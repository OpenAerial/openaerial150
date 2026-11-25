# FAST-LIO 部署

[中文](fast-lio.md) | [English](fast-lio.en.md)

状态：后续计划，当前不是已完成的教程。参考上游 [FAST_LIO](https://github.com/hku-mars/FAST_LIO)。

需先确认 ROS 2 适配实现及其具体分支/提交，并验证 Orin NX 环境、两种雷达的驱动支持、点云/IMU 消息、时间戳、安装方向与外参。

提纲：版本矩阵 → 数据输入检查 → 构建与运行 → 启动配置 → 标定 → 固定数据回放 → 建图结果与资源占用 → 与 PX4 的估计接入验证。

Mid-360S 与 Mid-360L 分别提供配置和结果；D435i 作为独立可选挂载，不作为这条 LiDAR–IMU 里程计路线的必要条件。
