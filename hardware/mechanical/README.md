# 结构与装配

[中文](README.md) · [English](README.en.md)

[整机 STEP](exports/OpenAerial150.step) · [机架 STEP](exports/Airframe.step) · [图册](drawings/OpenAerial150.pdf) · [CAD 源码](source/README.md) · [平板轮廓](exports/README.md) · [自制件](../bom/Fabrication.csv)

| 电池预留区 | 主板下方 |
| --- | --- |
| ![电池取出后的铝柱与碳板](../../assets/BatteryBay.png) | ![飞塔、光流与桨保](../../assets/Underside.png) |

主碳板厚 3 mm。电调靠近主板，飞控在电调下方。前部两片开窗侧架跨过横置的机载电脑，支承 2.5 mm 铝制雷达板。后部四根 Ø6 × 50 mm 铝柱支承 2 mm 碳纤维顶板，电池长边沿 Y 轴。电池固定和出线空间需结合实物验证。

## 一体式分电板支架

| 装板位置 | 横梁和开窗斜筋 |
| --- | --- |
| ![分电板与支架](../../assets/PDBFrame.png) | ![一体架背面](../../assets/Support.png) |

[PA12 支架](source/parts/PDBFrame.step)外形为 21 × 64 × 46 mm。四个 M2 横孔对应 PCB 的 54 × 36 mm 孔距。两道横梁连接立柱，四道斜筋把载荷传到底脚。主板上四个 Ø3.3 mm 通孔位于 X = −19.5、−9.5，Y = ±27。底部嵌件的孔径和抗拔能力待试样确认。

装配坐标和自制件几何可用于二次设计。图示的细节多于公开 STEP 的外购件包络。桨保配图改编自 irabud / FUNSKII，见[来源和许可](../../docs/licensing.md)。[装配说明](../../docs/assembly.md) · [间隙与待验证项](../../tests/README.md)

2026.12.30对结构进行审查，发现：
1.机载电脑的螺孔以及预留高度不匹配
2.激光雷达没有倾斜角度
3.存在非标铝件
未审查部分：接收机
将于下次提交修改时修正这些错误。
