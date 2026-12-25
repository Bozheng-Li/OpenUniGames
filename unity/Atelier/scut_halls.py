"""GZIC's three-arch south gate, folded library and lakeside clock court."""
from __future__ import annotations

from math import cos, sin, tau

from campus_detail import canopy_tag, elevation
from campus_facades import Stock, plaque, roof, shell
from campus_plan import OPEN, Plan, Plot
from campus_rooms import Room
from joinery import wall
from craft import Book, Part, CREAM, CORE, CUT, GOLD, KRAFT, NAVY, RED, TEAL, tint

BRICK, CLAY, SHADOW = "b85035", "dc774b", "73322c"
TILE, MOSS, BLUE = "225956", "358677", "2c5567"
LIGHT, FOAM = "ffe19a", "ffeed3"


def entry(book: Book, s: Plot) -> None:
    """A brick three-arch south hall and a freestanding campus-name stone."""
    main = s.id == "SouthGate"
    p = book.part(s.id, (s.x, 0, s.z), (0, s.angle, 0))
    if main:
        hall = book.part("SouthArchHall", (0, 0, 0), parent=p)
        face = -1.82
        depth = 3.58
        eave, ridge = 5.65, 7.45
        openings = ((-8.0, 2.25, 2.1), (0.0, 2.75, 2.1), (8.0, 2.25, 2.1))

        # Four solid stretches form the piers between the three unobstructed
        # archways. The centre passage stays aligned with the campus path.
        piers = ((-13.0, -10.25), (-5.75, -2.75), (2.75, 5.75), (10.25, 13.0))
        for left, right in piers:
            width = right-left
            centre = (left+right)*.5
            wall(hall, centre, eave*.5, face+.22, width, eave, .56,
                 "a84d3a", "Kraft", "79382f", "884032")
            book.block((centre, 0, face+.22), width, .56, eave, parent=hall)
            for row in range(1, 7):
                y = row*.72
                hall.slab((centre, y, face-.085), (width-.12, .045, .07),
                          "cc7858" if row%2 else "d28a67", "Kraft", "8c4434")

        # The clear arch heads are built as faceted brick voussoirs. Their
        # two fine bands read at a distance while the openings remain open.
        for centre, radius, spring in openings:
            for ring, color, stroke in ((.06, "db9a73", .13), (.25, "824235", .09)):
                points = []
                r = radius+ring
                for j in range(33):
                    angle = 3.141592653589793*(1-j/32)
                    points.append((centre+r*cos(angle), spring+r*sin(angle), face-.105))
                hall.stroke(points, stroke, color, "Kraft", .09)
            for side in (-1, 1):
                x = centre+side*radius
                hall.slab((x, spring*.5, face-.105), (.105, spring, .095),
                          "d1906b", "Kraft", "824235")

        # Brick spandrel, shallow raised trim and the triangular gable.
        wall(hall, 0, 5.4, face+.18, 26, .8, .56,
             "a84d3a", "Kraft", "79382f", "884032")
        book.block((0, 5.4, face+.18), 26, .56, .8, parent=hall)
        hall.slab((0, 5.82, face-.12), (26.15, .15, .72), "d2946c", "Kraft", "824235")
        hall.panel([(-13, eave, face), (13, eave, face), (0, ridge, face)],
                   (0, 0, .56), "a84d3a", "Kraft", "79382f", "884032")
        hall.panel([(-13, eave, face+depth), (13, eave, face+depth), (0, ridge, face+depth)],
                   (0, 0, -.14), "a84d3a", "Kraft", "79382f", "884032")
        for side in (-1, 1):
            hall.panel([(0, ridge, face-.23), (side*13.55, eave-.16, face-.23),
                        (side*13.55, eave-.16, face+depth), (0, ridge, face+depth)],
                       (0, .12, 0), "4e6253", "Kraft", "34463c", "405347")
            hall.beam((0, ridge+.04, face-.27), (side*13.62, eave-.12, face-.27),
                      .12, "d6c4a1", "Kraft", .11)
        hall.slab((0, ridge+.025, face+depth*.5), (.2, .16, depth+.54),
                  "3d5147", "Kraft", "d4c09b")
        book.block((0, (eave+ridge)*.5, face+.25), 26, depth, ridge-eave, parent=hall)

        # The low pale stone sits on the centre of the approach, like the
        # bilingual campus-name marker in the reference photograph.
        x, z = 0.0, -4.65
        width = 17.6
        p.slab((x,.12,z),(width+.50,.24,.94),"b8ab92","Kraft","81755f")
        p.slab((x,.67,z),(width,.90,.76),"e7e1d4","Kraft","bcb29f")
        p.slab((x,1.13,z),(width+.22,.12,.84),"f1ede4","Kraft","c7bdab")
        plaque(book,s,p,(x,.85,z-.392),width-.42,"e7e1d4",.34)
        canopy_tag(book,p,"GzicSouth",(x,.43,z-.394),width-.42,.28,"e7e1d4")
        return

    # Secondary entrances keep their marker beside the route, never across it.
    h = 2.75
    x = -s.w*.34
    width = s.w*.30
    p.slab((x, h*.5, 0), (width, h, .62), "8b4c3d", "Kraft", "67382f")
    p.slab((x, h+.11, 0), (width+.18, .22, .83), "c4a778", "Kraft", "806943")
    plaque(book, s, p, (x, 1.56, -.35), min(width*.82, 3.2), "554b3e", .54)
    book.block((x, 0, 0), width+.18, .83, h+.22, parent=p)


def clock(book: Book, s: Plot) -> None:
    """A slit of light on each side and a hollow four-lancet crown."""
    p = book.part(s.id, (s.x, 0, s.z))
    h = 17.8
    p.slab((0, h/2, 0), (2.6, h, 2.6), BRICK, "Kraft", "983f2e")
    for k in range(4):
        p.local((0, 0, 0), (0, 90*k, 0))
        p.slab((0, .42, -1.38), (2.88, .82, .16), CLAY, "Card", CORE)
        for y in (3, 6.3, 9.6, 12.9):
            p.slab((0, y, -1.32), (.23, 1.21, .097), SHADOW)
            p.slab((0, y, -1.38), (.104, 1.132, .04), LIGHT, "Lamplight")
        p.oval((0, 15.43, -1.45), 1.031, 1.031, .18, GOLD, "Gold", 32)
        p.oval((0, 15.43, -1.482), .931, .931, .048, TILE, "Card", 32)
        for j in range(12):
            dx, dy = sin(j*tau/12), cos(j*tau/12)
            p.beam((dx*.713, 15.43+dy*.713, -1.522),
                   (dx*.871, 15.43+dy*.871, -1.522), .066, CREAM, "Lamplight")
        p.stroke([(-.421, 15.73, -1.56), (0, 15.43, -1.56), (.57, 15.79, -1.56)], .083, GOLD)
        p.slab((0, h-.18, -1.35), (2.85, .283, .236), CLAY, edge=CORE)
        p.slab((-1.09, h+1.85, -1.09), (.41, 3.8, .41), BRICK, "Kraft", CLAY)
        p.slab((0, h+1.88, -1.12), (.183, 3.81, .237), GOLD, "Lamplight")
        p.panel([(-1.63, h+3.63, -1.63), (0, h+5.55, 0), (1.63, h+3.63, -1.63)],
                (0, -.132, 0), MOSS if k%2 else TILE, "Origami", GOLD)
        p.beam((-1.61, h+3.696, -1.61), (0, h+5.57, 0), .088, FOAM)
    p.local()
    p.rod((0, h+.08, 0), (0, h+3.69, 0), .65, LIGHT, "Lamplight", 8, .21)
    p.rod((0, h+5.44, 0), (0, h+6.34, 0), .09, GOLD, "Gold", 6, .02)
    book.block((0, 0, 0), 2.95, 2.95, h+6.34, parent=p)
    plaque(book, s, p, (0, 1.53, -1.37), 2.23, NAVY)


def fins(p: Part, s: Plot, top: float, ink: Stock) -> None:
    """Grouped vertical sun screens, broken at the glass stair bays."""
    for side in (-1, 1):
        p.local((0, 0, side*s.d/2), (0, 180 if side>0 else 0, 0))
        count = max(6, round(s.w/1.12))
        start = 3.731 if s.room else 3.16
        for j in range(count+1):
            x = (s.w-.3)*(j/count-.5)
            if j in (count//3, count//3+1):
                continue
            width = .322 if j in (0, count, count//3-1, count//3+2) else .132
            p.slab((x, (top+start)/2, -.205), (width, top-start, .414), ink.paper, "Kraft", CORE)
        for y in (start, top-.084):
            p.slab((0, y, -.27), (s.w, .173, .51), ink.paper, edge=ink.shade)
    p.local()


def library(book: Book, s: Plot, p: Part, top: float) -> None:
    """E3's real form is a wide book shaped volume with a glass valley.

    The previous asset used a four sided green roof.  E3 is built as two
    outward leaning brick wings over a planted plinth.  The centre is a tall
    glazed atrium with a projecting horizontal reading box.
    """
    half_w, half_d = s.w*.5, s.d*.5
    base = 3.35
    upper = top-.18
    front = -half_d-.54
    brick, brick_light = "a94c3a", "c86a4d"
    cream, dark, glass = "f0e2c7", "253d4b", "426a78"

    # The planted archive plinth rises from the lake side and hides the generic
    # lower shell while keeping the original walkable footprint.
    for side in (-1, 1):
        inner, outer = side*4.45, side*(half_w-.55)
        p.panel([(inner, base, front+.06), (outer, base, front+.06),
                 (side*(half_w+.72), base+.08, front-.08),
                 (side*5.25, upper-.08, front-.08)],
                (0, 0, .38), brick, "Kraft", "74372f")
        p.panel([(side*5.25, base+.06, front-.04),
                 (side*(half_w+.72), base+.06, front-.04),
                 (side*(half_w+.72), base+.28, front+.95),
                 (side*5.25, base+.28, front+.95)],
                (0, 0, .16), "6c944b", "Leaf", "4c713c")
        # Window ribbons sit between the brick ribs.
        for row in range(4):
            y = base+.43+row*2.23
            p.slab((side*9.75, y, front-.13), (9.55, .78, .075), glass, "Window", dark)
            p.slab((side*9.75, y+.47, front-.17), (9.55, .07, .09), brick_light)
        # The diagonal red fins are the feature that reads from across the lake.
        for j in range(19):
            t = j/18
            xb = side*(5.02 + 8.95*t)
            xt = side*(5.58 + 10.02*t)
            p.beam((xb, base+.28, front-.28), (xt, upper-.18, front-.28),
                   .19, brick_light, "Kraft", .28)

    # The north and south ends turn the fins around the corners and make the
    # building read as a single folded object from the approach paths.
    for facing in (-1, 1):
        z = facing*half_d
        p.slab((0, upper+.04, z*.12), (s.w+1.25, .16, s.d+.32), "c9c4b8", "Kraft", brick)
        for side in (-1, 1):
            x = side*(half_w+.42)
            p.beam((x, base+.25, z), (side*(half_w+1.05), upper-.18, z), .2,
                   brick_light, "Kraft", .25)

    # Close the two visible ends with the same outward lean.  This covers the
    # old rectangular shell on the approach corner and makes the roof silhouette
    # match the aerial photographs.
    for side in (-1, 1):
        xb = side*(half_w+.05)
        xt = side*(half_w+1.28)
        p.panel([(xb, base, -half_d-.08), (xb, base, half_d+.08),
                 (xt, upper, half_d-.28), (xt, upper, -half_d-.28)],
                (side*.32, 0, 0), brick, "Kraft", "74372f")
        for row in range(4):
            y0 = base+.5+row*2.17
            y1 = y0+1.16
            x0 = side*(half_w+.05+1.28*(y0-base)/(upper-base))
            x1 = side*(half_w+.05+1.28*(y1-base)/(upper-base))
            p.panel([(x0, y0, -half_d+.72), (x0, y0, half_d-1.04),
                     (x1, y1, half_d-1.04), (x1, y1, -half_d+.72)],
                    (side*.08, 0, 0), glass, "Window", dark)
        for j in range(10):
            z = -half_d+.95+j*(s.d-2.0)/9
            p.beam((side*(half_w+.12), base+.28, z),
                   (side*(half_w+1.2), upper-.18, z), .13, brick_light, "Kraft", .20)

    # A deep glass atrium remains visible between the two book stacks.
    wall(p, 0, (base+upper)/2, front-.30, 9.1, upper-base-.35, .08, glass, "Window", dark)
    for j in range(13):
        x = (j/12-.5)*8.92
        p.slab((x, (base+upper)/2, front-.38), (.055, upper-base-.4, .08), dark)
    for y in (5.1, 7.4, 9.7, 12.0):
        p.slab((0, y, front-.39), (8.95, .06, .09), dark)

    # The projecting horizontal box and the recessed entrance are visible in
    # the official south elevation.
    wall(p, 0, 6.78, front-1.00, 13.2, 1.72, 1.1, cream, "Kraft", "d1c29d")
    wall(p, 0, 6.78, front-1.58, 11.55, .92, .06, "8db8c0", "Cellophane", dark)
    for x in (-5.25, -2.63, 0, 2.63, 5.25):
        p.slab((x, 6.78, front-1.63), (.045, .88, .07), dark)
    wall(p, 0, 4.18, front-.74, 10.7, 1.55, .08, dark, "Window", dark)
    p.slab((0, 5.08, front-1.24), (12.2, .22, 2.05), cream, "Kraft", "b8a980")
    # Two sloped paper banks lead up to the entrance, matching the grass berm.
    for side in (-1, 1):
        p.panel([(side*5.35, 3.38, front-.06), (side*1.78, 3.38, front-.06),
                 (side*4.72, 5.0, front-1.02), (side*6.32, 5.0, front-1.02)],
                (0, 0, .38), "92ad58", "Leaf", "6e8845")
    for x in (-5.65, 5.65):
        p.slab((x, 4.05, front-.55), (.16, 1.45, .12), cream)

    # A flat roof and two shallow service courts complete the aerial silhouette.
    p.slab((0, upper+.18, 0), (s.w+1.1, .28, s.d+.45), "c9c4b8", "Kraft", brick)
    p.slab((0, upper+.34, 0), (9.8, .09, s.d-2.2), "b6d5d5", "Window", dark)
    book.block((0, base, 0), s.w+1.1, s.d+.45, upper-base+.35, parent=p)


def core(book: Book, s: Plot, p: Part, top: float) -> None:
    """Layered brick and deep windows for the Zhihe service centre."""
    w, d = s.w, s.d
    front = -d/2-.66
    brick, glass, frame = "9f4939", "31586b", "243b49"
    base = 3.45
    wall(p, 0, (base+top)/2, front+.14, w+1.02, top-base, .35, brick, "Kraft", SHADOW)
    for n in range(3):
        y = base+n*2.82
        shift = (-.74, .64, -.48)[n]
        span = w+1.55
        height = 1.65
        wall(p, shift, y+.86, front-.10, span, height, .16, glass, "Window", frame)
        p.slab((shift, y+.06, front-.22), (span+.28, .22, .22), brick, "Kraft", SHADOW)
        p.slab((shift, y+1.72, front-.22), (span+.28, .22, .22), brick, "Kraft", SHADOW)
        for j in range(19):
            x = shift+(j/18-.5)*span
            p.slab((x, y+.86, front-.30), (.065, 1.65, .12), frame)
        # Narrow balcony rails make the three layers visibly offset.
        p.slab((shift, y+.02, front-1.02), (span, .08, 1.08), brick, "Kraft", SHADOW)
        p.slab((shift, y+.98, front-1.55), (span, .06, .08), frame)
        for j in range(25):
            p.slab((shift+(j/24-.5)*span, y+.49, front-1.55), (.035, .92, .05), frame)
    # A taller glass stair bay breaks the horizontal ribbons at one end.
    wall(p, -3.62, 8.0, front-.41, 3.55, 8.2, .09, "6d9ba1", "Cellophane", frame)
    for j in range(6):
        p.slab((-5.34+j*.69, 8.0, front-.48), (.06, 8.1, .11), frame)
    for y in (4.2, 6.0, 7.8, 9.6, 11.4):
        p.slab((-3.62, y, front-.50), (3.45, .06, .12), frame)
    p.slab((0, top+.15, 0), (w+1.05, .25, d+.8), "3d684e", "Kraft", brick)
    book.block((0, base, front+.05), w+1.05, d+.8, top-base+.25, parent=p)


def laboratories(s: Plot, p: Part, top: float) -> None:
    """The two D3 stair windows read as round openings from across the lake."""
    z = -s.d/2
    y = top-3.49
    for side in (-1, 1):
        x = side*(s.w/2-3.34)
        wall(p,x,top*.5+1.87,z-.535,6.39,top-3.74,.49,BRICK,"Kraft",SHADOW)
        p.oval((x,y,z-.572), 2.74, 2.74, .078, CLAY, "Kraft", 40, CORE)
        p.oval((x,y,z-.612), 2.533, 2.533, .062, "222e40", "Card", 40)
        for a, b, c, d in [(-1.69,1.57,2.13,.05), (2.13,.05,-1.67,-1.62)]:
            p.beam((x+side*a,y+b,z-.648), (x+side*c,y+d,z-.648), .378, FOAM, "Kraft", .082)
        p.slab((x, top+.12, z+3), (6.76, .254, 7.28), TILE, edge=FOAM)
        p.panel([(x-3.57,top+.19,z-.75),(x+3.57,top+.19,z-.75),
                 (x+2.1,top+1.31,z+.8),(x-2.1,top+1.31,z+.8)],
                (0,-.11,0), MOSS, "Origami", GOLD)
        p.slab((x, top+1.23, z+3.6), (4.27, .162, 5.65), MOSS, edge=CORE)
        p.slab((x, top+.751, z+3.66), (4.07, .989, 5.46), TILE, edge=BLUE)
    for j in range(-3, 4):
        x = j*1.18
        h = top+2.14-abs(x)*.54
        p.slab((x, (h+3.79)*.5, z-.34), (.219, h-3.79, .698), CLAY, "Kraft", SHADOW)
    p.stroke([(-3.72,top+.16,z-.51),(0,top+2.18,z-.51),(3.72,top+.16,z-.51)],.23,BRICK)
def seminar(room: Room) -> None:
    """Separate modules for the screens, then print two topic-specific boards."""
    room.classroom()
    p, x, z = room.p, room.x, room.z
    room.turn(0, 0)
    for side in (-1, 1):
        u = side*max(1.96,x*.53)
        for j in range(3):
            start = (u-1.16, 1.28+.263*j, z-.178)
            if room.site.id in ("C1", "D3", "F3Study"):
                p.stroke([(u+.181*(k-6), 1.49+(j-1)*.322+sin(k*.68+j+side)*.213, z-.161)
                          for k in range(13)], .025, (FOAM, GOLD, "82e8ce")[j])
            else:
                p.beam(start,(u+.36+j*.23,start[1],start[2]),.034,FOAM)
                p.oval((u+.868,start[1],z-.199),.057,.057,.014,GOLD,n=8)
        room.solid(u,z-.099,2.88,.193,1.41,y=.76)
    canopy_tag(room.book,p,"Gzic"+room.site.id,(0,2.661,z-.172),3.01,.49,TILE)


def reading(room: Room) -> None:
    room.library()
    room.shelf(0,room.z-.36,min(6.2,room.x),rows=5)
    room.turn(0,0)
    canopy_tag(room.book,room.p,"Gzic"+room.site.id,(0,2.888,room.z-.97),4.18,.52,NAVY)
    if room.site.id != "Stacks":
        return
    for side in (-1,1):
        for j in range(3):
            room.shelf(side*10.6, (j-1)*4.8, 3.538, 90*side, 4)
        # Carrels surround the open aisle beneath the skylight.
        for j in range(3):
            z = (j-1)*4.141
            room.table(3.1*side,z,2.39,"lamp")
            room.chair(3.1*side,z-.974,180)
            room.chair(3.1*side,z+.974)


def interior(book: Book, s: Plot, root: Part) -> None:
    room = Room(book,s,root)
    room.mat()
    if s.room=="stacks":
        reading(room)
    elif s.room in ("class","studio"):
        seminar(room)
    elif s.room=="canteen":
        room.canteen()
    elif s.room=="lounge":
        room.lounge()
        canopy_tag(book,room.p,"Gzic"+s.id,(0,2.59,room.z-.57),3.27,.53,BRICK)
    elif s.room=="basket":
        room.gym()
        canopy_tag(book,room.p,"GzicArena",(0,3.24,room.z-.32),3.68,.78,NAVY)
    elif s.room=="forum":
        p, z = room.p, room.z
        p.slab((0,.143,z-1.49),(s.w-3.2,.239,2.62),CLAY,"Kraft",CORE)
        p.slab((0,1.894,z-.46),(8.07,2.237,.19),NAVY,"Book",GOLD)
        p.slab((0,1.903,z-.585),(7.78,2,.084),FOAM)
        for j in range(12):
            p.slab(((j-5.5)*.481,1.343+.043*j,z-.65),(.376,.31+.086*j,.082),TEAL)
        room.solid(0,z-1.49,s.w-3.2,2.62,2.17)
        for side in (-1,1):
            for row in range(4):
                for col in range(5):
                    room.chair(side*(1.67+1.396*col),1.88-1.69*row,180)
        canopy_tag(book,p,"GzicForum",(0,.59,z-.76),4.69,.48,TILE)
    elif s.room=="cafe":
        room.shelf(0,room.z-.36,4.8,rows=3)
        for side in (-1,1):
            room.table(2.5*side,0,2.238,"dining")
            room.chair(2.5*side,-.97,180)
            room.chair(2.5*side,.97)
        canopy_tag(book,room.p,"GzicCafe",(0,2.482,room.z-.88),3.1,.581,CLAY)
    else:
        raise ValueError(s.id)


def make() -> None:
    plan = Plan("ScutGzic")
    book = Book(plan.name+"Halls")
    for site in plan.sites.values():
        if site.form=="gate":
            entry(book,site)
        if site.form in OPEN:
            continue
        if site.form=="tower":
            clock(book,site)
            continue
        for s in site.blocks:
            root = book.part(s.id,(s.x,0,s.z),(0,s.angle,0))
            upper = book.part("Upper_"+s.id,parent=root)
            # GZIC uses a restrained brick, cream, glass and dark green palette.
            # Keep the paper materials bright enough for the game while removing
            # the blue apartment look of the first pass.
            paper = {"highrise":"a75545","house":"b45a45","shop":"c46b4e","gym":"a64b3d",
                     "library":"a94c3a","health":"b56a47","lab":"a95142","core":"9f4939"}.get(s.form,BRICK)
            ink = Stock(paper, "f0e2c7", "2b4852", "3d6b50", tint(paper,-.31))
            top = shell(book,s,root,upper,ink,False)
            if s.id=="Stacks":
                library(book,s,upper,top)
            elif s.id=="Core":
                core(book,s,upper,top)
            else:
                roof(upper,s,ink,top,False)
                if s.id=="D3":
                    laboratories(s,upper,top)
                    book.block((0,top,0),s.w,s.d,2.31,parent=upper)
                elif s.form in ("engineering","research","lab","teaching","highrise"):
                    fins(upper,s,top,ink)
                else:
                    elevation(book,s,root,upper,ink,False,top)
            if s.room:
                interior(book,s,root)
    book.save()
