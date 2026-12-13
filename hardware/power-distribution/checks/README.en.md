# Design checks

[中文](README.md) · [English](README.en.md)

**HOLD.** The checks cover files only. No prototype, electrical load, thermal, protection or flight tests have been performed.

- [Native readback](native.json) used a disposable headless JLCEDA Pro copy. Both documents have 98 references. Netlists exported before and after the detailed DRC matched all 238 [pin entries](../drawings/OpenAerial150-PDB-pads.csv). Both detailed lists were empty, but readiness reported notLoaded. Verify interactive rebuild, ERC pin types and rule coverage.
- [Copper check](gerber.json) joined physical conductors and plated barrels across four layers, then compared probe data to the pin list. There are 347 tracks, 33 named nets and 13 isolated pins. No short, split net or unassigned copper was detected. Minimum different-net spacing was approximately 0.2066 mm. [Mask and stencil checks](mask.json) found no legend over openings or vias intruding on exposed pads. Both C17 pads omit paste. Arc polygonization limits precision. Obtain a fabricator CAM review.
- [Bare board STEP](board.json) reopened as one valid solid with 103 openings. [Rail estimates](rail-screen.csv) cover feedback, shunt drop, ripple and current thresholds. They exclude connector and wiring losses. The U3 0.75 A point is a stress case.
- [Checksums](SHA256SUMS.txt) use paths relative to the PDB folder and exclude the manifest itself.

[Back to the PDB](../README.en.md)
