from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from src.load_estimator import LoadResult, LoadStatus

STATUS_COLORS = {
    LoadStatus.EMPTY: (0, 200, 80),
    LoadStatus.HALF: (255, 180, 0),
    LoadStatus.FULL: (255, 60, 60),
}


def draw_results(image_path: Path, results: list[LoadResult], out_path: Path) -> None:
    img = Image.open(image_path).convert("RGB")
    draw = ImageDraw.Draw(img)

    for idx, item in enumerate(results, start=1):
        ship = item.ship
        cabin = item.cabin
        color = STATUS_COLORS[item.status]

        draw.rectangle(
            [ship.x, ship.y, ship.x + ship.w, ship.y + ship.h],
            outline=(0, 200, 80),
            width=3,
        )
        draw.text((ship.x + 4, max(0, ship.y - 18)), "ship", fill=(0, 200, 80))
        draw.rectangle(
            [cabin.x, cabin.y, cabin.x + cabin.w, cabin.y + cabin.h],
            outline=color,
            width=3,
        )
        label = f"cabin {item.status.value} coef={item.coef_load:.2f}"
        draw.text((cabin.x + 4, max(0, cabin.y - 18)), label, fill=color)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
