"""FreeCAD faces for rails, grid webs and horizontal perimeter braces.

For a vertical part, the XY plane represents the along-rail and vertical axes.
Its origin is the outer corner datum, even where a finger recess removes
material from the corresponding end of the face.
"""

from itertools import product
from math import cos, pi, tan

import FreeCAD as App
import Part

WEB_TAB_HEIGHT = 40.0
TAB_RECESS = 0.5
PLY = 8.0
LOWER_WIDTH = 48.0
UPPER_WIDTH = 24.0
GUSSET_REACH = 150.0
LEG_PASSAGE = 41.2
FINGER_WIDTH = 26.0
CORNER_STATION = 100.0


def _vector(u, z):
    return App.Vector(u, z, 0)


def _rectangle(u0, u1, z0, z1):
    corners = [(u0, z0), (u1, z0), (u1, z1), (u0, z1), (u0, z0)]
    return Part.Face(Part.makePolygon([_vector(*point) for point in corners]))


def _disk(u, z, radius):
    return Part.Face(Part.Wire([Part.makeCircle(radius, _vector(u, z))]))


def _mortise(centre, centre_height, width, height, radius):
    """Build the straight-sided R04 socket with paired semicircles at each end."""
    left, right = centre - width / 2, centre + width / 2
    low, high = centre_height - height / 2, centre_height + height / 2

    edges = [
        Part.makeLine(_vector(left, low), _vector(left, high)),
        Part.Arc(
            _vector(left, high),
            _vector(left + radius, high + radius),
            _vector(left + 2 * radius, high),
        ).toShape(),
        Part.makeLine(
            _vector(left + 2 * radius, high), _vector(right - 2 * radius, high)
        ),
        Part.Arc(
            _vector(right - 2 * radius, high),
            _vector(right - radius, high + radius),
            _vector(right, high),
        ).toShape(),
        Part.makeLine(_vector(right, high), _vector(right, low)),
        Part.Arc(
            _vector(right, low),
            _vector(right - radius, low - radius),
            _vector(right - 2 * radius, low),
        ).toShape(),
        Part.makeLine(
            _vector(right - 2 * radius, low), _vector(left + 2 * radius, low)
        ),
        Part.Arc(
            _vector(left + 2 * radius, low),
            _vector(left + radius, low - radius),
            _vector(left, low),
        ).toShape(),
    ]
    return Part.Face(Part.Wire(edges))


def _single_face(shape):
    if len(shape.Faces) != 1 or not shape.isValid():
        raise ValueError("Rail cutting did not produce one valid planar face.")
    return shape.Faces[0]


def rail_face(
    length,
    height,
    stock,
    clearance,
    kind,
    mortise_centres,
    relief,
    screw_centres=(),
    screw_clearance=3.5,
):
    """Return one pierced rail face at local ``(u, z)`` in the XY plane.

    Clearance is the total mating-wall allowance. Half of it is used at each
    finger shoulder. Mortise centres and the supplied screw centres use the
    full exterior datum.
    """
    half_clearance = clearance / 2
    inset = stock + half_clearance
    mid_low, mid_high = height * 3 / 8, height * 5 / 8
    mortise_width = stock + clearance
    if not (
        length > 2 * (inset + relief)
        and clearance > 0
        and stock > 0
        and 0 < 4 * relief < mortise_width
        and height > WEB_TAB_HEIGHT + clearance + 2 * relief
        and mid_high - mid_low > 2 * relief + clearance
    ):
        raise ValueError(
            "Rail stock, allowance and cutter relief do not fit the envelope."
        )

    if kind in {"short", "end"}:
        low, high = mid_low - half_clearance, mid_high + half_clearance
        end_voids = [(low, high)]
        root_heights = [low, high]
    elif kind in {"long", "side"}:
        end_voids = [(0, mid_low), (mid_high, height)]
        root_heights = [mid_low, mid_high]
    else:
        raise ValueError(f"Unknown rail kind: {kind}")

    face = _rectangle(0, length, 0, height)
    for lower, upper in end_voids:
        face = face.cut(_rectangle(0, inset, lower, upper))
        face = face.cut(_rectangle(length - inset, length, lower, upper))
    # Remove a tool-radius disc centred on each internal corner. This gives
    # the mating finger a square envelope without adding solid to its recess.
    for u in (inset, length - inset):
        for z in root_heights:
            face = face.cut(_disk(u, z, relief))

    mortises = [
        _mortise(centre, height / 2, mortise_width, WEB_TAB_HEIGHT + clearance, relief)
        for centre in mortise_centres
    ]
    screws = [_disk(u, z, screw_clearance / 2) for u, z in screw_centres]
    for opening in [*mortises, *screws]:
        if abs(face.common(opening).Area - opening.Area) > 1e-6:
            raise ValueError(
                "A mortise or screw centre overlaps another opening or the rail edge."
            )
        face = face.cut(opening)
    # One half of each relieved opening makes an open edge socket.
    for station, z in product(finger_stations(length), (0, height)):
        socket = _mortise(station, z, FINGER_WIDTH + clearance, 2 * PLY, relief)
        face = face.cut(socket)
    return _single_face(face)


def finger_stations(length):
    """One finger in each gusset plus Maryport's equally spaced array."""
    count = int(length // 300)
    return (
        CORNER_STATION,
        *(length * i / (count + 1) for i in range(1, count + 1)),
        length - CORNER_STATION,
    )


def web_face(span, height, stock, clearance, relief, crossings, slots_up):
    """Reconstruct the R04 tongues and laps, then rebate both ends for plywood."""
    face = _rectangle(TAB_RECESS, span - TAB_RECESS, 0, height)
    low = (height - WEB_TAB_HEIGHT) / 2
    high = height - low
    for start, stop, root in (
        (TAB_RECESS, stock, stock - relief),
        (span - stock, span - TAB_RECESS, span - stock + relief),
    ):
        face = face.cut(_rectangle(start, stop, 0, low))
        face = face.cut(_rectangle(start, stop, high, height))
        for z in (low, high):
            face = face.cut(_disk(root, z, relief))
    for station in crossings:
        slot = _mortise(
            station,
            height if slots_up else 0,
            stock + clearance,
            height + clearance,
            relief,
        )
        face = face.cut(slot)

    gap = clearance / 2
    for band, z, edge in (
        (LOWER_WIDTH, PLY + gap, 0),
        (UPPER_WIDTH, height - PLY - gap, height),
    ):
        reach = stock + band + gap
        for end, shoulder in ((0, reach), (span, span - reach)):
            face = face.cut(_rectangle(end, shoulder, edge, z))
            face = face.cut(_disk(shoulder, z, relief))
    return _single_face(face)


def _rounded_octagon(points, radius):
    """Round the eight 135 degree corners of the central opening."""
    vertices = [_vector(*p) for p in points]
    arcs = []
    tangent = radius * tan(pi / 8)
    for i, vertex in enumerate(vertices):
        incoming = (vertices[i - 1] - vertex).normalize()
        outgoing = (vertices[(i + 1) % 8] - vertex).normalize()
        bisector = (incoming + outgoing).normalize()
        start = vertex + incoming * tangent
        mid = vertex + bisector * (radius / cos(pi / 8) - radius)
        end = vertex + outgoing * tangent
        arcs.append((start, mid, end))
    edges = []
    for i, arc in enumerate(arcs):
        edges.append(Part.makeLine(arcs[i - 1][2], arc[0]))
        edges.append(Part.Arc(*arc).toShape())
    return Part.Face(Part.Wire(edges))


def brace_face(width, length, stock, relief, *, upper):
    """Single plywood ring with integral gussets, through fingers and root relief."""
    band = UPPER_WIDTH if upper else LOWER_WIDTH
    inset = stock + band
    bevel = stock + GUSSET_REACH - band
    inner = [
        (inset, bevel),
        (bevel, inset),
        (width - bevel, inset),
        (width - inset, bevel),
        (width - inset, length - bevel),
        (width - bevel, length - inset),
        (bevel, length - inset),
        (inset, length - bevel),
    ]
    aperture = _rounded_octagon(inner, relief)
    face = _rectangle(0, width, 0, length).cut(aperture)

    def gaps(span):
        half = FINGER_WIDTH / 2
        boundaries = [0]
        for centre in finger_stations(span):
            boundaries.extend((centre - half, centre + half))
        boundaries.append(span)
        return zip(boundaries[::2], boundaries[1::2], strict=True)

    roots = []
    for x, edge in ((stock, 0), (width - stock, width)):
        for start, end in gaps(length):
            face = face.cut(_rectangle(edge, x, start, end))
            roots.extend(_disk(x, y, relief) for y in (start, end) if 0 < y < length)
    for y, edge in ((stock, 0), (length - stock, length)):
        for start, end in gaps(width):
            face = face.cut(_rectangle(start, end, edge, y))
            roots.extend(_disk(x, y, relief) for x in (start, end) if 0 < x < width)
    face = face.cut(roots)
    if not upper:
        for x, dx in ((stock, 1), (width - stock, -1)):
            for y, dy in ((stock, 1), (length - stock, -1)):
                px, py = x + dx * LEG_PASSAGE, y + dy * LEG_PASSAGE
                face = face.cut(_rectangle(x, px, y, py))
                face = face.cut(_disk(px, py, relief))

    return _single_face(face)
