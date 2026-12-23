# 设计核验记录

[中文](README.md) · [English](README.en.md)

| 检查对象 | 结果与边界 |
| --- | --- |
| [自制件](../hardware/mechanical/source/README.md) | 参数化重建 11 种零件，安装 14 件。与随附 STEP 逐件双向布尔差集为零 |
| [公开装配](../hardware/mechanical/exports/README.md) | 机架回读 166 个有效实体、7 色。整机 233 个实例、289 个有效实体、33 色。两条重建路径的尺寸、位置、体积、面积与颜色一致 |
| [平板](../hardware/mechanical/exports/profiles/holes.csv) | 5 份 DXF 共 85 个圆孔及圆窗，单位为 mm。电机垫座外圆不计入孔数 |
| [分电板](../hardware/power-distribution/checks/README.md) | 原理图与板图各 98 个位号，238 个引脚一致。原生 DRC 就绪状态仍为 notLoaded，须在界面复核 |
| [室内仿真](../simulation/px4-lio-ego/README.md) | WSL 2 闭环记录采用 X500 动力学和理想雷达，不能推导本机动力或续航 |

## 在本机核对仓库数据

在仓库根目录运行 `python3 tests/check_hardware.py`，Windows 可用 `python tests/check_hardware.py`。脚本仅使用 Python 标准库。它复算整机 BOM 质量和重心，核对自制件数量、STEP 与 DXF 路径、紧固件坐标和轴向，再验证分电板文件的 SHA-256 摘要。出现差异时会返回非零退出码。

通过检查只说明这些文件相互吻合。几何重建见[结构源码](../hardware/mechanical/source/README.md)，仿真结果见[运行记录](../simulation/README.md)，原生电气规则检查仍待完成。

## 详细装配中的风险项

以下为带详细器件和参考桨保的静态几何检查。公开 STEP 对外购件采用简化包络，不能复算这些局部余量。

- 支架到 J5、前电池柱的最小距离分别为 1.953 和 1.000 mm。相线距载板支架螺钉最近 0.484 mm，需实测固定和磨损风险。
- D435i 两处 M3×5 与参考孔各有约 4.203 mm³ 交叠。需核对实物螺纹和孔深。
- 90 mm 扫掠圆柱与[参考护圈](../docs/licensing.md)最近约 0.714 mm。未计入偏心、跳动、制造公差和动态变形。
- 电池空间仅作几何预留。固定方式、实际插头与线束、供电保护、结构载荷、振动、温升、静推余量和飞行试验仍待完成。
