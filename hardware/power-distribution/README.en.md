# OpenAerial150-PDB · Avionics power distribution

[中文](README.md) · [English](README.en.md)

**HOLD · Engineering review only. Do not order or build from these files.** The 60 × 42 mm board has four copper layers and components on both sides. J1 takes a separately protected 6S avionics feed. Route ESC and motor current outside this board.

[Editable project](source/OpenAerial150-PDB.eprj3) · [Schematic](drawings/OpenAerial150-PDB-schematic.pdf) · [Assembly](drawings/OpenAerial150-PDB-assembly.pdf) · [Copper plots](drawings/OpenAerial150-PDB-layers.pdf) · [Bare board STEP](drawings/OpenAerial150-PDB-board.step) · [BOM](bom/README.en.md) · [CAM review](fabrication/README.en.md) · [Checks](checks/README.en.md)

| Top | Bottom, flipped left to right |
|---|---|
| ![Top artwork](drawings/OpenAerial150-PDB-top.svg) | ![Bottom artwork](drawings/OpenAerial150-PDB-bottom.svg) |

## Interfaces

Coordinates use the top view, origin at the upper left, X right and Y down. See the [pad and net table](drawings/OpenAerial150-PDB-pads.csv) for board pin numbers.

| Ref | Board connector | Y, mm | Pin 1 / pin 2 | Function |
|---|---|---:|---|---|
| J1 | XT60PW-M, left | 21.0 | GND / RAW | W03, protected 6S avionics branch |
| J3 | XT30PW-F, upper right | 13.6 | 15V / GND | W10, Orin NX with fan, SSD and USB camera, 4 A total target |
| J4 | XT30PW-F, lower right | 28.4 | 12V / GND | W11, MID-360, 1.5 A target |
| J5 | SM02B-GHS-TB, upper left | 9.3 | 5V_SVC / GND | 0.25 A bench service only. Leave open in flight. Never inject power. |

**J3 and J4 accept the same plug at different voltages.** The connectors are 14.8 mm apart on center. Label each harness, provide mechanical error prevention and strain relief, and check simultaneous mating and bend clearance. Verify polarity and voltage before connecting loads. Never parallel or backfeed outputs.

## Limits

U3 starts the 5 V rail and U7 supplies local 3.3 V. PG5 enables 12 V. A separate delay enables 15 V. The 5 V enable network gives about 16.87 V typical startup and up to 17.85 V in the tolerance calculation. At 18 V, measure voltage after wiring and protection losses. Provide independent pack monitoring and computer shutdown. See the [regulator data](https://www.ti.com/lit/ds/symlink/lmr36520.pdf) and [rail estimates](checks/rail-screen.csv).

The 78 W output target would require about 5.10 A at 18 V and dissipate 13.76 W at an assumed 85% efficiency. Continuous output, upstream fuse coordination, startup, thermal margins, ripple, transients, protection and motor noise remain unverified.

Four 2.30 mm non-plated holes have a 54 × 36 mm pitch. Reserve 5 mm diameter insulating seats. Check isolation from carbon plates and the C4 lead form. Regenerate inner-layer clearances and recheck connectivity after any pad or via change.

## Provenance

Derived from [OpenAerial 360 Power](https://github.com/OpenAerial/openaerial360/tree/a04ba897ba4be73e54a623d1a2da9821eb641270/electronics/Power). Changes cover board outline, two-sided placement, routing, inner power plane, enable logic and service supply. Retained files include the [upstream notice](LICENSES/LICENSE), [hardware terms](LICENSES/CERN-OHL-S-2.0.txt), [upstream documentation terms](LICENSES/CC-BY-4.0.txt) and [layer template notice](LICENSES/LAYER-TEMPLATE-LICENSE.txt). Third-party rights remain with their owners. Component 3D models are excluded.
