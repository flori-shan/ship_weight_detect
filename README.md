# 船舶载重判别

复现专利 [CN 118397574 A](docs/patent_flow.md) 的思路：侧视 TV 图像 → 检测 **ship / cabin** → `Coefload = wcabin / hcabin` → 按阈值输出空/半/满载。

数据来自雷达学报公开 TV 样本（train 20 + val 9），自己补标了 cabin。YOLOv8n 训了一版 baseline，公式和分档代码都接好了。

**有个前提要说清楚：** 公开数据没有载重标签，也没法从连拍里看出空/半/满。所以检测走真实 pipeline，载重分档用 `samples/load_demo/` 里三张示例图做 mock——只证明分档公式能跑通，不声称真实精度。

---

## 怎么跑

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python3 scripts/demo_load_all.py          # 载重三档 mock，不用训模型
bash scripts/run_verify.sh                # 看标注可视化
python3 scripts/train.py --epochs 80 --export-onnx   # 本地出 best.pt / best.onnx
python3 scripts/infer.py --image data/images/val/huizhong6_tv_10p50_v000.jpg
```

仓库自带 `weights/yolov8n.pt`；`best.pt` 体积大在 `.gitignore` 里，clone 后需自己训。细节见 [`data/LABELING.md`](data/LABELING.md)、[`samples/load_demo/README.md`](samples/load_demo/README.md)。

---

## 流程

```text
采集 → LabelImg 标 ship/cabin → YOLOv8 训练/推理 → Coefload → 阈值 → empty / half / full
         data/                  scripts/train.py     load_estimator.py   thresholds.yaml
                              scripts/infer.py
```

上线时：`infer.py` 检出的 cabin 框 → `load_estimator.py` 算 Coefload → 比阈值出档位。本仓库缺载重标签，后半段单独用 mock 演示。

（专利里的 S1–S4 步骤对照见 [`docs/patent_flow.md`](docs/patent_flow.md)。）

分档规则（`configs/thresholds.yaml`，演示值 `loadhalf=2.8`, `loadfull=2.2`）：

```text
Coefload > 2.8        → empty
2.2 ~ 2.8             → half
Coefload < 2.2        → full
```

生产阈值按船型 + 机位 + 客户装卸记录标定，不能全球通用。

---

## 标注

两类框：`ship` 整船；`cabin` 侧视载货区（露天舱口或主甲板段），不含驾驶楼。混合了 huizhong6 / drycargo / baycargo / bihai，细则见 `data/LABELING.md`。

![huizhong6](docs/images/label_huizhong6.jpg)
![baycargo](docs/images/label_baycargo.jpg)
![bihai](docs/images/label_bihai.jpg)

---

## 检测结果（baseline）

val 9 张上：mAP@0.5 **55%**，Recall **48%**（cabin 框偏扁，小样本下漏检多）。M4 CPU + ONNX 约 **16 FPS**。样本量不够，指标只说明链路通了。

![val 预测](docs/images/val_pred.jpg)

---

## 载重 mock

真实场景里，空/半/满应是**不同吃水、不同照片**，检测出的 cabin 框自然变。Mock 选了三张不同的 huizhong6 侧视帧，用各自标注框算出不同 Coefload，落在三档阈值里——**仅演示分档逻辑，不是这三张图的真实载重**。

```bash
python3 scripts/demo_load_all.py
```

| empty | half | full |
|:---:|:---:|:---:|
| ![empty](docs/images/mock_empty.jpg) | ![half](docs/images/mock_half.jpg) | ![full](docs/images/mock_full.jpg) |

---

## 目录

```text
configs/thresholds.yaml
data/                  图片 + YOLO 标签
samples/load_demo/     载重 mock
src/                   detector, load_estimator, pipeline
scripts/               train, infer, demo_load_all, verify_labels
docs/images/           README 附图
```

---

## 已知限制

- 29 张混合船型，检测精度有限；infer 输出的档位不能当真实载重。
- 封闭船（bihai）的 cabin 是工程近似；AIS 有船长船宽，替代不了像素级 cabin 框。
- 演示阈值 2.8 / 2.2 是占位，上线要客户数据标定。

专利全文对照见 [`docs/patent_flow.md`](docs/patent_flow.md)（含 S1–S4 步骤表）。
