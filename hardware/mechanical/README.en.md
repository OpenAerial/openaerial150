# Structure and assembly

[中文](README.md) · [English](README.en.md)

[Assembly STEP](exports/OpenAerial150.step) · [Frame STEP](exports/Airframe.step) · [Drawings](drawings/OpenAerial150.pdf) · [CAD source](source/README.en.md) · [Profiles](exports/README.en.md) · [Custom parts](../bom/Fabrication.csv)

| Battery space | Below the main plate |
| --- | --- |
| ![Posts and cover with the battery removed](../../assets/BatteryBay.png) | ![Electronics, optical flow and guard](../../assets/Underside.png) |

The ESC sits against the 3 mm main deck with the flight controller below it. Two windowed side rails span the computer and support a 2.5 mm aluminium lidar plate. Four Ø6 × 50 mm aluminium posts carry the 2 mm carbon cover. The battery runs along Y. Retention and lead clearance still need a physical check.

## One-piece board carrier

| Board position | Crossbars and open gussets |
| --- | --- |
| ![Populated carrier](../../assets/PDBFrame.png) | ![Rear of the carrier](../../assets/Support.png) |

The [PA12 carrier](source/parts/PDBFrame.step) measures 21 × 64 × 46 mm. Four transverse M2 holes match the board's 54 × 36 mm pattern. Two crossbars link the uprights and four gussets brace the feet. The four Ø3.3 mm deck holes are at X = −19.5 and −9.5, Y = ±27. Insert fit and pull-out strength require samples.

The STEP uses simplified purchased modules. The illustrations show more detail and adapt the guard by irabud / FUNSKII. See [credits](../../docs/licensing.en.md), [assembly](../../docs/assembly.en.md) and [clearance checks](../../tests/README.en.md).
