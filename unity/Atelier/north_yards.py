"""Two independent commons with south entries and a clear east-west crossing."""
from __future__ import annotations

from math import cos, pi, sin, tau

from craft import (
    Book, P, Vector, Y, Z, CORE, CUT, GOLD, KRAFT, MINT, PALE, RED, ROSE, SUN, TEAL, bezier,
    tint,
)
from fixtures import bench, bicycle, open_book
from garden import CANOPY, LEMON, blossom, tree, tuft
from joinery import wall
from lettering import mail_plane
from north_stock import BRICK, MOSS, OAK, PATH, SLATE, WARM, WINE, Site, deck, nameplate, ribbon

_LAWN = .067
_SUN = "f2ce91"
_CLOVE = "87433f"
_POST = "33776a"
_MULBERRY = "783642"


def _walks(book: Book, site: Site, dye: str) -> None:
    p = book.part("PressedCourtyard")
    outline = [(-15.963, -9.728), (-15.749, -9.941), (15.751, -9.941), (15.962, -9.736),
               (15.962, 9.748), (15.739, 9.932), (-15.744, 9.932), (-15.963, 9.725)]
    deck(book, p, outline, _LAWN, "e7d6b0", [(-15.939, -9.922, 15.93, 9.921)])
    for x in (-14.266, -9.461, -4.566, 4.616, 9.481, 14.221):
        p.slab((x, _LAWN+.004, 0), (.014, .008, 19.694), "d6b98c")
    for z in (-7.818, -5.743, -2.071, 2.014, 4.813, 7.662):
        p.slab((0, _LAWN+.004, z), (31.763, .008, .021), "d1b78b")
    radius = PATH*.557
    p.slab((0, _LAWN+.009, -.006), (31.824, .01, radius*2), PALE)
    p.slab((0, _LAWN+.016, -3.529), (radius*2, .01, 12.806), CUT)
    for i in range(40):
        x = (i-19.5)*.788
        p.slab((x, _LAWN+.017, 0), (.021, .007, 2.531), CORE)
    for j in range(17):
        z = -9.612+j*.746
        p.slab((0, _LAWN+.023, z), (2.443, .007, .027), WARM)
    for side in (-1, 1):
        p.slab((0, _LAWN+.017, side*1.307), (31.873, .008, .063), dye)
        p.slab((side*1.312, _LAWN+.024, -3.578), (.061, .008, 12.642), dye)
        for i in range(16):
            x = 1.463+i*.923
            p.slab((x*side, _LAWN+.023, .211), (.241, .011, .046), WARM)
    p.disc((0, _LAWN+.033, 0), 1.484, .011, WARM, "Card", 24)
    p.ring((0, _LAWN+.04, 0), 1.461, .052, .013, dye, "Card", 24)
    p.ring((0, _LAWN+.041, 0), 1.235, .037, .011, CUT, "Card", 24)
    for j in range(8):
        a = j*tau/8
        p.flat([(0, 0), (.426*cos(a+.31), .426*sin(a+.31)), (cos(a), sin(a)),
                (.426*cos(a-.31), .426*sin(a-.31))], _LAWN+.041, .009, dye if j%2 else OAK)
    p.disc((0, _LAWN+.046, 0), .179, .012, GOLD, "Gold", n=9)
    p.slab((0, _LAWN+.032, 1.793), (.07, .017, 1.747), CUT)
    p.local((0, _LAWN+.03, 1.896), (90, 0, 0))
    mail_plane(p, (0, 0, -.022), .433, dye)


def _name_wall(book: Book, site: Site, ink: str, wall_color: str) -> None:
    x, _, z = site.sign
    p = book.part("EntryGardenTablet", (x, _LAWN, z+.37))
    p.slab((0, .166, 0), (5.227, .331, .862), WARM, "Card", OAK)
    p.slab((0, 1.123, 0), (5.103, 1.789, .502), wall_color, "Card", wall_color)
    for i in range(4):
        p.slab((0, .35+.453*i, -.003), (5.123, .017, .509), "a66b5b")
    for i in range(4):
        p.slab(((i-1.5)*1.028, 1.153, -.003), (.016, 1.716, .513), "a66b5b")
    p.slab((0, 2.051, 0), (5.252, .163, .643), CUT, "Card", CORE)
    p.slab((0, 2.141, 0), (5.301, .039, .704), ink)
    for j in range(10):
        u = -2.317+j*.518
        tuft(p, (u, .26, -.385), .378, LEMON, j+4, 4)
        if not j%2:
            blossom(p, (u, .486, -.454), .171, (ROSE, SUN)[j%4 == 0],
                    forward=Vector((0, .474, -.78)), seed=j)
    for s in (-1, 1):
        p.slab((s*2.391, 1.079, 0), (.139, 1.964, .591), ink)
        p.disc((s*2.401, 2.289, 0), .147, .146, WARM, n=8)
        p.rod((s*2.401, 2.287, 0), (s*2.401, 2.386, 0), .149, GOLD, "Gold", n=8, top=.064)
    book.block((x, _LAWN, z+.37), 5.184, .816, 2.184)
    nameplate(book, site, ink, h=.65)


def _porter(book: Book, at: P, dye: str) -> None:
    p = book.part("ParcelWindow", at)
    w, d = 1.146, .753
    p.slab((0, .039, 0), (w*2+.127, .079, d*2+.126), WARM, "Kraft", CORE)
    for x in (-w, w):
        a = (x, d if x < 0 else -d)
        b = (x, -d if x < 0 else d)
        ribbon(p, a, b, .071, 2.413, 2, 3, low=.741, upper=.369, clear=True, face=CUT, rim=dye)
    ribbon(p, (w, d), (-w, d), .071, 2.413, 3, 1, low=.903, upper=.307,
           clear=True, face=PALE, rim=dye)
    wall(p, 0, .469, -d-.011, 2*w, .832, .315, dye, "Corrugated", CORE)
    p.slab((0, .909, -d+.071), (2.312, .077, .643), CUT, "Card", WARM)
    p.slab((0, 2.469, 0), (2.583, .148, 1.812), CUT, "Card", CORE)
    p.slab((0, 2.573, 0), (2.754, .127, 1.973), dye, "Corrugated", tint(dye, .18))
    for i in range(9):
        u = -.52*w*1.76+i*.263
        p.cut([(u-.114, 2.439), (u+.114, 2.439), (u+.114, 2.179), (u, 2.108),
               (u-.114, 2.179)], -d-.156, .051, dye if i%2 else CORE, "Kraft", WARM)
    for i in range(3):
        x = -.766+i*.34
        h = .287+i*.049
        p.slab((x, .947+h*.5, -.583), (.306, h, .293), KRAFT, "Corrugated", OAK)
        p.slab((x, .948+h*.5, -.583), (.061, h+.013, .305), PALE, "Washi")
    p.local((.485, .953, -.694), (0, -12, 0))
    open_book(p, .577)
    book.block(at, 2.427, 1.66, 2.535)


def _tree_pair(book: Book, locations: list[PLAN], palette: tuple[str, ...], seed: int) -> None:
    p = book.part("TreeSeats")
    source = book.part("FirstShade", (locations[0][0], _LAWN, locations[0][1]),
                       scale=(.831, .941, .831))
    tree(source, seed, palette, full=False)
    for i, (x, z) in enumerate(locations):
        pos = (x, _LAWN, z)
        if i:
            book.link(source, f"PaperTree{i}", pos, (0, 84*i, 0), scale=(.85, 1.031, .85))
        p.disc((x, _LAWN+.262, z), .901, .279, MOSS, "Kraft", 12, edge=OAK)
        p.ring((x, _LAWN+.343, z), 1.041, .346, .127, CUT, "Card", 12, edge=WARM)
        p.ring((x, _LAWN+.353, z), .944, .041, .021, BRICK, "Card", 12)
        for j in range(4):
            a = tau*j/4
            tuft(p, (x+.472*cos(a), _LAWN+.259, z+.472*sin(a)), .411, palette, i*2+j, 5)
        book.block((x, _LAWN, z), 1.769, 1.769, .352, role="Planter")
        book.block((x, _LAWN, z), .445, .443, 2.493, role="Trunk")


def _cycle_stand(book: Book, label: str, at: P, yaw: float, color: str) -> None:
    p = book.part(label+"Bicycle", at, (0, yaw, 0))
    bicycle(p, color)
    p.local()
    p.slab((-.557, .051, 0), (.646, .107, .403), SLATE)
    for side in (-1, 1):
        p.stroke([(-.839, .051, side*.131), (-.757, .459, side*.131),
                  (-.411, .458, side*.131), (-.227, .057, side*.131)], .04, TEAL)
    book.block(Vector(at)-Z*.023, 1.866, .486, 1.154, yaw, "Rail")


def _rest(book: Book, label: str, pos: PLAN, yaw: float, color: str) -> None:
    p = book.part(label+"Bench", (pos[0], _LAWN, pos[1]), (0, yaw, 0))
    bench(p, color)
    book.block((pos[0], _LAWN, pos[1]), 2.067, .569, .587, yaw, "Bench")
    off = Vector((pos[0], _LAWN+.561, pos[1]))+Vector((sin(yaw*pi/180), 0, cos(yaw*pi/180)))*.291
    book.block(off, 2.067, .131, .652, yaw, "Rail")


def _welcome_rope(book: Book) -> None:
    p = book.part("PaperBunting")
    for side in (-1, 1):
        x, z = side*5.391, -5.669
        for dx in (-2.299, 2.299):
            p.rod((x+dx, _LAWN, z), (x+dx, 2.978, z), .061, OAK, n=7)
            p.rod((x+dx, _LAWN, z), (x+dx, .302, z), .177, WINE, n=8, top=.116)
            p.disc((x+dx, 3.017, z), .109, .125, GOLD, "Gold", n=7)
            book.block((x+dx, _LAWN, z), .197, .195, 2.941, role="Trunk")
        rope = bezier((x-2.299, 2.899, z), (x-1.617, 2.36, z-.102),
                      (x+1.147, 2.343, z-.142), (x+2.299, 2.899, z), 11)
        p.stroke(rope, .019, OAK)
        for i, (a, b) in enumerate(zip(rope, rope[1:])):
            tip = a.lerp(b, .527)-Y*.303-Z*.093
            centre = a.lerp(b, .5)
            c = (WINE, TEAL, SUN, BRICK, ROSE)[i%5]
            p.panel([a.lerp(b, .102), centre, tip], (0, 0, .019), c, "Origami", CUT)
            p.panel([centre, a.lerp(b, .831), tip], (0, 0, .019), tint(c, .184), "Origami", WARM)


def _dryer(book: Book, x: float, z: float) -> None:
    p = book.part("DryingCourt", (x, _LAWN, z))
    for side in (-1, 1):
        u = side*1.384
        p.slab((u, .063, 0), (.193, .126, .817), BRICK)
        p.rod((u, 0, 0), (u, 2.102, 0), .047, _POST, n=7)
        p.beam((u, 2.041, -.341), (u, 2.041, .341), .057, OAK)
    for v in (-.259, .258):
        p.beam((-1.403, 2.039, v), (1.391, 2.039, v), .047, _POST)
    for j in range(4):
        x0 = (j-1.5)*.608
        p.stroke([(x0, 2.06, -.254), (x0, 1.933, -.254), (x0-.211, 1.835, -.254),
                  (x0+.21, 1.835, -.254), (x0, 1.933, -.254)], .018, _CLOVE)
        dye = (TEAL, WARM, MINT, ROSE)[j]
        p.cut([(x0-.134, 1.94), (x0-.294, 1.783), (x0-.219, 1.562), (x0-.174, 1.603),
               (x0-.181, 1.174), (x0+.169, 1.103), (x0+.186, 1.66), (x0+.244, 1.594),
               (x0+.292, 1.786), (x0+.123, 1.948), (x0, 1.863)], -.287, .063,
              dye, "Origami", CUT, tint(dye, .19))
        p.oval((x0, 1.629, -.307), .065, .067, .031, CUT, n=8)
    p.cut([(-.761, 2.065), (.838, 2.065), (.714, .652), (-.816, .71)],
          .234, .137, "72a3bf", "Corrugated", PALE, MINT)
    book.block((x, _LAWN, z), 2.841, .634, 2.088)


def jinsha_court(book: Book, site: Site) -> None:
    _walks(book, site, _CLOVE)
    _name_wall(book, site, WINE, _SUN)
    _porter(book, (4.228, _LAWN, -8.747), _CLOVE)
    _tree_pair(book, [(-7.431, -2.738), (7.514, -2.917), (-7.524, 5.364),
                      (7.498, 5.261)], LEMON, 35)
    _welcome_rope(book)
    _rest(book, "West", (-4.131, -2.509), 0, BRICK)
    _rest(book, "East", (4.219, -2.537), 0, OAK)
    _cycle_stand(book, "Shore", (-12.501, site.floor, -7.632), 0, TEAL)
    _cycle_stand(book, "Tide", (12.501, site.floor, 7.644), 0, RED)


def qianjiang_court(book: Book, site: Site) -> None:
    _walks(book, site, _POST)
    _name_wall(book, site, _MULBERRY, _CLOVE)
    _porter(book, (-3.142, _LAWN, -8.803), _POST)
    _tree_pair(book, [(-3.237, -4.764), (3.253, -6.19), (-12.61, 5.614),
                      (12.624, 5.492)], CANOPY, 67)
    _dryer(book, 3.19, -3.104)
    _rest(book, "TerraceWest", (-12.767, 3.074), 0, OAK)
    _rest(book, "TerraceEast", (12.691, 3.117), 0, BRICK)
    _cycle_stand(book, "Post", (-7.351, site.floor, 5.143), 90, RED)
    _cycle_stand(book, "River", (7.296, site.floor, 5.36), 90, TEAL)
    _cycle_stand(book, "Commuter", (8.238, site.floor, 5.517), 90, BRICK)
