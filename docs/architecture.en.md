# System architecture

[中文](architecture.md) · [English](architecture.en.md)

The MicoAir743v2 handles low-level control. The Orin NX runs perception and planning on ROS 2. The platform targets PX4 and ArduPilot. The current [indoor demo](../simulation/README.en.md) runs PX4 SITL only. Hardware firmware and transport are open decisions.

~~~mermaid
flowchart LR
  BAT[6S] --> ESC[AM32 70 A]
  ESC --> M[4 motors]
  BAT --> F[Avionics protection] --> PDB[OpenAerial 150 PDB]
  PDB -->|J3 · 15 V| NX[Orin NX / ROS 2]
  PDB -->|J4 · 12 V| LD[MID-360]
  LD -. Ethernet .-> NX
  CAM[D435i] -. USB .-> NX
  NX <-.-> FC[MicoAir743v2]
  RX[TRS] <-.-> FC
  OF[MTF-01] -.-> FC
  FC -.-> ESC
~~~

Solid lines show the main power paths. Dashed lines show data and control. The ESC bypasses the avionics board. J3 and J4 use interchangeable connectors at different voltages. Flight controller power, upstream protection and harness details are still open. See the [connector map](../hardware/wiring/README.en.md) and [board review](../hardware/power-distribution/README.en.md).

[Hardware configuration](../product.json) · [ROS 2 topic map](../software/ros2/README.en.md) · [Calibration and configuration](../configs/README.en.md)
