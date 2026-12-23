# From sketch to assembly

[Back to OpenAerial 150](../README.en.md) · [中文](README.md) · English

[**Full video · 48 seconds · MP4 · 1280 × 720**](https://raw.githubusercontent.com/OpenAerial/openaerial150/main/assets/OpenAerial150-SOLIDWORKS.mp4)　[File in this repository](OpenAerial150-SOLIDWORKS.mp4)　[Product sheet](OpenAerial150.pdf)

[![Detailed OpenAerial 150 CAD render](hero.png)](https://raw.githubusercontent.com/OpenAerial/openaerial150/main/assets/OpenAerial150-SOLIDWORKS.mp4)

The film follows modelling and assembly in SOLIDWORKS. The final eight seconds show a rotating CAD render. If your browser downloads the video, use these timestamps in a local player.

| Time | Scene | Design files |
| --- | --- | --- |
| 00:00 | Front camera and layout | [System architecture](../docs/architecture.en.md) · [Purchased modules](../hardware/commercial-modules/README.en.md) |
| 00:04 | Carbon deck outline, motor mounts and cutouts | [Deck DXF](../hardware/mechanical/exports/profiles/MainPlate.dxf) · [58 deck holes and other profiles](../hardware/mechanical/exports/profiles/holes.csv) |
| 00:16 | One-piece support and four-layer avionics board | [Support STEP](../hardware/mechanical/source/parts/PDBFrame.step) · [Board project and review limits](../hardware/power-distribution/README.en.md) |
| 00:22 | Flight stack, motors, props and guard | [Underside](Underside.png) · [Fastener positions](../hardware/bom/Fasteners.csv) |
| 00:32 | Front camera, roof lidar and rear battery | [Assembly sequence](../docs/assembly.en.md) · [Battery clearance](BatteryBay.png) |
| 00:40 | Turntable view | [Assembly STEP](../hardware/mechanical/exports/OpenAerial150.step) · [Drawings](../hardware/mechanical/drawings/OpenAerial150.pdf) |

## Why the model counts differ

The detailed model in the video has **250 assembly instances and 2,258 solids**. The [public model](../hardware/mechanical/source/README.en.md) uses CadQuery for custom parts and simplified envelopes for the guard and several purchased components. The [STEP readback](../tests/README.en.md) records **233 instances and 289 valid solids**. Use the [system BOM](../hardware/bom/OpenAerial150.csv) for quantities. This CAD sequence does not establish flight performance or assembly readiness.

[Poster](Poster.png) · [Banner](Banner.png) · [Support](Support.png) · [Mounted board](PDBFrame.png) · [Animated preview](Assembly.webp)

The illustrated guard adapts work by irabud / FUNSKII under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See [sources and modifications](../docs/licensing.en.md).
