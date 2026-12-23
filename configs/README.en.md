# Simulation configuration and hardware calibration

[中文](README.md) · [English](README.en.md)

| Source | Use |
| --- | --- |
| [product.json](../product.json) · [Vehicle BOM](../hardware/bom/OpenAerial150.csv) | Check design selections, quantities and mass estimates |
| [scene.py](../simulation/px4-lio-ego/scene.py) · [run.sh](../simulation/px4-lio-ego/run.sh) | Inspect the Gazebo scene, simulated sensors and PX4 SITL settings |
| [fast_lio.yaml](../simulation/px4-lio-ego/fast_lio.yaml) · [ego.yaml](../simulation/px4-lio-ego/ego.yaml) | Inspect localization and planning parameters for the demo |

Networking, flight controller settings and sensor extrinsics still need hardware validation.

The [body frame](../hardware/README.en.md) places the XY origin at the centre of the four motor axes projected onto the top surface of the main carbon plate (Z = 0). Coordinates are in millimetres, with X forward, Y left and Z up. Record the parent and child frames, transform direction, units and calibration data source for measured extrinsics. Check each sensor’s measurement origin separately from its mounting centre.
