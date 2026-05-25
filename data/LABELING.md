# 标注与数据说明

## 当前 train 船型（混合）

| 前缀 | 张数 | 船型特点 | cabin 标哪里 |
|------|------|----------|--------------|
| **huizhong6** / **drycargo** | 10 | 侧视货船，甲板/舱口较开敞 | 中间主甲板或露天货舱开口 |
| **baycargo** | 2 | **露天货仓**（凹形开口，见 `baycargo_tv_16p50_t001`） | 中间**凹陷货舱开口**外接矩形，不含船尾白楼 |
| **bihai_*** | 8 | 化学品/产品船，甲板较封闭 | 侧视**主甲板载货段**（工程近似），仍不含驾驶楼 |

**统一原则（贴近专利「船舱外框」）：**

- **ship (0)**：整船（船头→船尾，水线→最高点含桅杆）
- **cabin (1)**：侧视可见的**载货/露天舱口区域**外接矩形；**never** 船尾白色上层建筑（驾驶楼）
- 舱口前后高低不一：顶取开口最高、底取最低、左右取最宽（YOLO 只能横平竖直）

### baycargo 露天货仓示例（`baycargo_tv_16p50_t001`）

```text
  船头   [  凹形露天货舱开口（标 cabin）  ]   [白楼=驾驶楼，不标 cabin]
         ↑ 看得见舱壁/舱沿的整块区域
  ├──────────── ship 整船 ────────────────────┤
```

不要标：船底水线窄条、不要把 cabin 与 ship 做成同宽同高的底边带。

---

## LabelImg 操作

| 步骤 | 设置 |
|------|------|
| Open Dir | `data/images/train` → 再标 `val` |
| Change Save Dir | `data/labels/train`（或 val） |
| 格式 | **YOLO**（不是 PascalVOC / xml） |

类别顺序（`data/classes.txt`）：`0=ship`，`1=cabin`

---

## 混合数据集训练说明

train 里**开放舱（huizhong6/drycargo/baycargo）与较封闭（bihai）并存**，可以训练，但：

1. **标注语义要统一**：cabin 始终 =「货舱/舱口开口」，不是驾驶楼、不是整船
2. **优先标开放舱侧视图**（更贴专利 Coefload 物理意义）
3. **bihai** 若看不清舱口，标主甲板中段即可，README 注明船型差异
4. **载重精度**仍用 `samples/load_demo/` mock（方案 A），不在混合 train 上声称空/半/满验证

---

## 标完检查

```bash
bash scripts/run_verify.sh
# 或: source .venv/bin/activate && python3 scripts/verify_labels.py
open data/verify/train
```

## 训练（标完后）

```bash
source .venv/bin/activate
python scripts/train.py --epochs 80
python scripts/export_onnx.py
python scripts/infer.py --image data/images/val/huizhong6_tv_10p50_v000.jpg
```

载重 mock：`python scripts/demo_load_all.py`

## 专利依据（简述）

CN 118397574 A：检测 ship + cabin 框，`Coefload=wcabin/hcabin`；采集含**沙船**及侧舷监测。  
本仓库公开数据为多种货船混合；**开放舱**最贴专利附图，**封闭/化学品船**的 cabin 为同一规则下的工程近似。
