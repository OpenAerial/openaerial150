# Orin NX 与达妙 V2.1 载板

[中文](jetson-setup.md) · [English](jetson-setup.en.md)

[整机 BOM](../hardware/bom/OpenAerial150.csv)按 Jetson Orin NX 16GB、DM-ORIN NX V2.1、2230 SSD 和风冷组件估算质量。SSD 与散热器的具体型号待定。仓库尚无经实机验证的系统镜像或刷机配置。

| 检查项 | 需要核对的内容 |
| --- | --- |
| 系统镜像 | 对照[达妙资料](https://github.com/dmBots/orin-board)和 [NVIDIA JetPack 版本表](https://developer.nvidia.com/embedded/jetpack-archive)，确认载板修订与板级支持包匹配，记录 JetPack、内核、Ubuntu 和 ROS 2 版本 |
| 接口 | 按[接线设计](../hardware/wiring/README.md)分别核对 [MID-360 以太网](lidar.md)、[D435i USB](d435i.md) 和[飞控通信](px4-ros2.md) |
| 并发负载 | 同时采集点云、IMU 和深度图，记录功耗、温度、降频、数据中断及写盘速度 |

[PC 端室内演示](../simulation/px4-lio-ego/README.md)的运行记录不包含 Orin NX 性能数据。
