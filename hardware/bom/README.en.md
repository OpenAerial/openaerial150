# System BOM and mass budget

[中文](README.md) · [English](README.en.md)

The [system BOM](OpenAerial150.csv) lists 46 groups with quantity, total mass per group, centroid and estimation basis. Mass includes quantity. The budget is 1664.8 g with the battery or 1179.8 g without the 485 g pack. Estimated loaded centre of gravity is (+0.524, 0, +23.204) mm in the [vehicle frame](../README.en.md).

- [Custom parts](Fabrication.csv) lists eleven part types and relative STEP and DXF paths.
- [Fasteners](Fasteners.csv) lists 96 placements. XYZ gives the part origin and `axis-X/Y/Z` gives the axis unit vector, both in the vehicle frame. The four transverse M2 nuts on the PCB support point along −X and their mating screws along +X. Identifiers are local to this table.
- The [board BOM](../power-distribution/bom/README.en.md) expands the 55 g PCBA allowance already included above.

Harnesses and accessories have a 120 g allowance. Retention, hardware sizes, cable lengths and the assembled weight require physical verification.
