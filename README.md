<h1 align="center">OpenAerial 150</h1>
<p align="center">
  <strong>面向飞控集成与室内导航的开源小型四旋翼平台</strong><br>
  中文 · <a href="README.en.md">English</a> · <a href="https://github.com/OpenAerial">OpenAerial</a> · <a href="hardware/README.md">硬件资料</a> · <a href="simulation/px4-lio-ego/README.md">运行仿真</a>
</p>

<p align="center">
  <a href="https://raw.githubusercontent.com/OpenAerial/openaerial150/main/assets/OpenAerial150-SOLIDWORKS.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero.png">
      <img src="assets/Assembly.webp" width="880" alt="OpenAerial 150 整机旋转渲染，展示机顶雷达、前视相机和后部电池舱">
    </picture>
  </a>
</p>
<p align="center">
  <a href="https://raw.githubusercontent.com/OpenAerial/openaerial150/main/assets/OpenAerial150-SOLIDWORKS.mp4"><strong>从草图到整机 · 48 秒宣传片 MP4</strong></a> · <a href="assets/README.md">按视频章节找图纸</a> · <a href="assets/OpenAerial150.pdf">产品页 PDF</a>
</p>

OpenAerial 150 基于怪象 35（OddityRC XI35）开发，保留原装一体桨保，重新设计了主碳板、传感器支架和航电分电板。整机对角轴距为 **152 mm**。机顶的 MID-360 和机头的 D435i 共用一台 Jetson Orin NX，飞控、电调和下视光流布置在主板下方。

**当前进度**　结构与电路已公开，供设计评审。[分电板仍处于 HOLD 状态](hardware/power-distribution/README.md)，请勿直接投产。室内导航仿真已在 WSL 2 跑通，实机台架和飞行验证尚未完成。

## 从哪里开始

| 想做什么 | 直接入口 |
| --- | --- |
| 看整机、改结构 | [整机 STEP](hardware/mechanical/exports/OpenAerial150.step) · [机架 STEP](hardware/mechanical/exports/Airframe.step) · [五页图册](hardware/mechanical/drawings/OpenAerial150.pdf) · [CadQuery 源码](hardware/mechanical/source/README.md) · [DXF 与孔位](hardware/mechanical/exports/README.md) |
| 核对零件和装配 | [整机 BOM](hardware/bom/OpenAerial150.csv) · [自制件](hardware/bom/Fabrication.csv) · [紧固件](hardware/bom/Fasteners.csv) · [装配顺序](docs/assembly.md) · [核验记录](tests/README.md) |
| 检查供电 | [嘉立创 EDA 工程](hardware/power-distribution/source/README.md) · [原理图](hardware/power-distribution/drawings/OpenAerial150-PDB-schematic.pdf) · [板级 BOM](hardware/power-distribution/bom/README.md) · [接线与极性](hardware/wiring/README.md) |
| 复现室内导航 | [安装与启动](simulation/px4-lio-ego/README.md) · [ROS 2 话题与日志](software/ros2/README.md) · [WSL 2 运行结果](simulation/px4-lio-ego/wsl-result.json) |

## 在电脑上跑一次室内导航

按[仿真指南](simulation/px4-lio-ego/README.md)装好 Ubuntu 22.04、ROS 2 Humble、Gazebo Harmonic 和构建依赖。在仓库根目录按环境选一条命令，首次启动会自动构建缺少的程序。

| 环境 | 启动命令 | 默认显示 |
| --- | --- | --- |
| WSL 2 | `bash simulation/px4-lio-ego/run-wsl.sh` | 无界面，可加 `--gui` |
| 原生 Ubuntu（含双系统） | `bash simulation/px4-lio-ego/run-native.sh` | 打开 Gazebo，可加 `--headless` |

PX4 SITL 控制起降，FAST-LIO2 提供定位，EGO-Planner 规划绕障轨迹。[两次 WSL 2 记录](simulation/README.md)的到点误差为 0.286 m 和 0.269 m。仿真使用 X500 动力学和理想化雷达，无法据此推算 150 的实机性能。

## 硬件参考配置

| 子系统 | 本次设计 |
| --- | --- |
| 结构与动力 | XI35 桨保、3 mm 主碳板、PA12 分电板支架、4 台 T-Motor VELOX V2306 V3 1950KV、Gemfan D90-5 五叶桨 |
| 飞控与通信 | 微空 MicoAir743v2、AM32 70 A 四合一电调、TRS 遥数一体接收机、MTF-01 光流 |
| 机载计算与感知 | Jetson Orin NX 16GB、达妙 V2.1 载板、Livox MID-360、RealSense D435i |
| 电池与航电 | 后部横置格氏 G-TECH 6S 3300 mAh 45C，60 × 42 mm 四层航电板为计算和雷达分别设计 15 V 与 12 V 支路 |
| 质量预算 | 含电池约 **1.665 kg**，其中电池按 485 g 计，线束及附件预留 120 g。电池固定、推力余量、温升、续航待实测 |

[整机配置](product.json)记录这一版设计。机载软件采用 ROS 2，飞控面向 PX4 与 ArduPilot 适配。当前示例使用 PX4，算法和固件版本随各实验记录。参见[系统架构](docs/architecture.md)、[实机集成清单](tutorials/README.md)和[下一步验证](docs/roadmap.md)。

## 参与 OpenAerial

欢迎在 [Issues](https://github.com/OpenAerial/openaerial150/issues) 分享复现结果。硬件问题请附器件型号和装配照片，仿真问题请附启动命令、环境与日志。[贡献指南](CONTRIBUTING.md) · [变更记录](CHANGELOG.md) · [OpenAerial 250](https://github.com/OpenAerial/openaerial250) · [OpenAerial 360](https://github.com/OpenAerial/openaerial360)

宣传片展示 SOLIDWORKS 详细装配。公开 STEP 使用简化的外购件安装外形。画面中的桨保改编自 irabud / FUNSKII，遵循 CC BY-NC-SA 4.0。[设计参考](docs/reference-platform.md) · [许可与署名](docs/licensing.md)
