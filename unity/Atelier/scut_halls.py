"""Brick piers, the mortarboard library, cantilevered Core and D3 clock court."""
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
    """Keep the open aisle between two sets of folded brick gateposts."""
    p = book.part(s.id, (s.x, 0, s.z), (0, s.angle, 0))
    main = s.id == "SouthGate"
    h = 5.3 if main else 3.85
    for side in (-1, 1):
        for k in range(2):
            x = side * s.w * (.194 + .201*k)
            w = 1.43 if main else .93
            p.slab((x, h*.5, 0), (w, h, w), BRICK, "Kraft", SHADOW)
            for i in (-1, 1):
                p.slab((x+i*w*.42, h*.36, -w*.55), (w*.164, h*.72, .18), CLAY, edge=CORE)
            for j in range(6):
                p.slab((x, h*(.748+.043*j), 0), (w+.13, h*.024, w+.13), FOAM, edge=KRAFT)
            p.slab((x, h+.12, 0), (w+.31, .237, w+.31), BRICK, "Kraft", CORE)
            book.block((x, 0, 0), w+.14, w+.31, h+.24, parent=p)
        x = side*s.w*.2945
        span = .201*s.w
        for y in (.35, h*.63, h*.69):
            p.slab((x, y, 0), (span, .102, .137), NAVY)
        for j in range(1, 12):
            p.slab((x+span*(j/12-.5), h*.37, 0), (.064, h*.66, .063), BLUE)
        book.block((x, 0, 0), span, .142, h*.714, parent=p)
    # The stone inscription sits beside the approach. Its letters come from the service.
    x, w = s.w*.295, min(s.w*.311, 8.5)
    p.slab((x, .27, -1.63), (w+.31, .5, 1.16), CLAY, "Kraft", CORE)
    p.slab((x, 1.157, -1.63), (w, 1.32, .83), FOAM, "Kraft", KRAFT)
    plaque(book, s, p, (x, 1.186, -2.06), w-.22, SHADOW, .96)
    book.block((x, 0, -1.63), w+.31, 1.17, 1.85, parent=p)
    if main:
        canopy_tag(book, p, "GzicSouth", (-x, 2.27, -.106), 5.21, .58, TILE)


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
    """Four creased roof leaves around a skylight form E3's academic cap."""
    x, z = s.w*.5, s.d*.5
    p.slab((0, top+.21, 0), (s.w+.38, .42, s.d+.35), SHADOW, "Kraft", CORE)
    p.slab((0, top+.82, 0), (s.w-2, 1.13, s.d-1.7), BLUE, "Window", TILE)
    for i in range(4):
        p.local((0, 0, 0), (0, i*90, 0))
        w, d = (x, z) if i%2==0 else (z, x)
        a, b, c = w+1.78, d+1.78, 3.85
        outer, inner = top+1.39, top+3.35
        p.panel([(-a, outer, -b), (a, outer, -b), (c, inner, -c), (-c, inner, -c)],
                (0, -.281, 0), ("2a655d","489781","438673","347767")[i], "Origami", FOAM)
        p.beam((-a, outer+.043, -b), (-c, inner+.046, -c), .128, FOAM)
        p.slab((0, outer-.298, -b+.04), (a*2, .113, .156), CLAY, "Kraft", GOLD)
        # A thin copper seam follows each folded panel from eave to skylight.
        for j in range(1, 28):
            t = j/14-1
            p.beam((a*t, outer+.029, -b), (c*t, inner+.029, -c), .047, "8bbea1", "Washi")
        for j in range(-5, 6):
            p.beam((j*.67, inner+.042, -c), (0, top+3.9, 0), .036, FOAM)
        p.panel([(-c, inner, -c), (c, inner, -c), (0, top+3.87, 0)], (0, -.092, 0),
                "77bdc6", "Window", FOAM)
        for side in (-1, 1):
            for n in range(5):
                u = side*(w-(n+.5)*w*.121)
                p.slab((u, (top+3.67)/2, -d-.299), (.24, top-3.67, .601), CLAY, "Kraft", CORE)
            p.slab((side*(w-.55), top+.64, -d+.34), (.71, 1.016, .84), BRICK)
        if i%2 == 0:
            # A recessed, broad blue lantern between the two book stacks.
            for j in range(-4, 5):
                u = j*1.117
                wall(p, u, (top+3.82)*.5, -d-.247, 1.103, top-3.82, .071,
                     "387589" if j%2 else "458c9c", "Window", NAVY)
                p.slab((u-.537, (top+3.81)*.5, -d-.304), (.072, top-3.79, .149), FOAM)
            for n in range(4):
                p.slab((0, 3.87+n*(top-4.03)/3, -d-.37), (10.19, .131, .222), FOAM, edge=KRAFT)
            for side in (-1, 1):
                p.slab((side*5.286, (top+3.71)*.5, -d-.365), (.411, top-3.63, .741), BRICK)
                p.panel([(0,4,-d-.876),(side*4.95,5.06,-d-.641),
                         (side*4.95,4.88,-d-2.019),(0,3.82,-d-2.254)],
                        (0,-.099,0), FOAM, "Origami", GOLD)
    p.local()
    book.block((0, top, 0), 2*x+3.6, 2*z+3.6, 3.98, parent=p)
    for side in (-1, 1):
        book.block((0, 3.72, side*(z+1.1)), 10.92, 2.28, top-3.72, parent=p)


def core(book: Book, s: Plot, p: Part, top: float) -> None:
    """Offset frames, balcony railings and a sunlit ribbon on the lake side."""
    w, d = s.w, s.d
    for n in range(3):
        y = 3.74 + n*(top-3.83)/3
        h = (top-3.83)/3
        x = (-1 if n%2 else 1)*.79
        z = -d/2-.58-.22*n
        span = w+1.62
        bay = span/18
        for j in range(18):
            u = x + bay*(j-8.5)
            dye = ("24556a", "2c6776", "33697a", "417f8e")[(n*5+j*7)%4]
            wall(p,u,y+h*.5,z+.225,bay-.016,h-.39,.14,dye,"Window",NAVY)
            p.slab((u-bay*.5, y+h*.5, z+.16), (.064, h-.38, .127), NAVY)
            if (n*7+j)%7 in (0,1,2):
                wall(p,u,y+h*.73,z+.191,bay-.086,h*.093,.022,LIGHT,"Lamplight",GOLD)
            if (n*5+j)%6 == 1:
                p.cut([(u-.35,y+.52),(u-.21,y+.52),(u+.25,y+h*.66),(u+.09,y+h*.66)],
                      z+.204,.013,tint(dye,.25),"Window")
        p.slab((x,y+h*.657,z+.138),(span,.058,.109),NAVY)
        for lift in (.211, h-.189):
            wall(p,x,y+lift,z-.385,span+.614,.382,.77,"a6412f","Kraft",SHADOW)
        if n==2:
            wall(p,x,y+h-.35,z-.53,span+.694,.71,.49,BRICK,"Kraft",SHADOW)
            p.slab((x,y+h-.731,z-.23),(span-.39,.056,.097),LIGHT,"Lamplight")
        for side in (-1, 1):
            wall(p,x+side*(span/2+.087),y+h/2,z-.395,.436,h,.77,BRICK,"Kraft",SHADOW)
            p.slab((side*(w/2+.142), y+.199, .171), (.47, .39, d+.53), BRICK, edge=BRICK)
        if n==0:
            # An open balcony with thin posts in front of the first long ribbon.
            p.slab((x,y+.215,z-.71),(span,.24,1.02),CLAY,"Kraft",SHADOW)
            p.slab((x,y+1.248,z-1.108),(span,.073,.105),NAVY)
            for i in range(33):
                p.slab((x+span*(i/32-.5),y+.789,z-1.108),(.039,.937,.053),BLUE)
    p.slab((0, top+.114, 0), (w+.71, .203, d+.67), BRICK, "Kraft", CORE)
    for n in range(2):
        p.slab((0, top+.26+n*.649, d/2), (w, .064, .066), NAVY)
    for j in range(22):
        p.slab(((j/21-.5)*w, top+.596, d/2), (.034,.681,.05), BLUE)
    book.block((0, 3.72, -d/2-.917), w+3.9, 1.84, top-3.42, parent=p)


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
        # Carrels surround the open aisle beneath the cap.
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
            paper = {"highrise":"e6ab76","house":"c86542","shop":"ea9658","gym":"ad483b",
                     "library":"ca6744","health":"eab783","lab":"bc5941","core":"9f392d"}.get(s.form,BRICK)
            ink = Stock(paper, FOAM if s.form!="core" else CLAY, BLUE, TILE, tint(paper,-.31))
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
