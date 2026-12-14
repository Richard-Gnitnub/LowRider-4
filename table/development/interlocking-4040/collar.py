"""FreeCAD geometry for a 4040 fitting trial, in millimetres."""

from itertools import pairwise
from math import sqrt

import Part
from FreeCAD import Vector

LEG_PAD = 10.0
RIDGE_RADIUS = 14.0
RIM_RISE = 12.0
RIM_HEIGHT = 4.0
TRANSITION = 1.0
WING_STATION = 61.0
WING_DIAMETER = 3.2
WING_HEIGHTS = (14.0, 32.0, 50.0)
LEG_BOLT_DIAMETER = 6.2
LEG_BOLT_HEIGHTS = (20.0, 50.0)


def _section(z, opening, wing_span, wing_thickness, rim):
    pad = opening + LEG_PAD + rim
    wing = wing_thickness + rim
    radius = RIDGE_RADIUS + rim
    centre = pad - radius

    clockwise = [
        (opening, 0),
        (wing_span, 0),
        (wing_span, wing),
        (pad + TRANSITION, wing),
        (pad, wing + TRANSITION),
        (pad, centre),
    ]
    counterclockwise = [
        (centre, pad),
        (wing + TRANSITION, pad),
        (wing, pad + TRANSITION),
        (wing, wing_span),
        (0, wing_span),
        (0, opening),
        (opening, opening),
        clockwise[0],
    ]
    start = [Vector(x, y, z) for x, y in clockwise]
    end = [Vector(x, y, z) for x, y in counterclockwise]
    midpoint = centre + radius / sqrt(2.0)
    corner = Part.Arc(start[-1], Vector(midpoint, midpoint, z), end[0]).toShape()
    edges = [Part.makeLine(a, b) for a, b in pairwise(start)]
    edges.append(corner)
    edges.extend(Part.makeLine(a, b) for a, b in pairwise(end))
    return Part.Wire(edges)


def make_collar(
    height=72.0, opening=40.2, wing_span=70.0, wing_thickness=5.0
) -> Part.Shape:
    """Build the trial collar against rail inner faces X=0 and Y=0.

    The corner pocket is open towards those faces. The 40 mm gauge centres
    halfway across the aperture in both axes. The mounting holes are
    clearance features and depend on the receiving pilot and slot hardware.
    """
    rim_start = height - RIM_HEIGHT
    ramp_start = rim_start - RIM_RISE
    pad = opening + LEG_PAD
    if not (
        opening >= 40.0
        and wing_thickness > 0
        and wing_thickness + TRANSITION < pad - RIDGE_RADIUS
        and wing_span
        > max(pad + RIM_RISE + TRANSITION, WING_STATION + WING_DIAMETER / 2)
        and pad + TRANSITION < WING_STATION - WING_DIAMETER / 2
        and ramp_start > max(LEG_BOLT_HEIGHTS) + LEG_BOLT_DIAMETER / 2
    ):
        raise ValueError(
            "Collar dimensions leave inadequate room for the trial fixing geometry."
        )

    def wire(z, rim=0):
        return _section(z, opening, wing_span, wing_thickness, rim)

    body = Part.Face(wire(0)).extrude(Vector(0, 0, ramp_start))
    transition = Part.makeLoft(
        [wire(ramp_start), wire(rim_start, RIM_RISE)], True, True
    )
    rim = Part.Face(wire(rim_start, RIM_RISE)).extrude(Vector(0, 0, RIM_HEIGHT))

    cutters = []
    for z in WING_HEIGHTS:
        cutters.append(
            Part.makeCylinder(
                WING_DIAMETER / 2,
                wing_thickness + 2,
                Vector(WING_STATION, -1, z),
                Vector(0, 1, 0),
            )
        )
        cutters.append(
            Part.makeCylinder(
                WING_DIAMETER / 2,
                wing_thickness + 2,
                Vector(-1, WING_STATION, z),
                Vector(1, 0, 0),
            )
        )
    for z in LEG_BOLT_HEIGHTS:
        centre = opening / 2
        cutters.append(
            Part.makeCylinder(
                LEG_BOLT_DIAMETER / 2,
                LEG_PAD + 2,
                Vector(centre, opening - 1, z),
                Vector(0, 1, 0),
            )
        )
        cutters.append(
            Part.makeCylinder(
                LEG_BOLT_DIAMETER / 2,
                LEG_PAD + 2,
                Vector(opening - 1, centre, z),
                Vector(1, 0, 0),
            )
        )
    return body.fuse([transition, rim]).cut(Part.makeCompound(cutters)).removeSplitter()
