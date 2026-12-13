# Assembly and service access

[中文](assembly.md) · [English](assembly.en.md)

Review the [drawings](../hardware/mechanical/drawings/OpenAerial150.pdf), [fastener positions](../hardware/bom/Fasteners.csv) and [STEP](../hardware/mechanical/exports/OpenAerial150.step) together. Dimensions are in mm.

1. Check access below the deck. Align the PCB with the four transverse M2 holes on the PA12 carrier off the vehicle. Hole spacing is 54 × 36.
2. Align four M3×6 screws from below the bare deck with the inserts before routing phase wires and adding the lower stack. The Ø4.5 × 4 insert envelopes leave about 1.25 at the thinnest rear wall. Bore size and pull-out strength need sample tests.
3. Position the ESC above the flight controller. Check vibration mounts, wires and fastener clearance, then verify the seven guard mounts and flow plate.
4. Align the computer and camera bracket. Side rails support the aluminium lidar plate. Check camera thread depth, cooling and connector access.
5. The four rear posts and top plate reserve space for a transverse battery. Remove the battery before accessing rear motors or transverse board screws. Battery restraint and harness details remain open.

[Checks and limitations](../tests/README.en.md) · [Harness interfaces](../hardware/wiring/README.en.md)

## PCB registration

For local [bare board STEP](../hardware/power-distribution/drawings/OpenAerial150-PDB-board.step) coordinates (x, y, z), use vehicle coordinates (−2.50 + z, x − 30, 46.50 + y). The four mounting axes lie at Y = ±27 and Z = 7.5 and 43.5. The bare board is nominally 1.60 mm thick. The assembly envelope is 1.62 mm. Both reference X = −2.50 mm at the rear, so the front faces differ by 0.02 mm. Use the board documentation for fabrication thickness.
