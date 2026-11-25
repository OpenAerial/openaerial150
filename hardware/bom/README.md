# 整机选型 BOM

[中文](README.md) | [English](README.en.md)

当前为初始选型清单，机器可读来源为 [product.json](../../product.json)，尚不是完整采购或制造 BOM。

| 标识 | 模块 | 状态 |
| --- | --- | --- |
| OA150-FRAME | OpenAerial openaerial150 airframe | 自研计划 |
| OA150-PDB | OpenAerial openaerial150 power distribution board | 自研计划 |
| OA150-COMPUTE | NVIDIA Jetson Orin NX | 已选型 |
| OA150-CARRIER | DAMIAO Orin NX carrier board | 已选型 |
| OA150-FC | MicoAir MicoAir743v2 | 已选型 |
| OA150-ESC | MicoAir 60A ESC | 已选型 |
| OA150-RC | 待定 ELRS receiver | 已选型 |
| OA150-LIDAR-S | Livox Mid-360S | 默认 |
| OA150-LIDAR-L | Livox Mid-360L | 雷达替代选项 |
| OA150-CAMERA | RealSense D435i | 可选挂载 |

数量为设计规划，尚未实物核对。两种雷达二选一，D435i 仅在启用选配时计入；电调数量指模块数量，通道形态待核对。

动力、电池、存储、散热、紧固件与线束，以及具体 SKU、版本、价格和完整物料仍待补充。分电板板级 BOM 单独存放于[分电板目录](../power-distribution/bom/README.md)。
