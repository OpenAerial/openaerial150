# 制造审查资料

[中文](README.md) · [English](README.en.md)

**HOLD · 禁止直接投产。** [Gerber、钻孔与飞针数据](OpenAerial150-PDB-Gerber.zip) · [贴片坐标](OpenAerial150-PDB-SMT.csv) · [物料清单](../bom/OpenAerial150-PDB-BOM.csv) · [复核记录](../checks/README.md)

- FR-4，60 × 42 × 1.60 mm。由正到背为外层 70 µm、介质 0.16 mm、GND 35 µm、芯板 1.07 mm、VIN 35 µm、介质 0.16 mm、外层 70 µm。铜厚、孔铜、压合与 0.20 mm 最小异网间距工艺须经板厂确认。
- 4 个 Ø2.30 非镀通孔。14 个镀通焊盘孔包含 J1 的两个 2.40 × 1.00 mm G85 长槽。另有 85 个 Ø0.30 过孔。**Drill_PTH_Through.DRL 已包含全部过孔，禁止与 Drill_PTH_Through_Via.DRL 重复叠钻。**
- 贴片正面 33 件，背面 39 件。C17 不贴且无锡膏。坐标以正面左上为原点，向右、向下为正，单位 mm。角度保留编辑器逆时针约定。背面镜像、零度、双面回流支撑、焊盘及实际极性必须由装配厂复核。飞针表用于网络比对，不代表已有实物检测。

[返回分电板](../README.md)
