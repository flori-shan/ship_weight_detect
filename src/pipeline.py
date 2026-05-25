from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from src.detector import ShipLoadDetector, pair_ship_cabin
from src.load_estimator import BBox, LoadResult, Thresholds, estimate_load
from src.visualize import draw_results


def run_on_detections(
    image_path: Path,
    ships: list[BBox],
    cabins: list[BBox],
    thresholds: Thresholds,
) -> list[LoadResult]:
    from src.detector import Detection

    ship_dets = [Detection(0, "ship", 1.0, s) for s in ships]
    cabin_dets = [Detection(1, "cabin", 1.0, c) for c in cabins]
    pairs = pair_ship_cabin(ship_dets, cabin_dets)
    return [estimate_load(ship.bbox, cabin.bbox, thresholds) for ship, cabin in pairs]


def run_on_image(
    image_path: Path,
    weights: Path,
    config_path: Path,
    thresholds: Thresholds,
    *,
    allow_heuristic_cabin: bool = True,
) -> list[LoadResult]:
    detector = ShipLoadDetector(weights, config_path)
    ships, cabins = detector.detect(image_path)
    pairs = pair_ship_cabin(ships, cabins, allow_heuristic=allow_heuristic_cabin)
    return [estimate_load(s.bbox, c.bbox, thresholds) for s, c in pairs]


def save_json(
    results: list[LoadResult],
    out_path: Path,
    image_path: Path,
    *,
    backend: str | None = None,
) -> None:
    payload = {
        "image": str(image_path),
        "backend": backend,
        "results": [
            {
                "ship": asdict(r.ship),
                "cabin": asdict(r.cabin),
                "coef_load": round(r.coef_load, 4),
                "status": r.status.value,
            }
            for r in results
        ],
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
