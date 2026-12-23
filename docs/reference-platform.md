# OpenAerial 150 的设计来源

[中文](reference-platform.md) · [English](reference-platform.en.md) · [返回首页](../README.md)

[OpenAerial](https://github.com/OpenAerial) 将 150 用于小型四旋翼飞控集成与室内导航研究。以下资料说明设计中保留了哪些实物、参考了哪些方案，以及可以从哪里继续修改。

| 来源 | 在 150 上的用途 |
| --- | --- |
| [怪象 35 / OddityRC XI35 系列](https://oddityrc.com/pages/about-us) | 保留原装一体桨保，按 152 mm 对角轴距设计新的主碳板、传感器支架和电池舱。装配前核对桨保代次和七处孔位 |
| [云纵科技 Sunray-150](https://www.yundrone.cn/products/Sunray150) | 早期参考其小型科研无人机的模块布局。150 的零件与尺寸以[结构图册](../hardware/mechanical/drawings/README.md)和[整机 BOM](../hardware/bom/README.md)为准 |
| [OpenAerial 360 电源设计](https://github.com/OpenAerial/openaerial360/tree/a04ba897ba4be73e54a623d1a2da9821eb641270/electronics/Power) | 调整板框、布局、走线和供电电路，形成 150 的[四层航电分电板](../hardware/power-distribution/README.md) |
| irabud / FUNSKII | 用于[影片与配图](../assets/README.md)的桨保参考模型。公开 STEP 另绘安装外形，改编范围见[署名说明](licensing.md) |

[OpenAerial 250](https://github.com/OpenAerial/openaerial250) 关注 250 mm 轴距机型的方案设计和选型。[OpenAerial 360](https://github.com/OpenAerial/openaerial360) 提供激光雷达、双目深度和机载计算集成资料。各项目的板卡、尺寸和验证记录分别维护。
