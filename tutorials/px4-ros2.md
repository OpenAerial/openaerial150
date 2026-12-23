# 检查 PX4 与 ROS 2 的通信

[中文](px4-ros2.md) · [English](px4-ros2.en.md)

## 在仿真中检查外部定位

[启动脚本](../simulation/px4-lio-ego/run.sh)运行 Micro XRCE-DDS Agent。[任务节点](../simulation/px4-lio-ego/mission.py)向 `/fmu/in/vehicle_visual_odometry` 发布 FAST-LIO2 位姿，从 `/fmu/out/estimator_status_flags` 读取 PX4 估计器的融合状态。

打开运行目录里的 `result.json`，与 [WSL 2 记录](../simulation/px4-lio-ego/wsl-result.json)对照。

- `messages.lio` 统计收到的里程计消息。`messages.flags` 统计收到的估计器状态消息。
- 从起飞到轨迹跟踪，`ev_fusion_samples` 统计外部位置融合生效的状态样本，`gnss_fusion_samples` 统计 GNSS 位置或速度融合生效的样本。
- 如果收到里程计但未进入跟踪，先看 `phase` 和 `reason`，再查 `mission.log`、`agent.log` 和 `px4.log`。完整判定见[演示说明](../simulation/px4-lio-ego/README.md)。

## 实机待验证

对照 [PX4 ROS 2 指南](https://docs.px4.io/v1.16/en/ros2/user_guide)和[飞控资料](../firmware/px4/README.md)，核对实际传输接口、固件与 `px4_msgs` 版本、时间同步和坐标转换。仿真脚本包含自动解锁与飞行指令，仅限隔离的 SITL 环境使用。
