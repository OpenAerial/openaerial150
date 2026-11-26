"""Generate the small indoor scene and add two sensors to stock PX4 X500."""

import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


WORLD = "oa150_room"
MODEL = "x500_0"
GOAL = (5.0, 0.0, 1.25)
OBSTACLE_CENTER = (2.45, -0.10, 1.10)
OBSTACLE_SIZE = (0.75, 1.05, 2.20)


def add(element, tag, value=None, **attrs):
    node = ET.SubElement(element, tag, attrs)
    node.text = value
    return node


def box(world, name, xyz, dimensions, color):
    model = add(world, "model", name=name)
    add(model, "static", "true")
    add(model, "pose", " ".join(map(str, (*xyz, 0, 0, 0))))
    link = add(model, "link", name="body")
    for kind in ("collision", "visual"):
        shape = add(link, kind, name=kind)
        size = add(add(add(shape, "geometry"), "box"), "size")
        size.text = " ".join(map(str, dimensions))
        if kind == "visual":
            add(add(shape, "material"), "ambient", color)


def write_scene(px4_models, output):
    output.mkdir(parents=True, exist_ok=True)
    # Overlay just the base model. Its inertial, motor and collision data stay
    # identical to the pinned PX4 models. The generated files are run artifacts.
    overlay = output / "models" / "x500_base"
    overlay.mkdir(parents=True, exist_ok=True)
    base = px4_models / "x500_base"
    shutil.copyfile(base / "model.config", overlay / "model.config")
    for assets in ("meshes", "materials"):
        if (base / assets).is_dir():
            (overlay / assets).symlink_to(base / assets, target_is_directory=True)
    vehicle = ET.parse(base / "model.sdf")
    body = vehicle.find("./model/link[@name='base_link']")
    imu = add(body, "sensor", name="lio_imu", type="imu")
    add(imu, "topic", "/oa150/imu")
    add(imu, "always_on", "true")
    add(imu, "update_rate", "200")
    lidar = add(body, "sensor", name="mid360s_proxy", type="gpu_lidar")
    add(lidar, "pose", "0 0 0.16 0 0 0")
    add(lidar, "topic", "/oa150/lidar")
    add(lidar, "always_on", "true")
    add(lidar, "update_rate", "10")
    scan = add(add(lidar, "lidar"), "scan")
    for axis, samples, low, high in (
        ("horizontal", 360, -3.14159265, 3.14159265),
        ("vertical", 16, -0.12217305, 0.90757121),
    ):
        section = add(scan, axis)
        for key, value in (("samples", samples), ("min_angle", low), ("max_angle", high)):
            add(section, key, str(value))
    range_ = add(lidar.find("lidar"), "range")
    add(range_, "min", "0.15")
    add(range_, "max", "18")
    vehicle.write(overlay / "model.sdf", encoding="utf-8", xml_declaration=True)

    sdf = ET.Element("sdf", version="1.9")
    world = add(sdf, "world", name=WORLD)
    add(world, "magnetic_field", "6e-06 2.3e-05 -4.2e-05")
    add(world, "atmosphere", type="adiabatic")
    physics = add(world, "physics", name="default", type="ignored")
    add(physics, "max_step_size", "0.004")
    add(physics, "real_time_factor", "1.0")
    for system in ("Physics", "UserCommands", "SceneBroadcaster", "Imu",
                   "NavSat", "AirPressure", "Magnetometer", "Sensors"):
        # Gazebo system filenames separate CamelCase words with dashes.
        library = "navsat" if system == "NavSat" else re.sub(
            r"(?<!^)(?=[A-Z])", "-", system).lower()
        plugin = add(world, "plugin", filename=f"gz-sim-{library}-system",
                     name=f"gz::sim::systems::{system}")
        if system == "Sensors":
            add(plugin, "render_engine", "ogre2")
    sky = add(world, "light", name="ceiling_light", type="directional")
    add(sky, "direction", "-0.3 0.2 -1")
    add(sky, "diffuse", "0.9 0.9 0.9 1")
    gray = "0.54 0.58 0.64 1"
    box(world, "floor", (2, 0, -0.1), (16, 9, 0.2), gray)
    box(world, "ceiling", (2, 0, 3.45), (16, 9, 0.12), gray)
    for y in (-4.5, 4.5):
        box(world, f"wall_y_{y}", (2, y, 1.7), (16, 0.16, 3.4), gray)
    for x in (-6, 10):
        box(world, f"wall_x_{x}", (x, 0, 1.7), (0.16, 9, 3.4), gray)
    box(world, "obstacle", OBSTACLE_CENTER, OBSTACLE_SIZE, "0.8 0.3 0.12 1")
    box(world, "side_crate", (3.5, 3.35, 0.5), (1.0, 0.8, 1.0), gray)
    box(world, "back_crate", (-2.8, -2.7, 0.55), (1.3, 0.8, 1.1), gray)
    model = add(world, "include")
    add(model, "uri", "model://x500")
    add(model, "name", MODEL)
    add(model, "pose", "0 0 0.30 0 0 0")
    ET.indent(sdf)
    ET.ElementTree(sdf).write(output / "room.sdf", encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    write_scene(*(Path(arg).resolve() for arg in sys.argv[1:]))
