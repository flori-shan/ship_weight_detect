#!/usr/bin/env python3
"""Train YOLOv8 baseline and optionally export ONNX."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def patch_data_yaml(data_yaml: Path) -> None:
    text = data_yaml.read_text(encoding="utf-8")
    abs_data = (ROOT / "data").resolve()
    lines = []
    for line in text.splitlines():
        if line.startswith("path:"):
            lines.append(f"path: {abs_data}")
        else:
            lines.append(line)
    data_yaml.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=ROOT / "data" / "data.yaml")
    parser.add_argument("--model", default=str(ROOT / "weights" / "yolov8n.pt"), help="预训练权重")
    parser.add_argument("--epochs", type=int, default=50)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=4)
    parser.add_argument("--name", default="ship_load_baseline")
    parser.add_argument("--pseudo-cabin", action="store_true", help="从 ship 框自动生成 cabin（仅 baseline）")
    parser.add_argument("--export-onnx", action="store_true", help="训练后导出 ONNX")
    args = parser.parse_args()

    if args.pseudo_cabin:
        subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "gen_pseudo_cabin.py"), "--replace"],
            check=True,
        )

    patch_data_yaml(args.data)

    from ultralytics import YOLO

    model = YOLO(args.model)
    results = model.train(
        data=str(args.data),
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        project=str(ROOT / "runs" / "detect"),
        name=args.name,
        exist_ok=True,
        patience=15,
        workers=0,
    )

    best = Path(results.save_dir) / "weights" / "best.pt"
    out_pt = ROOT / "weights" / "best.pt"
    out_pt.parent.mkdir(parents=True, exist_ok=True)
    if best.exists():
        out_pt.write_bytes(best.read_bytes())
        print(f"baseline PT: {out_pt}")

    if args.export_onnx and out_pt.exists():
        subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "export_onnx.py"),
                "--weights",
                str(out_pt),
            ],
            check=True,
        )


if __name__ == "__main__":
    main()
