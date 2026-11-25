# openaerial150

[中文](README.md) | [English](README.en.md)

**面向自主飞行研究与开发的开放无人机参考平台。**

openaerial150 是 OpenAerial 的首款独立产品仓库，采用 **PX4 + ROS 2** 架构。我们将围绕一套可复现的参考配置，开放完整自研结构设计、分电板硬件、BOM、装配资料，以及后续部署与验证流程。

**当前阶段：设计与集成。** 本次发布建立了工作目录、硬件选型清单和教程规划；CAD、分电板源文件、完整制造 BOM 与实机验证记录尚待加入。

![OpenAerial](assets/openaerial-logo.png)

## 已确定的配置

| 模块 | 选型 |
| --- | --- |
| 机载计算 | NVIDIA Jetson Orin NX + 达妙载板，具体 SKU 与载板版本待确认 |
| 飞控 | 微空 H743 V2 / MicoAir743v2，采用 PX4 |
| 电调 | 微空 60A，具体料号与固件待确认 |
| 接收机 | ELRS，具体型号与频段待确认 |
| 默认激光雷达 | Livox Mid-360S |
| 替代激光雷达 | Livox Mid-360L，与 Mid-360S 二选一 |
| 可选挂载 | RealSense D435i |
| 软件架构 | PX4 + ROS 2，具体版本组合待验证 |

机器可读选型见 [product.json](product.json)，物料范围见[整机 BOM](hardware/bom/README.md)。上表为选型，不代表整机兼容性已经验证。

## 开放内容

- [机械结构](hardware/mechanical/README.md)：可编辑零件与装配体、STEP、工程图及装配说明。
- [自研分电板](hardware/power-distribution/README.md)：原理图、PCB 源文件、必要设计库、详细图纸、板级 BOM 与制造输出。
- [硬件集成](hardware/commercial-modules/README.md)：机载电脑、飞控、电调、接收机和传感器的型号与接线记录。
- [PX4 固件](firmware/px4/README.md)与 [ROS 2 软件](software/ros2/README.md)：后续参数、接口和运行入口。
- [教程](tutorials/README.md)：Jetson 环境、PX4–ROS 2、雷达驱动、FAST-LIO 与可选 D435i 部署。
- [仿真](simulation/README.md)与[验证](tests/README.md)：后续可复现任务和结果。

## 设计参考与资料入口

平台形态与模块化布局参考云纵科技 [Sunray-150](https://www.yundrone.cn/products/Sunray150)；本项目的结构、分电板与集成资料在本仓库独立维护。参见[设计参考](docs/reference-platform.md)。

[系统架构](docs/architecture.md) · [装配规划](docs/assembly.md) · [路线图](docs/roadmap.md) · [贡献指南](CONTRIBUTING.md) · [许可与来源](docs/licensing.md)

当前没有可直接用于整机飞行的发布包。后续版本将固定设计修订、硬件配置、固件、ROS 2 环境与验证记录。
