# Fabrication review

[中文](README.md) · [English](README.en.md)

**HOLD · Do not release to production.** [Gerber, drills and probe data](OpenAerial150-PDB-Gerber.zip) · [Placement](OpenAerial150-PDB-SMT.csv) · [BOM](../bom/OpenAerial150-PDB-BOM.csv) · [Checks](../checks/README.en.md)

- Nominal FR-4 board, 60 × 42 × 1.60 mm. From top to bottom the stack is 70 µm copper, 0.16 mm dielectric, 35 µm GND, 1.07 mm core, 35 µm VIN, 0.16 mm dielectric and 70 µm copper. Confirm copper, plating, lamination and 0.20 mm net clearance with the fabricator.
- Four Ø2.30 mm non-plated mounts. Fourteen plated pad holes include two G85 slots on J1 measuring 2.40 × 1.00 mm. There are 85 additional Ø0.30 mm vias. **Drill_PTH_Through.DRL already includes every via. Do not drill Drill_PTH_Through_Via.DRL again.**
- Place 33 top and 39 bottom SMT parts. Omit C17 and its paste. View from the top, origin upper left, X right and Y down, in mm. Angles follow the editor's counterclockwise convention. Confirm bottom mirroring, zero rotation, two-pass support, land patterns and polarity. Flying probe data describes design intent. No physical board has been tested.

[Back to the PDB](../README.en.md)
