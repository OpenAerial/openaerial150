# Exchange models and profiles

[中文](README.md) · [English](README.en.md)

The [assembly STEP](OpenAerial150.step) includes representations of the computer, sensors, propulsion and battery. The [frame STEP](Airframe.step) isolates structure, hardware and the guard interface. Use the guard for positioning only. Actual propeller clearance and tooling require physical geometry. STEP preserves colours. See the [rendering](../../../assets/hero.png) for finishes.

| DXF | Material | Thickness mm | Circular holes and windows |
| --- | --- | ---: | ---: |
| [Main plate](profiles/MainPlate.dxf) | CFRP | 3 | 58 |
| [Lidar plate](profiles/LidarPlate.dxf) | 6061-T6 | 2.5 | 10 |
| [Battery cover](profiles/BatteryTop.dxf) | CFRP | 2 | 6 |
| [Flow plate](profiles/FlowPlate.dxf) | CFRP | 2 | 6 |
| [Motor spacer](profiles/MotorSeat.dxf) | Aluminium | 1 | 5 |

The [hole table](profiles/holes.csv) uses mm. Motor spacers use the local shaft centre. Other parts use vehicle XY. See DXF for non-circular openings. Profiles are nominal at 1∶1 with no cutter or kerf compensation.
