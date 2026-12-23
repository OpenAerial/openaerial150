# PX4 + FAST-LIO2 + EGO-Planner indoor simulation

[中文](README.md) · English · [Recorded results](../README.en.md) · [OpenAerial 150](../../README.en.md)

Run this PC example in an isolated PX4 SITL environment. It automatically arms, takes off, avoids obstacles and lands. Gazebo supplies point clouds and IMU data. FAST-LIO2 provides localization to EGO-Planner and PX4. The mission node sends trajectory setpoints to PX4 and uses Gazebo ground truth to check readiness and measure the outcome.

## 1. Install prerequisites

On x86-64 Ubuntu 22.04 under WSL 2 or native Linux, install [ROS 2 Humble](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html) with `ros-humble-ros-base`. Follow the [PX4 v1.16 Ubuntu guide](https://docs.px4.io/v1.16/en/dev_setup/dev_env_linux_ubuntu) for the simulation build dependencies and Gazebo Harmonic. You can skip the ARM toolchain. Install the remaining packages below.

```bash
sudo apt install git build-essential cmake ninja-build libpcl-dev libeigen3-dev \
  libgz-transport13-dev python3-colcon-common-extensions python3-numpy python3-scipy \
  ros-humble-cv-bridge ros-humble-image-transport ros-humble-message-filters \
  ros-humble-pcl-conversions ros-humble-rmw-cyclonedds-cpp ros-humble-tf2-ros
```

## 2. Choose one launcher

Run the appropriate command from the repository root in a Linux terminal. Both launchers invoke [setup.sh](setup.sh) when binaries are missing. The first build needs internet access.

**WSL 2 runs headless by default.** Append `--gui` to use WSLg.

```bash
bash simulation/px4-lio-ego/run-wsl.sh
```

**Native Ubuntu, including dual boot, opens Gazebo by default.** Use a desktop session or append `--headless`.

```bash
bash simulation/px4-lio-ego/run-native.sh
```

## 3. Check the result

Open the run directory printed in the terminal. A successful run writes `pass: true` in `result.json`. The launcher exits nonzero on failure. See the [mission code](mission.py) and [two WSL 2 results](wsl-result.json). Native Ubuntu has yet to be tested separately.

| Check | Acceptance and diagnostics |
| --- | --- |
| Localization | `ev_fusion_samples > 10` and `gnss_fusion_samples == 0`. Inspect [PX4 estimator flags](../../tutorials/px4-ros2.en.md) |
| Planning | Tracking requires a spline and a position command from EGO. Check [ROS 2 topics and logs](../../software/ros2/README.en.md) |
| Goal and obstacles | Ground-truth goal error below 0.40 m and minimum vehicle-centre distance to obstacles above 0.32 m |
| Finish | Landing requested, touchdown and disarming confirmed, no abort reason |

## Build and model scope

The repository can live on a Windows drive mounted under `/mnt/`. Build outputs, dependencies and logs default to `~/.cache/oa150-demo` on the Linux filesystem. Run `bash setup.sh` in `simulation/px4-lio-ego` to rebuild manually. Set `OA150_BUILD_JOBS` to change the default of two build jobs. To reuse a clean PX4 checkout matching [deps.sh](deps.sh), set `OA150_PX4_DIR` to its absolute path.

The demo builds `px4_sitl_default` at [PX4 v1.16.0](https://github.com/PX4/PX4-Autopilot/releases/tag/v1.16.0) with [IMPACT's ROS 2 adaptations of FAST-LIO2 and EGO-Planner](https://github.com/Accelerate11/IMPACT/tree/c5e66303a6f951979b644718b897a2624ab62813/src). The [bridge](bridge/bridge.cpp) uses Gazebo Transport directly. The [scene](scene.py) combines X500 dynamics with an idealized Mid-360S field of view and regular point clouds with one timestamp per scan. The real [MID-360](../../tutorials/lidar.en.md), [MicoAir743v2](../../firmware/px4/README.en.md), airframe dynamics and compute performance need independent tests.
