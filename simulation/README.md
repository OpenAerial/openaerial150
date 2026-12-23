# 室内导航仿真

[中文](README.md) · [English](README.en.md) · [返回 OpenAerial 150](../README.md)

[安装依赖并启动](px4-lio-ego/README.md) · [查看场景](px4-lio-ego/scene.py) · [话题和日志](../software/ros2/README.md) · [验收代码](px4-lio-ego/mission.py)

在 Gazebo 的固定室内场景中，四旋翼从静止起飞，使用 FAST-LIO2 定位，沿 EGO-Planner 的轨迹绕过障碍物，到达目标后降落。任务节点用 Gazebo 真值计算到点误差和机体中心到障碍物的距离。

## 已记录的结果

[两次运行](px4-lio-ego/wsl-result.json)使用 WSL 2、Ubuntu 22.04、ROS 2 Humble、Gazebo Sim 8.13.0 和 PX4 v1.16.0，均为无界面模式。原生 Ubuntu 入口默认打开 Gazebo，尚未单独实跑。

| 运行 | 到点误差 | 机体中心到障碍物的最小距离 | 外部定位 / GNSS 融合样本 | 结束状态 |
| --- | ---: | ---: | ---: | --- |
| 1 | 0.286 m | 0.966 m | 26 / 0 | 已降落 |
| 2 | 0.269 m | 0.738 m | 26 / 0 | 已降落 |

每次运行请读本次输出目录中的 `result.json`。仓库里的 `wsl-result.json` 仅作对照。若未通过，先检查 `phase` 和 `reason`，再看[定位输入](../tutorials/fast-lio.md)和[飞控融合](../tutorials/px4-ros2.md)。

## 从仿真到实机

Gazebo 使用上游 X500 动力学。模拟雷达按 Mid-360S 视场生成理想化点云。[150 硬件设计](../hardware/README.md)使用 MID-360、D435i 和 MTF-01。演示未接入相机和光流，也未使用 150 的质量、惯量和实测动力数据。表中距离指机体中心到障碍物的距离，不能当作桨保净距。
