# Electrical drawings and alignment model

[中文](README.md) · [English](README.en.md)

[Schematic PDF](OpenAerial150-PDB-schematic.pdf) · [Assembly and dimensions](OpenAerial150-PDB-assembly.pdf) · [Four copper layers](OpenAerial150-PDB-layers.pdf) · [Pad nets](OpenAerial150-PDB-pads.csv) · [Top](OpenAerial150-PDB-top.svg) · [Bottom](OpenAerial150-PDB-bottom.svg)

Matching net labels indicate connections. All copper plots look through the top. The bottom assembly view and preview flip the board left to right. See [CAM notes](../fabrication/README.en.md).

The [bare board STEP](OpenAerial150-PDB-board.step) comes from the outline and drill data. The origin lies on the back at the top-left corner as seen from the front. X points right, Y up, Z toward the front. Bounds in mm are 0…60, −42…0 and 0…1.60. Mount centers have X values 3 and 57 and Y values −3 and −39. This model omits copper relief, mask, solder, parts and wires.

[Back to the PDB](../README.en.md)
