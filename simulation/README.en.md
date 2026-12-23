# Indoor navigation simulation

[中文](README.md) · [English](README.en.md) · [Back to OpenAerial 150](../README.en.md)

[Install and launch](px4-lio-ego/README.en.md) · [Scene](px4-lio-ego/scene.py) · [Topics and logs](../software/ros2/README.en.md) · [Acceptance logic](px4-lio-ego/mission.py)

A simulated quadrotor takes off, localizes with FAST-LIO2, follows an EGO-Planner trajectory around obstacles and lands at the goal. The mission node uses Gazebo ground truth to measure goal error and the distance from the vehicle centre to obstacles.

## Recorded results

[Both runs](px4-lio-ego/wsl-result.json) used WSL 2, Ubuntu 22.04, ROS 2 Humble, Gazebo Sim 8.13.0 and PX4 v1.16.0 in headless mode. Native Ubuntu opens the Gazebo GUI by default and has yet to be tested separately.

| Run | Goal error | Minimum centre-to-obstacle distance | External / GNSS fusion samples | End state |
| --- | ---: | ---: | ---: | --- |
| 1 | 0.286 m | 0.966 m | 26 / 0 | Landed |
| 2 | 0.269 m | 0.738 m | 26 / 0 | Landed |

Read `result.json` in the new run directory. The bundled `wsl-result.json` is a reference. For a failed run, start with `phase` and `reason`, then check [localization inputs](../tutorials/fast-lio.en.md) and [PX4 fusion](../tutorials/px4-ros2.en.md).

## Moving to hardware

Gazebo uses stock X500 dynamics and an idealized lidar with the Mid-360S field of view. The [150 design](../hardware/README.en.md) includes a MID-360, D435i and MTF-01. The example omits the camera and optical flow sensor. It does not model the 150's mass, inertia or measured propulsion. The distances above are measured from the vehicle centre and do not account for the propeller guard.
