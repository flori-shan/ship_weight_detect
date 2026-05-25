#!/usr/bin/env python3
"""Export YOLO .pt weights to ONNX."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--weights", type=Path, default=ROOT / "weights" / "best.pt")
    parser.add_argument("--out", type=Path, default=ROOT / "weights" / "best.onnx")
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--half", action="store_true", help="FP16 ONNX")
    args = parser.parse_args()

    if not args.weights.exists():
        raise SystemExit(f"权重不存在: {args.weights}")

    from ultralytics import YOLO

    model = YOLO(str(args.weights))
    exported = model.export(
        format="onnx",
        imgsz=args.imgsz,
        half=args.half,
        simplify=True,
        opset=12,
    )
    exported_path = Path(exported)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    if exported_path.resolve() != args.out.resolve():
        shutil.copy2(exported_path, args.out)
    print(f"ONNX 已导出: {args.out}")


if __name__ == "__main__":
    main()
