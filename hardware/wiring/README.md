# 供电与信号

[中文](README.md) · [English](README.en.md)

[分电板接口与极性](../power-distribution/README.md) · [逐脚网络](../power-distribution/drawings/OpenAerial150-PDB-pads.csv) · [原理图](../power-distribution/drawings/OpenAerial150-PDB-schematic.pdf)

| 接口 | 设计用途 |
| --- | --- |
| J1 / W03 | 受独立上游保护的 6S 航电分支。电调主电流另走动力支路 |
| J3 / W10 | 15 V，计算支路目标 4 A，含 SSD、风扇和 USB 相机 |
| J4 / W11 | 12 V，MID-360 支路目标 1.5 A |
| J5 | 5 V 检修口，装机留空 |
| 数据 | MID-360 走以太网，D435i 走 USB，均接机载电脑 |

**J3 与 J4 接头相同，输出电压不同。** 线端防错与插拔余量待核对。图中省略外接插头。线长、线径、上游保护、飞控供电、数据针脚和应力释放均未定稿，本表仅说明接口分工。
