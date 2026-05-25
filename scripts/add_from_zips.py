#!/usr/bin/env python3
"""Incrementally add curated images from new zip packs into data/."""

from __future__ import annotations

import argparse
import importlib.util
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

_spec = importlib.util.spec_from_file_location(
    "curate_dataset", ROOT / "scripts" / "curate_dataset.py"
)
_curate = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_curate)

collect_from_zip = _curate.collect_from_zip
parse_dldete = _curate.parse_dldete
pick_diverse = _curate.pick_diverse
CURATE_ROOT = _curate.ROOT

NEW_ZIPS = [
    ("huizhong6", CURATE_ROOT / "20250106103943_2002_AT_413212990_1.zip", 6, 2),
    ("baycargo", CURATE_ROOT / "20250314154739_2002_AT_200000000_1.zip", 4, 1),
]

NEW_SKIP = {
    "20250106103942_2003_AT_413212990_1.zip": "与 2002 同场景重复",
    "20250114144131_2002_AT_200000000_1.zip": "目标过小/过远，不适合标 cabin",
    "20250117103453_2003_AT_413697880_1.zip": "多目标混杂、检测置信度低",
    "20250117103454_2002_AT_413697880_1.zip": "多目标混杂、检测置信度低",
}


def next_index(data_root: Path, split: str, prefix: str, modality: str) -> int:
    img_dir = data_root / "images" / split
    best = -1
    token = f"{prefix}_{modality}_"
    suffix = f"_{split[0]}"
    for path in img_dir.glob(f"{token}*.jpg"):
        name = path.stem
        idx_part = name.split(suffix)[-1] if suffix in name else name[-3:]
        if idx_part.isdigit():
            best = max(best, int(idx_part))
    return best + 1


def append_manifest(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        old = path.read_text(encoding="utf-8")
        if "## 增量添加" not in old:
            old += "\n## 增量添加\n\n| 新文件名 | split | 来源 | 船名 | 模态 | 焦距 |\n|---|---|---|---|---|---|\n"
        path.write_text(old + "".join(lines), encoding="utf-8")
    else:
        header = "# 数据集筛选报告\n\n## 增量添加\n\n| 新文件名 | split | 来源 | 船名 | 模态 | 焦距 |\n|---|---|---|---|---|---|\n"
        path.write_text(header + "".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-root", type=Path, default=ROOT / "data")
    args = parser.parse_args()

    selected: list[dict] = []
    for prefix, zpath, tv_q, ir_q in NEW_ZIPS:
        if not zpath.exists():
            print(f"跳过缺失: {zpath.name}")
            continue
        all_recs = collect_from_zip(prefix, zpath)
        tv = [r for r in all_recs if r["modality"] == "tv"]
        ir = [r for r in all_recs if r["modality"] == "ir"]
        selected.extend(pick_diverse(tv, tv_q) + pick_diverse(ir, ir_q))

    train: list[dict] = []
    val: list[dict] = []
    by_group: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for r in selected:
        by_group[(r["prefix"], r["modality"])].append(r)
    for (_p, _m), items in by_group.items():
        items = sorted(items, key=lambda x: x["ts"])
        n_val = max(1, int(len(items) * 0.25)) if len(items) >= 4 else 1
        val.extend(items[:n_val])
        train.extend(items[n_val:])

    manifest_lines: list[str] = []

    def emit(split: str, items: list[dict]) -> None:
        for r in items:
            idx = next_index(args.data_root, split, r["prefix"], r["modality"])
            focal = (r.get("focal") or "0").replace(".", "p")
            new_name = f"{r['prefix']}_{r['modality']}_{focal}_{split[0]}{idx:03d}.jpg"
            img_path = args.data_root / "images" / split / new_name
            lbl_path = args.data_root / "labels" / split / new_name.replace(".jpg", ".txt")
            img_path.parent.mkdir(parents=True, exist_ok=True)
            lbl_path.parent.mkdir(parents=True, exist_ok=True)
            img_path.write_bytes(r["img_bytes"])
            yolo = parse_dldete(r["dldete_text"], r["w"], r["h"])
            lbl_path.write_text("\n".join(yolo) + ("\n" if yolo else ""))
            manifest_lines.append(
                f"| `{new_name}` | {split} | `{r['zip']}` / `{r['inner']}` | "
                f"{r['ship_name']} | {r['modality']} | {r.get('focal','?')} |\n"
            )
            print(f"added {split}: {new_name}")

    emit("train", train)
    emit("val", val)

    append_manifest(args.data_root / "manifest" / "selected_images.md", manifest_lines)

    skip_path = args.data_root / "manifest" / "skipped_zips.md"
    old = skip_path.read_text(encoding="utf-8") if skip_path.exists() else "# 未纳入 data 的 zip\n\n"
    for name, reason in sorted(NEW_SKIP.items()):
        line = f"- `{name}`：{reason}\n"
        if line not in old:
            old += line
    skip_path.write_text(old, encoding="utf-8")

    n_train = len(list((args.data_root / "images" / "train").glob("*.jpg")))
    n_val = len(list((args.data_root / "images" / "val").glob("*.jpg")))
    print(f"added train={len(train)} val={len(val)} | total now train={n_train} val={n_val}")


if __name__ == "__main__":
    main()
