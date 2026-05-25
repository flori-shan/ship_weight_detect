# 数据集筛选报告
生成时间：自动脚本 `scripts/curate_dataset.py`

## 采用的 zip

| 代号 | zip | TV | IR | 说明 |
|---|---|---|---|---|
| drycargo | `20250107155816_2002_AT_412331720_1.zip` | 14 | 4 | HUI ZHONG / 未知类型干货船 |
| bihai_anchor | `20250305103638_2002_AT_413203610_1.zip` | 8 | 3 | BIHAI 7 / 石油化学品船 |
| bihai_sail | `20250312101233_2002_AT_413203610_1.zip` | 8 | 3 | BIHAI 7 / 石油化学品船 |

## 未采用的 zip

| zip | 原因 |
|---|---|
| `20250106102222_2003_AT_412450000_1.zip` | 客船，不适合载重 |
| `20250107155816_2003_AT_412331720_1.zip` | 与 2002 同场景重复 |
| `20250117101738_2003_AT_352003977_1.zip` | 以尾视/多目标为主 |
| `20250117101739_2002_AT_352003977_1.zip` | 以尾视/多目标为主 |
| `20250124112948_2002_ST_413021330_1.zip` | 搜救船 |
| `20250124112948_2003_ST_413021330_1.zip` | 搜救船 |
| `20250124121318_2002_AT_414150000_1.zip` | 搜救船 |
| `20250124121319_2003_AT_414150000_1.zip` | 搜救船 |
| `20250305103638_2003_AT_413203610_1.zip` | 与 2002 同场景重复 |
| `20250312101233_2003_AT_413203610_1.zip` | 与 2002 同场景重复 |
## 入选文件

| 新文件名 | split | 来源 | 船名 | 模态 | 焦距 |
|---|---|---|---|---|---|
| `drycargo_tv_10p50_t000.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.58_20250107155857_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t001.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.58_20250107155918_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t002.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.58_20250107155939_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t003.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.57_20250107160000_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t004.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.58_20250107160021_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t005.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.55_20250107160042_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t006.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.56_20250107160103_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t007.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.56_20250107160123_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t008.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.56_20250107160144_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t009.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.56_20250107160205_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t010.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.56_20250107160225_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_t011.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.56_20250107160246_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_ir_5p00_t012.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_412331720_5.00_-0.790_12.57_20250107155945_2.jpg` | HUI ZHONG | ir | 5.00 |
| `drycargo_ir_5p00_t013.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_412331720_5.00_-0.790_12.56_20250107160113_2.jpg` | HUI ZHONG | ir | 5.00 |
| `drycargo_ir_5p00_t014.jpg` | train | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_412331720_5.00_-0.790_12.56_20250107160241_2.jpg` | HUI ZHONG | ir | 5.00 |
| `bihai_anchor_tv_19p00_t000.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_19.00_0.000_13.30_20250305103711_2.jpg` | BIHAI 7 | tv | 19.00 |
| `bihai_anchor_tv_10p50_t001.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.50_0.000_13.30_20250305103839_2.jpg` | BIHAI 7 | tv | 10.50 |
| `bihai_anchor_tv_19p00_t002.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_19.00_0.000_13.30_20250305103910_2.jpg` | BIHAI 7 | tv | 19.00 |
| `bihai_anchor_tv_12p00_t003.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_12.00_0.000_13.30_20250305103952_2.jpg` | BIHAI 7 | tv | 12.00 |
| `bihai_anchor_tv_10p50_t004.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.50_0.000_13.30_20250305104013_2.jpg` | BIHAI 7 | tv | 10.50 |
| `bihai_anchor_tv_10p50_t005.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.50_0.000_13.30_20250305104018_2.jpg` | BIHAI 7 | tv | 10.50 |
| `bihai_anchor_tv_18p20_t006.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_18.20_0.000_13.30_20250305104028_2.jpg` | BIHAI 7 | tv | 18.20 |
| `bihai_anchor_ir_5p00_t007.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_413203610_5.00_0.000_13.30_20250305103803_2.jpg` | BIHAI 7 | ir | 5.00 |
| `bihai_anchor_ir_5p00_t008.jpg` | train | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_413203610_5.00_0.000_13.30_20250305103920_2.jpg` | BIHAI 7 | ir | 5.00 |
| `bihai_sail_tv_26p40_t000.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_26.40_0.000_0.10_20250312101248_2.jpg` | BIHAI 7 | tv | 26.40 |
| `bihai_sail_tv_10p50_t001.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.50_0.000_0.10_20250312101254_2.jpg` | BIHAI 7 | tv | 10.50 |
| `bihai_sail_tv_10p50_t002.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.50_0.000_1.60_20250312101341_2.jpg` | BIHAI 7 | tv | 10.50 |
| `bihai_sail_tv_10p50_t003.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.50_0.000_1.70_20250312101351_2.jpg` | BIHAI 7 | tv | 10.50 |
| `bihai_sail_tv_10p50_t004.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.50_0.000_2.60_20250312101417_2.jpg` | BIHAI 7 | tv | 10.50 |
| `bihai_sail_tv_13p80_t005.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_13.80_0.000_11.90_20250312101726_2.jpg` | BIHAI 7 | tv | 13.80 |
| `bihai_sail_tv_10p60_t006.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.60_0.000_12.10_20250312101732_2.jpg` | BIHAI 7 | tv | 10.60 |
| `bihai_sail_ir_5p00_t007.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_413203610_5.00_0.000_2.90_20250312101428_2.jpg` | BIHAI 7 | ir | 5.00 |
| `bihai_sail_ir_5p00_t008.jpg` | train | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_413203610_5.00_0.000_7.40_20250312101600_2.jpg` | BIHAI 7 | ir | 5.00 |
| `drycargo_tv_10p50_v000.jpg` | val | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.58_20250107155815_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_tv_10p50_v001.jpg` | val | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_412331720_10.50_-0.790_12.58_20250107155837_2.jpg` | HUI ZHONG | tv | 10.50 |
| `drycargo_ir_5p00_v002.jpg` | val | `20250107155816_2002_AT_412331720_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_412331720_5.00_-0.790_12.58_20250107155815_2.jpg` | HUI ZHONG | ir | 5.00 |
| `bihai_anchor_tv_10p50_v000.jpg` | val | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_10.50_0.000_13.30_20250305103643_2.jpg` | BIHAI 7 | tv | 10.50 |
| `bihai_anchor_ir_5p00_v001.jpg` | val | `20250305103638_2002_AT_413203610_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_413203610_5.00_0.000_13.30_20250305103643_2.jpg` | BIHAI 7 | ir | 5.00 |
| `bihai_sail_tv_23p50_v000.jpg` | val | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413203610_23.50_44.490_0.00_20250312101242_2.jpg` | BIHAI 7 | tv | 23.50 |
| `bihai_sail_ir_5p00_v001.jpg` | val | `20250312101233_2002_AT_413203610_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_413203610_5.00_44.490_0.00_20250312101242_2.jpg` | BIHAI 7 | ir | 5.00 |

## 增量添加

| 新文件名 | split | 来源 | 船名 | 模态 | 焦距 |
|---|---|---|---|---|---|
| `huizhong6_tv_10p50_t000.jpg` | train | `20250106103943_2002_AT_413212990_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413212990_10.50_-0.270_16.40_20250106104237_2.jpg` | HUI ZHONG 6 | tv | 10.50 |
| `huizhong6_tv_10p50_t001.jpg` | train | `20250106103943_2002_AT_413212990_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413212990_10.50_-0.290_15.53_20250106104533_2.jpg` | HUI ZHONG 6 | tv | 10.50 |
| `huizhong6_tv_8p30_t002.jpg` | train | `20250106103943_2002_AT_413212990_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413212990_8.30_-0.330_12.18_20250106104834_2.jpg` | HUI ZHONG 6 | tv | 8.30 |
| `huizhong6_tv_8p30_t003.jpg` | train | `20250106103943_2002_AT_413212990_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413212990_8.30_-0.400_14.09_20250106105247_2.jpg` | HUI ZHONG 6 | tv | 8.30 |
| `huizhong6_tv_8p30_t004.jpg` | train | `20250106103943_2002_AT_413212990_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413212990_8.30_-0.360_19.10_20250106105701_2.jpg` | HUI ZHONG 6 | tv | 8.30 |
| `huizhong6_ir_4p00_t000.jpg` | train | `20250106103943_2002_AT_413212990_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_413212990_4.00_-0.330_13.26_20250106104829_2.jpg` | HUI ZHONG 6 | ir | 4.00 |
| `baycargo_tv_15p90_t000.jpg` | train | `20250314154739_2002_AT_200000000_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_200000000_15.90_0.000_7.70_20250314155203_2.jpg` |  | tv | 15.90 |
| `baycargo_tv_16p50_t001.jpg` | train | `20250314154739_2002_AT_200000000_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_200000000_16.50_0.000_6.90_20250314155347_2.jpg` |  | tv | 16.50 |
| `baycargo_tv_10p60_t002.jpg` | train | `20250314154739_2002_AT_200000000_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_200000000_10.60_0.000_6.80_20250314155353_2.jpg` |  | tv | 10.60 |
| `huizhong6_tv_10p50_v000.jpg` | val | `20250106103943_2002_AT_413212990_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_413212990_10.50_-0.240_18.05_20250106103942_2.jpg` | HUI ZHONG 6 | tv | 10.50 |
| `huizhong6_ir_5p00_v000.jpg` | val | `20250106103943_2002_AT_413212990_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_413212990_5.00_-0.240_18.05_20250106103942_2.jpg` | HUI ZHONG 6 | ir | 5.00 |
| `baycargo_tv_10p50_v000.jpg` | val | `20250314154739_2002_AT_200000000_1.zip` / `Photo_ScreenShot_TV_2002_AIS_0_200000000_10.50_0.000_17.79_20250314154754_2.jpg` |  | tv | 10.50 |
| `baycargo_ir_5p00_v000.jpg` | val | `20250314154739_2002_AT_200000000_1.zip` / `Photo_ScreenShot_Inf_2002_AIS_0_200000000_5.00_0.000_17.79_20250314154754_2.jpg` |  | ir | 5.00 |
