# Checking PX4 and ROS 2 communication

[中文](px4-ros2.md) · [English](px4-ros2.en.md)

## Check external position fusion in simulation

The [launcher](../simulation/px4-lio-ego/run.sh) starts the Micro XRCE-DDS Agent. The [mission node](../simulation/px4-lio-ego/mission.py) publishes FAST-LIO2 poses on `/fmu/in/vehicle_visual_odometry` and reads PX4 estimator flags from `/fmu/out/estimator_status_flags`.

Compare `result.json` in the run directory with the [WSL 2 results](../simulation/px4-lio-ego/wsl-result.json).

- `messages.lio` counts received odometry messages. `messages.flags` counts estimator status messages.
- From takeoff through tracking, `ev_fusion_samples` counts status samples with external position fusion active. `gnss_fusion_samples` counts samples with GNSS position or velocity fusion active.
- If odometry arrives but tracking never starts, inspect `phase` and `reason`, then `mission.log`, `agent.log` and `px4.log`. See the [demo guide](../simulation/px4-lio-ego/README.en.md) for the full acceptance criteria.

## Outstanding hardware checks

Use the [PX4 ROS 2 guide](https://docs.px4.io/v1.16/en/ros2/user_guide) and [flight controller notes](../firmware/px4/README.en.md) to check the transport, firmware and `px4_msgs` versions, clock synchronization and frame conversions. The simulation scripts issue arming and flight commands automatically. Use them only in an isolated SITL environment.
