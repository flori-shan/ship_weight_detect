# 载重 Mock 演示

公开数据**没有空/半/满载标注**，用 **预设 bbox + 三张示例图** 演示载重分档公式，与 `data/` 检测训练分开。

## 设计说明

**不是**「同一张图 P 三个框假装三种载重」。

Mock 使用 **三张不同的 huizhong6 侧视帧**，各自带 hand-label 的 ship/cabin 框，算出的 Coefload 分别落在空/半/满演示区间内：

```text
不同侧视帧 → 不同 cabin 宽高 → 不同 Coefload → 阈值分档
```

上线后：`infer.py` 检出 cabin 框 → `load_estimator.py` 分档，无需 mock。

> 三帧的「空/半/满」是按系数区间归类的**示意**，不是客户确认的真实载重。专利步骤编号见 [`docs/patent_flow.md`](../docs/patent_flow.md)。

## 文件

| 文件 | 说明 |
|------|------|
| `empty_side.jpg` | 示例帧 A → cabin 较宽 → 空载区间 |
| `half_side.jpg` | 示例帧 B → cabin 中等 → 半载区间 |
| `full_side.jpg` | 示例帧 C → cabin 较窄 → 满载区间 |
| `empty.json` / `half.json` / `full.json` | 各帧 ship/cabin 像素框 |

## 一键跑三档

```bash
python3 scripts/demo_load_all.py
# 输出: outputs/mock/empty|half|full.json + *_viz.jpg + summary.json
```

## 与检测的关系

```text
检测   data/ + YOLO（train.py / infer.py）  →  ship/cabin 框
载重   本目录 mock bbox                     →  Coefload + 三档（示意）
```

生产环境：检测输出的 cabin 框直接接载重分档，无需 mock。
