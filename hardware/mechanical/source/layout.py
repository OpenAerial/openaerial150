"""OpenAerial 150 mounting coordinates. X forward, Y left, Z up. All lengths in mm, aircraft origin on top of the 3 mm main plate."""


def grid(xx, b):
    return [(x, y) for x in xx for y in (-b, b)]


def rect(x, a, b):
    return grid([x - a, x + a], b)


def holes(d, xy):
    return [[x, y, d] for x, y in xy]


wheelbase, prop_d = 152, 90
u = wheelbase / 2**1.5
motors = rect(0, u, u)
guard = [
    (-82.5, 0),
    (-34.5, 0),
    (34.5, 0),
    (0, -44.8),
    (0, 44.8),
    (91.5, -15),
    (91.5, 15),
]
drop = 1.12
guard_z = -22.38 - drop
FC_X, FC_Z, ESC_Z = 0, -17.0, -9.2
front_shift = 15.0
NX_X, NX_Z = 27 + front_shift, 8
LD_X, LD_Z = 42, 49
BAT_X, BAT_Z = -53.0, 26.5
CAM_X, CAM_Z = 95.05 + front_shift, 16.5
PDB_X, PDB_Z = -17.5 + front_shift, 25.5
OF_X, OF_Z = 0, -34.5 - drop
stack = rect(FC_X, 15.25, 15.25)
dm = rect(NX_X, 21.5, 40)
mid = rect(LD_X, 18, 24)
lid = grid([-2 + front_shift, 57 + front_shift], 35.75)
cam = grid([63 + front_shift], 26)
cage = grid([-82, -24], 21)
flow = rect(OF_X, 6, 12.15)
pdbfeet = grid([PDB_X - 7, PDB_X - 17], 27)
pdb_wh = (60, 42)
mount_pcd = 16.0
mount_drill = 3.3
mount_xy = [
    (mount_pcd / 2, 0),
    (0, mount_pcd / 2),
    (-mount_pcd / 2, 0),
    (0, -mount_pcd / 2),
]
mount_pattern = [(x + dx, y + dy) for x, y in motors for dx, dy in mount_xy]
plateholes = (
    holes(3.3, guard + stack + dm + lid + cam + cage + pdbfeet)
    + holes(5, motors)
    + holes(mount_drill, mount_pattern)
)
plates = {
    "LidarPlate": [
        5,
        78,
        40,
        2.5,
        LD_Z - 2.5,
        4,
        holes(3.25, lid + mid) + holes(21, [(29, 0), (55, 0)]),
    ],
    "BatteryTop": [
        -88,
        -18,
        34,
        2,
        50,
        6,
        holes(3.25, cage) + holes(24, [(-68, 0), (-38, 0)]),
    ],
}
spacer_h = 1.0
mount_z = -3.0 - spacer_h
seat_z = mount_z - (30.65 - 12.0)
hub_h = 5.5
nut_z = seat_z - hub_h
motor_weight_g = 33.7
prop_weight_g = 3.52
cavity = (48.0, 145.0, 44.0)
battery = {"ACE_GTECH_6S3300_45C": ((44.0, 141.0, 41.6), 485.0)}
