# 装配与检修

[中文](assembly.md) · [English](assembly.en.md)

对照[结构图册](../hardware/mechanical/drawings/OpenAerial150.pdf)、[紧固件位置](../hardware/bom/Fasteners.csv)和[整机 STEP](../hardware/mechanical/exports/OpenAerial150.step)检查安装顺序。尺寸以 mm 表示。

1. 核对主板下表面的螺钉空间。在机外将分电板与 PA12 支架的四处 M2 横孔对齐。板孔距为 54 × 36。
2. 从裸主板下方将四颗 M3×6 对准支架底脚的嵌件，再布置相线和下层飞塔。嵌件按 Ø4.5 × 4 占位，后排孔附近最薄约 1.25，底孔和抗拔强度需用试样确认。
3. 电调在上，飞控在下。复核隔振件、相线与紧固件的余量，再核对桨保七孔和光流托板。
4. 对齐机载电脑和相机支架。两侧开窗架支承雷达铝板。检查相机紧固孔深度、散热器与接口的插拔空间。
5. 后部四根铝柱和顶部碳板围出横置电池空间。检修后部电机或分电板横向螺钉前先取出电池。模型未定义电池约束及实际线束。

[间隙检查与试验限制](../tests/README.md) · [线束接口](../hardware/wiring/README.md)

## 分电板对位

[裸板 STEP](../hardware/power-distribution/drawings/OpenAerial150-PDB-board.step)坐标为 (x, y, z) 时，机体坐标为 (−2.50 + z, x − 30, 46.50 + y)。可用四孔轴线 Y = ±27、Z = 7.5 和 43.5 核对方向。裸板标称厚 1.60 mm，整机中的简化包络为 1.62 mm。两者背面均位于 X = −2.50 mm，前表面相差 0.02 mm。制板厚度以电路板资料为准。
