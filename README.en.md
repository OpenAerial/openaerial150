# openaerial150

[中文](README.md) | [English](README.en.md)

**An open-source UAV research and development platform based on the OddityRC XI35 airframe.**

openaerial150 uses the XI35 airframe as the mechanical basis for hardware integration, autopilot integration, and algorithm testing. The project will share mechanical adaptations, its own power distribution board, BOMs, assembly guides, and test records so developers can build the aircraft, swap modules, and reproduce experiments.

The repository documents a **reference build** for system integration and performance demonstrations. Developers can choose their algorithms and firmware versions. Each demo records its tested versions, parameters, and results for reproduction.

**Stage: design and integration.** The [indoor simulation demo](simulation/px4-lio-ego/README.en.md) has passed closed-loop validation on WSL 2. Mechanical CAD, power board sources, complete manufacturing BOMs, and physical aircraft performance records are pending.

![OpenAerial](assets/openaerial-logo.png)

## Reference demo configuration

| Module | Selection |
| --- | --- |
| Companion computer | NVIDIA Jetson Orin NX + DAMIAO carrier; exact SKU and carrier revision pending |
| Flight controller | MicoAir H743 V2 / MicoAir743v2, with PX4 in the current demo |
| ESC | MicoAir 60A; exact part number and firmware pending |
| Receiver | ELRS; exact model and frequency band pending |
| Default LiDAR | Livox Mid-360S |
| Alternative LiDAR | Livox Mid-360L; choose one of the two LiDARs |
| Optional payload | RealSense D435i |
| Companion software | ROS 2, with algorithms and versions recorded per demo |

See [product.json](product.json) for the machine-readable demo configuration and the [system BOM](hardware/bom/README.en.md) for scope. Use the test records for the corresponding build to assess compatibility and performance.

## Materials to be shared

- [Mechanical design](hardware/mechanical/README.en.md): editable adaptation parts and assemblies, STEP, drawings, and assembly guidance.
- [Original power distribution board](hardware/power-distribution/README.en.md): schematics, PCB sources, required libraries, detailed drawings, board BOM, and manufacturing outputs.
- [Hardware integration](hardware/commercial-modules/README.en.md): computer, flight controller, ESC, receiver, and sensor identification and wiring.
- [PX4 integration example](firmware/px4/README.en.md) and [ROS 2 software](software/ros2/README.en.md): parameters, interfaces, and launch instructions.
- [Tutorials](tutorials/README.en.md): Jetson setup, PX4–ROS 2, LiDAR drivers, FAST-LIO, and optional D435i integration.
- [Simulation](simulation/README.en.md) and [validation](tests/README.en.md): reproducible missions, test methods, and results.

## Design reference and navigation

The aircraft is mechanically based on the XI35. See [Design reference](docs/reference-platform.en.md) for the frame source, scope of the adaptations, and prior product research.

[Architecture](docs/architecture.en.md) · [Assembly plan](docs/assembly.en.md) · [Roadmap](docs/roadmap.en.md) · [Contributing](CONTRIBUTING.en.md) · [Licensing and provenance](docs/licensing.en.md)

Release packages will identify the corresponding design revision, demo configuration, and validation records.
