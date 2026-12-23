# PX4 + FAST-LIO2 + EGO-Planner 室内仿真

中文 · [English](README.en.md) · [已记录的结果](../README.md) · [回到 OpenAerial 150](../../README.md)

演示在 PC 上运行，包含自动解锁、起飞、绕障和降落。请使用独立的 PX4 SITL 环境。Gazebo 提供点云与 IMU，FAST-LIO2 同时为 EGO-Planner 和 PX4 提供定位，规划指令经任务节点发给 PX4。Gazebo 真值用于状态检查和验收。

## 1. 首次安装

在 x86-64 Ubuntu 22.04（WSL 2 或原生系统）中安装 [ROS 2 Humble](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html) 的 `ros-humble-ros-base`。按 [PX4 v1.16 Ubuntu 开发指南](https://docs.px4.io/v1.16/en/dev_setup/dev_env_linux_ubuntu)安装仿真构建依赖和 Gazebo Harmonic，无需 ARM 工具链。再安装以下依赖。

```bash
sudo apt install git build-essential cmake ninja-build libpcl-dev libeigen3-dev \
  libgz-transport13-dev python3-colcon-common-extensions python3-numpy python3-scipy \
  ros-humble-cv-bridge ros-humble-image-transport ros-humble-message-filters \
  ros-humble-pcl-conversions ros-humble-rmw-cyclonedds-cpp ros-humble-tf2-ros
```

## 2. 选择一个启动入口

打开 Linux 终端，在仓库根目录执行对应命令。两个入口都会在缺少程序时先运行 [setup.sh](setup.sh)，首次构建需要联网。

**WSL 2 默认无界面。** 有 WSLg 时可在命令后加 `--gui`。

```bash
bash simulation/px4-lio-ego/run-wsl.sh
```

**原生 Ubuntu（含双系统）默认打开 Gazebo。** 在桌面会话运行，或加 `--headless` 关闭界面。

```bash
bash simulation/px4-lio-ego/run-native.sh
```

## 3. 核对结果

打开终端打印的运行目录。成功时 `result.json` 中 `pass` 为 `true`，失败时脚本返回非零退出码。核对[任务代码](mission.py)和[两次 WSL 2 输出](wsl-result.json)。原生 Ubuntu 仍待独立实跑。

| 检查 | 判据或排查入口 |
| --- | --- |
| 定位 | `ev_fusion_samples > 10` 且 `gnss_fusion_samples == 0`。检查 [PX4 融合状态](../../tutorials/px4-ros2.md) |
| 规划 | 进入跟踪前需收到 EGO 样条和位置指令。对照 [ROS 2 话题与日志](../../software/ros2/README.md) |
| 到点与绕障 | 真值到点误差小于 0.40 m，机体中心到障碍物最小距离大于 0.32 m |
| 任务结束 | 已请求降落、确认着地并上锁，无中止原因 |

## 构建与模型范围

仓库可放在 `/mnt/<盘符>/`，依赖、构建和日志默认放在 Linux 文件系统的 `~/.cache/oa150-demo`。进入 `simulation/px4-lio-ego` 后可用 `bash setup.sh` 手动重建。通过 `OA150_BUILD_JOBS` 设置并行度，默认 2。已准备好匹配 [deps.sh](deps.sh) 提交号的干净 PX4 仓库时，可把 `OA150_PX4_DIR` 设为其绝对路径。

本例固定 [PX4 v1.16.0](https://github.com/PX4/PX4-Autopilot/releases/tag/v1.16.0) 并构建 `px4_sitl_default`。FAST-LIO2 与 EGO-Planner 使用 [IMPACT 的 ROS 2 适配](https://github.com/Accelerate11/IMPACT/tree/c5e66303a6f951979b644718b897a2624ab62813/src)。[桥接程序](bridge/bridge.cpp)直接使用 Gazebo Transport。[场景](scene.py)基于 X500 和 Mid-360S 视场代理，生成规则、帧内同一时刻的点云。实机的 [MID-360](../../tutorials/lidar.md)、[MicoAir743v2](../../firmware/px4/README.md)、动力学和计算性能需独立验证。
