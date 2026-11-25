# System selection BOM

[中文](README.md) | [English](README.en.md)

This is the initial selection list, sourced from [product.json](../../product.json), not a complete purchasing or manufacturing BOM.

| Identifier | Module | Status |
| --- | --- | --- |
| OA150-FRAME | OpenAerial openaerial150 airframe | Planned original design |
| OA150-PDB | OpenAerial openaerial150 power distribution board | Planned original design |
| OA150-COMPUTE | NVIDIA Jetson Orin NX | Selected |
| OA150-CARRIER | DAMIAO Orin NX carrier board | Selected |
| OA150-FC | MicoAir MicoAir743v2 | Selected |
| OA150-ESC | MicoAir 60A ESC | Selected |
| OA150-RC | TBD ELRS receiver | Selected |
| OA150-LIDAR-S | Livox Mid-360S | Default |
| OA150-LIDAR-L | Livox Mid-360L | Alternative LiDAR |
| OA150-CAMERA | RealSense D435i | Optional payload |

Quantities are planned and not physically verified. Choose one LiDAR; include D435i only when enabled. The ESC quantity counts modules; its channel configuration needs confirmation.

Propulsion, battery, storage, cooling, fasteners, harnesses, exact SKUs, revisions, prices, and remaining parts are pending. Maintain the board component BOM separately under the [power board](../power-distribution/bom/README.en.md).
