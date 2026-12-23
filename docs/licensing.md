# 许可与来源

[中文](licensing.md) · [English](licensing.en.md)

## 结构与配图

OpenAerial 150 自研结构的授权条款待确定。公开装配使用独立绘制的安装包络，外购件原始 CAD、商标和第三方资料的权利归各权利人。[设计参考](reference-platform.md) · [品牌来源](https://github.com/Accelerate11/OpenAerial/blob/main/assets/branding/README.md)

[产品页](../assets/OpenAerial150.pdf)、海报、横幅、整机主图、空舱图、仰视图及[装配总图](../hardware/mechanical/drawings/OpenAerial150.pdf)中的桨保源自 [irabud · 怪象35圈圈机架](https://makerworld.com.cn/zh/models/1267915)。[FUNSKII 35](https://funskii.com/zh-cn/products/lidar-35) 调整了涵道位置、材质和网格。本项目从其标准版 [GLB](https://funskii.com/models/funskii-35-standard.glb) 提取 Frame 部分，合并重合点，修补三处缺面，按 152 mm 对角轴距缩放，绕 Z 轴旋转 180° 后下移 1.12 mm。含该改编内容的图像按 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 共享，须署名、限非商业使用、相同方式共享并说明改动。其用途为装配示意。

[宣传片和动态预览](../assets/README.md)展示了同一桨保改编模型，署名和改动说明同上。视频中的详细装配与仓库中的简化 STEP 分开维护。

## 分电板

[分电板](../hardware/power-distribution/README.md)基于 OpenAerial 360 的电源设计，已修改板框、器件布局、布线和供电电路。硬件沿用 [CERN-OHL-S-2.0](../hardware/power-distribution/LICENSES/CERN-OHL-S-2.0.txt)。上游文档、层模板与第三方内容的适用范围见[原声明](../hardware/power-distribution/LICENSES/)。

## 软件与资料

PX4、ROS 2、FAST-LIO、驱动及依赖各自沿用上游许可。未单独标注的项目原创资料尚待确定授权条款。
