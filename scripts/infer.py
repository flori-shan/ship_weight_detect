#!/usr/bin/env python3
"""End-to-end: YOLO (ONNX) detect + load estimation."""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.load_estimator import Thresholds
from src.pipeline import run_on_image, save_json
from src.visualize import draw_results


def resolve_weights(explicit: Path | None) -> Path:
    if explicit is not None:
        return explicit
    onnx = ROOT / "weights" / "best.onnx"
    pt = ROOT / "weights" / "best.pt"
    if onnx.exists():
        return onnx
    return pt


def main() -> None:
    parser = argparse.ArgumentParser(description="检测(PT/ONNX) + 载重判别")
    parser.add_argument("--image", type=Path, required=True)
    parser.add_argument("--weights", type=Path, default=None, help="best.onnx 或 best.pt")
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "thresholds.yaml")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "outputs" / "infer")
    args = parser.parse_args()

    weights = resolve_weights(args.weights)
    if not args.image.exists():
        raise SystemExit(f"图片不存在: {args.image}")
    if not weights.exists():
        raise SystemExit(
            f"权重不存在: {weights}\n请先运行: python scripts/train.py\n"
            "载重 mock 演示: python scripts/demo_load_all.py"
        )

    thresholds = Thresholds.from_yaml(args.config)
    t0 = time.perf_counter()
    results = run_on_image(args.image, weights, args.config, thresholds)
    elapsed_ms = (time.perf_counter() - t0) * 1000

    stem = args.image.stem
    json_path = args.out_dir / f"{stem}.json"
    viz_path = args.out_dir / f"{stem}_viz.jpg"
    save_json(results, json_path, args.image, backend=weights.suffix)
    draw_results(args.image, results, viz_path)

    print(f"backend: {weights.suffix} ({weights.name})")
    print(f"输入: {args.image}")
    print(f"推理+载重: {elapsed_ms:.1f} ms")
    print(f"JSON: {json_path}")
    print(f"可视化: {viz_path}")
    if not results:
        print("未得到 ship 检测；请检查权重或降低 conf_threshold。")
        return
    for i, r in enumerate(results, 1):
        print(
            f"  #{i} status={r.status.value} coef={r.coef_load:.3f} "
            f"cabin=({r.cabin.w:.0f}x{r.cabin.h:.0f})"
        )


if __name__ == "__main__":
    main()
