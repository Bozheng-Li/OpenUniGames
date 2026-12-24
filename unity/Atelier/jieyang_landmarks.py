"""The north gate frames the library. A second round opening crowns the stacks."""
from __future__ import annotations

from dataclasses import replace
from math import cos, sin, tau

from campus_facades import Stock, shell
from campus_plan import Plot
from craft import CORE, GOLD, NAVY, Book, Part, arc, tint

CHALK = "fff8e5"
MARL = "ddcfb3"
SLATE = "456275"
JASPER = "277780"


def north_gate(book: Book, s: Plot, p: Part) -> None:
    # The front of the stone faces University Road. The two passages beside
    # the stone, not the inscription, line up with the paths along the lawn.
    h, a, b = 5.85, s.w/2, s.d/2
    for side in (-1, 1):
        for x in (6.84, 13.41, 16.88):
            for z in (-1.83, 1.83):
                p.rod((side*x, 0, z), (side*x, h, z), .231, CHALK, "Kraft", 12)
                p.disc((side*x, .168, z), .273, .165, SLATE, n=12)
                book.block((side*x, 0, z), .52, .52, h, parent=p)
        x = side*15.14
        p.slab((x, 1.54, 0), (2.92, 3.08, 3.14), MARL, "Kraft", CHALK)
        p.slab((x, 2.01, 0), (2.98, 1.48, 3.19), "368599", "Window")
        for dx in (-1.46, 0, 1.46):
            for z in (-1.61, 1.61):
                p.slab((x+dx, 2.01, z), (.078, 1.49, .05), SLATE)
        p.slab((x, 3.15, 0), (3.32, .173, 3.89), CHALK, "Kraft", CORE)
        book.block((x, 0, 0), 3, 3.21, 3.24, parent=p)

    # Match each point on the inner ellipse to the rectangular outer hem.
    rim = arc((0, h+.34, 0), 6.16, 64, depth=1.93)
    outer = []
    for i in range(65):
        u, v = cos(tau*i/64), sin(tau*i/64)
        n = max(abs(u), abs(v))
        outer.append((a*u/n, h+.34, b*v/n))
    p.band(outer, rim, (0, -.34, 0), CHALK, "Kraft", MARL, CHALK)
    p.ring((0, h+.373, 0), 6.27, .097, .056, GOLD, "Gold", 64, ratio=2.04/6.27)
    for side in (-1, 1):
        p.slab((0, h+.32, side*b), (s.w, .088, .06), SLATE)
        p.slab((0, h-.044, side*(b-.11)), (s.w, .084, .218), CHALK, "Kraft", CORE)
        book.block((0, h-.09, side*(b-.25)), s.w, .5, .461, parent=p)
        book.block((side*(a+6)/2, h, 0), a-6, s.d-1, .34, parent=p)

    stone = book.part("Plate_"+s.id, (0, 1.074, -1.08), parent=p)
    stone.cut([(-5.79, -.911), (-5.51, .929), (5.51, .929), (5.79, -.911)],
              0, 1.73, "758992", "Kraft", "b8bbb0")
    p.slab((0, .119, -.215), (11.68, .183, 1.88), MARL, "Kraft", CORE)
    p.slab((0, .249, -1.097), (11.32, .042, .03), GOLD, "Gold")
    for x in (-5.2, -2.61, 0, 2.61, 5.2):
        p.slab((x, .163, -1.37), (.286, .259, .36), NAVY)
        p.slab((x, .312, -1.36), (.213, .053, .25), "ffe4a0", "Lamplight")
    book.block((0, 0, -.331), 11.68, 2.45, 2, parent=p)


def west_gate(book: Book, s: Plot, p: Part) -> None:
    p.local((0, 1.29, -.81))
    edge = [(-4.79, -1.2), (-4.12, .17), (-2.93, .91), (-.34, 1.26),
            (2.64, .98), (3.47, .66), (4.9, -.87), (4.63, -1.2)]
    p.cut(edge, 0, 1.69, "b16638", "Torn", "d78d42")
    for i, dye in ((0, "d79754"), (2, "e7ab69"), (5, "804631")):
        p.cut([*edge[i:i+2], (edge[i][0]*.78, edge[i][1]*.59)], -.013, .015, dye, "Kraft")
    p.local()
    # LetterSigns fits the legend to the mesh bounds. Keep those bounds
    # inside the flat face, away from the two sloping shoulders.
    face = book.part("Plate_"+s.id, (0, 1.259, -.832), parent=p)
    face.cut([(-3.11, -.655), (-2.69, .629), (2.69, .629), (3.11, -.655)],
             0, .025, "b16638", "Torn", "b16638")
    book.block((0, 0, 0), 9.58, 1.72, 2.37, parent=p)
    p.slab((0, .136, -1.212), (10.35, .245, .776), MARL, "Kraft", CORE)
    for i in range(29):
        x = (i-14)*.345
        p.rod((x, .242, -1.212), (x, .442+i%3*.037, -1.212),
              .28, ("669453", "8ea442", "548867")[i%3], "Leaf", 7, .18)
        p.disc((x+.032, .524+i%3*.037, -1.254), .105, .089,
               ("ff8b75", "ffbf34", "ff7068")[i%3], "Torn", 6)
    book.block((0, 0, -1.212), 10.35, .776, .53, role="Bench", parent=p)
    for side in (-1, 1):
        x = side*(s.w/2-.57)
        p.slab((x, 1.294, 0), (1.08, 2.588, 1.26), "edcb99", "Kraft", CORE)
        p.slab((x, 2.705, 0), (1.22, .264, 1.39), CHALK, "Kraft", SLATE)
        p.slab((x, 2.784, 0), (1.204, .131, 1.38), GOLD, "Lamplight")
        book.block((x, 0, 0), 1.1, 1.28, 2.86, parent=p)


def tower(book: Book, s: Plot, p: Part) -> None:
    """The open white frame at the east end of the little bridge."""
    p.disc((0, .127, 0), 2.1, .113, MARL, "Kraft", 24, edge=CORE)
    book.block((0, 0, 0), 3.55, 3.55, .127, role="Deck", parent=p)
    for i in range(4):
        p.local(rot=(0, i*90, 0))
        p.slab((1, 8.5, 1), (.343, 17, .343), CHALK, "Kraft", MARL)
        p.slab((0, 16.819, 1), (1.66, .362, .322), CHALK, "Kraft", MARL)
        p.slab((0, 2.307, 1), (1.66, 4.37, .23), CHALK, "Kraft", MARL)
        # A folded compass rose facing each of the four paths.
        for sign in (-1, 1):
            p.cut([(0, 2.49), (0, 2.49+sign*.97), (.31*sign, 2.49)],
                  1.116, .037, JASPER, "Kraft", CORE)
            p.cut([(0, 2.49), (0, 2.49+sign*.97), (-.31*sign, 2.49)],
                  1.116, .037, GOLD, "Gold", CORE)
        for j in range(4):
            p.beam((-.88, 4.5+j*2.3, 1), (.88, 6.8+j*2.3, 1), .089, SLATE)
            p.beam((.88, 4.5+j*2.3, 1), (-.88, 6.8+j*2.3, 1), .064, MARL)
            p.slab((0, 4.5+j*2.3, 1), (1.67, .126, .23), CHALK)
    p.local()
    p.rod((0, 4.5, 0), (0, 13.8, 0), .371, JASPER, n=8)
    p.ring((0, 13.78, 0), .876, .313, .22, GOLD, "Gold", 12)
    p.rod((0, 13.82, 0), (0, 15, 0), .672, "ffd37c", "Lamplight", 8, .28)
    book.block((0, .127, 0), 2.37, 2.37, 16.88, parent=p)


def ribbon(p: Part, x: float, y: float, z: float, w: float, d: float,
           height: float, dye: str) -> None:
    """Glazed slot and overhanging fore-edge of one 'book'."""
    p.slab((x, y+height/2, z), (w-.17, height, d-.17), dye, "Window")
    for side in (-1, 1):
        for j in range(round(w/1.08)):
            a = (j+.5)*w/round(w/1.08)-w/2
            p.slab((x+a, y+.368, z+side*(d/2-.071)), (.047, .735, .067), SLATE)
        for j in range(round(d/1.08)):
            a = (j+.5)*d/round(d/1.08)-d/2
            p.slab((x+side*(w/2-.071), y+.368, z+a), (.067, .735, .047), SLATE)
    p.slab((x, y+height/2+.36, z), (w, height-.72, d), CHALK, "Kraft", CHALK, MARL)
    p.slab((x, y+height-.059, z), (w+.043, .081, d+.043), CHALK, "Kraft", "e2dcc7")


def drum(p: Part, y: float, radius: float) -> None:
    """Paired window walls, a real oculus and a radial row of paper mullions."""
    inner = radius*.41
    for h in (y, y+2.95):
        p.ring((0, h+.214, 0), radius, radius-inner, .214, CHALK, "Kraft", 80, edge=MARL)
        p.ring((0, h+.247, 0), radius-.063, .082, .035, "d3974f", "Gold", 80)
    for r, count in ((radius-.25, 80), (inner+.17, 40)):
        for j in range(count):
            a, b = (tau*j/count, tau*(j+1)/count)
            dye = ("22506d", "2f718c", "418299", "32738d", "245978")[j//3 % 5]
            x, z = r*cos(a), r*sin(a)
            u, v = r*cos(b), r*sin(b)
            p.panel([(x, y+.2, z), (u, y+.2, v), (u, y+2.96, v), (x, y+2.96, z)],
                    (-.04*cos(a), 0, -.04*sin(a)), dye, "Window")
            p.rod((x, y+.206, z), (x, y+2.95, z), .047, SLATE, n=6)
            if r>inner+1 and j%5 in (0, 1):
                p.face([(x*1.002, y+2.77, z*1.002), (u*1.002, y+2.77, v*1.002),
                        (u*1.002, y+1.04, v*1.002)], tint(dye, .22), "Window")
        for h in (.34, 2.28, 2.842):
            p.ring((0, y+h, 0), r+.04, .096, .063, SLATE, "Kraft", count)
    for i in range(40):
        a = tau*i/40
        p.beam((inner*cos(a), y+3.164, inner*sin(a)),
               (radius*cos(a), y+3.164, radius*sin(a)), .034, MARL)


def library(book: Book, s: Plot, root: Part, upper: Part) -> None:
    ink = Stock(SLATE, CHALK, NAVY, MARL, JASPER)
    y = shell(book, replace(s, floors=1, form="stacks"), root, upper, ink, False)
    upper.slab((0, y-.064, 0), (s.w, .128, s.d), MARL, "Kraft", CORE)
    # The split on the lake side runs up the entire stepped north front.
    for i in range(3):
        w, d = s.w+1.6-i*1.46, s.d+1.2-i*1.174
        z = .44*i
        ribbon(upper, 0, y, z+d*.152, w, d*.696, 2.436, "245671")
        for sign in (-1, 1):
            span = w*.5-1.64
            ribbon(upper, sign*(span/2+1.64), y, z-d*.348, span, d*.304, 2.436, "336d83")
        upper.slab((0, y+.138, z-d*.348), (3.28, .276, d*.304), MARL, "Kraft", CORE)
        for n in range(4):
            upper.slab((0, y+.372+n*.149, z-d*.472), (3.278, .049, .065), SLATE)
        y += 2.436
    for i in range(16):
        # Straddle the opening between the two front stacks.
        a = tau*(i+.5)/16
        x, z = 9.7*cos(a), 9.7*sin(a)
        upper.rod((x, y, z), (x, y+1.145, z), .223, CHALK, "Kraft", 10)
    upper.disc((0, y+.04, 0), 5.06, .038, JASPER, "Window", 40)
    upper.ring((0, y+.08, 0), 4.71, .242, .044, CHALK, "Kraft", 40)
    drum(upper, y+1.145, s.w*.454)
    book.block((0, 3.64, 0), s.w+1.6, s.d+1.2, y+.04-3.64, parent=root)
