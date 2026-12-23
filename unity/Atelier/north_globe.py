"""A gilded paper globe that turns inside a stationary tilted brass meridian."""
from __future__ import annotations

from math import cos, radians, sin, tau

from mathutils.geometry import tessellate_polygon

from craft import Book, Part, Vector, Y, Z, CORE, CUT, GOLD
from north_stock import PLAN

_RADIUS = .773
_RELIEF = .792
_SILK = "ffdfa3"
_COAST = "bf7733"
_SEAS = ("527573", "557876", "55726c", "617f77")

# Hand-cut silhouettes, in degrees. Features are deliberately larger than life
# so each island is still a visible piece of card in the walking camera.
_ISLANDS = (
    ((-10, 37), (-7, 44), (1, 45), (-5, 49), (6, 53), (14, 54), (25, 61),
     (16, 64), (7, 57), (5, 61), (21, 71), (39, 68), (39, 63), (48, 68), (67, 71),
     (76, 73), (96, 77), (109, 74), (116, 72), (146, 72), (164, 68), (178, 66),
     (173, 59), (163, 61), (158, 51), (152, 57), (140, 59), (135, 55), (142, 48),
     (129, 41), (127, 34), (122, 38), (121, 30), (116, 23), (108, 21), (109, 13),
     (105, 9), (101, 13), (101, 4), (97, 10), (96, 17), (89, 22), (80, 13),
     (78, 8), (72, 17), (68, 24), (57, 26), (49, 30), (51, 24), (58, 22),
     (53, 15), (44, 13), (35, 28), (32, 34), (25, 37), (28, 41), (21, 40),
     (20, 36), (14, 44), (16, 38), (10, 43), (6, 42), (0, 37)),
    ((-17, 22), (-11, 29), (-5, 36), (11, 37), (14, 33), (27, 32), (33, 30),
     (36, 22), (44, 11), (51, 12), (45, 2), (39, -5), (41, -15), (36, -20),
     (33, -27), (27, -34), (18, -35), (12, -23), (12, -14), (8, 2),
     (3, 6), (-7, 4), (-15, 11)),
    ((113, -23), (122, -17), (128, -15), (132, -11), (140, -17), (144, -10),
     (149, -19), (154, -25), (151, -34), (145, -39), (138, -35), (135, -31),
     (125, -32), (115, -35)),
    ((-168, 66), (-154, 71), (-131, 69), (-115, 71), (-92, 74), (-86, 69),
     (-98, 61), (-84, 55), (-80, 62), (-71, 61), (-58, 52), (-67, 46),
     (-76, 40), (-81, 32), (-80, 25), (-86, 30), (-94, 29), (-96, 19),
     (-89, 21), (-85, 13), (-78, 9), (-81, 7), (-92, 15), (-104, 19),
     (-110, 28), (-117, 32), (-124, 41), (-123, 50), (-136, 56), (-143, 60),
     (-151, 58), (-161, 56), (-157, 61), (-165, 63)),
    ((-79, 8), (-73, 12), (-61, 10), (-53, 4), (-47, -1), (-35, -6),
     (-40, -19), (-47, -24), (-54, -33), (-61, -39), (-64, -48), (-67, -55),
     (-73, -51), (-75, -35), (-71, -21), (-77, -12), (-81, -4)),
    ((-72, 78), (-44, 83), (-21, 81), (-16, 73), (-32, 67), (-45, 60), (-52, 68), (-59, 75)),
    ((-7, 50), (1, 51), (-3, 59), (-6, 57), (-4, 53)),
    ((45, -24), (50, -17), (49, -12), (44, -18)),
    ((128, 32), (134, 35), (141, 43), (145, 44), (141, 37), (132, 32)),
    ((120, 19), (124, 17), (127, 9), (122, 12)),
    ((97, 6), (106, -5), (103, -6), (95, 3)),
    ((109, 0), (113, 4), (119, 6), (117, -3), (112, -4)),
    ((105, -6), (116, -7), (115, -9), (107, -8)),
    ((130, -2), (140, -3), (151, -7), (148, -10), (135, -6)),
    ((167, -47), (175, -41), (178, -36), (174, -37), (165, -44)),
)


def _point(lon: float, lat: float, r: float) -> Vector:
    u, v = radians(lon-54), radians(lat)
    return Vector((sin(u)*cos(v), sin(v), -cos(u)*cos(v))) * r


def _ocean(p: Part) -> None:
    for x in range(0, 360, 10):
        dye = _SEAS[(x//10) % len(_SEAS)]
        for y in range(-90, 90, 10):
            p.face([_point(x, y, _RADIUS), _point(x, y+10, _RADIUS),
                    _point(x+10, y+10, _RADIUS), _point(x+10, y, _RADIUS)], dye, "Origami")
    # Laminate the graticule under the relief. The lines disappear at coastlines.
    for x in range(0, 360, 30):
        for y in range(-90, 90, 10):
            p.face([_point(x-.38, y, .777), _point(x-.38, y+10, .777),
                    _point(x+.38, y+10, .777), _point(x+.38, y, .777)], _SILK)
    for y in (-60, -30, 0, 30, 60):
        for x in range(0, 360, 10):
            d = .46 if y == 0 else .29
            p.face([_point(x, y-d, .778), _point(x, y+d, .778),
                    _point(x+10, y+d, .778), _point(x+10, y-d, .778)], CUT if y == 0 else _SILK)


def _land(p: Part, shape: tuple[PLAN, ...], dye: str) -> None:
    """Split the longest angular edge first to keep the relief above the gores."""
    outline = [Vector((x, y, 0)) for x, y in shape]

    def paint(a: Vector, b: Vector, c: Vector) -> None:
        a, b, c = max(((a, b, c), (b, c, a), (c, a, b)), key=lambda t: (t[0]-t[1]).length_squared)
        if (a-b).length > 15:
            m = (a+b)*.5
            paint(a, m, c)
            paint(m, b, c)
            return
        face = [_point(q.x, q.y, _RELIEF) for q in (a, b, c)]
        if (face[1]-face[0]).cross(face[2]-face[0]).dot(face[0]) < 0:
            face.reverse()
        p.face(face, dye, "Gold")

    def edge(a: Vector, b: Vector) -> None:
        if (a-b).length > 15:
            m = (a+b)*.5
            edge(a, m)
            edge(m, b)
            return
        p.face([_point(a.x, a.y, .763), _point(a.x, a.y, _RELIEF),
                _point(b.x, b.y, _RELIEF), _point(b.x, b.y, .763)], _COAST, "Kraft")

    for i, j, k in tessellate_polygon([outline]):
        paint(outline[i], outline[j], outline[k])
    for i, q in enumerate(outline):
        edge(outline[i-1], q)


def armillary(book: Book, stand: Part, ground: float) -> None:
    # Keep the moving mesh's +Z parallel to the spindle in the Unity home pose.
    mid = 1.835
    globe = book.part("Exhibit", (0, ground+mid, -.4), (-67, 90, 0))
    globe.local(rot=(0, -90, -90))
    _ocean(globe)
    for j, shape in enumerate(_ISLANDS):
        _land(globe, shape, ("f5c672", "e6ac5f", "eeb971")[j%3])
    globe.local()
    globe.rod(-Z*.838, Z*.838, .025, GOLD, "Gold", 8)
    q = Y*mid
    tilt = radians(23)
    axis = Vector((sin(tilt), cos(tilt), 0))
    arm = Vector((cos(tilt), -sin(tilt), 0))*.747+Z*.665
    centre = [q+(axis*cos(i*tau/44)+arm*sin(i*tau/44))*.895 for i in range(45)]
    stand.band(centre, [q+(v-q)*.96 for v in centre], axis.cross(arm)*.038, GOLD, "Gold", CORE)
    for side in (-1, 1):
        stand.rod(q+axis*(side*.813), q+axis*(side*.904), .051, GOLD, "Gold", 8)
    stand.rod((0, .967, 0), (0, 1.056, 0), .195, CORE, n=10, top=.096)
