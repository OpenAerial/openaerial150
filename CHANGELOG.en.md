# Changelog

[中文](CHANGELOG.md) · [English](CHANGELOG.en.md)

## Design walkthrough and reproducibility checks

- Added [From sketch to assembly](assets/README.en.md) with timestamps linked to drawings, electronics and assembly files.
- Separated battery dimensions from bay clearance in the manifest and included both the MID-360 and D435i. Distinguished integration targets from the PX4 simulation.
- Clarified the vehicle origin and corrected four transverse M2 nut axes in the fastener table. Added a [hardware data check](tests/check_hardware.py).
- Updated launcher instructions, ROS 2 topic maps, acceptance records and hardware integration notes.

## Hardware design publication
- Added the 152 mm frame, transverse battery space, one-piece board carrier and assembly placements.
- Published parametric sources, STEP, DXF, drawings, mass budget and fastener list.
- Added the 60 × 42 mm avionics board project, BOM, drawings, fabrication review data and checks.
- Updated bilingual documentation and product sheet. Distinguished the hardware configuration from the simulation model.

## Project setup
Established the hardware, firmware, software and tutorial directories and indoor simulation entry points for WSL 2 and Ubuntu.
