from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

from src.load_estimator import BBox


@dataclass(frozen=True)
class Detection:
    cls_id: int
    cls_name: str
    conf: float
    bbox: BBox


CLASS_NAMES = {0: "ship", 1: "cabin"}


def load_config(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def heuristic_cabin_from_ship(ship: BBox) -> BBox:
    """Fallback when model misses cabin (baseline / ship-only detections)."""
    w = ship.w * 0.72
    h = ship.h * 0.52
    x = ship.x + (ship.w - w) / 2
    y = ship.y + ship.h * 0.08
    return BBox(x=x, y=y, w=w, h=h)


def _center_inside(inner: BBox, outer: BBox) -> bool:
    return (
        outer.x <= inner.cx <= outer.x + outer.w
        and outer.y <= inner.cy <= outer.y + outer.h
    )


def _iou(a: BBox, b: BBox) -> float:
    x1 = max(a.x, b.x)
    y1 = max(a.y, b.y)
    x2 = min(a.x + a.w, b.x + b.w)
    y2 = min(a.y + a.h, b.y + b.h)
    inter = max(0.0, x2 - x1) * max(0.0, y2 - y1)
    if inter <= 0:
        return 0.0
    union = a.w * a.h + b.w * b.h - inter
    return inter / union if union > 0 else 0.0


def pair_ship_cabin(
    ships: list[Detection],
    cabins: list[Detection],
    *,
    allow_heuristic: bool = True,
) -> list[tuple[Detection, Detection]]:
    pairs: list[tuple[Detection, Detection]] = []
    used_cabins: set[int] = set()

    for ship in ships:
        best_idx = -1
        best_score = -1.0
        for idx, cabin in enumerate(cabins):
            if idx in used_cabins:
                continue
            score = 0.0
            if _center_inside(cabin.bbox, ship.bbox):
                score = 1.0 + _iou(cabin.bbox, ship.bbox)
            else:
                score = _iou(cabin.bbox, ship.bbox)
            if score > best_score:
                best_score = score
                best_idx = idx
        if best_idx >= 0 and best_score > 0.05:
            used_cabins.add(best_idx)
            pairs.append((ship, cabins[best_idx]))
        elif allow_heuristic:
            pseudo = heuristic_cabin_from_ship(ship.bbox)
            pairs.append(
                (
                    ship,
                    Detection(1, "cabin", ship.conf, pseudo),
                )
            )

    return pairs


def _parse_ultralytics_result(result) -> tuple[list[Detection], list[Detection]]:
    ships: list[Detection] = []
    cabins: list[Detection] = []
    names = result.names

    for box in result.boxes:
        cls_id = int(box.cls.item())
        conf = float(box.conf.item())
        x1, y1, x2, y2 = box.xyxy[0].tolist()
        bbox = BBox(x=x1, y=y1, w=x2 - x1, h=y2 - y1)
        cls_name = names.get(cls_id, CLASS_NAMES.get(cls_id, str(cls_id)))
        det = Detection(cls_id=cls_id, cls_name=cls_name, conf=conf, bbox=bbox)
        if cls_id == 0:
            ships.append(det)
        elif cls_id == 1:
            cabins.append(det)

    return ships, cabins


class ShipLoadDetector:
    """YOLOv8 detector; supports .pt and .onnx via Ultralytics."""

    def __init__(self, weights: Path, config_path: Path):
        from ultralytics import YOLO

        self.weights = weights
        self.backend = weights.suffix.lower()
        self.model = YOLO(str(weights))
        cfg = load_config(config_path)
        self.conf = float(cfg.get("conf_threshold", 0.25))
        self.iou = float(cfg.get("iou_threshold", 0.45))

    def detect(self, image_path: Path) -> tuple[list[Detection], list[Detection]]:
        results = self.model.predict(
            source=str(image_path),
            conf=self.conf,
            iou=self.iou,
            verbose=False,
        )[0]
        return _parse_ultralytics_result(results)
