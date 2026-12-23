# OpenAerial 150 hardware

[中文](README.md) · [English](README.en.md)

[Assembly CAD](mechanical/exports/OpenAerial150.step) · [Drawings](mechanical/drawings/OpenAerial150.pdf) · [Schematic](power-distribution/drawings/OpenAerial150-PDB-schematic.pdf) · [System BOM](bom/OpenAerial150.csv)

Start with the [assembly sequence](../docs/assembly.en.md). The XY origin is the centre of the four motor axes projected onto the top of the main plate (Z = 0). Coordinates are in mm, with X forward, Y left and Z up. The PCB has its own coordinate system.

| Directory | Contents |
| --- | --- |
| [mechanical](mechanical/README.en.md) | Parametric parts, placements, STEP, DXF and drawings |
| [power-distribution](power-distribution/README.en.md) | Four-layer avionics PCB source, schematic, bare board STEP, BOM and fabrication review data |
| [bom](bom/README.en.md) | System mass budget, custom parts and fastener locations |
| [commercial-modules](commercial-modules/README.en.md) | Modules and installation assumptions |
| [wiring](wiring/README.en.md) | Power branches, connector map and harness limitations |

See the [review notes](../tests/README.en.md) for CAD checks, simulation and pending tests.
