"""Build and verify a development table in the FreeCAD host Python."""

import argparse
import hashlib
import itertools
import json
import math
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree

import FreeCAD as App
import Part
from collar import WING_HEIGHTS, WING_STATION, make_collar
from perimeter import rail_face

V = App.Vector
WIDTH = 1040.0
LENGTH = 1863.0
HEIGHT = 90.0
STOCK = 18.0
FIT_ALLOWANCE = 0.4
RELIEF = 3.3
COLLAR_HEIGHT = 72.0
COLLAR_OPENING = 40.2
RAIL_SCREW_Z = HEIGHT * 3 / 16
EDGE_PILOT = (2.0, 14.0)  # Diameter and depth to the 118 degree tip.
COLLAR_PILOT = (2.0, 9.0)
SIDE = App.Rotation(V(0, 1, 0), V(0, 0, 1), V(1, 0, 0), "ZXY")
END = App.Rotation(V(1, 0, 0), V(0, 0, 1), V(0, -1, 0), "ZXY")
R04_SHA = "c0b18db910bc49b83f252e84089ddb70ba3f18af6c817afa4ee4ae2da713fe08"
SVG_TOKEN = re.compile(r"[MLAZ]|-?(?:\d+(?:\.\d*)?|\.\d+)")
EPS_VOLUME = 1e-5


def require(condition, message):
    if not condition:
        raise ValueError(message)


def web_profile(archive, file, reverse_height):
    """Read the original web. Its arcs are horizontal semicircles."""
    root = ElementTree.fromstring(archive.read(f"SVG/{file}"))
    (path,) = root.findall(".//{*}path")
    payload = path.attrib["d"]
    require(
        not re.sub(r"[\s,]", "", SVG_TOKEN.sub("", payload)), "Unexpected SVG syntax."
    )
    tokens = iter(SVG_TOKEN.findall(payload))
    require(next(tokens) == "M", "Web profile must begin with M.")
    start = current = (float(next(tokens)), float(next(tokens)))

    def point(uv):
        u, v = uv
        return V(u, HEIGHT - v if reverse_height else v, 0)

    edges = []
    closed = False
    for command in tokens:
        if command == "L":
            target = (float(next(tokens)), float(next(tokens)))
            edges.append(Part.makeLine(point(current), point(target)))
        elif command == "A":
            rx, ry, rotation, large, sweep, x, y = (
                float(next(tokens)) for _ in range(7)
            )
            require(
                rotation == large == 0
                and sweep in (0, 1)
                and rx == ry > 0
                and math.isclose(y, current[1], abs_tol=1e-7)
                and math.isclose(abs(x - current[0]), 2 * rx, abs_tol=1e-7),
                "Unsupported web arc. Inspect the original before rebuilding.",
            )
            target = (x, y)
            signed = math.copysign(rx, x - current[0]) * (1 - 2 * sweep)
            mid = ((current[0] + x) / 2, y + signed)
            edges.append(Part.Arc(point(current), point(mid), point(target)).toShape())
        elif command == "Z":
            if current != start:
                edges.append(Part.makeLine(point(current), point(start)))
            closed = True
            require(next(tokens, None) is None, "Expected one closed outer profile.")
            break
        else:
            raise ValueError(f"Unsupported web path command {command}")
        current = target
    require(closed, "Web profile has no closing segment.")
    face = Part.Face(Part.Wire(edges))
    require(face.isValid(), "Imported web face is invalid.")
    return face


def placed(face, rotation, xyz):
    solid = face.extrude(V(0, 0, STOCK))
    solid.Placement = App.Placement(V(*xyz), rotation)
    return solid


def translated(shape, direction):
    copy = shape.copy()
    copy.translate(direction)
    return copy


def cut(shape, tool, label, expected_volume=None):
    result = shape.cut(tool)
    removed = shape.Volume - result.Volume
    expected = tool.Volume if expected_volume is None else expected_volume
    require(
        abs(removed - expected) <= max(1e-5, expected * 1e-5),
        f"{label} unexpectedly removes {removed:.5f} rather than {expected:.5f} mm³.",
    )
    return result


def drill(shape, origin, axis, dimensions, label):
    diameter, depth = dimensions
    start = V(*origin)
    direction = V(*axis)
    radius = diameter / 2
    tip_length = radius / math.tan(math.radians(59))
    barrel_length = depth - tip_length
    barrel = Part.makeCylinder(radius, barrel_length, start, direction)
    tip = Part.makeCone(
        radius, 0, tip_length, start + direction * barrel_length, direction
    )
    return cut(shape, barrel.fuse(tip), label)


def head_seat(shape, x, y, y_direction, label):
    start = V(x, y, RAIL_SCREW_Z)
    axis = V(0, y_direction, 0)
    inner, outer = 3.5 / 2, 6.2 / 2
    depth = outer - inner  # 90 degree included angle.
    cone = Part.makeCone(outer, inner, depth, start, axis)
    overlap = Part.makeCylinder(inner, depth, start, axis)
    return cut(shape, cone, label, cone.Volume - overlap.Volume)


def make_core(archive):
    side_stations = [STOCK / 2 + (LENGTH - STOCK) * i / 7 for i in range(1, 7)]
    end_stations = [347.0, 693.0]
    end_clearances = [(x, RAIL_SCREW_Z) for x in (STOCK / 2, WIDTH - STOCK / 2)]
    side_face = rail_face(
        LENGTH, HEIGHT, STOCK, FIT_ALLOWANCE, "side", side_stations, RELIEF
    )
    end_face = rail_face(
        WIDTH,
        HEIGHT,
        STOCK,
        FIT_ALLOWANCE,
        "end",
        end_stations,
        RELIEF,
        screw_centres=end_clearances,
    )
    anchor = STOCK + WING_STATION
    receiver_start = STOCK + FIT_ALLOWANCE / 2
    core = {}
    for name, x, x_dir in (("SideLeft", 0, -1), ("SideRight", WIDTH - STOCK, 1)):
        shape = placed(side_face, SIDE, (x, 0, 0))
        for y, direction in ((receiver_start, 1), (LENGTH - receiver_start, -1)):
            shape = drill(
                shape,
                (x + STOCK / 2, y, RAIL_SCREW_Z),
                (0, direction, 0),
                EDGE_PILOT,
                f"{name} corner receiver",
            )
        inner_x = STOCK if x_dir == -1 else WIDTH - STOCK
        for y, z in itertools.product((anchor, LENGTH - anchor), WING_HEIGHTS):
            shape = drill(
                shape,
                (inner_x, y, z),
                (x_dir, 0, 0),
                COLLAR_PILOT,
                f"{name} collar receiver",
            )
        core[name] = shape
    for name, y, y_dir in (("EndNear", 0, 1), ("EndFar", LENGTH, -1)):
        inner_y = y + y_dir * STOCK
        shape = placed(end_face, END, (0, inner_y if y_dir == 1 else y, 0))
        for x, _ in end_clearances:
            shape = head_seat(shape, x, y, y_dir, f"{name} corner seat")
        for x, z in itertools.product((anchor, WIDTH - anchor), WING_HEIGHTS):
            shape = drill(
                shape,
                (x, inner_y, z),
                (0, -y_dir, 0),
                COLLAR_PILOT,
                f"{name} collar receiver",
            )
        core[name] = shape
    tab_recess = STOCK - 17.5
    along_y = web_profile(archive, "R04_03_Y_Web.svg", reverse_height=True)
    along_x = web_profile(archive, "R04_04_X_Web.svg", reverse_height=False)
    for index, x in enumerate(end_stations, 1):
        core[f"YWeb{index}"] = placed(along_y, SIDE, (x - STOCK / 2, tab_recess, 0))
    for index, y in enumerate(side_stations, 1):
        core[f"XWeb{index}"] = placed(along_x, END, (tab_recess, y + STOCK / 2, 0))
    return core


def make_support_fit():
    near_left = translated(
        make_collar(height=COLLAR_HEIGHT, opening=COLLAR_OPENING), V(STOCK, STOCK, 0)
    )
    gauge_offset = STOCK + (COLLAR_OPENING - 40.0) / 2
    gauge_overhang = 12.0
    gauge = Part.makeBox(
        40,
        40,
        COLLAR_HEIGHT + gauge_overhang,
        V(gauge_offset, gauge_offset, -gauge_overhang),
    )
    collars = {}
    gauges = {}
    for name, mirror_x, mirror_y in (
        ("NearLeft", False, False),
        ("NearRight", True, False),
        ("FarLeft", False, True),
        ("FarRight", True, True),
    ):
        fitted, fit_gauge = near_left, gauge
        if mirror_x:
            fitted = fitted.mirror(V(WIDTH / 2, 0, 0), V(1, 0, 0))
            fit_gauge = fit_gauge.mirror(V(WIDTH / 2, 0, 0), V(1, 0, 0))
        if mirror_y:
            fitted = fitted.mirror(V(0, LENGTH / 2, 0), V(0, 1, 0))
            fit_gauge = fit_gauge.mirror(V(0, LENGTH / 2, 0), V(0, 1, 0))
        collars[name] = fitted
        gauges[name] = fit_gauge
    return collars, gauges


def no_overlap(parts):
    checked = 0
    for (name_a, a), (name_b, b) in itertools.combinations(parts.items(), 2):
        shared = a.common(b).Volume if a.BoundBox.intersect(b.BoundBox) else 0
        require(
            shared <= EPS_VOLUME, f"{name_a} and {name_b} overlap by {shared:.6f} mm³."
        )
        checked += 1
    return checked


def verify_fastener_paths(core, collars):
    """Confirm the openings line up across the assembled components."""
    paths = 0
    for x_name, inside_x, direction_x in (
        ("Left", STOCK, 1),
        ("Right", WIDTH - STOCK, -1),
    ):
        side = core[f"Side{x_name}"]
        x = inside_x - direction_x * STOCK / 2
        for y_name, inside_y, direction_y in (
            ("Near", STOCK, 1),
            ("Far", LENGTH - STOCK, -1),
        ):
            end = core[f"End{y_name}"]
            collar = collars[f"{y_name}{x_name}"]
            outside_y = inside_y - direction_y * STOCK
            path = Part.makeCylinder(
                0.45, 31, V(x, outside_y, RAIL_SCREW_Z), V(0, direction_y, 0)
            )
            require(
                path.common(side).Volume + path.common(end).Volume <= EPS_VOLUME,
                f"Direct corner screw path is obstructed at {y_name}{x_name}.",
            )
            paths += 1
            for z in WING_HEIGHTS:
                for point, axis, rail in (
                    (
                        V(inside_x, inside_y + direction_y * WING_STATION, z),
                        V(direction_x, 0, 0),
                        side,
                    ),
                    (
                        V(inside_x + direction_x * WING_STATION, inside_y, z),
                        V(0, direction_y, 0),
                        end,
                    ),
                ):
                    path = Part.makeCylinder(0.45, 13, point + axis * 5, -axis)
                    access = Part.makeCylinder(4, 35, point + axis * 5, axis)
                    require(
                        path.common(rail).Volume + path.common(collar).Volume
                        <= EPS_VOLUME
                        and access.common(collar).Volume
                        + access.common(end).Volume
                        + access.common(side).Volume
                        <= EPS_VOLUME,
                        f"Collar screw or driver path is obstructed at {y_name}{x_name}, Z{z}.",
                    )
                    paths += 1
    return paths


def verify(core, collars, gauges):
    bodies = {
        **core,
        **{f"Collar{key}": shape for key, shape in collars.items()},
        **{f"Gauge{key}": shape for key, shape in gauges.items()},
    }
    for key, shape in bodies.items():
        require(
            len(shape.Solids) == 1 and shape.isValid(), f"Invalid single solid {key}."
        )
    extents = Part.makeCompound(list(core.values())).BoundBox
    dimensions = [
        round(extent, 6)
        for extent in (extents.XLength, extents.YLength, extents.ZLength)
    ]
    require(
        all(
            abs(value - target) < 1e-6
            for value, target in zip(dimensions, (WIDTH, LENGTH, HEIGHT), strict=True)
        ),
        "Core envelope changed.",
    )
    checked = no_overlap(bodies)
    installed = {
        name: shape for name, shape in core.items() if name.startswith(("XWeb", "YWeb"))
    }
    stations = (25.0, 18.0, 14.0, 9.0, 4.0, 1.0, 0.2, 0.0)
    directions = {
        "SideLeft": V(-1, 0, 0),
        "SideRight": V(1, 0, 0),
        "EndNear": V(0, -1, 0),
        "EndFar": V(0, 1, 0),
    }
    for name, axis in directions.items():
        for distance in stations:
            moving = translated(core[name], axis * distance)
            for target, fixed in installed.items():
                shared = (
                    moving.common(fixed).Volume
                    if moving.BoundBox.intersect(fixed.BoundBox)
                    else 0
                )
                require(
                    shared <= EPS_VOLUME,
                    f"{name} interferes with {target} {distance} mm from seating.",
                )
        installed[name] = core[name]
    bad_end = translated(core["EndNear"], V(0, 0.5, 0))
    bad_gauge = translated(gauges["NearLeft"], V(0.2, 0, 0))
    negative = {
        "end_over_insertion": bad_end.common(core["SideLeft"]).Volume,
        "gauge_lateral_shift": bad_gauge.common(collars["NearLeft"]).Volume,
    }
    require(
        all(value > EPS_VOLUME for value in negative.values()),
        "A fit control was not detected.",
    )
    return {
        "core_envelope_mm": dimensions,
        "valid_solids": len(bodies),
        "cad_pairs_with_zero_overlap": checked,
        "rail_insertion_positions": len(stations) * len(directions),
        "negative_control_overlap_mm3": {
            name: round(volume, 6) for name, volume in negative.items()
        },
        "corner_screw_paths": 4,
        "blind_collar_pilots": 24,
        "verified_screw_and_driver_paths": verify_fastener_paths(core, collars),
        "freecad": ".".join(App.Version()[:3]),
        "occt": Part.OCC_VERSION,
    }


def save_model(output, core, collars, gauges):
    doc = App.newDocument("LowRiderInterlocking4040")
    doc.Label = "LowRider 4 interlocking table and 4040 fit study"
    groups = (
        ("Core", "MDF core - finger corners and screw preparations", core),
        (
            "Collars",
            "72 mm collars - fit study",
            {f"Collar{key}": val for key, val in collars.items()},
        ),
        (
            "Gauges",
            "4040 square gauges - nominal section only",
            {f"Gauge{key}": val for key, val in gauges.items()},
        ),
    )
    for group_name, label, items in groups:
        group = doc.addObject("App::DocumentObjectGroup", group_name)
        group.Label = label
        for name, shape in items.items():
            obj = doc.addObject("Part::Feature", name)
            obj.Shape = shape
            obj.Label = re.sub(r"(?<=[a-z])(?=[A-Z0-9])", " ", name)
            group.addObject(obj)
            if App.GuiUp and group_name == "Gauges":
                obj.ViewObject.Visibility = False
    doc.recompute()
    doc.saveAs(str(output))
    App.closeDocument(doc.Name)
    opened = App.openDocument(str(output))
    opened.recompute()
    saved_core = {name: opened.getObject(name).Shape for name in core}
    saved_collars = {key: opened.getObject(f"Collar{key}").Shape for key in collars}
    saved_gauges = {key: opened.getObject(f"Gauge{key}").Shape for key in gauges}
    results = verify(saved_core, saved_collars, saved_gauges)
    App.closeDocument(opened.Name)
    return results


def main():
    repository = Path(__file__).resolve().parents[3]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--archive",
        type=Path,
        default=repository
        / ".local/evidence/table/historical/LowRider_V4_R04_Individual_Cut_Files.zip",
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    require(
        hashlib.sha256(args.archive.read_bytes()).hexdigest() == R04_SHA,
        "R04 source differs.",
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.archive) as archive:
        core = make_core(archive)
    collars, gauges = make_support_fit()
    before = verify(core, collars, gauges)
    after = save_model(args.output, core, collars, gauges)
    require(before == after, "Reopened model verification differs from the original.")
    print(json.dumps(after, indent=2))


if __name__ == "__main__":
    main()
