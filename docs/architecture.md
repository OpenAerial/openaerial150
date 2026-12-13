# 系统架构

[中文](architecture.md) · [English](architecture.en.md)

飞控负责底层控制，Orin NX 运行感知与规划。下图表示供电支路及信号关系。板端极性与待核对项目见[接线说明](../hardware/wiring/README.md)。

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

[室内仿真](../simulation/px4-lio-ego/README.md) 使用 PX4 和 ROS 2。实机传输接口、时间同步、固件版本与标定仍需验证。[整机配置](../product.json) · [分电板](../hardware/power-distribution/README.md)
