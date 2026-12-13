# System architecture

[中文](architecture.md) · [English](architecture.en.md)

The flight controller handles low-level control. The Orin NX handles perception and planning. The diagram shows power branches and signal paths. See [wiring](../hardware/wiring/README.en.md) for polarity and open items.

~~~mermaid
flowchart LR
  BAT[6S] --> ESC[AM32 70A]
  BAT --> F[Avionics protection] --> PDB[OpenAerial 150 PDB]
  PDB -->|15 V| NX[Orin NX]
  PDB -->|12 V| LD[MID-360]
  LD -->|Ethernet| NX
  CAM[D435i] <-->|USB| NX
  NX <--> FC[MicoAir743v2]
  RX[TRS] --> FC
  OF[MTF-01] --> FC
  FC --> ESC
  ESC --> M[4 motors]
~~~

The [indoor demo](../simulation/px4-lio-ego/README.en.md) uses PX4 and ROS 2. Physical transport, synchronization, firmware and calibration still require validation. [Configuration](../product.json) · [Power board](../hardware/power-distribution/README.en.md)
