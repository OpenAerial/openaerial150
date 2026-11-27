# openaerial150

[中文](README.md) | [English](README.en.md)

**基于怪象 35（OddityRC XI35 系列）的开源无人机研发平台。**

openaerial150 以怪象 35 机架为机械基础，面向无人机硬件集成、飞控适配和算法验证。项目将公开结构改装件、自研分电板、BOM、装配说明和测试资料，方便开发者搭建整机、替换模块，并复现各自的实验。

仓库中的软硬件选型是一套 **整机验证 Demo**，用来验证集成效果并展示这套配置的性能。平台不限定算法或固件版本，每个 Demo 单独记录实测版本、参数和结果，供开发者复现。

**当前阶段：设计与集成。** [室内仿真 Demo](simulation/px4-lio-ego/README.md) 已在 WSL 2 上完成闭环验证。机械 CAD、分电板源文件、完整制造 BOM 与实机性能记录尚待发布。

![OpenAerial](assets/openaerial-logo.png)

## 整机验证 Demo 选型

| 模块 | 选型 |
| --- | --- |
| 机载计算 | NVIDIA Jetson Orin NX + 达妙载板，具体 SKU 与载板版本待确认 |
| 飞控 | 微空 H743 V2 / MicoAir743v2，PX4 为当前演示方案 |
| 电调 | 微空 60A，具体料号与固件待确认 |
| 接收机 | ELRS，具体型号与频段待确认 |
| 默认激光雷达 | Livox Mid-360S |
| 替代激光雷达 | Livox Mid-360L，与 Mid-360S 二选一 |
| 可选挂载 | RealSense D435i |
| 机载软件 | ROS 2，具体算法和版本由各 Demo 记录 |

机器可读的 Demo 选型见 [product.json](product.json)，物料范围见[整机 BOM](hardware/bom/README.md)。整机兼容性和性能以对应配置的测试记录为准。

## 开放内容

- [机械结构](hardware/mechanical/README.md)：可编辑改装件与装配体、STEP、工程图及装配说明。
- [自研分电板](hardware/power-distribution/README.md)：原理图、PCB 源文件、必要设计库、详细图纸、板级 BOM 与制造输出。
- [硬件集成](hardware/commercial-modules/README.md)：机载电脑、飞控、电调、接收机和传感器的型号与接线记录。
- [PX4 适配示例](firmware/px4/README.md)与 [ROS 2 软件](software/ros2/README.md)：参数、接口和运行入口。
- [教程](tutorials/README.md)：Jetson 环境、PX4–ROS 2、雷达驱动、FAST-LIO 与可选 D435i 部署。
- [仿真](simulation/README.md)与[验证](tests/README.md)：可复现任务、测试方法和结果。

## 设计参考与资料入口

怪象 35 是整机的机械基础。机架来源、改装范围和早期产品调研见[设计参考](docs/reference-platform.md)。

[系统架构](docs/architecture.md) · [装配规划](docs/assembly.md) · [路线图](docs/roadmap.md) · [贡献指南](CONTRIBUTING.md) · [许可与来源](docs/licensing.md)

每个发布包会附上对应的设计修订、Demo 配置和验证记录。
