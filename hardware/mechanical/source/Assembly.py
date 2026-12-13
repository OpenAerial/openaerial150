"""Build OpenAerial 150 colour STEP assemblies with CadQuery 2.8.

Run python Assembly.py --output ../exports from this directory. The default is
a separate build directory. Dimensions are in mm. X points forward, Y left and
Z up. Placement matrices map local STEP coordinates into vehicle coordinates.
To substitute rebuilt structural parts, run python Structure.py followed by
python Assembly.py --parts build/parts. Other parts use the bundled library.

The parts directory supplies structure, fasteners, battery and propulsion
references. The analytical envelopes below represent installation interfaces.
They omit vendor CAD, circuit detail, plugs, flexible cables and thread profiles.
The parametric guard is for locating the mounting holes only. It cannot verify
blade clearance on the actual guard or serve as a fabrication model.
"""
from pathlib import Path
from collections import Counter
from math import sqrt, hypot, atan2, degrees
import argparse
import json
import re

import cadquery as cq
from OCP.gp import gp_Trsf

HERE = Path(__file__).resolve().parent
CUSTOM_PARTS = {
    "MainPlate", "LidarPlate", "BatteryTop", "PDBFrame", "FlowPlate",
    "CameraMount", "RailL", "RailR", "SkidA", "SkidF", "MotorSeat",
}
MOTOR_OFFSET = 152 / sqrt(8)
AXES = [(x, y) for x in (-MOTOR_OFFSET, MOTOR_OFFSET)
        for y in (-MOTOR_OFFSET, MOTOR_OFFSET)]
GUARD_POINTS = [(-82.5, 0), (-34.5, 0), (34.5, 0), (0, -44.8),
                (0, 44.8), (91.5, -15), (91.5, 15)]
STACK = [(x, y) for x in (-15.25, 15.25) for y in (-15.25, 15.25)]


def plate(x, y, z, width, depth, height, radius=0):
    """Rounded XY rectangle measured from its lower face."""
    part = cq.Workplane("XY").box(width, depth, height)
    if radius:
        part = part.edges("|Z").fillet(radius)
    return part.val().translate((x, y, z + height / 2))


def cylinder(x, y, z0, z1, radius):
    return cq.Solid.makeCylinder(radius, z1 - z0, (x, y, z0))


def axial(x0, x1, y, z, radius):
    return cq.Solid.makeCylinder(radius, x1 - x0, (x0, y, z), (1, 0, 0))


def drill(shape, points, diameter):
    return shape.cut(*[cylinder(x, y, -160, 160, diameter / 2) for x, y in points])


def compound(objects):
    return cq.Compound.makeCompound(list(objects))


def guard_envelope():
    """Independent annuli and bosses on the seven frame datums."""
    bodies = []
    for x, y in AXES:
        outer = cylinder(x, y, -32.62, -21.65, 51.74)
        bodies.append(outer.cut(cylinder(x, y, -34, -20, 46)))
    for x, y in GUARD_POINTS:
        bodies.append(cylinder(x, y, -32.62, -23.5, 4))
        for mx, my in AXES:
            dx, dy = mx - x, my - y
            distance = hypot(dx, dy)
            if distance > 65:
                continue
            length = distance - 49
            link = plate(length / 2, 0, -32.62, length, 6, 9.12)
            bodies.append(link.rotate((0, 0, 0), (0, 0, 1),
                          degrees(atan2(dy, dx))).translate((x, y, 0)))
    body = bodies[0].fuse(*bodies[1:]).clean()
    reliefs = [cylinder(x, y, -23.5, -20, 3.4) for x, y in GUARD_POINTS]
    body = drill(body.cut(*reliefs), GUARD_POINTS, 3.3).clean()
    assert len(body.Solids()) == 1
    return body


def motor_reference():
    """M3 holes on a 16 mm circle, 27.9 mm bell and a 5 mm prop shaft."""
    base = cylinder(0, 0, -3, 0, 10.8)
    base = drill(base, [(8, 0), (0, 8), (-8, 0), (0, -8)], 3.1)
    base = base.fuse(cylinder(0, 0, -6.22, -3, 6))
    stator = cylinder(0, 0, -9, -6.22, 11.3)
    bell = cylinder(0, 0, -14.3, -6.22, 13.95)
    bell = bell.cut(cylinder(0, 0, -9, -6, 12.6))
    shoulder = cq.Workplane("XZ").polyline([
        (0, -14.3), (13.95, -14.3), (13.95, -15.8),
        (6.2, -18.65), (0, -18.65)]).close().revolve().val()
    vent = cylinder(9.5, 0, -19, -14.25, 1.8)
    shoulder = shoulder.cut(*[vent.rotate((0, 0, 0), (0, 0, 1), i * 45)
                              for i in range(8)])
    return [("Mount", "246853", base), ("Stator", "C77C4F", stator),
            ("Bell", "E4E8E6", bell), ("Shoulder", "298259", shoulder),
            ("Shaft", "AAB0BD", cylinder(0, 0, -30.65, -18.65, 2.5))]


def reference_parts():
    """Assembly groups, names, sRGB colours, solids, optional translations."""
    yield "Guard", "GuardMountEnvelope", "394756", guard_envelope(), (0, 0, 0)
    motor = motor_reference()
    for x, y in AXES:
        for tag, colour, part in motor:
            yield "Motors", "Motor" + tag, colour, part, (x, y, -4)
    yield from electronics()


def electronics():
    """Simplified board and sensor envelopes, with mounting holes preserved."""
    zero = (0, 0, 0)
    green, black, silver = "13705B", "253142", "BCC6CD"
    gold, white, blue = "E6A935", "DCE3E8", "204D6B"
    light = "4C6277"
    # Sensor module on the upper plate, including its four fixture axes.
    mounts = [(x, y) for x in (24, 60) for y in (-24, 24)]
    floor = drill(plate(42, 0, 49, 64.8, 64.8, 5, 11), mounts, 3.2)
    shell = plate(42, 0, 54, 64.87, 64.87, 28, 12)
    ports = compound(cq.Solid.makeCylinder(5, 7.865, (x, 32.435, 63.25),
                                           (0, 1, 0)) for x in (36, 48))
    yield "Lidar", "LidarBase", light, floor, zero
    yield "Lidar", "LidarHousing", black, shell, zero
    yield "Lidar", "LidarSockets", silver, ports, zero
    yield "Lidar", "LidarWindow", "123141", cylinder(42, 0, 82, 108.1, 25.49), zero
    yield "Lidar", "LidarCap", black, cylinder(42, 0, 108.1, 109.0971, 25), zero
    # Front stereo camera. Blind holes align with the two screws through the mount.
    camera = (cq.Workplane("XY").box(24.65, 89.9, 25).edges("|X").fillet(11.8)
              .val().translate((97.325, 0, 16.5)))
    camera = camera.cut(*[axial(84, 88, y, 16.5, 1.6) for y in (-22.5, 22.5)])
    face = (cq.Workplane("XY").box(.40, 83, 18).edges("|X").fillet(8.5)
            .val().translate((109.85, 0, 16.5)))
    lenses = [(-32.5, 4.6), (-11.5, 3.9), (17.5, 4.6), (32.5, 3.9)]
    windows = [axial(110.05, 110.126, y, 16.5, r) for y, r in lenses]
    yield "Camera", "StereoHousing", silver, camera, zero
    yield "Camera", "StereoFace", black, face, zero
    yield "Camera", "StereoWindows", blue, compound(windows), zero
    # Dual-sided power distribution board, rear datum X = -2.5.
    pcb = cq.Workplane("XY").box(1.62, 60, 42).edges("|X").fillet(1).val()
    pcb = pcb.translate((-1.69, 0, 25.5))
    pcb = pcb.cut(*[axial(-3, 0, y, z, 1.15) for y in (-27, 27) for z in (7.5, 43.5)])
    sockets = [plate(3.17, -24.7, 17.75, 8.10, 18.1, 15.5, .7)]
    sockets += [plate(1.695, 23.46, z, 5.15, 14.25, 13.30, .6)
                for z in (11.435, 26.235)]
    rear = [plate(-4.5, y, 15.25, 4, 10, 11, .4) for y in (5.2, -8.3)]
    rear += [plate(-3.6, 1, 31, 2.2, 28, 10, .3)]
    front = [plate(1.12, 3.25, 30.2, 4, 11, 10, .5),
             plate(7.075, -18.4, 5.65, 15.91, 9.9, 10, .5),
             plate(.42, 2, 10.2, 2.6, 23, 12, .3)]
    yield "Power", "PowerBoard", green, pcb, zero
    yield "Power", "BoardPowerPorts", "F9BA2E", compound(sockets), zero
    yield "Power", "ServicePort", white, plate(1.25, -26.9, 34.325, 4.26, 4.86, 5.75), zero
    yield "Power", "PowerRearZones", light, compound(rear), zero
    yield "Power", "PowerFrontZones", black, compound(front), zero
    # Two 30.5 mm stack patterns. The external shape is reserved for wiring.
    fc = drill(plate(0, 0, -17.8, 36, 36, 1.6, 2.6), STACK, 4)
    esc = drill(plate(0, 0, -10, 39, 39, 1.6, 3), STACK, 4)
    yield "Stack", "ControllerBoard", green, fc, zero
    yield "Stack", "ControllerPackages", black, compound([
        plate(0, 0, -20, 9, 9, 2.2), plate(0, 0, -16.2, 12, 12, 1.8),
        plate(0, 13, -16.2, 13, 10, 2.4), plate(0, -15, -16.2, 9, 6, 3)]), zero
    yield "Stack", "ControllerPorts", white, compound(
        plate(x, y, -16.2, 4, 9, 3.1) for x in (-15, 15) for y in (-6, 6)), zero
    yield "Stack", "SpeedControlBoard", "195559", esc, zero
    pads = [plate(x, y, -10, 3.58, 2.25, 1.6) for x in (-13.25, -8.75, -4.25, 4.25, 8.75, 13.25)
            for y in (-20.625, 20.625)]
    pads += [plate(-21.25, y, -10, 3.5, 5, 1.6) for y in (-4.6, 4.6)]
    yield "Stack", "SpeedControlPads", gold, compound(pads), zero
    yield "Stack", "SpeedControlPowerStage", light, compound(
        plate(x, y, -8.4, 6.2, 6, 1.55, .5) for x in (-8, 0, 8) for y in (-14, -6, 6, 14)), zero
    yield "Stack", "SpeedControlSocket", white, plate(17.3, 0, -8.4, 4.1, 10.4, 2.2), zero
    yield "Stack", "SpeedControlIC", black, plate(0, 0, -12.2, 22, 15, 2.2), zero
    # Downward optical flow and radio, with separate contact pad.
    mounts = [(x, y) for x in (-6, 6) for y in (-12.15, 12.15)]
    flow = drill(plate(0, 0, -36.87, 17, 29.3, 1.25, 2), mounts, 2.3)
    yield "Navigation", "FlowBoard", green, flow, zero
    yield "Navigation", "FlowModule", black, plate(0, 0, -39.01, 13, 17, 2.14), zero
    yield "Navigation", "FlowOptics", blue, compound([
        cylinder(-2.7, 4.2, -43.16, -39.01, 2.5),
        cylinder(2.4, -2, -46.87, -39.01, 3.5)]), zero
    yield "Navigation", "RadioPad", black, plate(-60, 0, -4, 22, 16, 1), zero
    yield "Navigation", "RadioBoard", green, plate(-60, 0, -5, 24, 18.2, 1), zero
    yield "Navigation", "RadioModule", light, plate(-60, 0, -9.8, 22, 16, 4.8), zero
    # Carrier plate, compute module and cooling envelope.
    mounts = [(x, y) for x in (20.5, 63.5) for y in (-40, 40)]
    carrier = drill(plate(42.07, 0, 8, 50.08, 86.822, 2.0818, 2), mounts, 3.25)
    yield "Compute", "CarrierBoard", "0E5D58", carrier, zero
    yield "Compute", "CarrierUnderside", black, plate(42, 0, 4.86, 39, 60, 3.14, 1), zero
    yield "Compute", "CardSocket", black, plate(43, 0, 10.0818, 8, 65, 8.99), zero
    yield "Compute", "ComputerModule", green, plate(42, 0, 19.0718, 45, 69.6, 1.6, 1), zero
    yield "Compute", "ThermalStack", light, plate(42, 0, 20.6718, 28, 24, 2.7, 1), zero
    yield "Compute", "CarrierPowerPort", "F5C043", plate(50, -38, 10.0818, 13.3, 10.5, 5.294), zero
    yield "Compute", "CarrierIO", silver, compound([
        plate(35, 38.2, 10.0818, 14, 9.5, 4.5),
        plate(51, 38.2, 10.0818, 11, 9.5, 6.5),
        plate(61.5, 11.8, 10.0818, 11.2, 9.8, 3.2)]), zero
    base = plate(42, 0, 23.3718, 49, 65, 2, 1)
    fins = [plate(19.5 + 3 * i, 0, 25.3718, 1.2, 64, 6) for i in range(16)]
    yield "Compute", "HeatSink", "49576A", base.fuse(*fins).clean(), zero
    fan = plate(42, 0, 31.3718, 40, 40, 10, 2)
    yield "Compute", "FanHousing", black, fan.cut(cylinder(42, 0, 30, 43, 18.5)), zero
    hub = cylinder(42, 0, 32, 41.0818, 6)
    blade = plate(53.7, 1.5, 32.5, 12, 4, 7, .75)
    blades = [blade.rotate((42, 0, 0), (42, 0, 1), i * 45) for i in range(8)]
    yield "Compute", "FanRotor", "85929E", hub.fuse(*blades).clean(), zero
    yield "Compute", "FanCap", "F48233", cylinder(42, 0, 41.0818, 41.2818, 2.5), zero


def components(parts=None):
    """Load one copy of each local part and reuse it for repeated placements."""
    records = json.loads((HERE / "placement.json").read_text(encoding="utf-8"))
    overrides = {}
    if parts is not None:
        parts = Path(parts)
        if not parts.is_dir():
            raise FileNotFoundError(f"Missing structural parts folder {parts}")
        for name in sorted(CUSTOM_PARTS):
            path = parts / (name + ".step")
            if path.is_file():
                overrides[name] = path
            else:
                print(f"Using bundled {path.name} (missing in {parts})")
        print(f"Loading {len(overrides)} custom parts from {parts}", flush=True)
    library = {}
    for row in records:
        name = row["part"]
        if name not in library:
            step = overrides.get(name, HERE / "parts" / (name + ".step"))
            library[name] = cq.importers.importStep(str(step)).val()
            assert library[name].isValid(), name
        transform = gp_Trsf()
        transform.SetValues(*(v for axis in row["transform"] for v in axis))
        yield row["group"], name, row["colour"], library[name], cq.Location(transform)
    for group, name, colour, shape, offset in reference_parts():
        assert shape.isValid(), name
        yield group, name, colour, shape, cq.Location(cq.Vector(*offset))


def export(output, title, entries):
    assembly = cq.Assembly(name=title)
    groups = {}
    counts = Counter()
    total_solids = 0
    for group, name, colour, part, position in entries:
        index = counts[name] = counts[name] + 1
        if group not in groups:
            groups[group] = cq.Assembly(name=group)
        identifier = f"{name}_{index:02d}"
        components = part.Solids()
        total_solids += len(components)
        paint = cq.Color("#" + colour)
        if len(components) == 1:
            groups[group].add(part, name=identifier, loc=position, color=paint)
        else:
            # Some STEP viewers discard colours applied only to a compound.
            children = cq.Assembly(name=identifier)
            for number, body in enumerate(components, start=1):
                children.add(body, name=f"{identifier}_Body_{number:02d}", color=paint)
            groups[group].add(children, loc=position)
    for key in sorted(groups):
        assembly.add(groups[key])
    output.mkdir(exist_ok=True, parents=True)
    target = output / (title + ".step")
    assembly.export(str(target))
    text = target.read_text(encoding="ascii")
    header = (f"FILE_NAME('{target.name}','2026-12-13T00:00:00',"
              "('OpenAerial'),('OpenAerial'),'Open CASCADE','OpenAerial 150','');")
    text = re.sub(r"FILE_NAME\(.*?\);", header, text, count=1, flags=re.S)
    target.write_text(text, encoding="ascii", newline="\n")
    print(f"{target.name}   {sum(counts.values())} parts   {total_solids} solids"
          f"   {target.stat().st_size:,} bytes", flush=True)


def build(output, parts=None):
    rows = list(components(parts))
    frame = [r for r in rows if r[0] in ("Structure", "Hardware", "Guard")]
    export(output, "Airframe", frame)
    export(output, "OpenAerial150", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "build")
    parser.add_argument("--parts", type=Path, metavar="DIR",
                        help="Prefer structural STEP files from DIR, e.g. build/parts")
    args = parser.parse_args()
    build(args.output, args.parts)
