# 系统架构

[中文](architecture.md) · [English](architecture.en.md)

MicoAir743v2 负责底层控制，Orin NX 通过 ROS 2 运行感知与规划。飞控面向 PX4 和 ArduPilot 适配。当前[室内仿真](../simulation/README.md)仅使用 PX4 SITL，实机固件与传输接口尚未定型。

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

实线表示主要供电路径，虚线表示数据和控制。电调主电流绕过航电板。J3 和 J4 接头可互插，电压不同。飞控供电、上游保护和线束仍待确认。板端极性与限制见[接线说明](../hardware/wiring/README.md)和[分电板评审](../hardware/power-distribution/README.md)。

[整机配置](../product.json) · [ROS 2 话题](../software/ros2/README.md) · [标定与参数](../configs/README.md)
