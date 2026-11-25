# openaerial150

[中文](README.md) | [English](README.en.md)

**An open reference UAV platform for autonomous flight research and development.**

openaerial150 is OpenAerial's first dedicated product repository, built around **PX4 + ROS 2**. We plan to share original mechanical designs, the power distribution board, BOMs, assembly materials, and deployment and validation workflows around a reproducible reference configuration.

**Stage: design and integration.** This initial commit establishes the workspace, component selections, and tutorial plan. CAD, power board sources, complete manufacturing BOMs, and flight validation records are still to be added.

![OpenAerial](assets/openaerial-logo.png)

## Selected configuration

| Module | Selection |
| --- | --- |
| Companion computer | NVIDIA Jetson Orin NX + DAMIAO carrier; exact SKU and carrier revision pending |
| Flight controller | MicoAir H743 V2 / MicoAir743v2, using PX4 |
| ESC | MicoAir 60A; exact part number and firmware pending |
| Receiver | ELRS; exact model and frequency band pending |
| Default LiDAR | Livox Mid-360S |
| Alternative LiDAR | Livox Mid-360L; choose one of the two LiDARs |
| Optional payload | RealSense D435i |
| Software architecture | PX4 + ROS 2; exact version combination to be validated |

See [product.json](product.json) for machine-readable selections and the [system BOM](hardware/bom/README.en.md) for scope. These are component choices, not verified system compatibility.

## Materials to be shared

- [Mechanical design](hardware/mechanical/README.en.md): editable parts and assemblies, STEP, drawings, and assembly guidance.
- [Original power distribution board](hardware/power-distribution/README.en.md): schematics, PCB sources, required libraries, detailed drawings, board BOM, and manufacturing outputs.
- [Hardware integration](hardware/commercial-modules/README.en.md): computer, flight controller, ESC, receiver, and sensor identification and wiring.
- [PX4 firmware](firmware/px4/README.en.md) and [ROS 2 software](software/ros2/README.en.md): future parameters, interfaces, and runtime entry points.
- [Tutorials](tutorials/README.en.md): Jetson setup, PX4–ROS 2, LiDAR drivers, FAST-LIO, and optional D435i integration.
- [Simulation](simulation/README.en.md) and [validation](tests/README.en.md): future reproducible tasks and results.

## Design reference and navigation

The platform form and modular layout reference YunDrone's [Sunray-150](https://www.yundrone.cn/products/Sunray150). Project-specific structures, power board, and integration materials are maintained independently here. See [Design reference](docs/reference-platform.en.md).

[Architecture](docs/architecture.en.md) · [Assembly plan](docs/assembly.en.md) · [Roadmap](docs/roadmap.en.md) · [Contributing](CONTRIBUTING.en.md) · [Licensing and provenance](docs/licensing.en.md)

No ready-to-fly system release is available yet. Future releases will fix design revisions, configuration, firmware, ROS 2 environment, and validation records.
