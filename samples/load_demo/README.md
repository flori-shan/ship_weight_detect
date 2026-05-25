# 载重 Mock 演示（方案 A · 专利 S4）

公开数据**没有空/半/满载标注**，因此载重判别用 **预设 bbox + 多张示例图** 演示专利公式，与 `data/` 检测训练分离。

## 设计说明

**不是**「同一张图 P 三个框假装三种载重」。

Mock 使用 **三张不同的 huizhong6 侧视帧**，各自带 **真实 hand-label 的 ship/cabin 框**（几何本就不一样），算出的 Coefload 分别落在空/半/满演示区间内，用来说明：

```text
不同侧视帧 → 不同 cabin 宽高 → 不同 Coefload → 阈值分档
```

上线后：同一机位、**不同吃水时刻**拍到的图，检测框会自然变化，再接同一套 S4 公式。

> **诚实边界**：这三帧的「空/半/满」是 **按系数区间归类** 的示意，不是客户确认的真实载重状态。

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
检测 (S2–S3)  data/ 真实图 + YOLO  →  ship/cabin 框
载重 (S4)      本目录 mock bbox     →  Coefload + 三档（示意）
```

生产环境：S3 输出 cabin 框 → 直接接 S4，无需 mock。
