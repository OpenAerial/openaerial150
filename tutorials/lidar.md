# MID-360 点云与 IMU 检查

[中文](lidar.md) · [English](lidar.en.md)

[整机设计](../hardware/commercial-modules/README.md)将一台 Livox MID-360 安装在机顶，通过以太网接入 Orin NX。供电与数据接口见[接线说明](../hardware/wiring/README.md)。

实机接入尚待验证。对照 [Livox ROS Driver 2](https://github.com/Livox-SDK/livox_ros_driver2) 检查以下项目。

1. 记录雷达固件、驱动版本、网卡、主机与雷达地址，核对点云和 IMU 的接收端口。
2. 在 ROS 2 环境中用 `ros2 topic list -t` 查看实际话题和消息类型。若采用 Livox 自定义消息，检查帧的 `timebase` 和各点的 `offset_time`。若采用 PointCloud2，确认定位程序能读取对应的逐点时间字段和单位。
3. 同步录制点云与 IMU，检查时间戳是否回跳、数据是否中断，以及 IMU 采样区间是否覆盖每帧扫描时间。

[仿真桥接程序](../simulation/px4-lio-ego/bridge/bridge.cpp)转发 Gazebo 点云，不能验证真实扫描时序。下一步见 [FAST-LIO2 输入检查](fast-lio.md)。
