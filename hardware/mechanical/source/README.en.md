# Parametric parts and assembly

[中文](README.md) · [English](README.en.md)

Run these commands from this directory in an isolated Python environment. CadQuery includes ezdxf as a dependency. Outputs go to build.

~~~sh
python -m pip install cadquery==2.8.0
python Structure.py
python Assembly.py --parts build/parts
~~~

1. [layout.py](layout.py) defines mounting patterns and datums. [Structure.py](Structure.py) builds eleven custom part types and exports STEP, DXF and a hole table under build/parts and build/profiles.
2. [Assembly.py](Assembly.py) combines [placement.json](placement.json) with analytical installation envelopes. The --parts option gives newly generated parts priority and loads the rest from [parts](parts/). Run python Assembly.py alone to use the supplied parts.
3. Each 3 × 4 matrix maps local part coordinates into vehicle coordinates. The last column is translation in mm. If you change mounting patterns or heights, also check the fixed placements, module envelopes and drawings. There is no automatic constraint solver.

## Check the rebuild

With Python 3.12 and CadQuery 2.8.0, expect 166 solids for the frame and 233 instances with 289 solids for the full assembly. Compare `build/profiles/holes.csv` with the [published hole table](../exports/profiles/holes.csv) row by row. Check STEP geometry, placement and part colours. The exporter can reorder colour records, so equivalent models may have different file hashes.

[Prebuilt exports](../exports/README.en.md) · [Custom parts](../../bom/Fabrication.csv) · [Data checks](../../../tests/README.en.md)
