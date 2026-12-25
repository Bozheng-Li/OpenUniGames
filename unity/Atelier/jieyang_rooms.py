"""Miniatures for the reading circle, engineering labs and coastal campus life."""
from __future__ import annotations

from math import cos, degrees, sin, tau

from campus_detail import canopy_tag
from campus_life import lesson, score_sheet
from campus_plan import Plot
from campus_rooms import Room
from craft import CORE, CREAM, GOLD, KRAFT, NAVY, RED, TEAL, Book, Part
from fixtures import open_book, table_lamp
from jieyang_landmarks import CHALK, JASPER, MARL, SLATE
from north_stock import DESK


def label(r: Room, text: str, span: float, dye: str = NAVY) -> None:
    r.turn(0, 0)
    canopy_tag(r.book, r.p, text, (0, 2.611, r.z-.39), span, .551, dye)


def reading_circle(r: Room) -> None:
    """Open the ring at all four compass points so the aisles connect."""
    p = r.p
    for rad, width, colour in ((7.81, .082, JASPER), (3.34, .15, GOLD), (2.21, .23, JASPER)):
        p.ring((0, .031, 0), rad, width, .011, colour, "Book", 64)
    for i in range(16):
        if i%4==0:
            continue
        a = i*tau/16
        x, z = sin(a), cos(a)
        r.turn(5.71*x, 5.71*z, degrees(a))
        r.solid(0, 0, 1.96, .94, DESK, "Table")
        p.flat([(-.94, -.47), (.94, -.47), (1.106, .47), (-1.106, .47)], DESK, .102,
               CHALK, "Kraft", CORE)
        for side in (-1, 1):
            p.slab((.76*side, .347, 0), (.074, .687, .701), SLATE)
        p.local((5.71*x, DESK, 5.71*z), (0, degrees(a)-11, 0))
        open_book(p, .593, (RED, NAVY, TEAL)[i%3])
        if i%2:
            p.local((5.89*x+.61*z, DESK, 5.89*z-.61*x))
            table_lamp(p, JASPER)
        r.chair(6.771*x, 6.771*z, degrees(a))
        r.chair(4.68*x, 4.68*z, degrees(a)+180)

    for side in (-1, 1):
        for j in range(5):
            r.shelf(side*(r.x-.45), (j-2)*3.73, 3.34, 90*side, 5)
        for k in range(3):
            r.shelf(side*(3.31+k*3.39), r.z-.421, 3.11, rows=4)
        for j in (-1, 0, 1):
            x, z = side*9.57, j*5.47
            r.table(x, z, 2.75, "lamp")
            r.chair(x, z-1, 180)
            r.chair(x, z+1)

    # A stack of books opens into a paper mobile below the circular skylight.
    r.turn(0, 0)
    p.disc((0, .202, 0), 1.81, .18, SLATE, "Kraft", 32, edge=CORE)
    p.disc((0, .418, 0), 1.49, .214, CHALK, "Kraft", 32, edge=MARL)
    for i, colour in enumerate((TEAL, RED, NAVY)):
        p.local((0, .419+i*.196, 0), (0, 14-19*i, 0))
        p.slab((0, .096, 0), (1.966, .192, 1.24), colour, "Book")
        p.slab((0, .096, -.064), (1.903, .121, 1.14), CHALK, "Kraft")
    p.local((0, 1.016, 0))
    open_book(p, 1.82, RED)
    r.solid(0, 0, 3.11, 3.11, 1.28, "Table")
    r.turn(0, 0)
    for rad, y in ((2.48, 3.405), (1.92, 3.257), (1.36, 3.114)):
        p.ring((0, y, 0), rad, .152, .087, GOLD, "Lamplight", 48)
    for i in range(13):
        a = i*tau/13
        h = 1.53+.097*i
        p.local((.958*cos(a), h, .958*sin(a)), (0, 90-degrees(a), 0))
        p.rod((0, .06, 0), (0, 3.527-h, 0), .007, KRAFT, n=5)
        for side in (-1, 1):
            p.panel([(0, 0, -.158), (side*.254, .136, -.037), (side*.269, .106, .177),
                     (0, 0, .144)], (0, -.016, 0), (CREAM, GOLD, TEAL)[i%3], "Origami")
    label(r, "JieyangReading", 3.55, JASPER)


def machine(p: Part, lift: float) -> None:
    """A two-link paper arm with a pin at each end and two jaws."""
    p.disc((0, .134, 0), .456, .132, NAVY, "Kraft", 16, edge=CORE)
    p.rod((0, .135, 0), (0, .462, 0), .34, GOLD, "Kraft", 10, .218)
    pivots = [(0, .456, 0), (-.492, 1.288+lift, 0), (.56, 1.069+lift, 0)]
    for a, b in zip(pivots, pivots[1:]):
        p.beam(a, b, .239, "e38629", "Kraft", depth=.256)
        p.beam((a[0], a[1], -.138), (b[0], b[1], -.138), .049, CHALK, depth=.021)
    for x, y, z in pivots:
        p.rod((x, y, z-.167), (x, y, z+.167), .171, SLATE, "Kraft", 12)
        p.oval((x, y, -.181), .084, .084, .037, CHALK, n=8)
    a = pivots[-1][1]
    for side in (-1, 1):
        x = .56+side*.176
        p.stroke([(.56, a, 0), (x, a-.166, 0), (x, a-.374, 0),
                  (x-side*.063, a-.398, 0)], .067, NAVY)
    p.rod((.56, a-.519, 0), (.56, a-.28, 0), .092, TEAL, "Card", 9, .142)


def rover(p: Part) -> None:
    p.slab((0, .284, 0), (1.34, .219, .721), TEAL, "Kraft", CORE)
    for sign in (-1, 1):
        for end in (-1, 1):
            x, z = .452*sign, .43*end
            p.rod((x, .226, z-.066), (x, .226, z+.066), .215, NAVY, n=16)
            p.rod((x, .226, z), (x, .226, z+end*.074), .119, GOLD, n=10)
        p.slab((.17, .709, .243*sign), (.061, .658, .063), SLATE)
        p.slab((.168, 1.062, .234*sign), (.652, .069, .392), CHALK, "Origami", RED)
    p.slab((-.217, .48, 0), (.62, .16, .451), GOLD, "Card", CORE)
    p.rod((-.498, .554, 0), (-.682, .953, 0), .021, NAVY)
    p.disc((-.682, .977, 0), .059, .046, RED, n=8)


def workshop(r: Room) -> None:
    p, kind = r.p, r.site.room
    for side in (-1, 1):
        x = side*r.x*.463
        for j in (-1, 1):
            z = j*r.z*.416
            r.turn(x, z)
            p.slab((0, .408, 0), (3.2, .804, 1.62), JASPER, "Kraft", MARL)
            p.slab((0, .851, 0), (3.34, .094, 1.74), CHALK, "Kraft", CORE)
            r.solid(0, 0, 3.34, 1.74, 1.016, "Table")
            p.local((x, .907, z), (0, 14*j, 0))
            if kind=="robotics":
                machine(p, .273 if j>0 else 0)
            elif kind=="maker":
                rover(p)
            else:
                # Material samples in cut, rolled and pleated form.
                for k, dye in enumerate((RED, GOLD, JASPER, SLATE)):
                    u = (k-1.5)*.611
                    p.rod((u, 0, 0), (u, .52+.172*k, 0), .199, dye, "Corrugated", 8+4*k)
                    p.disc((u, .53+.172*k, 0), .141, .015, MARL, n=8)
            r.table(side*(r.x-1.81), z, 1.78, "screen")
            r.chair(side*(r.x-1.81), z-.921, 180)
        r.shelf(side*(r.x*.53), r.z-.331, 3.98, rows=4)
    label(r, "Lab"+r.site.id, 4.25)


def tea_board(p: Part) -> None:
    p.slab((0, .046, 0), (1.213, .092, .764), KRAFT, "Kraft", CORE)
    for j in range(9):
        p.slab((0, .094, (j-4)*.073), (1.12, .011, .024), "8a4436")
    p.rod((-.223, .092, 0), (-.223, .301, 0), .141, "b35238", "Kraft", 12, .192)
    p.rod((-.223, .301, 0), (-.223, .374, 0), .192, "943c2d", "Kraft", 12, .111)
    p.disc((-.223, .401, 0), .136, .035, "c5613a", n=12)
    p.disc((-.223, .444, 0), .041, .046, GOLD, n=8)
    p.rod((-.117, .205, 0), (.064, .378, 0), .081, "b35238", n=8, top=.029)
    p.stroke([(-.36, .175, 0), (-.504, .238, 0), (-.491, .333, 0), (-.356, .318, 0)], .051, "934734")
    for x, z in ((.193, -.141), (.419, -.037), (.221, .123)):
        p.rod((x, .101, z), (x, .206, z), .056, CHALK, n=12, top=.103)
        p.disc((x, .209, z), .081, .009, "ce6822", n=12)


def tea_room(r: Room) -> None:
    for side in (-1, 1):
        for i in range(3):
            x = side*(3.12+4.413*i)
            r.turn(x, 0)
            p = r.p
            p.disc((0, DESK, 0), 1.011, .113, "c47a44", "Kraft", 20, edge=CORE)
            p.rod((0, 0, 0), (0, DESK-.111, 0), .413, SLATE, n=8, top=.254)
            r.solid(0, 0, 1.893, 1.893, DESK, "Table")
            p.local((x, DESK, 0))
            tea_board(p)
            r.chair(x, -1.357, 180)
            r.chair(x, 1.357)
            r.shelf(x, r.z-.33, 2.713, rows=3)
    label(r, "GongfuTea", 3.663, "96452b")


def auditorium(r: Room) -> None:
    p, z, a = r.p, r.z, r.x-.91
    stage = r.site.room=="stage"
    p.slab((0, .103, z-1.72), (2*a, .183, 3.193), "c37d44", "Kraft", CORE)
    r.solid(0, z-1.72, 2*a, 3.193, .195, "Deck")
    p.slab((0, 1.744, z-.259), (2*a, 3.09, .197), NAVY, "Book", CORE)
    r.solid(0, z-.259, 2*a, .197, 3.29)
    # Layered waves on the apron recall the sea beyond the south ridge.
    for k, col in enumerate(("427da0", "4ab1ac", "99d7b6")):
        for j in range(8):
            x = a*(j/4-1)
            p.cut([(x, .197), (x+a/4, .197), (x+a/4, 1.049-.229*k),
                   (x+a/8, 1.248-.229*k), (x, 1.049-.229*k)], z-.403-.031*k, .026, col)
    p.oval((0, 1.679, z-.43), .583, .583, .074, GOLD, "Gold", 32)
    for sign in (-1, 1):
        for i in range(7):
            u = (a-.173-i*.27)*sign
            p.cut([(u-.159, .205), (u+.159, .205), (u+.176, 3.25), (u-.176, 3.25)],
                  z-.582-i%2*.071, .123, RED if i%2 else "a33830", "Origami")
        r.solid(sign*(a-.996), z-.51, 1.951, .393, 3.26)
        # Leave a walking aisle between rows. Pack seats close enough to keep
        # a walking avatar from squeezing between two adjacent chair backs.
        for j in range(5 if stage else 4):
            for i in range(8 if stage else 4):
                r.chair(sign*(1.444+j*1.031), z-4.93-i*1.712, 180)
        r.turn(0, 0)
    label(r, "Stage"+r.site.id, 4.84, "b94330")


def training(r: Room) -> None:
    for x in (-8.06, -3.06, 3.06, 8.06):
        r.turn(x, 0)
        p = r.p
        p.slab((0, .793, 0), (1.844, .087, 3.342), "256299", "Kraft", MARL)
        r.solid(0, 0, 1.844, 3.342, 1.056, "Table")
        p.slab((0, .946, 0), (1.878, .209, .032), "b7e4da", "Tracing")
        for k in (-1, 1):
            p.slab((0, .84, k*1.622), (1.812, .009, .043), CREAM)
            for dx in (-.79, .79):
                p.slab((dx, .38, k*1.46), (.114, .758, .119), NAVY)
            p.disc((k*.58, .872, k*1.216), .153, .031, RED if k<0 else NAVY, n=14)
            p.beam((k*.58, .86, k*1.352), (k*.58, .86, k*1.543), .056, KRAFT)
    label(r, "JyPing", 3.8)


def furnish(book: Book, s: Plot, root: Part) -> None:
    r = Room(book, s, root)
    r.mat()
    if s.room=="stacks":
        reading_circle(r)
    elif s.room in ("robotics", "materials", "maker"):
        workshop(r)
    elif s.room=="tea":
        tea_room(r)
    elif s.room in ("stage", "lecture"):
        auditorium(r)
    elif s.room=="ping":
        training(r)
    elif s.room=="basket":
        r.gym()
        score_sheet(r)
    elif s.room in ("studio", "class", "circuit"):
        r.classroom()
        lesson(r)
    elif s.room=="canteen":
        r.canteen()
    elif s.room in ("office", "home", "conference"):
        r.lounge()
        label(r, "Foyer"+s.id, 3.72, JASPER)
    else:
        raise ValueError(f"Unknown Jieyang interior {s.room}")
