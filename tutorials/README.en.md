# Flight controller integration and indoor navigation

[中文](README.md) · [English](README.en.md)

**Reproduce indoor navigation.** Follow the [simulation guide](../simulation/px4-lio-ego/README.en.md) to install dependencies and choose the WSL 2 or native Ubuntu launcher. PX4, ROS 2, FAST-LIO2 and EGO-Planner handle takeoff, obstacle avoidance and landing in a fixed scene. [Both recorded runs](../simulation/px4-lio-ego/wsl-result.json) passed on WSL 2 with X500 dynamics and an idealized lidar.

**Prepare for hardware integration.** The pages below cover design interfaces, references and outstanding checks. The project has yet to validate a hardware configuration on the bench.

| Task | Start here |
| --- | --- |
| Identify the companion environment | [Orin NX 16GB and DAMIAO V2.1 carrier](jetson-setup.en.md) |
| Check flight controller communication and external position fusion | [PX4 and ROS 2](px4-ros2.en.md) |
| Check point cloud and IMU timing | [MID-360](lidar.en.md) |
| Inspect odometry and planner inputs | [FAST-LIO2](fast-lio.en.md) |
| Check forward depth and camera frames | [D435i](d435i.en.md) |

The [ROS 2 interface guide](../software/ros2/README.en.md) lists simulation topics and logs. The current demo uses PX4 only. ArduPilot integration is planned.
