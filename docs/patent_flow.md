# 专利流程对照

专利：CN 118397574 A — 基于计算机视觉实现船舶载重判别方法及系统

| 步骤 | 专利描述 | 本仓库实现 |
|------|----------|------------|
| S1 | 采集航行船舶图像 | `data/images/`（雷达学报子集） |
| S2 | 标注 ship/cabin，训练 YOLO | LabelImg + `scripts/train.py` (YOLOv8) |
| S3 | 推理得到 ship/cabin 框 | `scripts/infer.py` → `src/detector.py` |
| S4 | Coefload = wcabin/hcabin，阈值分级 | `src/load_estimator.py` + `configs/thresholds.yaml` |

载重 mock 演示（无权重）：`scripts/demo_mock.py` + `samples/load_demo/`
