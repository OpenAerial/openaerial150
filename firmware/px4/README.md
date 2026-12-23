# PX4 仿真与实机固件

[中文](README.md) · [English](README.en.md)

[室内演示](../../simulation/px4-lio-ego/README.md)固定 PX4 v1.16.0。[构建脚本](../../simulation/px4-lio-ego/setup.sh)生成 PC 上运行的 `px4_sitl_default`，源码提交见 [deps.sh](../../simulation/px4-lio-ego/deps.sh)。该版本仅用于复现演示。

[整机设计](../../hardware/commercial-modules/README.md)采用 MicoAir743v2。仓库尚未发布经台架验证的飞控固件或参数包。集成时对照 [MicoAir743v2 手册](https://micoair.com/en/docs/flight-controller/micoair743/micoair743v2-flight-controller-manual)核对实物修订、引导程序与固件目标，记录 AM32 70A 四合一电调、TRS 空中端、MTF-01 光流和机载电脑各自占用的接口。

[PX4 与 ROS 2 通信检查](../../tutorials/px4-ros2.md) · [供电与信号](../../hardware/wiring/README.md)
