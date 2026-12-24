"""Ivory teaching courts, coloured dormitory spines and the sports colonnade."""
from __future__ import annotations

from dataclasses import replace

from campus_plan import GROUND, OPEN, Plan, Plot
from campus_facades import Stock, shell
from craft import CORE, GOLD, NAVY, Book, Part, tint
from jieyang_landmarks import CHALK, JASPER, MARL, SLATE, library, north_gate, ribbon, tower, west_gate
from jieyang_rooms import furnish
from north_stock import STOREY

CLAY = "c35940"
SHADES = ("4f99ba", "63aaa1", "df7955", "d7a741", "86a959")


def volume(p: Part, x: float, z: float, w: float, d: float, y: float, floors: int,
           accent: str, balconies: bool = False) -> None:
    """An open court is assembled from separate volumes with inside and outside windows."""
    h = STOREY*floors
    p.slab((x, y+h/2, z), (w, h, d), CHALK, "Kraft", CHALK, MARL)
    for side in (-1, 1):
        for along in (True, False):
            width = w if along else d
            if along:
                p.local((x, y, z-side*d/2), (0, 0 if side==1 else 180, 0))
            else:
                p.local((x-side*w/2, y, z), (0, 90*side, 0))
            if width < 5.7:
                for j in range(floors):
                    p.slab((0, j*STOREY+1.39, -.023), (.422, 1.54, .055), SLATE, "Window")
                p.slab((width*.34, h/2, -.053), (.697, h, .129), accent)
                continue
            count = max(3, round((width-.9)/1.86))
            step = (width-.9)/count
            for j in range(floors):
                base = j*STOREY
                for i in range(count):
                    u = (i+.5-count/2)*step
                    dye = ("315a75", "357a91", "487d8e", "5196a3", "31576a")[(i+j*3+side)%5]
                    p.slab((u, base+1.271, -.039), (step-.128, 1.91, .08), dye, "Window")
                    p.slab((u, base+1.795, -.097), (step-.13, .064, .043), MARL)
                    if (i+j)%4==0:
                        p.cut([(u-step*.409, base+1.685), (u-step*.16, base+1.685),
                               (u-step*.409, base+.671)], -.093, .016, tint(dye, .31), "Window")
                    if balconies and along:
                        p.slab((u, base+.152, -.365), (step-.074, .134, .733), CHALK, "Kraft", MARL)
                        p.slab((u, base+.574, -.707), (step-.071, .74, .064), SLATE, "Corrugated")
                        p.slab((u, base+.946, -.707), (step-.047, .073, .076), CHALK)
                        if (i+j+side)%4==0:
                            p.slab((u, base+.739, -.763), (.692, .501, .046), SHADES[j%5], "Washi")
                p.slab((0, base+.126, -.152), (width-.056, .253, .31), CHALK, "Kraft", MARL)
            for i in range(count+1):
                u = (i-count/2)*step
                depth = .752 if balconies and along else .319
                p.slab((u, h/2, -depth/2), (.139, h, depth), CHALK, "Kraft", MARL)
            if width>12 and not balconies:
                p.slab((width*.272, h/2, -.343), (.192, h, .087), accent, "Kraft")
    p.local()
    p.slab((x, y+h+.065, z), (w+.174, .13, d+.195), CHALK, "Kraft", CORE)
    p.slab((x, y+h+.148, z), (w-.49, .037, d-.49), "dbd5c5", "Card", MARL)


def quadrangle(p: Part, s: Plot, base: float, accent: str) -> None:
    # Leave an open light well above the walkable ground floor. Leading edges
    # and the inner gallery alternate in colour where the four wings meet.
    w, d, n = s.w, s.d, s.floors-1
    depth = d*.278
    for side in (-1, 1):
        volume(p, 0, side*(d-depth)*.5, w, depth, base, n, accent)
        volume(p, side*w*.367, 0, w*.266, d-2*depth-.124, base, n, accent)
    p.slab((0, base+.034, 0), (w*.436, .064, d*.39), JASPER, "Window")
    for i in range(-4, 5):
        p.slab((i*w*.046, base+.084, 0), (.047, .046, d*.39), CHALK)
    y = base+n*STOREY+.174
    for j in range(3):
        x, z = w*.203+j*1.067, -d*.37
        p.slab((x, y+.244, z), (.82, .481, 1.231), SLATE, "Kraft", MARL)
        for k in range(6):
            p.slab((x, y+.503, z+.174*(k-2.5)), (.788, .055, .083), "90b7ba")


def residence(p: Part, s: Plot, base: float, accent: str) -> None:
    w, d, n = s.w, s.d, s.floors-1
    if s.form=="faculty":
        volume(p, 0, 0, w, d, base, n, accent, True)
        return
    for sign in (-1, 1):
        volume(p, 0, sign*d*.338, w, d*.324, base, n, accent, True)
    # The coloured lift tower closes just one end of the dormitory U.
    h = n*STOREY
    p.slab((-w/2+1.74, base+h/2, 0), (3.48, h, d*.352), CHALK, "Kraft", MARL)
    p.slab((-w/2+.198, base+h*.5+.44, 0), (1.39, h+.88, 2.91), accent, "Book", CORE)
    for j in range(n):
        p.slab((-w/2-.51, base+j*STOREY+1.2, 0), (.077, 1.623, .811), SLATE, "Window")


def colonnade(book: Book, root: Part, p: Part, s: Plot, y: float) -> None:
    w, d = s.w, s.d
    top = max(y, 6.07)
    if top>y:
        p.slab((0, (y+top)/2, 0), (w, top-y, d), SLATE, "Window")
    for sign in (-1, 1):
        for j in range(8):
            z = d*(j/7-.5)
            x = (w*.5+.79)*sign
            root.slab((x, top/2, z), (.227, top, .342), CHALK, "Kraft", MARL)
            book.block((x, 0, z), .227, .342, top, parent=root)
    p.slab((0, top+.09, 0), (w+2.36, .18, d+.619), CHALK, "Kraft", MARL)
    dye = SLATE if s.form=="train" else CLAY
    p.slab((0, top+1.55, 0), (w-.13, 2.74, d-.1), dye, "Kraft", dye)
    p.slab((0, top+2.957, 0), (w+.057, .079, d+.058), CHALK, "Kraft", MARL)
    for i in range(int(w/.663)):
        x = .663*(i-(int(w/.663)-1)/2)
        for j in range(3):
            p.slab((x, top+.996+j*.566, -d/2+.038), (.223, .223, .031), NAVY, "Window")
    for x in (-w*.265, 0, w*.265):
        p.slab((x, top+3.091, 0), (w*.156, .181, d*.67), "75b0be", "Window", SLATE)
        for j in range(9):
            p.slab((x, top+3.192, d*(j-4)*.082), (w*.158, .021, .049), CHALK)


def building(book: Book, s: Plot, root: Part, upper: Part) -> None:
    if s.form=="library":
        library(book, s, root, upper)
        return
    accent = SHADES[sum(map(ord, s.id))%len(SHADES)]
    ground = "586570" if s.form in ("lab", "house", "admin") else "e8d8b9"
    ink = Stock(ground, CHALK, SLATE, MARL, JASPER)
    base = shell(book, replace(s, floors=1), root, upper, ink, False)
    upper.slab((0, base-.024, 0), (s.w+.31, .164, s.d+.31), CHALK, "Kraft", CORE)
    if s.form in ("lab", "teaching", "workshop"):
        quadrangle(upper, s, base, accent)
    elif s.form in ("house", "faculty"):
        residence(upper, s, base, accent)
    elif s.form in ("gym", "theatre", "train"):
        colonnade(book, root, upper, s, base)
    elif s.form=="admin":
        volume(upper, 0, 0, s.w, s.d, base, 1, SLATE)
        volume(upper, -3.82, 2.56, 14.35, 9.23, base+STOREY+.17, s.floors-2, MARL)
    elif s.form=="exchange":
        for i in range(s.floors-1):
            ribbon(upper, -.64*i, base+i*STOREY, 0, s.w+.31-1.28*i, s.d, STOREY, SLATE)
    else:
        volume(upper, 0, 0, s.w, s.d, base, s.floors-1, accent)
        if s.form=="dining":
            upper.slab((-s.w*.37, base+s.floors, 0), (1.187, 2*s.floors, s.d+.872), CLAY, "Kraft", GOLD)


def links(book: Book) -> None:
    """Open-sided galleries over the east teaching lane."""
    p = book.part("EastGalleries")
    for x, z, width in ((38.5, 35, 6.36), (38.25, 10, 5.78)):
        for y in (3.73, 6.27):
            p.slab((x, y, z), (width, .219, 2.232), CHALK, "Kraft", MARL)
        for sign in (-1, 1):
            p.slab((x, 4.257, z+sign*1.079), (width, .84, .132), CLAY, "Book", CORE)
            for i in range(7):
                p.slab((x+width*(i/6-.5), 5, z+sign), (.092, 2.43, .093), CHALK)
        book.block((x, 3.62, z), width, 2.239, 2.76, parent=p)


def make() -> None:
    plan = Plan("GdutJieyang")
    book = Book(plan.name+"Halls")
    for s in plan.sites.values():
        if s.form in OPEN and s.form!="gate":
            continue
        y = plan.floor(s.x, s.z)-GROUND
        root = book.part(s.id, (s.x, y, s.z), (0, s.angle, 0))
        if s.form=="gate":
            (north_gate if s.id=="JieyangGate" else west_gate)(book, s, root)
        elif s.form=="tower":
            tower(book, s, root)
        else:
            building(book, s, root, book.part("Upper_"+s.id, parent=root))
            if s.room:
                furnish(book, s, root)
    links(book)
    book.save()
