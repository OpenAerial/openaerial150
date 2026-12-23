# 从草图到整机

[返回 OpenAerial 150](../README.md) · 中文 · [English](README.en.md)

[**完整宣传片 · 48 秒 · MP4 · 1280 × 720**](https://raw.githubusercontent.com/OpenAerial/openaerial150/main/assets/OpenAerial150-SOLIDWORKS.mp4)　[仓库内原文件](OpenAerial150-SOLIDWORKS.mp4)　[产品页 PDF](OpenAerial150.pdf)

[![OpenAerial 150 详细装配的 CAD 渲染](hero.png)](https://raw.githubusercontent.com/OpenAerial/openaerial150/main/assets/OpenAerial150-SOLIDWORKS.mp4)

影片记录了 SOLIDWORKS 中的建模与装配，最后 8 秒为整机渲染。若浏览器下载了 MP4，可用本地播放器跳转到下列时间。

| 时间 | 画面 | 对照文件 |
| --- | --- | --- |
| 00:00 | 从前视相机看整机布局 | [系统架构](../docs/architecture.md) · [外购模块](../hardware/commercial-modules/README.md) |
| 00:04 | 主碳板轮廓、电机安装孔与减重窗 | [主板 DXF](../hardware/mechanical/exports/profiles/MainPlate.dxf) · [58 个主板圆孔及其他板件孔位](../hardware/mechanical/exports/profiles/holes.csv) |
| 00:16 | 一体式支架与四层分电板装配 | [支架 STEP](../hardware/mechanical/source/parts/PDBFrame.step) · [分电板工程与审查限制](../hardware/power-distribution/README.md) |
| 00:22 | 飞塔、电机、五叶桨与桨保 | [机腹视图](Underside.png) · [紧固件位置](../hardware/bom/Fasteners.csv) |
| 00:32 | 前视相机、机顶雷达及后置电池 | [装配顺序](../docs/assembly.md) · [电池预留区](BatteryBay.png) |
| 00:40 | 整机旋转展示 | [整机 STEP](../hardware/mechanical/exports/OpenAerial150.step) · [结构图册](../hardware/mechanical/drawings/OpenAerial150.pdf) |

## 为什么装配数量不同

片尾的 **250 个装配实例、2,258 个实体**来自详细展示模型。为便于复用和分发，[公开模型](../hardware/mechanical/source/README.md)用 CadQuery 构建自制件，为多种外购件和桨保绘制简化安装外形。整机 STEP 的[回读记录](../tests/README.md)为 **233 个实例、289 个有效实体**。核对采购数量请用[整机 BOM](../hardware/bom/OpenAerial150.csv)。装配动画不代表实测飞行或装配放行。

[海报](Poster.png) · [横幅](Banner.png) · [分电板支架](Support.png) · [装板位置](PDBFrame.png) · [动态预览](Assembly.webp)

画面中的桨保改编自 irabud / FUNSKII，按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 署名共享。详见[来源及改动](../docs/licensing.md)。
