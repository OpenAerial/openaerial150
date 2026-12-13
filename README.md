# OpenAerial 150

[中文](README.md) · [English](README.en.md)

**152 mm 轴距的四旋翼感知研发平台**

![OpenAerial 150 整机 CAD 渲染](assets/hero.png)

[整机 STEP](hardware/mechanical/exports/OpenAerial150.step)　·　[结构图册](hardware/mechanical/drawings/OpenAerial150.pdf)　·　[分电板工程](hardware/power-distribution/source/README.md)　·　[原理图](hardware/power-distribution/drawings/OpenAerial150-PDB-schematic.pdf)　·　[整机 BOM](hardware/bom/OpenAerial150.csv)　·　[产品页 PDF](assets/OpenAerial150.pdf)

机顶的 MID-360 采集周围的三维点云，机头的 D435i 提供前视深度。Orin NX 横置在雷达下方，分电板立在机载电脑和电池之间。翻到主碳板下方，可以看到电调、飞控和光流模块。

| 模块 | 设计配置 |
| --- | --- |
| 机架 | 怪象 35（OddityRC XI35）原装桨保，3 mm 主碳板，PA12 一体式分电板支架 |
| 动力 | T-Motor VELOX V2306 V3 1950KV × 4，Gemfan D90-5 五叶桨 |
| 电池 | 格氏 ACE G-TECH 6S 3300 mAh 45C，机尾横置，预留 48 × 145 × 44 mm |
| 计算与感知 | Jetson Orin NX 16GB、达妙 V2.1 载板、Livox MID-360、RealSense D435i、微空 MTF-01 |
| 飞控与电调 | MicoAir743v2、微空 AM32 70A 四合一、TRS 空中端 |
| 航电供电 | 60 × 42 mm 四层分电板，15 V 计算支路与 12 V 雷达支路 |
| 整机质量 | 预算约 1.665 kg，含 485 g 电池和 120 g 线束及附件，待实称 |

**当前供设计评审。** 已公开自制件参数化源码、装配坐标、分电板源工程和制造参考文件。电池仅预留空间，固定方式、动力余量、温升与续航仍待实测。请先阅读[核验记录](tests/README.md)和[分电板限制](hardware/power-distribution/README.md)。

## 从图纸到装配

| 任务 | 文件 |
| --- | --- |
| 修改结构 | [参数与重建方法](hardware/mechanical/source/README.md) · [机架 STEP](hardware/mechanical/exports/Airframe.step) · [平板 DXF](hardware/mechanical/exports/profiles/) · [孔位表](hardware/mechanical/exports/profiles/holes.csv) |
| 核对装配 | [结构分层](hardware/mechanical/README.md) · [装配顺序](docs/assembly.md) · [自制件清单](hardware/bom/Fabrication.csv) · [外购模块](hardware/commercial-modules/README.md) |
| 检查供电 | [分电板](hardware/power-distribution/README.md) · [板级 BOM](hardware/power-distribution/bom/README.md) · [Gerber 与贴片坐标](hardware/power-distribution/fabrication/README.md) · [线束接口](hardware/wiring/README.md) |

## 仿真与开发

[室内仿真 Demo](simulation/px4-lio-ego/README.md) 已在 WSL 2 上完成 PX4、FAST-LIO2 与 EGO-Planner 闭环验证。仿真使用 X500 动力学和理想雷达，实机配置见 [product.json](product.json)。

[系统架构](docs/architecture.md) · [PX4](firmware/px4/README.md) · [ROS 2](software/ros2/README.md) · [教程](tutorials/README.md) · [路线图](docs/roadmap.md) · [贡献指南](CONTRIBUTING.md)

[海报](assets/Poster.png) · [横幅](assets/Banner.png) · [设计参考](docs/reference-platform.md) · [许可与来源](docs/licensing.md)

配图中的桨保改编自 irabud / FUNSKII，按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 署名与共享。公开 STEP 使用独立绘制的安装包络。
