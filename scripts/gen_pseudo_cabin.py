#!/usr/bin/env python3
"""Derive pseudo cabin boxes from ship boxes for baseline training."""

from __future__ import annotations

import argparse
from pathlib import Path


def yolo_to_xywh(line: str) -> tuple[int, float, float, float, float]:
    parts = line.split()
    return int(parts[0]), float(parts[1]), float(parts[2]), float(parts[3]), float(parts[4])


def xywh_to_yolo(cls_id: int, cx: float, cy: float, w: float, h: float) -> str:
    return f"{cls_id} {cx:.6f} {cy:.6f} {w:.6f} {h:.6f}"


def pseudo_cabin_from_ship(cx: float, cy: float, w: float, h: float) -> tuple[float, float, float, float]:
    """Side-view heuristic: cabin = upper-center deck opening of ship box."""
    cabin_w = w * 0.72
    cabin_h = h * 0.52
    cabin_cx = cx
    cabin_cy = cy - h * 0.12
    cabin_cx = min(max(cabin_cx, cabin_w / 2), 1 - cabin_w / 2)
    cabin_cy = min(max(cabin_cy, cabin_h / 2), 1 - cabin_h / 2)
    return cabin_cx, cabin_cy, cabin_w, cabin_h


def process_label(path: Path, replace: bool = False) -> int:
    lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    ships = [yolo_to_xywh(ln) for ln in lines if yolo_to_xywh(ln)[0] == 0]
    cabins = [yolo_to_xywh(ln) for ln in lines if yolo_to_xywh(ln)[0] == 1]
    if cabins and not replace:
        return 0

    out = [ln for ln in lines if yolo_to_xywh(ln)[0] == 0]
    added = 0
    for _cls, cx, cy, w, h in ships:
        ccx, ccy, cw, ch = pseudo_cabin_from_ship(cx, cy, w, h)
        out.append(xywh_to_yolo(1, ccx, ccy, cw, ch))
        added += 1

    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return added


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-root", type=Path, default=Path(__file__).resolve().parents[1] / "data")
    parser.add_argument("--replace", action="store_true")
    args = parser.parse_args()

    total = 0
    for split in ("train", "val"):
        lbl_dir = args.data_root / "labels" / split
        for lbl in sorted(lbl_dir.glob("*.txt")):
            total += process_label(lbl, replace=args.replace)
    print(f"已写入 pseudo cabin 标签，共 {total} 个 cabin 框")
    print("说明: baseline 用，正式训练请用手标 cabin 覆盖。")


if __name__ == "__main__":
    main()
