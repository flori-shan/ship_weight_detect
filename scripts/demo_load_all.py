#!/usr/bin/env python3
"""Run all load-demo mock cases (Plan A)."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

_spec = importlib.util.spec_from_file_location(
    "demo_mock", ROOT / "scripts" / "demo_mock.py"
)
_demo = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_demo)

load_mock = _demo.load_mock

from src.load_estimator import Thresholds  # noqa: E402
from src.pipeline import run_on_detections, save_json  # noqa: E402
from src.visualize import draw_results  # noqa: E402


def main() -> None:
    demo_dir = ROOT / "samples" / "load_demo"
    out_dir = ROOT / "outputs" / "mock"
    config = ROOT / "configs" / "thresholds.yaml"
    thresholds = Thresholds.from_yaml(config)

    print("=" * 60)
    print("方案 A：载重判别 Mock 演示（专利 S4，无需 YOLO 权重）")
    print("=" * 60)
    print(f"阈值: loadhalf={thresholds.loadhalf}, loadfull={thresholds.loadfull}\n")

    rows: list[tuple[str, float, str, str, bool]] = []

    for name in ("empty", "half", "full"):
        mock_path = demo_dir / f"{name}.json"
        meta = json.loads(mock_path.read_text(encoding="utf-8"))
        image, ships, cabins = load_mock(mock_path)
        results = run_on_detections(image, ships, cabins, thresholds)

        json_path = out_dir / f"{name}.json"
        viz_path = out_dir / f"{name}_viz.jpg"
        save_json(results, json_path, image)
        draw_results(image, results, viz_path)

        r = results[0]
        ok = r.status.value == meta.get("load_status_expected", name)
        rows.append((name, r.coef_load, r.status.value, meta.get("description", ""), ok))
        print(f"[{name}] coef={r.coef_load:.2f} → {r.status.value:5s}  viz={viz_path.name}")

    print("\n汇总:")
    print(f"{'档位':<8} {'Coefload':<10} {'输出':<8} {'符合预期'}")
    for name, coef, status, _, ok in rows:
        print(f"{name:<8} {coef:<10.2f} {status:<8} {'✓' if ok else '✗'}")

    summary = out_dir / "summary.json"
    summary.write_text(
        json.dumps(
            [
                {"case": n, "coef_load": c, "status": s, "ok": ok}
                for n, c, s, _, ok in rows
            ],
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"\n输出目录: {out_dir}")
    print("检测 pipeline 见: python scripts/train.py → scripts/infer.py")


if __name__ == "__main__":
    main()
