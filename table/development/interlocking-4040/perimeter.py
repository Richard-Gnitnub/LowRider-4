"""FreeCAD faces for the interlocking table rails.

The XY plane of each face represents the along-rail and vertical axes.
Its origin is the outer corner datum, even where a finger recess removes
material from the corresponding end of the face.
"""

import FreeCAD as App
import Part

WEB_TAB_HEIGHT = 40.0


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
    return _single_face(face)
