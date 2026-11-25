# 系统架构

[中文](architecture.md) | [English](architecture.en.md)

架构方向已确定为 PX4 + ROS 2，具体版本和接口实现尚待集成验证。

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

PX4 承担底层飞行控制；Orin NX 上的 ROS 2 承担驱动、感知与后续自主能力。PX4–ROS 2 通信接口参考[官方指南](https://docs.px4.io/main/en/ros2/user_guide)，实际传输方式、消息版本、时间同步与估计输入方式在验证后固定。

FAST-LIO 是后续部署计划；ROS 2 适配实现、雷达驱动版本、时间戳与坐标约定均待确认。参见[教程规划](../tutorials/fast-lio.md)。
