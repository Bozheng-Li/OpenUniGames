"""A stream, three timber walks and the terraced shore above Shenquan Bay."""
from __future__ import annotations

from math import cos, sin, tau
from random import Random

from campus_plan import GROUND, Plan, box_at, merge

# Load FOLDBOOK_DIECUT via campus_plan before importing Shapely in Blender.
import shapely as sh
from campus_border import hem
from campus_ground import crossing, substrate
from campus_grove import dress, grove_tree
from campus_sport import make_sports
from craft import CORE, CREAM, GOLD, NAVY, RED, TEAL, Book, Part, Vector, Y, tint
from garden import blossom
from gdut_gardens import bicycles, palm
from jieyang_landmarks import CHALK, JASPER, MARL, SLATE
from jieyang_paper import LANDINGS, PADDIES, STEPS


def ascent(book: Book, plan: Plan) -> None:
    """The staircase and both rails meet the fold at the landing and the bank."""
    site, fold = plan.sites["BookSteps"], plan.terraces[0]
    x, width = site.x, site.w
    start = fold.z+fold.d/2
    n = STEPS
    rise, tread = fold.height/n, fold.run/n
    p = book.part("Stone_BookSteps")
    for j in range(n):
        z = start-(j+.5)*tread
        y = GROUND+j*rise
        p.slab((x, y+rise/2, z), (width, rise, tread), CHALK if j%3 else MARL, "Kraft", CORE)
        p.slab((x, y+rise-.018, z+tread/2), (width, .037, .035), GOLD, "Gold")
        book.block((x, y, z), width, tread, rise, role="Deck", parent=p)
        for side in (-1, 1):
            u = x+side*width/2
            p.slab((u, y+.517, z), (.096, 1.035, .096), SLATE, "Kraft", CORE)
            book.block((u, y, z), .137, tread, 1.04, role="Rail", parent=p)
    for side in (-1, 1):
        u = x+side*width/2
        for y, c, w in ((.28, SLATE, .089), (.93, TEAL, .12), (1.02, CHALK, .06)):
            p.beam((u, y, start), (u, y+fold.height, start-fold.run), w, c)
    for j in range(7):
        p.slab((x+(j-3)*1.61, GROUND+fold.height+.01, -62.6), (1.58, .019, 4.633),
               MARL if j%2 else CHALK, "Kraft", CORE)


def garden_rows(book: Book, plan: Plan):
    """Keep the view through the gate clear of trees, street lamps and bicycles."""
    reserve = [box_at(0, 55, 16, 91, 0), box_at(-4, -65, 15, 40, 0),
               box_at(-4, -98, 19, 12, 0), box_at(91, -30, 30, 18, 0),
               box_at(-187, 0, 11, 21, 0)]
    reserve += [box_at(plan.sites[k].x, plan.sites[k].z, 6, 3.5, yaw) for k, yaw in LANDINGS.items()]
    first = {}
    places = [("Palm", side*6.89, z) for side in (-1, 1) for z in (57, 62, 68, 73)]
    places += [("Bloom", x, z) for x, z in
               ((-39, -55), (-32, -51.9), (-24, -55), (-18, -50), (9, -44), (16, -46),
                (24, -45), (31, -43), (34, -39), (-79, 18), (-79, 25), (-79, 33),
                (-79, 42), (63, 6), (62, 15), (63, 20))]
    places += [("Lychee", x, z) for x, z in
               ((-93, 82), (-88, 81), (-99, 75), (-98, 84), (-88, 68), (-80, 65), (-74, 72))]
    for i, (kind, x, z) in enumerate(places):
        spot = sh.Point(x, z)
        if not plan.available.contains(spot) or plan.pavement.distance(spot)<.63:
            continue
        name = f"Crown_{kind}{i:02}"
        at = (x, plan.floor(x, z), z)
        if kind in first:
            p = book.link(first[kind], name, at, (0, 107*i, 0))
        else:
            first[kind] = p = book.part(name, at)
            if kind=="Palm":
                palm(p)
            elif kind=="Bloom":
                grove_tree(p, 4)
            else:
                grove_tree(p, 0)
                for j in range(13):
                    a = j*tau/13
                    for k in range(5):
                        u = k*tau/5
                        centre = (1.62*cos(a)+.159*cos(u), 3.17+.124*(j%5), 1.62*sin(a)+.159*sin(u))
                        p.rod(centre, Vector(centre)+Y*.205, .106, RED if k%2 else "fd8f46", "Torn", 7, .076)
        book.block((0, 0, 0), .78 if kind=="Palm" else .51, .51, 3.97, role="Trunk", parent=p)
        reserve.append(spot.buffer(1.28))
    for i, (x, z) in enumerate(((-31, 55), (-60.4, 54.2), (20, 46), (-122, 46.61),
                                (-113.2, -1.9), (65, 53), (125, 10.83), (85, 19.51))):
        stall = box_at(x, z, 3.66, 1.9, 0)
        if not plan.available.covers(stall):
            raise ValueError(f"Bicycle rack {i} obstructs the path")
        name = f"Read_Rack{i}"
        if i==0:
            bikes = p = book.part(name, (x, GROUND, z))
            bicycles(p)
        else:
            p = book.link(bikes, name, (x, GROUND, z))
        book.block((0, 0, 0), 3.47, 1.713, 1.06, role="Bench", parent=p)
        reserve.append(stall)
    return merge(reserve)


def landings(book: Book, plan: Plan) -> None:
    """A sail-shaped lamp and timber inlay mark each of the four launch points."""
    for key, yaw in LANDINGS.items():
        s = plan.sites[key]
        p = book.part("Shore_"+key, (s.x, GROUND, s.z), (0, yaw, 0))
        p.slab((0, .019, 0), (4.2, .038, 2.5), SLATE, "Kraft", CORE)
        for i in range(11):
            x = (i-5)*.38
            p.slab((x, .052, 0), (.368, .032, 2.49), ("cf844a", "e29e5d")[i%2], "Kraft", MARL)
            for z in (-1, 1):
                p.disc((x, .072, z), .031, .006, SLATE, n=7)
        book.block((0, 0, 0), 4.2, 2.5, .068, role="Deck", parent=p)
        for side in (-1, 1):
            x = side*1.84
            h = .55 if side>0 else 1.87
            p.rod((x, .066, -.68), (x, h, -.68), .127, JASPER, n=10)
            p.disc((x, h+.044, -.68), .145, .078, GOLD, "Gold", 10, edge=CHALK)
            for z in (-.82, -.55):
                p.oval((x, .38, z), .1, .1, .025, CREAM, "Lamplight", 10)
            book.block((x, 0, -.68), .289, .289, h+.04, role="Rail", parent=p)
        for a, b, ink in ((.14, .33, CHALK), (.33, .875, RED)):
            p.cut([(-1.84+a, .826), (-1.84+b, .826), (-1.7, 1.784)], -.711, .067, ink, "Kraft", MARL)
        p.cut([(-2, .826), (-2.376, .826), (-2, 1.552)], -.711, .067, GOLD, "Gold", MARL)


def wetland(book: Book, plan: Plan) -> None:
    """Water lilies on the still ponds. Keep launch points and oar strokes open."""
    p = book.part("Marsh")
    rng = Random(445224)
    for name in ("LilyPond", "ReedPond", "WestGatePool", "Cove", "GrovePond", "Lagoon"):
        water = plan.pools[name]
        band = water.buffer(-.316) - water.buffer(-1.2 if name=="Lagoon" else -2.31)
        band = band - plan.guards.buffer(.78) - plan.signs
        x0, z0, x1, z1 = water.bounds
        for _ in range(round(water.area*.48)):
            x, z = rng.uniform(x0, x1), rng.uniform(z0, z1)
            if not sh.contains_xy(band, x, z):
                continue
            p.disc((x, -.019, z), rng.uniform(.13, .28), .017,
                   rng.choice(("409168", "84bb54", "9fbb58")), "Leaf", 8)
            if rng.random()<.26:
                head = Vector((x, .119, z))
                p.rod((x, -.046, z), head, .019, TEAL, n=5)
                blossom(p, head, .158, rng.choice(("ff927a", "ffb3bf", CREAM)), 6, 2, seed=x)
    p = book.part("StreamGrass")
    for j in range(120):
        x = rng.choice((-1, 1))*rng.uniform(1.1, 6.3)
        z = rng.uniform(1, 38)
        if not plan.available.contains(sh.Point(x, z)):
            continue
        for k in range(7):
            a = k*tau/7
            p.blade((x, 0, z), (x+.269*cos(a), rng.uniform(.23, .64), z+.269*sin(a)),
                    (-.069*sin(a), 0, .069*cos(a)), (0, .135, 0),
                    ("688b42", "b4be53", "6f9e4c")[k%3], "Leaf")


def rice(book: Book) -> None:
    """Pleated rice ears on either side of the footpath through the eastern fields."""
    p = book.part("Harvest")
    rng = Random(2021)
    for x, z, w, d in PADDIES:
        p.slab((x, .05, z), (w, .04, d), "a1ae42", "Leaf", CORE)
        for j in range(int(w)):
            u = x-w/2+j+.5
            p.slab((u, .084, z), (.87, .055, d-.083), ("d8b943", "e7cb5a")[j%2], "Torn", MARL)
            for k in range(2*d):
                v = z-d/2+.25+.5*k
                h = rng.uniform(.45, .743)
                p.blade((u, .08, v), (u+.514, h, v+.183), (0, 0, .153), (0, .252, 0),
                        rng.choice(("95b747", "d9ce42", "b2bd33")), "Leaf")
                p.rod((u, .096, v), (u+.21, h, v), .023, "aa9831", n=5)
                p.rod((u+.21, h, v), (u+.474, h-.069, v), .08, GOLD, "Torn", 5, .042)


def sail(p: Part, x: float, z: float, size: float, colour: str) -> None:
    p.local((x, -1.46, z), scale=(size,)*3)
    p.cut([(-4, 1.29), (-2.41, 0), (2.54, 0), (4, 1.29)], -.93, 1.86, NAVY, "Kraft", CHALK)
    p.rod((0, 1, 0), (0, 8.68, 0), .085, MARL)
    for side in (-1, 1):
        y = 8.47 if side==1 else 6.49
        for a, b, dye in ((.123, 1.137, CHALK), (1.137, 3.37, colour)):
            p.panel([(side*a, 1.58, 0), (side*b, 1.58, -.39), (side*.082, y, 0)],
                    (0, 0, .067), dye, "Origami", CORE)
    p.local()


def shoreline(book: Book, plan: Plan, coast: list[tuple[int, int]]) -> None:
    """Windbreaks and a strip of small fields between the page and the beach."""
    rng = Random(4452)
    p = book.part("CoastalPlain")
    strip = sh.Polygon(coast+[(381, 366), (-419, 366)]).buffer(-3)
    strip = (strip & sh.box(-237, -165, 220, -48)) - plan.edge.buffer(5)
    # Use the far shore as a guide for irregular clusters. Keep the view
    # from the southern reading terrace open down the centre.
    beach = sh.LineString(coast)
    for j in range(100):
        start = beach.interpolate(rng.uniform(238, 660))
        x, z = start.x, start.y+rng.uniform(4, 20)
        for _ in range(7):
            x += rng.uniform(-3.8, 4.7)
            z += rng.uniform(-3.3, 3.6)
            if not sh.contains_xy(strip, x, z) or abs(x+4)<15:
                continue
            h = rng.uniform(2.33, 5.81)
            p.rod((x, -1.392, z), (x, h*.35, z), .165, "9c7854", n=5)
            dye = rng.choice(("589781", "8db451", "3a9484", "80aa63", "75ab80"))
            p.rod((x, h*.36-1.2, z), (x, h*.66-1.2, z), .78, dye, "Leaf", 6, h*.363)
            p.rod((x, h*.66-1.2, z), (x, h-1.2, z), h*.363, tint(dye, .076), "Leaf", 6, .478)
    for i in range(-12, 13):
        for j in range(-1, 6):
            x, z = 17*i+j*2, -106+j*11
            tile = box_at(x, z, 16.65, 10.7, 0)
            if not strip.contains(tile) or tile.distance(beach)<17:
                continue
            if abs(x+4)>32 and rng.random()<.135:
                # Small, pale blocks just above the treetops in the distance.
                for dx in (-5.34, 0, 5.34):
                    for dz in (-2.4, 2.4):
                        w, d = rng.uniform(3.1, 4.9), rng.uniform(2.7, 4.2)
                        h = rng.uniform(2.34, 6.13)
                        wall = tint("dfddca", rng.uniform(-.19, .03))
                        p.slab((x+dx, h*.5-1.4, z+dz), (w, h, d), wall, "Card")
                        p.slab((x+dx, h-1.34, z+dz), (w+.138, .18, d+.138), MARL, "Kraft", SLATE)
                        for k in range(int(h/1.72)):
                            p.slab((x+dx, h-2.12-1.72*k, z+dz+d*.5),
                                   (w*.71, .48, .043), "829faa", "Card")
                continue
            base = rng.choice(("cbd074", "b4ca68", "d5bd64", "b5c97c", "92be8b"))
            p.slab((x, -1.353, z), (16.65, .057, 10.7), base, "Card")
            for k in range(5):
                p.slab((x+3.27*(k-2), -1.312, z), (2.47, .032, 10.42), tint(base, .047), "Torn")


def horizon(book: Book, plan: Plan) -> None:
    """Keep the sea, sailboats and cut ridges beyond the playable page."""
    rng = Random(921)
    p = book.part("DistantFold")
    p.slab((0, -2.11, 0), (925, .86, 840), "6abdc6", "Card", CORE)
    coast = [(-426, -173), (-236, -153), (-180, -113), (-83, -121), (-32, -141),
             (0, -146), (49, -138), (86, -112), (190, -111), (368, -169)]
    shoreline(book, plan, coast)
    p.flat(coast+[(381, 366), (-419, 366)], -1.371, .27, "a9c788", "Card", CORE)
    p.band([(x, -1.408, z+1) for x, z in coast], [(x, -1.408, z-8) for x, z in coast],
           (0, -.16, 0), "f7d68c", "Torn", CHALK)
    for j in range(186):
        p.disc((rng.uniform(-241, 237), -1.636, rng.uniform(-336, -156)), rng.uniform(2, 17),
               .018, "b7e9dd", "Washi", 8, depth=.23)
    for x, z, scale, c in ((-27, -178, 1.01, RED), (24, -206, 1.376, GOLD), (139, -151, .92, RED),
                            (-149, -212, 1.217, GOLD), (-72, -237, 1.58, RED)):
        sail(p, x, z, scale, c)
    for layer, dye in enumerate(("62947b", "61959d", "8bb5b6")):
        for j in range(20):
            x, z = (j-10)*28, 159+layer*51+rng.uniform(-9, 11)
            h = 19+layer*9+8*sin(j*2.717)+rng.uniform(-5, 5)
            peak = (x, h, z)
            toe = [(x+52*cos(i*tau/7), -1.56, z+39*sin(i*tau/7)) for i in range(7)]
            for i in range(7):
                p.panel([toe[i-1], toe[i], peak], (0, -.39, 0), tint(dye, rng.uniform(-.094, .12)),
                        "Origami", CORE)


def make() -> None:
    plan = Plan("GdutJieyang")
    book = Book(plan.name+"Gardens")
    substrate(book, plan)
    crossing(book, plan)
    ascent(book, plan)
    make_sports(book, plan, blue=True)
    landings(book, plan)
    wetland(book, plan)
    rice(book)
    hem(book, plan)
    dress(book, plan, garden_rows(book, plan))
    horizon(book, plan)
    book.save()
