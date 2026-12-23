# 飞控集成与室内导航

[中文](README.md) · [English](README.en.md)

**复现室内导航**　按[仿真说明](../simulation/px4-lio-ego/README.md)安装依赖，选择 WSL 2 或原生 Ubuntu 入口。PX4、ROS 2、FAST-LIO2 和 EGO-Planner 在固定场景中完成起飞、绕障和降落。[两次通过记录](../simulation/px4-lio-ego/wsl-result.json)来自 WSL 2，使用 X500 动力学和理想化雷达。

**准备实机集成**　以下各页列出设计接口、资料来源和待验证项。实机尚无经过台架验证的配置。

| 任务 | 从哪里开始 |
| --- | --- |
| 确认机载环境 | [Orin NX 16GB 与达妙 V2.1 载板](jetson-setup.md) |
| 检查飞控通信和外部定位融合 | [PX4 与 ROS 2](px4-ros2.md) |
| 核对点云和 IMU 时间 | [MID-360](lidar.md) |
| 检查里程计与规划输入 | [FAST-LIO2](fast-lio.md) |
| 核对前视深度和相机坐标 | [D435i](d435i.md) |

[ROS 2 接口](../software/ros2/README.md)列出仿真话题和日志。ArduPilot 是后续适配目标，当前演示只使用 PX4。
