# Contribute to OpenAerial 150

[中文](CONTRIBUTING.md) · English · [Report a problem or share a build](https://github.com/OpenAerial/openaerial150/issues)

**For hardware reports**, include board revisions, part numbers, drawing or reference designators, assembly photos with scale, and expected and measured dimensions. The [design checks](tests/README.en.md) list interfaces and clearances that still need measurement.

**For simulation reports**, include the commit, WSL 2 or native Ubuntu environment, launch command, `result.json` and relevant [module logs](software/ros2/README.en.md). Note changes to the scene, parameters or dependencies. Remove credentials and unrelated local paths before uploading.

## Submit a change

- Keep [product.json](product.json), the [system BOM](hardware/bom/README.en.md) and both language versions in sync. Record changes to sensor mounting, power and calibration.
- Include editable sources, placements and matching exports for mechanical changes. For PCB changes update project references, schematic, board BOM, fabrication references and review records. Distinguish calculations, simulation and physical measurements.
- Document third-party sources, modifications and [licences](docs/licensing.en.md). Exclude restricted vendor models and local dependency caches.

Run these checks at the repository root with Python 3.9 or newer. No CAD or EDA installation is required.

```bash
python3 tests/check_hardware.py
python3 tests/check_links.py
```

[Automated checks](.github/workflows/checks.yml) also cover script syntax and both simulator entry points. Include [closed-loop results](simulation/README.en.md) for changes to simulation behaviour.
