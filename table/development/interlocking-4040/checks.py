"""Checks on the actual FreeCAD solids against the development cut list and seats."""

import csv
from pathlib import Path

from FreeCAD import Vector
from perimeter import FINGER_WIDTH, PLY, finger_stations


def verify_cut_list(core):
    """Match every named part to exactly one row and check its finished extents."""
    measured = set()
    path = Path(__file__).with_name("cut-list.csv")
    with path.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            items = row["objects"].split()
            if int(row["quantity"]) != len(items):
                raise ValueError(f"Quantity mismatch for {row['part']}.")
            expected = [
                float(row[key]) for key in ("length_mm", "width_mm", "thickness_mm")
            ]
            for name in items:
                if name in measured or name not in core:
                    raise ValueError(f"Unexpected cut list entry {name}.")
                bounds = core[name].BoundBox
                actual = sorted(
                    (bounds.XLength, bounds.YLength, bounds.ZLength), reverse=True
                )
                if any(
                    abs(a - b) > 1e-6 for a, b in zip(actual, expected, strict=True)
                ):
                    raise ValueError(
                        f"Cut list dimensions for {name} disagree with CAD {actual}."
                    )
                measured.add(name)
    if measured != set(core):
        raise ValueError(f"Missing cut list entries {set(core) - measured}.")
    return len(measured)


def verify_fingers(core, width, length, height, stock, allowance):
    """Probe both lips, the end, the root and the nominal flat seat at each joint."""
    checked = 0
    for brace, z, direction in (("LowerBrace", 0, 1), ("UpperBrace", height, -1)):
        for rail, span, origin, along, inward in (
            ("SideLeft", length, Vector(0, 0, z), Vector(0, 1, 0), Vector(1, 0, 0)),
            (
                "SideRight",
                length,
                Vector(width, 0, z),
                Vector(0, 1, 0),
                Vector(-1, 0, 0),
            ),
            ("EndNear", width, Vector(0, 0, z), Vector(1, 0, 0), Vector(0, 1, 0)),
            ("EndFar", width, Vector(0, length, z), Vector(1, 0, 0), Vector(0, -1, 0)),
        ):
            for station in finger_stations(span):
                centre = origin + along * station + Vector(0, 0, direction * PLY / 2)
                halfway = centre + inward * (stock / 2)
                shoulder = FINGER_WIDTH / 2
                for depth in (0.1, stock + 0.1):
                    if not core[brace].isInside(centre + inward * depth, 1e-6, False):
                        raise ValueError(
                            f"Missing {brace} finger at {rail} {station:g}."
                        )
                for sign in (-1, 1):
                    for offset, expect_brace, expect_rail in (
                        (shoulder - 0.1, True, False),
                        (shoulder + allowance / 4, False, False),
                        (shoulder + allowance / 2 + 0.1, False, True),
                    ):
                        point = halfway + along * (sign * offset)
                        if (
                            core[brace].isInside(point, 1e-6, False) != expect_brace
                            or core[rail].isInside(point, 1e-6, False) != expect_rail
                        ):
                            raise ValueError(
                                f"Wrong {brace} finger or socket width at {rail} {station:g}."
                            )
                seat = halfway + Vector(0, 0, direction * (PLY / 2 + 0.1))
                if not core[rail].isInside(seat, 1e-6, False):
                    raise ValueError(f"Missing {rail} seat at {station:g}.")
                checked += 1
    if checked != 52:
        raise ValueError(f"Expected 52 brace joints, found {checked}.")
    return checked
