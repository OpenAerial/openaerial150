# OpenAerial150-PDB · 航电分电板

[中文](README.md) · [English](README.en.md)

**HOLD · 仅供工程审查，禁止直接投产。** 60 × 42 mm 四层立板，双面装配。J1 仅接有独立上游保护的 6S 航电分支，电调和电机主电流不经过本板。

[可编辑工程](source/OpenAerial150-PDB.eprj3) · [原理图](drawings/OpenAerial150-PDB-schematic.pdf) · [装配图](drawings/OpenAerial150-PDB-assembly.pdf) · [四层铜图](drawings/OpenAerial150-PDB-layers.pdf) · [裸板 STEP](drawings/OpenAerial150-PDB-board.step) · [物料](bom/README.md) · [制造复核](fabrication/README.md) · [校验记录](checks/README.md)

| 正面 | 背面，左右翻转 |
|---|---|
| ![正面铜层、阻焊开窗与丝印](drawings/OpenAerial150-PDB-top.svg) | ![背面铜层和阻焊开窗](drawings/OpenAerial150-PDB-bottom.svg) |

## 接口与负载

按正面左上角为原点，X 向右、Y 向下。下表为板端针号，详见[逐脚网络与焊盘坐标](drawings/OpenAerial150-PDB-pads.csv)。

| 接口 | 板端与引出方向 | 距上缘 mm | 1 脚 / 2 脚 | 用途 |
|---|---|---:|---|---|
| J1 | XT60PW-M，左 | 21.0 | GND / RAW | W03，受保护的 6S 航电输入 |
| J3 | XT30PW-F，右上 | 13.6 | 15V / GND | W10，达妙 Orin NX、风扇、SSD 和 USB 相机合计目标 4 A |
| J4 | XT30PW-F，右下 | 28.4 | 12V / GND | W11，MID-360 目标 1.5 A |
| J5 | SM02B-GHS-TB，左上 | 9.3 | 5V_SVC / GND | 地面检修 0.25 A，装机留空，禁止外部供电 |

**J3、J4 可互插且电压不同。** 两座中心距 14.8 mm。线端应分别标明电压，增加机械防错与应力释放，实测同时插拔和弯线空间。接负载前核对极性和端电压。严禁并接输出或反灌。

## 电源顺序与验证边界

- U3 先建立 5 V，U7 产生本地 3.3 V。PG5 使能 12 V，15 V 经独立延时使能。5 V 使能网络的典型启动门槛约 16.87 V，电阻及门槛公差组合上端约 17.85 V。[LMR36520 资料](https://www.ti.com/lit/ds/symlink/lmr36520.pdf)与[负载估算](checks/rail-screen.csv)仅用于设计核算。18 V 工况下还要计入线束和保护器件压降，需单独管理电池欠压及计算机有序关机。
- J3 与 J4 输出目标合计 78 W。若整板效率为 85%，18 V 输入约 5.10 A，损耗约 13.76 W。双面布置下要实测升温、效率、纹波、启动浪涌、负载跃迁、保护动作和电机扰动。未据此选定上游保险，也未验证连续输出能力。
- 四个 Ø2.30 非镀通孔，孔距 54 × 36 mm。预留各 Ø5 mm 的绝缘安装区。检查碳板与焊脚之间的绝缘、紧固件净距、端子极性及 C4 的脚形。内层为静态铜区，改变焊盘和过孔位置后要重建避空并重做连通复核。

## 来源

本板衍生自 [OpenAerial 360 Power](https://github.com/OpenAerial/openaerial360/tree/a04ba897ba4be73e54a623d1a2da9821eb641270/electronics/Power)。本项目调整板框、双面布局、布线、内层电源面、使能与检修支路。保留[上游版权与范围](LICENSES/LICENSE)、[硬件许可](LICENSES/CERN-OHL-S-2.0.txt)、[原文档许可](LICENSES/CC-BY-4.0.txt)和[层模板声明](LICENSES/LAYER-TEMPLATE-LICENSE.txt)。第三方权利归原权利人。本目录未随附第三方器件三维模型。
