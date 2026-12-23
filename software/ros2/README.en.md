# ROS 2 interfaces for indoor navigation

[中文](README.md) · [English](README.en.md)

The [indoor simulation](../../simulation/px4-lio-ego/README.en.md) runs ROS 2 Humble on a PC. The table follows the topics connected by the [launcher](../../simulation/px4-lio-ego/run.sh). Find the logs in the run directory printed by the launcher.

| Stage | ROS 2 topics | Logs |
| --- | --- | --- |
| Gazebo sensor bridge | `/sim/lidar`, `/sim/imu`, `/clock` | `bridge.log` |
| FAST-LIO2 localization | `/lio/odom`, `/cloud_registered` | `fastlio.log` |
| EGO-Planner | Reads `/demo/planner_odom`, `/cloud_registered` and `/demo/goal`. Publishes `/planning/bspline`. | `ego.log` |
| Trajectory sampling | `/position_cmd` | `trajectory.log` |
| PX4 external odometry and position control | `/fmu/in/vehicle_visual_odometry`, `/fmu/in/trajectory_setpoint` | `mission.log`, `px4.log`, `agent.log` |

The [mission node](../../simulation/px4-lio-ego/mission.py) rotates body-frame velocity into the map frame for planning. It separately converts the pose and position setpoints for PX4. It uses `/sim/truth` for simulation health checks and error metrics. Neither localization nor planning uses ground truth.

The companion software targets ROS 2. Hardware drivers, launch configuration and [ArduPilot integration](https://ardupilot.org/dev/docs/ros2.html) still need validation. See the [integration checklist](../../tutorials/README.en.md).
