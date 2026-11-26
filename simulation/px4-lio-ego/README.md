# PX4 + FAST-LIO2 + EGO-Planner 室内仿真

[中文](README.md) | [English](README.en.md)

单架四旋翼在室内从静止起飞，使用 FAST-LIO2 定位，按 EGO-Planner 轨迹绕过固定障碍，到达目标后降落。ROS 2 负责传感器、定位和规划。PX4 SITL 负责估计融合与飞行控制。

```text
Gazebo 点云 / IMU ──→ FAST-LIO2 ──→ EGO-Planner ──→ 位置指令 ──→ PX4 SITL
                          └─→ 外部位置观测 (EKF2) ────────────┘
Gazebo 真值 ─────────────────────────→ 验收指标
```

**平台**：x86-64 Ubuntu 22.04、ROS 2 Humble、Gazebo Harmonic。依赖和日志默认存放在 Linux 文件系统的 `~/.cache/oa150-demo`，源码可以留在 `/mnt/<盘符>/`。

1. 安装 [ROS 2 Humble](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html) 的 `ros-humble-ros-base`，按 [PX4 v1.16 Ubuntu 开发环境](https://docs.px4.io/v1.16/en/dev_setup/dev_env_linux_ubuntu) 安装 PX4 构建依赖和 **Gazebo Harmonic**，无需 ARM 工具链。再安装本例的依赖。

   ```bash
   sudo apt install git build-essential cmake ninja-build libpcl-dev libeigen3-dev \
     libgz-transport13-dev python3-colcon-common-extensions python3-numpy python3-scipy \
     ros-humble-cv-bridge ros-humble-image-transport ros-humble-message-filters \
     ros-humble-pcl-conversions ros-humble-rmw-cyclonedds-cpp ros-humble-tf2-ros
   ```

2. 从仓库根目录进入仿真目录，按环境选择一个入口。安装完第 1 步的系统依赖后，入口会在缺少仿真程序时先构建，再启动演示。

   ```bash
   cd simulation/px4-lio-ego
   bash run-wsl.sh     # WSL 2，默认无界面
   bash run-native.sh  # 双系统 Ubuntu，默认打开 Gazebo
   ```

   WSLg 用户可用 `bash run-wsl.sh --gui`。原生 Ubuntu 使用桌面会话打开 Gazebo，也可用 `bash run-native.sh --headless` 跑无界面验证。

   首次构建会下载依赖。设置 `OA150_PX4_DIR=/绝对路径/PX4-Autopilot` 可复用干净的 PX4 v1.16.0 检出。`OA150_BUILD_JOBS` 默认 2。单独执行 `bash setup.sh` 可以重新构建。

终端会打印本次日志目录。以 `result.json` 的 `pass` 为准，失败时脚本返回非零。验收包含 PX4 的外部位置融合、EGO 样条及位置指令、Gazebo 真值到点误差小于 0.40 m、机体中心到障碍的最小距离大于 0.32 m，以及降落并上锁。进程异常退出时查看同目录的模块日志。该验证只使用固定场景。

2026-11-26 在 WSL 2 / Ubuntu 22.04 / Gazebo Sim 8.13.0 连续两次无界面运行通过。[WSL 验收输出](wsl-result.json)记录了到点误差、最小距离和融合状态。原生 Ubuntu 是复现目标，尚未单独实跑。

**与硬件的对应关系**：PX4 固定在 [v1.16.0](https://github.com/PX4/PX4-Autopilot/releases/tag/v1.16.0)，这是 [MicoAir743v2](https://micoair.com/en/docs/flight-controller/micoair743/micoair743v2-flight-controller-manual) 开始获得上游支持的版本，板级目标是 `micoair_h743-v2_default`。仿真使用 `px4_sitl` 和上游 X500 动力学；整机定型后再落入实测质量、惯量和动力。雷达代理借用项目默认 Mid-360S 的 360° 水平视场和约 59° 垂直视场，输出规则、同一帧时间的点云；真实扫描图案、逐点时间、噪声和装机外参仍需独立验证。机载端职责与 Orin NX 对齐，本例在 PC 运行。适用范围为 PX4 SITL。

源码版本见 [deps.sh](deps.sh)。FAST-LIO2 与 EGO-Planner 使用 [IMPACT 的 ROS 2 适配](https://github.com/Accelerate11/IMPACT/tree/c5e66303a6f951979b644718b897a2624ab62813/src)，分别保留其上游许可和来源说明。点云桥直接使用 Harmonic 的 Gazebo Transport，避免在 Humble 环境加载面向 Fortress 的桥接二进制。
