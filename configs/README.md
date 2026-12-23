# 仿真配置与实机标定

[中文](README.md) · [English](README.en.md)

| 资料 | 用途 |
| --- | --- |
| [product.json](../product.json) · [整机 BOM](../hardware/bom/OpenAerial150.csv) | 核对实机设计选型、数量和质量预算 |
| [scene.py](../simulation/px4-lio-ego/scene.py) · [run.sh](../simulation/px4-lio-ego/run.sh) | 查看 Gazebo 场景、仿真传感器和 PX4 SITL 启动设置 |
| [fast_lio.yaml](../simulation/px4-lio-ego/fast_lio.yaml) · [ego.yaml](../simulation/px4-lio-ego/ego.yaml) | 查看演示使用的定位与规划参数 |

实机的网络配置、飞控参数和传感器外参尚待验证。

[机体坐标](../hardware/README.md)以四根电机轴线的投影中心为 XY 原点，以主碳板上表面为 Z = 0。X 向前、Y 向左、Z 向上，单位为毫米。记录实测外参时，注明父子坐标系、变换方向、单位和标定数据来源。装配中心与传感器测量原点需分别确认。
