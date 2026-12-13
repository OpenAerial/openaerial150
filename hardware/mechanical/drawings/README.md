# OpenAerial 150 结构工程图

[中文](README.md) · [English](README.en.md)

[打开五页图册](OpenAerial150.pdf) · [孔位坐标表](../exports/profiles/holes.csv)

图册用于装配与接口审查。尺寸单位为毫米，图幅为 A3 横向。按图示比例打印时选择 100%，关闭“适合页面”。轴测图比例单列在每页标题栏中。请按尺寸标注和配套几何核对，避免在图面上量取加工尺寸。

| 页码 | 图纸 | 三维模型 | 平面轮廓 |
|---|---|---|---|
| 1 | 整机布置 | [整机 STEP](../exports/OpenAerial150.step) | — |
| 2 | 主碳板，厚 3 mm | [MainPlate.step](../source/parts/MainPlate.step) | [MainPlate.dxf](../exports/profiles/MainPlate.dxf) |
| 3 | 电池顶板，厚 2 mm | [BatteryTop.step](../source/parts/BatteryTop.step) | [BatteryTop.dxf](../exports/profiles/BatteryTop.dxf) |
| 4 | 雷达托板，厚 2.5 mm | [LidarPlate.step](../source/parts/LidarPlate.step) | [LidarPlate.dxf](../exports/profiles/LidarPlate.dxf) |
| 5 | 一体式分电板支架 | [PDBFrame.step](../source/parts/PDBFrame.step) | — |

## 如何核对孔位

四根电机轴线的投影中心为 XY 原点，主碳板上表面为 Z = 0。+X 指向机头，+Y 指向机身左侧，+Z 向上。三块平板的孔心均采用这套坐标，在孔位表中选择对应的零件名和 `airframe_xy` 行。

- 主碳板有 58 个圆孔。各电机的四个固定孔沿 X、Y 方向分布在直径 16 mm 的分度圆上。表中电机轴线坐标已取近似值，核对时使用配套 DXF 或坐标表。
- 电池顶板有 6 个圆孔，雷达托板有 10 个圆孔。坐标中的 ± 表示两侧对称位置。第 2 页中线开孔的直径与 X 值按顺序对应。
- 分电板支架底脚的嵌件孔与横向安装孔方向不同。第 5 页分别列出底面 XY 孔位和侧面 YZ 孔位。底孔直径、深度和公差需按实际嵌件与成形工艺复核。

## 使用范围

尺寸、公差、材料与安装条件尚需实物确认。电池图形仅表示横置时的最大外形，未包含固定件、线束与插头空间。图册不作为批量加工或飞行放行依据。

第 1 页的桨保几何改编自 irabud 的[怪象 35 圈圈机架](https://makerworld.com.cn/zh/models/1267915)及 [FUNSKII 35](https://funskii.com/zh-cn/products/lidar-35) 的简化模型。项目修补网格并按 152 mm 轴距缩放和定位。改编的桨保模型沿用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)，装配前应核对原装件的安装孔和桨尖间隙。
