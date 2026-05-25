#!/usr/bin/env python3
"""Draw YOLO labels on images for manual review."""

from __future__ import annotations

import argparse
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:
    raise SystemExit("请先安装: pip install pillow") from exc

COLORS = {
    0: (0, 200, 80),   # ship
    1: (255, 80, 0),   # cabin
}
NAMES = {0: "ship", 1: "cabin"}


def parse_yolo_label(label_path: Path) -> list[tuple[int, float, float, float, float]]:
    boxes = []
    if not label_path.exists():
        return boxes
    for line in label_path.read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) != 5:
            continue
        cls_id = int(parts[0])
        cx, cy, w, h = map(float, parts[1:])
        boxes.append((cls_id, cx, cy, w, h))
    return boxes


def draw_boxes(image_path: Path, label_path: Path, out_path: Path) -> None:
    img = Image.open(image_path).convert("RGB")
    w, h = img.size
    draw = ImageDraw.Draw(img)

    for cls_id, cx, cy, bw, bh in parse_yolo_label(label_path):
        x1 = (cx - bw / 2) * w
        y1 = (cy - bh / 2) * h
        x2 = (cx + bw / 2) * w
        y2 = (cy + bh / 2) * h
        color = COLORS.get(cls_id, (255, 255, 0))
        draw.rectangle([x1, y1, x2, y2], outline=color, width=3)
        draw.text((x1 + 4, max(0, y1 - 16)), NAMES.get(cls_id, str(cls_id)), fill=color)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Visualize YOLO labels")
    parser.add_argument(
        "--data-root",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "data",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "data" / "verify",
    )
    parser.add_argument("--split", choices=["train", "val", "all"], default="all")
    args = parser.parse_args()

    splits = ["train", "val"] if args.split == "all" else [args.split]
    count = 0
    for split in splits:
        img_dir = args.data_root / "images" / split
        lbl_dir = args.data_root / "labels" / split
        for img_path in sorted(img_dir.glob("*.jpg")):
            lbl_path = lbl_dir / f"{img_path.stem}.txt"
            out_path = args.out_dir / split / f"{img_path.stem}_viz.jpg"
            draw_boxes(img_path, lbl_path, out_path)
            count += 1

    print(f"已生成 {count} 张可视化图: {args.out_dir}")


if __name__ == "__main__":
    main()
