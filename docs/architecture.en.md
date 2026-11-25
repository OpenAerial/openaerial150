# System architecture

[中文](architecture.md) | [English](architecture.en.md)

PX4 + ROS 2 is the selected architecture. Exact versions and interfaces require integration validation.

```mermaid
flowchart LR
  RC[ELRS receiver] --> FC[MicoAir743v2 / PX4]
  NX[Orin NX + DAMIAO carrier / ROS 2] <--> FC
  L[Mid-360S or Mid-360L] --> NX
  C[Optional D435i] --> NX
  FC --> E[MicoAir 60A ESC]
  E --> M[Propulsion to be selected]
  P[Original power distribution board] --> NX
  P --> L
```

The diagram shows functional relationships. Power rails, signal levels, wiring, and communication methods remain to be designed. Put the complete power tree and actual connections in [Wiring](../hardware/wiring/README.en.md).

PX4 handles low-level flight control; ROS 2 on Orin NX handles drivers, perception, and future autonomy. Follow the [official PX4–ROS 2 guide](https://docs.px4.io/main/en/ros2/user_guide); fix transport, message versions, synchronization, and estimator inputs after validation.

FAST-LIO deployment is planned. Its ROS 2 implementation, LiDAR driver version, timestamps, and coordinate conventions remain to be confirmed. See the [tutorial plan](../tutorials/fast-lio.en.md).
