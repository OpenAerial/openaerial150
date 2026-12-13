# OpenAerial 150

[中文](README.md) · [English](README.en.md)

**A 152 mm quadrotor platform for perception research**

![OpenAerial 150 CAD rendering](assets/hero.png)

[Assembly STEP](hardware/mechanical/exports/OpenAerial150.step) · [Mechanical drawings](hardware/mechanical/drawings/OpenAerial150.pdf) · [PCB project](hardware/power-distribution/source/README.en.md) · [Schematic](hardware/power-distribution/drawings/OpenAerial150-PDB-schematic.pdf) · [System BOM](hardware/bom/OpenAerial150.csv) · [Product sheet](assets/OpenAerial150.pdf)

The roof-mounted MID-360 captures the surrounding point cloud. A front-facing D435i provides depth images. The Orin NX sits crosswise below the lidar, with an upright avionics board between the computer and the battery. The ESC, flight controller and optical flow sensor sit under the carbon deck.

| Subsystem | Design configuration |
| --- | --- |
| Frame | OddityRC XI35 propeller guard, 3 mm carbon deck, one-piece PA12 board carrier |
| Propulsion | Four T-Motor VELOX V2306 V3 1950KV motors and Gemfan D90-5 five-blade props |
| Battery | Gens ace G-TECH 6S 3300 mAh 45C, transverse rear bay with 48 × 145 × 44 mm reserved |
| Computing and sensing | Jetson Orin NX 16GB, DAMIAO V2.1 carrier, Livox MID-360, RealSense D435i and MicoAir MTF-01 |
| Control | MicoAir743v2, MicoAir AM32 70A 4-in-1 ESC and TRS air unit |
| Avionics | 60 × 42 mm four-layer PCB with a 15 V compute rail and a 12 V lidar rail |
| Estimated mass | 1.665 kg including a 485 g pack and 120 g for wiring and accessories, pending weighing |

**Design review only.** Parametric parts, assembly coordinates, editable board files and fabrication references are available. The battery bay reserves space only. Retention, thrust margin, temperature rise and endurance still require testing. See the [review notes](tests/README.en.md) and [board limitations](hardware/power-distribution/README.en.md).

## From drawings to assembly

| Task | Resources |
| --- | --- |
| Edit geometry | [Rebuild instructions](hardware/mechanical/source/README.en.md) · [Frame STEP](hardware/mechanical/exports/Airframe.step) · [DXF profiles](hardware/mechanical/exports/profiles/) · [Hole table](hardware/mechanical/exports/profiles/holes.csv) |
| Review the layout | [Structure](hardware/mechanical/README.en.md) · [Assembly order](docs/assembly.en.md) · [Custom parts](hardware/bom/Fabrication.csv) · [Modules](hardware/commercial-modules/README.en.md) |
| Inspect power | [Board](hardware/power-distribution/README.en.md) · [BOM](hardware/power-distribution/bom/README.en.md) · [Gerbers and placement](hardware/power-distribution/fabrication/README.en.md) · [Connections](hardware/wiring/README.en.md) |

## Simulation and development

The [indoor demo](simulation/px4-lio-ego/README.en.md) runs PX4, FAST-LIO2 and EGO-Planner in a closed loop tested on WSL 2. The demo uses X500 dynamics and an idealized lidar. See [product.json](product.json) for the hardware configuration.

[Architecture](docs/architecture.en.md) · [PX4](firmware/px4/README.en.md) · [ROS 2](software/ros2/README.en.md) · [Tutorials](tutorials/README.en.md) · [Roadmap](docs/roadmap.en.md) · [Contributing](CONTRIBUTING.en.md)

[Poster](assets/Poster.png) · [Banner](assets/Banner.png) · [Design references](docs/reference-platform.en.md) · [Licensing and credits](docs/licensing.en.md)

The illustrated guard adapts work by irabud / FUNSKII under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The STEP uses an independently drawn mounting envelope.
