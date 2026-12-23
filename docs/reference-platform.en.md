# Design references for OpenAerial 150

[中文](reference-platform.md) · [English](reference-platform.en.md) · [Back to project](../README.en.md)

[OpenAerial](https://github.com/OpenAerial) uses the 150 to explore flight control integration and indoor navigation on compact quadrotors. These references describe the origins of the hardware, the design choices and the illustrations.

| Source | Role in the 150 |
| --- | --- |
| [OddityRC XI35 family](https://oddityrc.com/pages/about-us) | Retains the one-piece guard. The new carbon deck, sensor mounts and battery bay fit a 152 mm diagonal wheelbase. Check the guard revision and seven mounting points before assembly |
| [YunDrone Sunray-150](https://www.yundrone.cn/products/Sunray150) | An early reference for module placement in compact research aircraft. For 150 geometry and parts, see the [drawings](../hardware/mechanical/drawings/README.en.md) and [system BOM](../hardware/bom/README.en.md) |
| [OpenAerial 360 Power](https://github.com/OpenAerial/openaerial360/tree/a04ba897ba4be73e54a623d1a2da9821eb641270/electronics/Power) | The [150 avionics PCB](../hardware/power-distribution/README.en.md) adapts the outline, layout, routing and power circuitry |
| irabud / FUNSKII | Reference guard model used in the [film and illustrations](../assets/README.en.md). The public STEP uses an independent mounting envelope. See the [credits](licensing.en.md) for changes |

[OpenAerial 250](https://github.com/OpenAerial/openaerial250) focuses on design and component selection for a 250 mm airframe. [OpenAerial 360](https://github.com/OpenAerial/openaerial360) covers lidar, stereo depth and onboard computing. Each project maintains its own board designs, dimensions and validation records.
