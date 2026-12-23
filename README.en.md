<h1 align="center">OpenAerial 150</h1>
<p align="center">
  <strong>A compact open platform for flight control and indoor navigation</strong><br>
  <a href="README.md">中文</a> · English · <a href="https://github.com/OpenAerial">OpenAerial</a> · <a href="hardware/README.en.md">Hardware</a> · <a href="simulation/px4-lio-ego/README.en.md">Run the simulation</a>
</p>

<p align="center">
  <a href="https://raw.githubusercontent.com/OpenAerial/openaerial150/main/assets/OpenAerial150-SOLIDWORKS.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero.png">
      <img src="assets/Assembly.webp" width="880" alt="OpenAerial 150 CAD turntable with the MID-360, D435i and rear battery bay">
    </picture>
  </a>
</p>
<p align="center">
  <a href="https://raw.githubusercontent.com/OpenAerial/openaerial150/main/assets/OpenAerial150-SOLIDWORKS.mp4"><strong>From sketch to assembly · 48 s MP4</strong></a> · <a href="assets/README.en.md">Video chapters and CAD files</a> · <a href="assets/OpenAerial150.pdf">Product sheet</a>
</p>

OpenAerial 150 retains the one-piece propeller guard from the OddityRC XI35 and adds a custom carbon deck, sensor mounts and avionics power board. The diagonal motor spacing is **152 mm**. A roof-mounted MID-360 and forward-facing D435i share a Jetson Orin NX. The flight controller, ESC and downward optical flow sensor sit below the deck.

**Design review in progress.** Mechanical and electrical files are available. The [power board is on HOLD](hardware/power-distribution/README.en.md) and is not cleared for fabrication. The indoor simulation has run on WSL 2. Bench and flight testing are still pending.

## Start here

| Task | Resources |
| --- | --- |
| Inspect or edit the airframe | [Assembly STEP](hardware/mechanical/exports/OpenAerial150.step) · [Frame STEP](hardware/mechanical/exports/Airframe.step) · [Five-page drawing set](hardware/mechanical/drawings/OpenAerial150.pdf) · [CadQuery source](hardware/mechanical/source/README.en.md) · [DXF and hole tables](hardware/mechanical/exports/README.en.md) |
| Check parts and assembly | [System BOM](hardware/bom/OpenAerial150.csv) · [Custom parts](hardware/bom/Fabrication.csv) · [Fasteners](hardware/bom/Fasteners.csv) · [Assembly order](docs/assembly.en.md) · [Design checks](tests/README.en.md) |
| Review power distribution | [EasyEDA Pro project](hardware/power-distribution/source/README.en.md) · [Schematic](hardware/power-distribution/drawings/OpenAerial150-PDB-schematic.pdf) · [Board BOM](hardware/power-distribution/bom/README.en.md) · [Wiring and polarity](hardware/wiring/README.en.md) |
| Reproduce indoor navigation | [Setup and launch](simulation/px4-lio-ego/README.en.md) · [ROS 2 topics and logs](software/ros2/README.en.md) · [WSL 2 results](simulation/px4-lio-ego/wsl-result.json) |

## Run an indoor mission on your PC

Follow the [simulation guide](simulation/px4-lio-ego/README.en.md) to install the build dependencies, ROS 2 Humble and Gazebo Harmonic on Ubuntu 22.04. Run one command from the repository root. Each launcher builds missing binaries on first use.

| Environment | Command | Display |
| --- | --- | --- |
| WSL 2 | `bash simulation/px4-lio-ego/run-wsl.sh` | Headless by default. Use `--gui` with WSLg |
| Native Ubuntu, including dual boot | `bash simulation/px4-lio-ego/run-native.sh` | Opens Gazebo. Use `--headless` to hide it |

PX4 SITL controls takeoff and landing. FAST-LIO2 estimates position and EGO-Planner routes the vehicle around obstacles. [Two WSL 2 runs](simulation/README.en.md) recorded goal errors of 0.286 m and 0.269 m. These results describe a simulated X500 with idealized lidar. Physical performance of the 150 remains unverified.

## Reference hardware

| Subsystem | Review configuration |
| --- | --- |
| Frame and propulsion | XI35 guard, 3 mm carbon deck, PA12 PCB support, four T-Motor VELOX V2306 V3 1950KV motors and Gemfan D90-5 five-blade props |
| Flight control and radio | MicoAir743v2, AM32 70 A 4-in-1 ESC, TRS combined RC and telemetry receiver, MTF-01 optical flow sensor |
| Compute and sensing | Jetson Orin NX 16GB, DAMIAO V2.1 carrier, Livox MID-360 and RealSense D435i |
| Battery and avionics | Transverse rear Gens ace G-TECH 6S 3300 mAh 45C pack. The 60 × 42 mm four-layer board targets 15 V for compute and 12 V for lidar |
| Mass budget | **1.665 kg** including a 485 g pack and 120 g for wiring and accessories. Battery retention, thrust margin, temperature rise and endurance need physical testing |

[product.json](product.json) describes this hardware revision. Onboard software uses ROS 2. The project targets PX4 and ArduPilot integration. The current example uses PX4. Each experiment records its own algorithms and firmware versions. See the [architecture](docs/architecture.en.md), [integration checklist](tutorials/README.en.md) and [roadmap](docs/roadmap.en.md).

## Contribute to OpenAerial

Share results in [Issues](https://github.com/OpenAerial/openaerial150/issues). Include part numbers and assembly photos for hardware reports, or launch commands, environment details and logs for simulation reports. [Contributing](CONTRIBUTING.en.md) · [Changes](CHANGELOG.en.md) · [OpenAerial 250](https://github.com/OpenAerial/openaerial250) · [OpenAerial 360](https://github.com/OpenAerial/openaerial360)

The film shows a detailed SOLIDWORKS assembly. The public STEP uses simplified mounting envelopes for purchased parts. The illustrated guard adapts work by irabud / FUNSKII under CC BY-NC-SA 4.0. [Design references](docs/reference-platform.en.md) · [Licensing and credits](docs/licensing.en.md)
