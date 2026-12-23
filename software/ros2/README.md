# 室内导航的 ROS 2 接口

[中文](README.md) · [English](README.en.md)

[室内仿真](../../simulation/px4-lio-ego/README.md)在 PC 上运行 ROS 2 Humble。下表按数据流列出[启动脚本](../../simulation/px4-lio-ego/run.sh)实际连接的话题。日志位于终端打印的运行目录。

| 环节 | ROS 2 话题 | 日志 |
| --- | --- | --- |
| Gazebo 传感器桥接 | `/sim/lidar`、`/sim/imu`、`/clock` | `bridge.log` |
| FAST-LIO2 定位 | `/lio/odom`、`/cloud_registered` | `fastlio.log` |
| EGO-Planner 规划 | 输入 `/demo/planner_odom`、`/cloud_registered`、`/demo/goal`，输出 `/planning/bspline` | `ego.log` |
| 轨迹采样 | `/position_cmd` | `trajectory.log` |
| PX4 外部定位与位置控制 | `/fmu/in/vehicle_visual_odometry`、`/fmu/in/trajectory_setpoint` | `mission.log`、`px4.log`、`agent.log` |

[任务节点](../../simulation/px4-lio-ego/mission.py)把里程计速度从机体系转到地图系供规划器使用，并单独转换发给 PX4 的位姿和位置指令。`/sim/truth` 用于检查仿真状态和计算误差，定位器和规划器不使用真值。

机载端以 ROS 2 为基础，实机驱动、启动配置与 [ArduPilot 适配](https://ardupilot.org/dev/docs/ros2.html)仍待验证。硬件接入见[集成清单](../../tutorials/README.md)。
