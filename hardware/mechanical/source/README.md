# 参数化零件与装配

[中文](README.md) · [English](README.en.md)

在本目录的独立 Python 环境中运行以下命令。CadQuery 会安装依赖 ezdxf。输出写入 build 目录。

~~~sh
python -m pip install cadquery==2.8.0
python Structure.py
python Assembly.py --parts build/parts
~~~

1. [layout.py](layout.py) 定义轴距、孔组、定位面与安装尺寸。[Structure.py](Structure.py) 构建 11 种自制件，并在 build/parts 和 build/profiles 导出 STEP、DXF 和孔位表。
2. [Assembly.py](Assembly.py) 根据 [placement.json](placement.json) 和脚本中的安装包络生成整机与机架。指定 --parts 时优先使用新生成的零件，其余从 [parts](parts/) 读取。直接运行 python Assembly.py 可从随附零件重建。
3. 每行变换是从零件坐标到机体坐标的 3 × 4 矩阵，最后一列是平移量，单位 mm。修改孔距、轴距或高度时，需同步复核装配矩阵、外购件包络和图纸。CAD 未使用自动求解的装配约束。

## 核对重建结果

在 Python 3.12 与 CadQuery 2.8.0 下，重建日志应显示机架 166 个实体、整机 233 个实例和 289 个实体。将 `build/profiles/holes.csv` 与[发布的孔位表](../exports/profiles/holes.csv)逐行比较。检查 STEP 时，请先核对几何、位置和零件颜色。导出器可能改变颜色记录的顺序，导致等价模型的文件摘要不同。

[预生成文件](../exports/README.md) · [结构清单](../../bom/Fabrication.csv) · [数据检查](../../../tests/README.md)
