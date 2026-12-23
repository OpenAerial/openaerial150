# 从 FAST-LIO2 定位到路径规划

[中文](fast-lio.md) · [English](fast-lio.en.md)

[室内演示](../simulation/px4-lio-ego/README.md)使用 [IMPACT 的 ROS 2 适配](https://github.com/Accelerate11/IMPACT/tree/c5e66303a6f951979b644718b897a2624ab62813/src)。算法背景见 [FAST_LIO 上游](https://github.com/hku-mars/FAST_LIO)。

1. [Gazebo 桥接程序](../simulation/px4-lio-ego/bridge/bridge.cpp)发布 `/sim/lidar` 和 `/sim/imu`。[FAST-LIO2 配置](../simulation/px4-lio-ego/fast_lio.yaml)指定输入话题、仿真时钟和传感器外参。
2. 定位输出 `/lio/odom` 与 `/cloud_registered`。[任务节点](../simulation/px4-lio-ego/mission.py)把里程计分别送往 PX4 和 EGO-Planner，规划器还要读取配准点云。
3. 在运行结果的 `messages` 中检查 `lio`、`cloud`、`plan` 和 `setpoint`。若已有定位和点云却没有轨迹，先查看任务是否进入规划阶段，再查[对应日志](../software/ros2/README.md)。

**实机迁移**　先用[真实 MID-360 数据](lidar.md)核对逐点时间、IMU 来源和雷达相对 IMU 的外参。保留同一段原始数据，回放检查静止漂移和运动时的点云重影。Orin NX 上的处理延迟和资源占用仍待测量。
