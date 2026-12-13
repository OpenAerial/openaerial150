# Power and signals

[中文](README.md) · [English](README.en.md)

[Connectors and polarity](../power-distribution/README.en.md) · [Pin map](../power-distribution/drawings/OpenAerial150-PDB-pads.csv) · [Schematic](../power-distribution/drawings/OpenAerial150-PDB-schematic.pdf)

| Port | Intended function |
| --- | --- |
| J1 / W03 | Independently protected 6S avionics branch. Main ESC current follows a separate path |
| J3 / W10 | 15 V, 4 A compute target including SSD, fan and USB camera |
| J4 / W11 | 12 V, 1.5 A MID-360 target |
| J5 | 5 V service port, left open in the vehicle |
| Data | MID-360 via Ethernet and D435i via USB to the companion computer |

**J3 and J4 accept the same plug at different voltages.** Keying and mating clearance remain open. The illustrations omit external plugs. Harness lengths, gauges, upstream protection, FC supply, data pinouts and strain relief still require review.
