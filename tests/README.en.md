# Design checks

[中文](README.md) · [English](README.en.md)

| Item | Result and limits |
| --- | --- |
| [Custom geometry](../hardware/mechanical/source/README.en.md) | Eleven part types at 14 locations. Two-way Boolean differences against supplied STEP parts were zero |
| [Public assembly](../hardware/mechanical/exports/README.en.md) | Frame readback gave 166 valid solids in 7 colours. Full model gave 233 instances and 289 valid solids in 33 colours. Both rebuild paths matched in bounds, locations, volume, area and colours |
| [Profiles](../hardware/mechanical/exports/profiles/holes.csv) | Five DXFs contain 85 circular bores and windows in mm. The spacer's circular perimeter is excluded |
| [PCB](../hardware/power-distribution/checks/README.en.md) | Both editors show 98 designators and 238 matching pins. Native DRC readiness returned notLoaded and needs interactive review |
| [Indoor simulation](../simulation/px4-lio-ego/README.en.md) | WSL 2 closed-loop run with X500 dynamics and idealized lidar. Hardware thrust and endurance remain unverified |

## Check the repository locally

Run `python3 tests/check_hardware.py` from the repository root, or `python tests/check_hardware.py` on Windows. The script uses the Python standard library. It recomputes mass and centre of gravity from the BOM, checks custom part counts, STEP and DXF paths, fastener locations and axes, then verifies SHA-256 digests for the board files. A mismatch returns a nonzero exit code.

A pass establishes file consistency only. See the [CAD source](../hardware/mechanical/source/README.en.md) for geometry rebuilds and the [run records](../simulation/README.en.md) for simulation results. Native electrical rule checks are pending.

## Detailed assembly review

The following static checks used detailed components and a reference guard. Simplified envelopes in the public STEP cannot reproduce these local clearances.

- Carrier to J5 and front battery post measured 1.953 and 1.000 mm respectively. A phase wire passes 0.484 mm from a carrier screw. Verify retention and abrasion.
- Both D435i M3×5 screws overlap the reference bores by about 4.203 mm³ each. Verify thread and depth.
- The 90 mm swept cylinder passes about 0.714 mm from the [reference guard](../docs/licensing.en.md). Eccentricity, runout, tolerances and dynamic deformation remain unaccounted for.
- The battery is a space reservation. Restraint, connector and wiring clearance, protection, structural loads, vibration, temperature rise, thrust margin and flight tests remain open.
