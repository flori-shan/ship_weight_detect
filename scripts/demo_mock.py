#!/usr/bin/env python3
"""Mock load detection demo without YOLO weights."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.load_estimator import BBox, Thresholds
from src.pipeline import run_on_detections, save_json
from src.visualize import draw_results


def load_mock(path: Path) -> tuple[Path, list[BBox], list[BBox]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    image = Path(data["image"])
    if not image.is_absolute():
        image = ROOT / image
    ships = [BBox(*box) for box in data["ships"]]
    cabins = [BBox(*box) for box in data["cabins"]]
    return image, ships, cabins


def main() -> None:
    parser = argparse.ArgumentParser(description="载重判别 mock 演示（无需权重）")
    parser.add_argument(
        "--mock",
        type=Path,
        default=ROOT / "samples" / "load_demo" / "half.json",
        help="mock 标注 JSON",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=ROOT / "configs" / "thresholds.yaml",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=ROOT / "outputs" / "mock",
    )
    args = parser.parse_args()

    image, ships, cabins = load_mock(args.mock)
    if not image.exists():
        raise SystemExit(f"图片不存在: {image}")

    thresholds = Thresholds.from_yaml(args.config)
    results = run_on_detections(image, ships, cabins, thresholds)

    stem = args.mock.stem
    json_path = args.out_dir / f"{stem}.json"
    viz_path = args.out_dir / f"{stem}_viz.jpg"
    save_json(results, json_path, image)
    draw_results(image, results, viz_path)

    print(f"Mock: {args.mock.name}")
    print(f"输入图片: {image}")
    print(f"输出 JSON: {json_path}")
    print(f"输出可视化: {viz_path}")
    for i, r in enumerate(results, 1):
        print(f"  #{i} status={r.status.value} coef_load={r.coef_load:.3f}")


if __name__ == "__main__":
    main()
