#!/usr/bin/env python3
"""Curate TV/IR images + DLDete ship labels from radar journal zip packs."""

from __future__ import annotations

import argparse
import re
import shutil
import struct
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# 可用于 ship/cabin 检测的 session（2002/2003 成对时只取 2002）
USE_ZIPS = [
    ("drycargo", ROOT / "20250107155816_2002_AT_412331720_1.zip", 14, 4),
    ("bihai_anchor", ROOT / "20250305103638_2002_AT_413203610_1.zip", 8, 3),
    ("bihai_sail", ROOT / "20250312101233_2002_AT_413203610_1.zip", 8, 3),
]

SKIP_ZIPS = {
    "20250106102222_2003_AT_412450000_1.zip": "客船，不适合载重",
    "20250117101738_2003_AT_352003977_1.zip": "以尾视/多目标为主",
    "20250117101739_2002_AT_352003977_1.zip": "以尾视/多目标为主",
    "20250124112948_2002_ST_413021330_1.zip": "搜救船",
    "20250124112948_2003_ST_413021330_1.zip": "搜救船",
    "20250124121318_2002_AT_414150000_1.zip": "搜救船",
    "20250124121319_2003_AT_414150000_1.zip": "搜救船",
    "20250107155816_2003_AT_412331720_1.zip": "与 2002 同场景重复",
    "20250305103638_2003_AT_413203610_1.zip": "与 2002 同场景重复",
    "20250312101233_2003_AT_413203610_1.zip": "与 2002 同场景重复",
}


def jpeg_size(path: Path) -> tuple[int, int]:
    with open(path, "rb") as f:
        data = f.read()
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i >= len(data):
            break
        marker = data[i]
        i += 1
        if marker in (0xC0, 0xC1, 0xC2):
            i += 3
            h = struct.unpack(">H", data[i : i + 2])[0]
            w = struct.unpack(">H", data[i + 2 : i + 4])[0]
            return w, h
        if i + 1 >= len(data):
            break
        seglen = struct.unpack(">H", data[i : i + 2])[0]
        i += seglen
    raise ValueError(f"cannot read jpeg: {path}")


def parse_meta(text: str) -> dict[str, str]:
    info: dict[str, str] = {}
    for line in text.splitlines():
        for sep in ("：", ":"):
            if sep in line:
                k, v = line.split(sep, 1)
                info[k.strip()] = v.strip()
                break
    return info


def parse_photo_meta(text: str) -> dict[str, str]:
    return parse_meta(text)


def parse_dldete(text: str, img_w: int, img_h: int, min_conf: float = 0.5) -> list[str]:
    lines: list[str] = []
    for raw in text.splitlines():
        parts = raw.strip().split(",")
        if len(parts) < 7:
            continue
        name = parts[1]
        conf = float(parts[2])
        if conf < min_conf:
            continue
        if "Passenger" in name and conf < 0.6:
            continue
        if "Buoy" in name:
            continue
        x, y, w, h = map(float, parts[3:7])
        if w * h < 4000:
            continue
        cx = (x + w / 2) / img_w
        cy = (y + h / 2) / img_h
        nw = w / img_w
        nh = h / img_h
        cx = min(max(cx, 0), 1)
        cy = min(max(cy, 0), 1)
        nw = min(max(nw, 0), 1)
        nh = min(max(nh, 0), 1)
        lines.append(f"0 {cx:.6f} {cy:.6f} {nw:.6f} {nh:.6f}")
    return lines


def score_record(rec: dict) -> float:
    cargo_area = 0.0
    cargo_conf = 0.0
    for parts in rec["dldete_lines"]:
        p = parts.split(",")
        if len(p) < 7:
            continue
        if "Cargo" not in p[1]:
            continue
        conf = float(p[2])
        w, h = float(p[5]), float(p[6])
        area = w * h * conf
        if area > cargo_area:
            cargo_area = area
            cargo_conf = conf
    if cargo_area <= 0:
        return 0.0
    focal = float(rec.get("focal") or 10.5)
    focal_bonus = 1.0 if 8.0 <= focal <= 20.0 else 0.7
    return cargo_area * focal_bonus


def collect_from_zip(prefix: str, zpath: Path) -> list[dict]:
    records: list[dict] = []
    with zipfile.ZipFile(zpath) as z:
        session_meta = parse_meta(z.read(zpath.stem + ".txt").decode("utf-8-sig", errors="ignore"))
        for name in z.namelist():
            if not name.endswith(".jpg"):
                continue
            modality = "tv" if "_TV_" in name else "ir" if "_Inf_" in name else None
            if modality is None:
                continue
            base = name[:-4]
            meta_name = base + ".txt"
            dldete_name = base + "_DLDete.txt"
            if dldete_name not in z.namelist():
                continue
            img_bytes = z.read(name)
            tmp = ROOT / ".tmp_curate" / name
            tmp.parent.mkdir(parents=True, exist_ok=True)
            tmp.write_bytes(img_bytes)
            w, h = jpeg_size(tmp)
            photo_meta = {}
            if meta_name in z.namelist():
                photo_meta = parse_photo_meta(z.read(meta_name).decode("utf-8-sig", errors="ignore"))
            dldete_text = z.read(dldete_name).decode("utf-8", errors="ignore")
            dldete_lines = [ln for ln in dldete_text.splitlines() if ln.strip()]
            ts = 0
            m = re.search(r"_(\d{8})(\d{6})_\d+\.jpg$", name)
            if m:
                ts = int(m.group(1) + m.group(2))
            rec = {
                "prefix": prefix,
                "modality": modality,
                "zip": zpath.name,
                "inner": name,
                "img_bytes": img_bytes,
                "w": w,
                "h": h,
                "dldete_lines": dldete_lines,
                "dldete_text": dldete_text,
                "focal": photo_meta.get("焦距"),
                "az": photo_meta.get("中心点方位(°)"),
                "ts": ts,
                "ship_name": session_meta.get("船名(AIS)", ""),
                "ship_type": session_meta.get("船只类型(AIS)", ""),
            }
            rec["score"] = score_record(rec)
            if rec["score"] > 0 and parse_dldete(dldete_text, w, h):
                records.append(rec)
    return records


def pick_diverse(records: list[dict], quota: int) -> list[dict]:
    records = sorted(records, key=lambda r: -r["score"])
    picked: list[dict] = []
    by_focal: dict[str, list[dict]] = defaultdict(list)
    for r in records:
        by_focal[r.get("focal") or "unknown"].append(r)
    focals = sorted(by_focal.keys(), key=lambda x: float(x) if x.replace(".", "", 1).isdigit() else 999)
    per = max(1, quota // max(1, len(focals)))
    for focal in focals:
        group = sorted(by_focal[focal], key=lambda r: r["ts"])
        step = max(1, len(group) // per)
        for r in group[::step][:per]:
            picked.append(r)
    if len(picked) < quota:
        for r in records:
            if r not in picked:
                picked.append(r)
            if len(picked) >= quota:
                break
    return picked[:quota]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-root", type=Path, default=ROOT / "data")
    args = parser.parse_args()

    tmp = ROOT / ".tmp_curate"
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True, exist_ok=True)

    for split in ["train", "val"]:
        img_dir = args.data_root / "images" / split
        lbl_dir = args.data_root / "labels" / split
        if img_dir.exists():
            shutil.rmtree(img_dir)
        if lbl_dir.exists():
            shutil.rmtree(lbl_dir)
        img_dir.mkdir(parents=True)
        lbl_dir.mkdir(parents=True)

    selected: list[dict] = []
    report: list[str] = [
        "# 数据集筛选报告\n",
        f"生成时间：自动脚本 `scripts/curate_dataset.py`\n\n",
        "## 采用的 zip\n\n",
        "| 代号 | zip | TV | IR | 说明 |\n",
        "|---|---|---|---|---|\n",
    ]

    for prefix, zpath, tv_quota, ir_quota in USE_ZIPS:
        if not zpath.exists():
            print(f"跳过缺失: {zpath.name}")
            continue
        all_recs = collect_from_zip(prefix, zpath)
        tv_recs = [r for r in all_recs if r["modality"] == "tv"]
        ir_recs = [r for r in all_recs if r["modality"] == "ir"]
        picked = pick_diverse(tv_recs, tv_quota) + pick_diverse(ir_recs, ir_quota)
        selected.extend(picked)
        ship = picked[0]["ship_name"] if picked else "?"
        stype = picked[0]["ship_type"] if picked else "?"
        report.append(
            f"| {prefix} | `{zpath.name}` | {len(pick_diverse(tv_recs, tv_quota))} | "
            f"{len(pick_diverse(ir_recs, ir_quota))} | {ship} / {stype} |\n"
        )

    report.extend(["\n## 未采用的 zip\n\n", "| zip | 原因 |\n", "|---|---|\n"])
    for name, reason in sorted(SKIP_ZIPS.items()):
        report.append(f"| `{name}` | {reason} |\n")

    # 80/20 split：按 session + 模态分层，避免 val 全是 ir
    train: list[dict] = []
    val: list[dict] = []
    by_group: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for r in selected:
        by_group[(r["prefix"], r["modality"])].append(r)
    for (_prefix, _mod), items in by_group.items():
        items = sorted(items, key=lambda r: r["ts"])
        n_val = max(1, int(len(items) * 0.2)) if len(items) >= 3 else 1
        val.extend(items[:n_val])
        train.extend(items[n_val:])

    manifest = [
        "## 入选文件\n\n",
        "| 新文件名 | split | 来源 | 船名 | 模态 | 焦距 |\n",
        "|---|---|---|---|---|---|\n",
    ]

    counters: dict[tuple[str, str], int] = defaultdict(int)

    def emit(split: str, items: list[dict]) -> None:
        for r in items:
            key = (split, r["prefix"])
            idx = counters[key]
            counters[key] += 1
            focal = (r.get("focal") or "0").replace(".", "p")
            new_name = f"{r['prefix']}_{r['modality']}_{focal}_{split[0]}{idx:03d}.jpg"
            img_path = args.data_root / "images" / split / new_name
            lbl_path = args.data_root / "labels" / split / new_name.replace(".jpg", ".txt")
            img_path.write_bytes(r["img_bytes"])
            yolo = parse_dldete(r["dldete_text"], r["w"], r["h"])
            lbl_path.write_text("\n".join(yolo) + ("\n" if yolo else ""))
            manifest.append(
                f"| `{new_name}` | {split} | `{r['zip']}` / `{r['inner']}` | "
                f"{r['ship_name']} | {r['modality']} | {r.get('focal','?')} |\n"
            )

    emit("train", train)
    emit("val", val)

    report_path = args.data_root / "manifest" / "selected_images.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("".join(report + manifest), encoding="utf-8")

    skip_path = args.data_root / "manifest" / "skipped_zips.md"
    skip_lines = ["# 未纳入 data 的 zip\n\n"] + [f"- `{k}`：{v}\n" for k, v in sorted(SKIP_ZIPS.items())]
    skip_path.write_text("".join(skip_lines), encoding="utf-8")

    if tmp.exists():
        shutil.rmtree(tmp)

    print(f"train={len(train)} val={len(val)} total={len(train)+len(val)}")
    print(f"manifest: {report_path}")


if __name__ == "__main__":
    main()
