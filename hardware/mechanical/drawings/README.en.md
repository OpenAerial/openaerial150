# OpenAerial 150 mechanical drawings

[中文](README.md) · [English](README.en.md)

[Open the five-sheet drawing set](OpenAerial150.pdf) · [Download hole coordinates](../exports/profiles/holes.csv)

Use these drawings to review fit and interfaces. Dimensions are in millimetres. For a scale print, choose A3 landscape at 100% and turn off “Fit to page”. Each title block gives a separate scale for the isometric view. Use the dimensions and companion geometry for measurements.

| Sheet | Drawing | 3D model | Profile |
|---|---|---|---|
| 1 | General arrangement | [Assembly STEP](../exports/OpenAerial150.step) | — |
| 2 | Main carbon plate, 3 mm | [MainPlate.step](../source/parts/MainPlate.step) | [MainPlate.dxf](../exports/profiles/MainPlate.dxf) |
| 3 | Battery top plate, 2 mm | [BatteryTop.step](../source/parts/BatteryTop.step) | [BatteryTop.dxf](../exports/profiles/BatteryTop.dxf) |
| 4 | LiDAR mounting plate, 2.5 mm | [LidarPlate.step](../source/parts/LidarPlate.step) | [LidarPlate.dxf](../exports/profiles/LidarPlate.dxf) |
| 5 | One-piece power distribution board frame | [PDBFrame.step](../source/parts/PDBFrame.step) | — |

## Check the hole locations

The XY origin is the centre of the four motor axes in plan view. The top face of the main plate defines Z = 0. Positive X points forward, positive Y to the aircraft's left, and positive Z up. For each plate, filter the coordinate table by its part name and the `airframe_xy` reference frame.

- The main plate has 58 circular holes. The four mounting holes for each motor lie on a 16 mm pitch circle along the X and Y axes. The drawing rounds the motor centre coordinates. Use the DXF or CSV for full precision.
- The battery top plate has 6 circular holes and the LiDAR plate has 10. The ± symbol denotes mirrored positions. For grouped holes on the centreline of sheet 2, match the diameters to the X values in the order shown.
- Sheet 5 lists the XY coordinates of the insert bores on the underside and the YZ coordinates of the transverse board mounting holes. Verify the bore diameter, depth and tolerances against the actual inserts and fabrication process.

## Scope

Dimensions, tolerances, materials and mounting conditions require physical checks. The transverse battery envelope excludes restraints, wiring and connector clearance. The drawing set is for design review only. It does not establish production or flight readiness.

The propeller guard on sheet 1 is adapted from [irabud's XI35 frame](https://makerworld.com.cn/zh/models/1267915) and the simplified [FUNSKII 35 model](https://funskii.com/zh-cn/products/lidar-35). The project repaired the mesh and scaled and positioned it for a 152 mm wheelbase. The adapted guard remains under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Check mounting holes and propeller tip clearance against the physical guard.
