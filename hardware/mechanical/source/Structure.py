"""Rebuild the eleven custom parts in their STEP coordinate systems.
Run this file to export solids and flat profiles under build/. All dimensions in mm.
"""

import csv
from pathlib import Path

import cadquery as q
import ezdxf
from layout import (
    CAM_X,
    CAM_Z,
    PDB_X,
    PDB_Z,
    flow,
    front_shift,
    motors,
    mount_drill,
    mount_xy,
    plateholes,
    plates,
    spacer_h,
)

shapes = {}


def put(name, shape):
    if len(shape.Solids()) != 1 or not shape.isValid():
        raise ValueError(f"Invalid solid: {name}")
    shapes[name] = shape


def outline(n):
    a, b, y, t, z, r, ps = plates[n]
    return [
        (a + r, -y),
        (b - r, -y),
        (b, r - y),
        (b, y - r),
        (b - r, y),
        (a + r, y),
        (a, y - r),
        (a, r - y),
    ]


def box(x, y, z, l, w, h, r=0):
    p = q.Workplane("XY").box(l, w, h)
    if r:
        p = p.edges("|Z").fillet(r)
    return p.val().translate((x, y, z))


def cyl(x, y, z, d, h):
    return q.Solid.makeCylinder(d / 2, h, (x, y, z))


def tube(x, y, z, d, h, id):
    return cyl(x, y, z, d, h).cut(cyl(x, y, z - 0.01, id, h + 0.02))


def poly(pts, z, t):
    return q.Workplane("XY", origin=(0, 0, z)).polyline(pts).close().extrude(t).val()


def rod(a, b, d):
    v = q.Vector(b) - q.Vector(a)
    return q.Solid.makeCylinder(d / 2, v.Length, a, v.normalized())


def rz(s, deg):
    return s.rotate((0, 0, 0), (0, 0, 1), deg)


def drill(s, pts, diam):
    return s.cut(*[cyl(x, y, -160, diam, 320) for x, y in pts])


# Main plate and upper decks.
top = [
    (-90, 27),
    (-82, 35),
    (-36, 35),
    (-16, 40),
    (-12, 39),
    (-6, 46),
    (-4, 49),
    (6, 49),
    (12, 45),
    (70, 45),
    (78, 40),
    (84, 33),
    (90, 21),
    (97, 21),
    (99, 17),
]
sh = poly(top + [(x, -y) for x, y in top[::-1]], -3, 3)
for x, y in motors:
    s = 1 if x > 0 else -1
    t = 1 if y > 0 else -1
    arm = rz(box(0, 0, -1.5, 52, 15, 3, 5), 45 * s * t).translate(
        (x - 13 * s, y - 13 * t, 0)
    )
    sh = sh.fuse(arm, cyl(x, y, -3, 25, 3))
sh = sh.clean()
extras = [
    (-59, 0, 21),
    (-43, 0, 6),
    (-58, 20, 12),
    (-58, -20, 12),
    (0, 0, 17),
    (51, 0, 15),
    (70, 0, 14),
    (35, 30, 12),
    (35, -30, 12),
]
sh = sh.cut(*[cyl(x, y, -4, d, 5) for x, y, d in plateholes + extras]).clean()
put("MainPlate", sh)
for n, (a, b, y, t, z, r, ps) in plates.items():
    sh = poly(outline(n), 0, t).cut(*[cyl(x, Y, -1, d, t + 2) for x, Y, d in ps])
    put(n, sh)


# PA12 one-piece PDB carrier. Keep board and transverse bolts on their existing datums.
def xp(a, b, y, z, d):
    return q.Solid.makeCylinder(d / 2, b - a, (a, y, z), (1, 0, 0))


def side(side_sign):
    y = side_sign * 27
    foot = box(-14.5, y, 2.5, 18, 10, 5, 1.35)
    spine = box(-8.5, y, 24, 3.5, 10, 44, 0.5)
    body = foot.fuse(spine)
    for yc in [y - 3.8, y + 3.8]:
        web = (
            q.Workplane("XZ", origin=(0, yc + 1.2, 0))
            .polyline([(-23.25, 4), (-9.55, 4), (-9.55, 45.5), (-11.1, 45.5)])
            .close()
            .extrude(2.4)
        )
        window = (
            q.Workplane("XZ", origin=(0, yc + 2, 0))
            .polyline([(-19.2, 8.4), (-12.8, 8.4), (-12.8, 30.1)])
            .close()
            .extrude(4)
            .edges("|Y")
            .fillet(0.96)
        )
        body = body.fuse(web.cut(window).val())
    body = body.cut(cyl(-24, 21 * side_sign, -1, 8, 52))
    for x in [-19.5, -9.5]:
        body = body.cut(cyl(x, y, -1, 4.50, 5.15))
    for z in [PDB_Z - 18, PDB_Z + 18]:
        body = body.fuse(xp(-7.2, PDB_X, y, z, 4.7)).cut(xp(-14, 0, y, z, 2.2))
    return body.clean()


# Radiused corners below and above the open centre, outside both transverse driver tunnels.
def rail(z):
    b = box(-10.5, 0, z, 3.5, 46, 3.8)
    for sign in [-1, 1]:
        b = b.fuse(
            q.Workplane("YZ", origin=(-12.25, 0, 0))
            .polyline(
                [
                    (sign * 17, z - 1.9),
                    (sign * 23, z - 6.2 if z > 25 else z - 1.9),
                    (sign * 23, z + 1.9 if z > 25 else z + 6.2),
                    (sign * 17, z + 1.9),
                ]
            )
            .close()
            .extrude(3.5)
            .val()
        )
    return b.clean()


carrier = side(-1).fuse(side(1), rail(13.8), rail(37.2)).clean()
assert len(carrier.Solids()) == 1 and carrier.isValid()
put("PDBFrame", carrier)

# Rails and camera are offset together by front_shift in the assembly.
for y in (-35.75, 35.75):
    edge = box(27.5, y, 45, 59, 3, 3).fuse(box(27.5, y, 24, 59, 3, 3))
    for x in [-2, 57]:
        edge = edge.fuse(cyl(x, y, 0, 6.4, 46.5))
    for i in range(4):
        x = -2 + 14.75 * i
        z0, z1 = (24, 45) if i % 2 == 0 else (45, 24)
        edge = edge.fuse(
            q.Workplane("XZ", origin=(0, y + 1.4, 0))
            .polyline([(x - 1.45, z0), (x + 1.45, z0), (x + 16.2, z1), (x + 13.30, z1)])
            .close()
            .extrude(2.8)
            .val()
        )
    edge = drill(edge.clean(), [(-2, y), (57, y)], 3.2)
    put("Rail" + ("L" if y > 0 else "R"), edge)

seat = CAM_X - front_shift - 25.05
base = drill(box(63.5, 0, 2, 11, 60, 4, 2), [(63, -26), (63, 26)], 3.35)
upright = box(seat - 1.5, 0, 12, 3, 60, 20).cut(box(seat, 0, 15, 12, 35, 16, 2))
for y in (-22.5, 22.5):
    upright = upright.cut(rod((seat - 4, y, CAM_Z), (seat + 1, y, CAM_Z), 3.25))
put("CameraMount", base.fuse(upright).clean())

# Individual motor spacer, landing feet and optical flow mount.
put("MotorSeat", drill(tube(0, 0, 0, 22.4, spacer_h, 7), mount_xy, mount_drill))
for x in [-82.5, 91.5]:
    foot = box(0, 0, -1.5, 11, 46, 3, 2.3)
    foot = drill(foot, [(0, 0)] if x < 0 else [(0, 15), (0, -15)], 3.3)
    for y in [-20, 20]:
        foot = foot.fuse(box(0, y, -11, 9, 4, 16, 1.8))
    put("Skid" + ("F" if x > 0 else "A"), foot.clean())
tray = box(0, 0, -32.5, 12, 98, 2, 4).fuse(box(0, 0, -32.5, 22, 36, 2, 3))
tray = drill(drill(tray.clean(), flow, 2.3), [(0, -44.8), (0, 44.8)], 3.3)
tray = tray.cut(box(0, 0, -33, 19, 17, 6, 2))

put("FlowPlate", tray)

profiles = ("MainPlate", "BatteryTop", "LidarPlate", "FlowPlate", "MotorSeat")


def export(folder):
    parts = folder / "parts"
    flats = folder / "profiles"
    for d in [parts, flats]:
        d.mkdir(parents=True, exist_ok=True)
    for name, solid in shapes.items():
        solid.exportStep(str(parts / (name + ".step")))
    with (flats / "holes.csv").open("w", newline="", encoding="utf-8") as stream:
        rows = csv.writer(stream, lineterminator="\n")
        rows.writerow(["part", "x_mm", "y_mm", "diameter_mm", "frame"])
        for name in profiles:
            path = flats / (name + ".dxf")
            wires = q.Workplane(obj=shapes[name]).faces(">Z").wires()
            q.exporters.export(wires, str(path))
            doc = ezdxf.readfile(path)
            doc.units = ezdxf.units.MM
            doc.saveas(path)
            for circle in sorted(
                doc.modelspace().query("CIRCLE"), key=lambda v: tuple(v.dxf.center)
            ):
                # The motor spacer has a circular outer profile, not a bore.
                if name == "MotorSeat" and abs(circle.dxf.radius - 11.2) < 1e-6:
                    continue
                x, y, _ = circle.dxf.center
                rows.writerow(
                    [
                        name,
                        round(x, 7),
                        round(y, 7),
                        round(2 * circle.dxf.radius, 7),
                        "motor_xy" if name == "MotorSeat" else "airframe_xy",
                    ]
                )


if __name__ == "__main__":
    export(Path(__file__).resolve().parent / "build")
