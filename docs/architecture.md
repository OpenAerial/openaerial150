# 系统架构

[中文](architecture.md) | [English](architecture.en.md)

平台由飞控和 ROS 2 机载软件组成。飞控负责底层飞行控制，机载端负责驱动、感知和自主飞行开发。平台面向 PX4 和 ArduPilot 适配，具体算法和固件版本按 Demo 记录。

下图展示仓库中以 PX4 为飞控方案的整机验证配置。

```mermaid
flowchart LR
  RC[ELRS 接收机] --> FC[MicoAir743v2 / PX4]
  NX[Orin NX + 达妙载板 / ROS 2] <--> FC
  L[Mid-360S 或 Mid-360L] --> NX
  C[D435i 可选] --> NX
  FC --> E[微空 60A 电调]
  E --> M[动力系统 待选型]
  P[自研分电板] --> NX
  P --> L
```

图表示职责与功能关系；供电输出、电平、线序和通信方式仍需设计。完整电源树与实际连接进入[接线目录](../hardware/wiring/README.md)。

PX4–ROS 2 通信接口参考[官方指南](https://docs.px4.io/main/en/ros2/user_guide)。传输方式、消息版本、时间同步和估计输入方式应随对应配置的验证记录一起保存。

[室内仿真](../simulation/px4-lio-ego/README.md)提供 FAST-LIO2 和 EGO-Planner 的集成示例。实际雷达部署见[教程规划](../tutorials/fast-lio.md)。
