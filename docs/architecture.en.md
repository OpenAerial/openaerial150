# System architecture

[中文](architecture.md) | [English](architecture.en.md)

The platform pairs an autopilot with ROS 2 companion software. The autopilot handles low-level flight control, and the companion computer runs drivers, perception, and autonomy software. The project targets PX4 and ArduPilot integration. Each demo records its algorithms and firmware versions.

The diagram shows the repository's system verification configuration with PX4.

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

See the [official PX4–ROS 2 guide](https://docs.px4.io/main/en/ros2/user_guide) for the integration interface. Record the transport, message versions, synchronization, and estimator inputs with the validation results for each configuration.

The [indoor simulation](../simulation/px4-lio-ego/README.en.md) demonstrates FAST-LIO2 and EGO-Planner integration. See the [tutorial plan](../tutorials/fast-lio.en.md) for deployment on physical LiDAR hardware.
