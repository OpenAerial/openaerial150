# From FAST-LIO2 odometry to path planning

[中文](fast-lio.md) · [English](fast-lio.en.md)

The [indoor demo](../simulation/px4-lio-ego/README.en.md) uses [IMPACT’s ROS 2 adaptation](https://github.com/Accelerate11/IMPACT/tree/c5e66303a6f951979b644718b897a2624ab62813/src). See [upstream FAST_LIO](https://github.com/hku-mars/FAST_LIO) for algorithm details.

1. The [Gazebo bridge](../simulation/px4-lio-ego/bridge/bridge.cpp) publishes `/sim/lidar` and `/sim/imu`. The [FAST-LIO2 configuration](../simulation/px4-lio-ego/fast_lio.yaml) specifies the input topics, simulation clock and sensor extrinsics.
2. Localization produces `/lio/odom` and `/cloud_registered`. The [mission node](../simulation/px4-lio-ego/mission.py) forwards odometry to PX4 and EGO-Planner separately. The planner also reads the registered cloud.
3. Check the `lio`, `cloud`, `plan` and `setpoint` counts under `messages` in the run result. If odometry and clouds arrive but no trajectory appears, check whether the mission reached planning, then inspect the [process logs](../software/ros2/README.en.md).

**Hardware validation** requires [MID-360 recordings](lidar.en.md) to verify per-point timing, the IMU source and lidar-to-IMU extrinsics. Replay the same recording to check drift at rest and ghosting in the registered cloud during motion. Processing latency and resource use on Orin NX remain unmeasured.
