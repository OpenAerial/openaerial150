"""Cross-check published design data with Python 3, without loading CAD or EDA."""

import csv
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HW = ROOT / "hardware"
BOM = HW / "bom"
SOURCE = HW / "mechanical" / "source"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_budget():
    config = json.loads((ROOT / "product.json").read_text(encoding="utf-8"))["configuration"]
    items = rows(ROOT / config["bom"])
    parts = {item["编号"]: item for item in items}
    require(len(parts) == len(items), "Duplicate part ID in system BOM")
    # Each mass is already the total for the entire group.
    mass = sum(float(item["合计 g"]) for item in items)
    require(mass > 0, "Empty or invalid mass budget")
    cg = []
    for axis in "XYZ":
        moment = sum(float(item["合计 g"]) * float(item[f"组重心 {axis} mm"]) for item in items)
        cg.append(moment / mass)
    for key, actual in (("mass_budget_g", round(mass, 3)),
                        ("estimated_cg_mm", [round(v, 3) for v in cg])):
        expected = config[key]
        require(actual == expected, f"BOM {key} = {actual}, product.json has {expected}")
    print(f"BOM: {len(items)} groups, {mass:.3f} g, CG ({cg[0]:.3f}, {cg[1]:.3f}, {cg[2]:.3f}) mm")
    return parts


def check_fabrication(placements, parts):
    # Stock aluminium standoffs are in the Structure group but are purchased.
    installed = Counter(p["part"] for p in placements
                        if p["group"] == "Structure" and not p["part"].startswith("Bush_"))
    profiles = HW / "mechanical" / "exports" / "profiles"
    flat = {r["part"] for r in rows(profiles / "holes.csv")}
    fabrication = rows(BOM / "Fabrication.csv")
    count = sum(installed.values())
    for row in fabrication:
        name = row["Part"]
        qty = int(row["Quantity"])
        require(qty == installed.pop(name, None) == int(parts[name]["数量"]),
                f"Fabrication.csv: inconsistent part or quantity for {name}")
        require(float(row["Mass budget (g, total)"]) == float(parts[name]["合计 g"]),
                f"Fabrication.csv: mass differs from system BOM for {name}")
        for kind, folder in (("STEP", SOURCE / "parts"), ("DXF", profiles)):
            if kind == "DXF" and name not in flat and not row[kind]:
                continue
            expected = folder / f"{name}.{kind.lower()}"
            require((BOM / row[kind]).resolve() == expected and expected.is_file(),
                    f"Fabrication.csv: missing or incorrect {kind} path for {name}")
    require(not installed, f"Missing from Fabrication.csv: {list(installed)}")
    print(f"Fabrication: {len(fabrication)} designs, {count} parts, masses and STEP/DXF paths match")


def check_fasteners(placements):
    # Match by part and position, independently of CSV row or assembly order.
    def key(part, xyz):
        return part, tuple(round(float(v), 6) for v in xyz)

    expected = {}
    for p in placements:
        part = p["part"]
        if not part.startswith(("ISO", "MotorBolt_", "Nut_")):
            continue
        transform = p["transform"]
        location = key(part, (r[3] for r in transform))
        require(location not in expected, f"Duplicate fastener in placement.json: {location}")
        # The transverse nut's local axis is -X. All others use local -Z.
        column = 0 if part == "Nut_transverse_M2" else 2
        expected[location] = tuple(-r[column] for r in transform)

    fasteners = rows(BOM / "Fasteners.csv")
    for row in fasteners:
        location = key(row["ID"], (row[a] for a in "XYZ"))
        label = f"Fasteners.csv i={row['i']} {location}"
        require(location in expected, f"{label}: unexpected or duplicate position")
        axis = expected.pop(location)
        actual = tuple(float(row[f"axis-{a}"]) for a in "XYZ")
        require(all(math.isclose(x, y, abs_tol=1e-6) for x, y in zip(actual, axis)),
                f"{label}: expected axis {axis}, found {actual}")
    require(not expected, f"Missing from Fasteners.csv: {list(expected)}")
    print(f"Fasteners: {len(fasteners)} positions and axes match")


def check_board():
    board = HW / "power-distribution"
    manifest = board / "checks" / "SHA256SUMS.txt"
    verified = set()
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        path = (board / name).resolve()
        require(board in path.parents and path not in verified, f"Invalid or duplicate path: {name}")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"SHA-256 mismatch: {name}")
        verified.add(path)
    require(verified, f"Empty manifest: {manifest}")
    print(f"Power board: {len(verified)} SHA-256 checksums match")


if __name__ == "__main__":
    try:
        placements = json.loads((SOURCE / "placement.json").read_text(encoding="utf-8"))
        parts = check_budget()
        check_fabrication(placements, parts)
        check_fasteners(placements)
        check_board()
    except (OSError, ValueError, KeyError, IndexError, TypeError, csv.Error) as exc:
        sys.exit(f"Hardware data check failed: {exc}")
