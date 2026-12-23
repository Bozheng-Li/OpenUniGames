"""Pocket stationery and the paired rolling forms of the two paper cats."""
from __future__ import annotations

from math import cos, radians, sin, tau

from craft import Book, Part, P, Vector, Z, ZERO, bezier
from north_life import _press
from north_yeye_stock import (
    BLUE, CARAMEL, CREAM, EDGE, GOLD, INK, LAKE, LAPIS, MILK, MINT, NAVY,
    PARCHMENT, RED, ROSE, SUN, Edition, corner, cut, line, mark, pin,
)

THREAD = "b72c35"
SEAL = "d33835"
LEATHER = "874431"
PINE = "126464"
CORAL = "ff8e65"
RADIUS = .428
DEPTH = .635


def _arc(r: float, z: float, n: int, a: float, b: float) -> list[Vector]:
    angles = [radians(a+(b-a)*j/n) for j in range(n+1)]
    return [Vector((r*cos(t), r*sin(t), z)) for t in angles]


def _band(p: Part, r: float, inner: float, z: float, thick: float, ink: str, *,
          a: float = 0, b: float = 360, n: int = 48, edge: str | None = None) -> None:
    p.band(_arc(r, z, n, a, b), _arc(inner, z, n, a, b), (0, 0, thick),
           ink, edge=edge or ink)


def _paper(p: Part, ink: Edition) -> None:
    # A single spiral returning five times from the central pressboard tube.
    n = 180
    pitch = .06
    near, far = [], []
    for j in range(n+1):
        t = j/n
        a = -.62+t*tau*5
        ray = Vector((cos(a), sin(a), 0))
        radius = .091+t*pitch*5
        near.append(ray*radius-Z*.291)
        far.append(ray*(radius+.028)-Z*.291)
    p.band(near, far, (0, 0, .582), CREAM, edge=ink.low, back=CREAM)
    inner = [q*.36+r*.64 for q, r in zip(near, far, strict=True)]
    for z in (-.0016, .5813):
        p.band([q+Z*z for q in near], [q+Z*z for q in inner], (0, 0, .0026),
               ink.light, edge=ink.low)
    # The backplate sits between the turns. The bore remains hollow.
    _band(p, .416, .087, -.282, .564, ink.fur, edge=ink.low)
    _band(p, .422, .414, -.304, .608, ink.light, edge=ink.fur, n=64)
    for z in (-.308, .27):
        _band(p, RADIUS, .384, z, .038, CREAM, edge=ink.low, n=64)
        _band(p, .419, .411, z-.0019, .0418, ink.fur, edge=ink.fur, n=64)
    for k in range(6):
        a = 60*k
        _band(p, .426, .419, -.263, .526, ink.low, a=a-3.5, b=a+3.5, n=3)
        _band(p, .427, .421, -.261, .522, ink.light, a=a-2, b=a-1, n=2)
        for z in (-.268, .241):
            _band(p, .426, .418, z, .027, ink.light, a=a+6, b=a+53, n=8)
        for z in (-.311, .306):
            _band(p, .404, .389, z, .005, ink.fur, a=a+4, b=a+19, n=3)
    # The tips of the paw, scarf and tail emerge *between* paper turns.
    for radius, a, b in ((.187, 18, 84), (.119, 155, 221), (.132, 258, 309)):
        _band(p, radius, radius-.013, -.3168, .0039, CREAM, a=a, b=b, n=13,
              edge=ink.low)
        for angle in (a, b-4):
            _band(p, radius, radius-.013, -.3149, .032, ink.light, a=angle, b=angle+4, n=2)
    # Register the blue ribbon and the two cream stripes where the seam overlaps.
    _band(p, .4278, .42, -.207, .414, BLUE, a=-41, b=-28, n=5)
    for z in (-.153, -.126):
        _band(p, .4279, .422, z, .012, CREAM, a=-40.9, b=-28.1, n=5)


def _tube(p: Part, ink: Edition) -> None:
    # The paper core can turn freely inside the shell's 0.087 radius bore.
    p.local(scale=(.837, .837, 1))
    _band(p, .099, .049, -DEPTH*.494, DEPTH*.988, CARAMEL, edge=LEATHER, n=32)
    for z in (-DEPTH*.5, DEPTH*.5-.013):
        _band(p, .095, .051, z+.0013, .0104, CREAM, edge=EDGE, n=32)
        _band(p, .079, .064, z, .013, ink.light, n=32)
    for j in range(4):
        a = 90*j+17
        for z in (-DEPTH*.5, DEPTH*.5-.012):
            _band(p, .102, .086, z, .012, ink.low, a=a, b=a+31, n=5)
    for j in range(6):
        _band(p, .053, .047, -.278+j*.092, .026, EDGE, n=24)
    p.local()


def _roll_paw(p: Part, ink: Edition) -> None:
    p.rod((0, 0, .004), (0, 0, .034), .018, ink.low, n=9)
    cut(p, [(-.063, -.018), (-.065, .077), (-.043, .108), (.005, .122),
            (.045, .113), (.067, .083), (.064, -.022)],
        -.003, .011, MILK, edge=PARCHMENT)
    cut(p, [(-.063, -.021), (-.062, .014), (.062, .016), (.064, -.022)],
        -.006, .019, ink.fur, edge=ink.low)
    mark(p, 0, .048, -.006, .026, .019, ink.blush, n=10, depth=.004)
    for j in (-1, 0, 1):
        mark(p, .031*j, .09-abs(j)*.009, -.0063, .0117, .014, ink.inner, n=8, depth=.004)
    line(p, [(-.043, -.004), (.049, -.005)], -.0072, .007, CREAM)


def _roll_tail(p: Part, ink: Edition) -> None:
    p.rod((0, 0, .004), (0, 0, .032), .018, ink.low, n=9)
    outline = [(.046, .031), (.017, -.04), (-.078, -.069), (-.133, -.03),
               (-.178, .072), (-.137, .135), (-.094, .109), (-.081, .035)]
    cut(p, outline, -.003, .014, ink.fur, edge=EDGE)
    cut(p, [(-.037, .017), (-.071, .025), (-.084, -.062), (-.048, -.06)],
        -.005, .003, ink.low, edge=ink.low)
    cut(p, [(-.102, -.043), (-.139, -.01), (-.113, .035), (-.077, .015)],
        -.0052, .003, ink.low, edge=ink.low)
    cut(p, [(-.178, .072), (-.137, .135), (-.094, .109), (-.091, .067), (-.161, .039)],
        -.006, .004, MILK, edge=PARCHMENT)
    line(p, [(-.16, .058), (-.096, .083)], -.007, .008, ink.light)


def _roll_scarf(p: Part, ink: Edition) -> None:
    p.rod((0, 0, .004), (0, 0, .032), .018, NAVY, n=9)
    cut(p, [(-.046, .032), (-.024, -.043), (.185, -.079), (.158, -.031),
            (.209, -.003), (.092, .024)], -.003, .012, BLUE, edge=NAVY)
    cut(p, [(-.041, .031), (.028, .042), (.041, -.028), (-.012, -.048)],
        -.006, .006, LAPIS, edge=NAVY)
    corner(p, .002, .003, -.0082, .016, MINT if ink.green else GOLD)
    for t in (.095, .118):
        line(p, [(t, .013), (t-.014, -.054)], -.005, .011, MILK)
    line(p, [(.034, -.041), (.16, -.064)], -.0046, .007, "6397ad")


def roll(book: Book, ink: Edition, at: P) -> None:
    name = ink.name+"Roll"
    root = book.part(name, at)
    _paper(book.part(name+"_Shell", parent=root), ink)
    _tube(book.part(name+"_Core", parent=root), ink)
    _roll_paw(book.part(name+"_Paw", (.134, .154, -.307), (0, 0, -27), root), ink)
    _roll_tail(book.part(name+"_Tail", (-.139, -.014, -.306), (0, 0, 12), root), ink)
    _roll_scarf(book.part(name+"_Scarf", (.048, -.146, -.307), (0, 0, -7), root), ink)


def _cord(p: Part, path: list[Vector], width: float, ink: str) -> None:
    for j, (a, b) in enumerate(zip(path, path[1:])):
        tangent = (b-a).normalized()
        p.rod(a-tangent*.0014, b+tangent*.0014, width, ink, "Card", 6)
        if j%3 == 0:
            q = a.lerp(b, .45)
            p.rod(q-tangent*.0025, q+tangent*.0025, width+.0008, CORAL, "Card", 6)


def bone(p: Part) -> None:
    # Asymmetric scoring edge, rounded burnishing end and a stitched leather grip.
    outline = [(-.034, -.079), (-.021, -.105), (.007, -.109), (.031, -.096),
               (.04, -.067), (.033, .036), (.038, .125), (.032, .185),
               (.021, .247), (.008, .287), (-.001, .301), (-.012, .292),
               (-.027, .22), (-.029, .138), (-.026, .039)]
    cut(p, outline, -.011, .022, PARCHMENT, edge=CARAMEL)
    lip = [(x*.883, (y-.084)*.976+.084) for x, y in outline]
    cut(p, lip, -.0148, .0296, MILK, edge=CREAM)
    cut(p, [(.025, .095), (.03, .161), (.026, .203), (.004, .262), (.017, .178)],
        -.0158, .0024, CREAM, edge=PARCHMENT)
    cut(p, [(-.029, -.041), (-.029, .035), (.033, .036), (.039, -.04)],
        -.016, .032, LEATHER, edge=SEAL)
    for j in range(5):
        line(p, [(-.028, -.031+.014*j), (.032, -.025+.014*j)], -.0174, .006,
             CARAMEL if j != 2 else GOLD)
    for j in range(6):
        line(p, [(-.023, .066+.017*j), (-.014+(j%2)*.007, .066+.017*j)],
             -.0157, .0031, CARAMEL)
    pin(p, .004, -.078, -.016, .016)
    mark(p, .004, -.078, -.0197, .006, .006, INK, n=8)
    knot = bezier((.004, -.078, -.022), (-.04, -.142, -.028),
                  (.029, -.158, .001), (.004, -.083, .021), 10)
    _cord(p, knot, .0045, SEAL)
    line(p, [(.003, .069), (.001, .198), (-.005, .272)], .016, .005, PARCHMENT)


def pencil(p: Part) -> None:
    # A slightly worn, hexagonal, school-red pencil with a natural wood bevel.
    p.rod((0, -.087, 0), (0, .151, 0), .021, SEAL, n=6)
    p.rod((0, .151, 0), (0, .207, 0), .021, PARCHMENT, n=6, top=.005)
    p.rod((0, .204, 0), (0, .224, 0), .0054, INK, n=6, top=.0007)
    for j in range(3):
        p.local(rot=(0, j*120, 0))
        line(p, [(.004, -.069), (.004, .148)], -.0185, .005, CREAM)
        cut(p, [(-.009, .147), (.002, .161), (.009, .148)], -.0189, .002, SEAL, edge=SEAL)
    p.local()
    p.rod((0, -.112, 0), (0, -.077, 0), .0216, GOLD, n=10)
    p.rod((0, -.138, 0), (0, -.112, 0), .0197, ROSE, n=10)
    p.rod((0, -.143, 0), (0, -.138, 0), .0168, CORAL, n=10, top=.0196)
    for t in (-.108, -.1, -.085):
        p.rod((0, t-.002, 0), (0, t+.002, 0), .0225, CARAMEL, n=10)
    for y in (.041, .116):
        p.rod((0, y, 0), (0, y+.006, 0), .0212, GOLD, n=6)
    corner(p, -.006, .081, -.0197, .007, GOLD)

def _sheet(p: Part, side: int) -> None:
    # Rotate the cover about the paper spine. Both text leaves sit below this axis.
    cover = [(0, -.111), (.167, -.111), (.184, -.095), (.184, .105),
             (.172, .121), (0, .121)]
    cut(p, cover, -.031, .009, PINE, edge=BLUE, side=side)
    cut(p, [(x*.946, y*.95) for x, y in cover], -.0228, .0141, MILK,
        edge=PARCHMENT, side=side)
    for y in (-.091, .104):
        line(p, [(.014, y), (.162, y)], -.0322, .005, GOLD, side=side)
    for j in range(7):
        y = .062-.017*j
        line(p, [(.023, y), (.14-j%3*.018, y)], -.0076, .0038,
             SEAL if j == 0 else BLUE, side=side, depth=.0013)
    if side > 0:
        # The tiny cut on the front reproduces the paper letter, not a logo.
        cut(p, [(.039, -.028), (.143, -.028), (.143, .045), (.039, .045)],
            -.0336, .0039, CREAM, edge=EDGE)
        cut(p, [(.039, .045), (.091, .006), (.143, .045)], -.035, .0035,
            PARCHMENT, edge=EDGE)
        mark(p, .091, .007, -.037, .014, .014, RED, n=10)
    else:
        for k in range(3):
            line(p, [(-.138, .037-k*.018), (-.059, .037-k*.018)], -.0323, .005, CREAM)
        cut(p, [(-.074, -.068), (-.074, -.14), (-.061, -.126), (-.047, -.141),
                (-.047, -.068)], -.01, .0042, SEAL, edge=THREAD)


def pocket(book: Book, at: P) -> None:
    root = book.part("PocketBook", at)
    left = book.part("PocketBook_Jacket", ZERO, (0, 8, 0), root)
    right = book.part("PocketBook_Cover", ZERO, (0, -8, 0), root)
    _sheet(left, -1)
    _sheet(right, 1)
    p = book.part("PocketBook_Page", ZERO, (0, -8, 0), root)
    cut(p, [(.012, -.099), (.144, -.099), (.166, -.078), (.166, .106), (.012, .106)],
        -.0016, .0032, MILK, edge=EDGE)
    cut(p, [(.143, -.099), (.143, -.078), (.166, -.078)],
        -.0023, .0047, PARCHMENT, edge=EDGE)
    for side in (-1, 1):
        for j in range(8):
            y = .072-j*.0178
            line(p, [(.023, y), (.144-(j%3)*.021, y)], side*.00242, .0036,
                 SEAL if not j else PINE, depth=.0015)
    spine = book.part("PocketBook_Spine", parent=root)
    spine.rod((0, -.112, 0), (0, .12, 0), .017, PINE, n=10)
    for y in (-.087, .084):
        spine.rod((0, y-.004, 0), (0, y+.004, 0), .0184, GOLD, n=10)


def thread(book: Book, at: P) -> None:
    root = book.part("Thread", at)
    p = book.part("Thread_String", parent=root)
    # An open red loop wraps around the paw with its knot beneath the thumb.
    points = bezier((0, 0, -.009), (-.096, -.032, -.015), (-.067, -.055, .058),
                    (-.028, -.051, .062), 11)
    points += bezier((-.028, -.051, .062), (.048, -.039, .066), (.06, -.022, .003),
                     (0, 0, 0), 10)[1:]
    _cord(p, points, .0072, THREAD)
    _cord(p, bezier((0, 0, 0), (.112, -.096, 0), (.181, -.098, .018),
                    (.283, .012, 0), 16), .0075, SEAL)
    mark(p, 0, 0, -.014, .021, .021, SEAL, depth=.031, edge=THREAD)
    line(p, [(-.016, .006), (.012, -.012)], -.015, .007, PARCHMENT)
    tip = book.part("Thread_End", (.283, .012, 0), parent=root)
    _band(tip, .021, .012, -.007, .015, GOLD, edge=CARAMEL, n=12)
    _cord(tip, bezier((.013, .008, 0), (.029, .021, 0), (.045, .023, .004),
                      (.069, .027, .002), 6), .0066, THREAD)
    cut(tip, [(.043, .024), (.054, .011), (.092, .022), (.083, .028), (.094, .039),
              (.058, .035)], -.005, .013, RED, edge=CORAL)
    line(tip, [(.05, .017), (.052, .032)], -.006, .006, GOLD)


def make() -> None:
    book = Book("CatTools")
    roll(book, SUN, (-.51, .48, 0))
    roll(book, LAKE, (.51, .48, 0))
    grip = book.part("BoneFolder", (-.854, -.357, 0))
    bone(book.part("BoneFolder_Blade", parent=grip))
    lead = book.part("Pencil", (-.521, -.357, 0))
    pencil(book.part("Pencil_Lead", parent=lead))
    pocket(book, (-.074, -.303, 0))
    thread(book, (.45, -.303, 0))
    _press(book)
