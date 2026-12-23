# Orin NX and DAMIAO V2.1 carrier

[中文](jetson-setup.md) · [English](jetson-setup.en.md)

The [vehicle BOM](../hardware/bom/OpenAerial150.csv) budgets mass for a Jetson Orin NX 16GB, DM-ORIN NX V2.1 carrier, 2230 SSD and active cooling. The exact SSD and cooler remain open. The repository has no hardware-validated system image or flashing configuration.

| Check | What to verify |
| --- | --- |
| System image | Consult the [DAMIAO repository](https://github.com/dmBots/orin-board) and [NVIDIA JetPack archive](https://developer.nvidia.com/embedded/jetpack-archive). Match the board support package to the carrier revision and record the JetPack, kernel, Ubuntu and ROS 2 versions. |
| Interfaces | Check [MID-360 Ethernet](lidar.en.md), [D435i USB](d435i.en.md) and [flight controller communication](px4-ros2.en.md) against the [wiring design](../hardware/wiring/README.en.md). |
| Concurrent load | Capture point clouds, IMU data and depth frames together. Record power consumption, temperatures, throttling, data gaps and storage throughput. |

The [PC simulation results](../simulation/px4-lio-ego/README.en.md) contain no Orin NX performance measurements.
