"""A paper boat, a swan, and the ripple that reaches the reeds."""
from __future__ import annotations

from math import cos, sin

from craft import Book, Part
from north_margin_fold import Spread
from north_margin_stock import (
    AQUA, BLUE, COCOA, CYAN, GOLD, HONEY, INK, IVORY, LEAF, MILK, NAVY, OAT, PINE, PINK,
    RED, RUST, SUN, TEAL, arc, cut, curve, facet, flower, frond, gleam, oval, pin, place,
    rect, trace,
)

LAGOON = "20647d"
WAKE = "e0fae7"
SHORE = "619489"
WILLOW = "4d7973"


def background(p: Part, side: int) -> None:
    with place(p, sx=side):
        if side < 0:
            oval(p, 790, 301, 176, 176, .43, "ffae74", 1.36, n=40)
            oval(p, 777, 316, 149, 149, 1.85, "ffe2a1", .8, n=40)
            for y, x, w in [(410, 847, 259), (396, 920, 219), (297, 417, 309), (281, 543, 152)]:
                rect(p, x, y, w, 9, 2.63, MILK, .7)
        else:
            for x, y, size in [(561, 332, 1), (690, 419, .68), (802, 368, .6)]:
                with place(p, x, y, sx=size, sy=size):
                    cut(p, [(-63, 25), (-13, 13), (0, 1), (20, 17), (62, 18),
                            (29, 9), (1, -13), (-25, 5)], .4, PINE, 1.4)
        # Arched tree silhouettes on the far bank.
        for i in range(18):
            x = 96+i*76
            r = 53+12*sin(i*.82)
            h = 75+37*cos(i*1.5)
            oval(p, x, 72, r, h, 3+i%3*.23, [CYAN, SHORE, WILLOW][i%3], .89, n=10)
        for x in (263, 590, 1130, 1217):
            rect(p, x, 20, 7, 101, 4.38, PINE, .85)
            trace(p, [(x-20, 104), (x, 80), (x+23, 100)], 5, 4.41, PINE)
        # A continuous shoreline disappears behind the folding carrier.
        cut(p, [(42, -189), (42, 61), (234, 92), (701, 34), (1009, 69),
                (1307, 37), (1430, 93), (1430, -190)], 5.26, TEAL)
        cut(p, [(42, 28), (448, 24), (623, -3), (1049, 31), (1430, -22),
                (1430, -547), (1397, -563), (42, -563)], 6.34, AQUA, .9)
        cut(p, [(42, -91), (702, -36), (918, -143), (1430, -89),
                (1430, -529), (815, -417), (42, -505)], 7.23, TEAL, .65)
        cut(p, [(42, -350), (901, -238), (1430, -282), (1430, -534),
                (1397, -563), (42, -563)], 7.94, LAGOON, .68)
        for i in range(23):
            x = 62+(i*401)%1090
            y = -28-(i*137)%490
            w = 90+(i*73)%130
            cut(p, [(x, y), (x+w*.4, y+5), (x+w, y), (x+w*.52, y-6)],
                8.6+i%2*.25, (CYAN, WAKE, AQUA, AQUA)[i%4], .71)
        for i, x in enumerate([1345, 1388, 1413]):
            y = 196+i*64
            trace(p, [(x-41, -32), (x-20, 132), (x, y)], 8, 9.12, PINE)
            oval(p, x, y, 13, 47, 9.78, COCOA, 1.3, n=10)
            frond(p, (x-41, -20), (x-126, 128+i*32), 27, 10.86, LEAF)
        for i in range(4):
            x = 106+i*286
            y = (-427, -321, -502, -379)[i]
            gleam(p, x, y, 9.68, 17, HONEY)
        # Hanging branches at both upper corners.
        trace(p, [(1415, 544), (1257, 482), (1017, 499)], 13, 3.24, PINE)
        for i in range(7):
            x = 1045+i*54
            path = [(x, 497+i*4), (x-23, 427), (x-22, 404), (x-58, 333-18*(i%4))]
            trace(p, path, 5, 4, WILLOW)
            for j in range(3):
                y = 443-j*41
                frond(p, (x-20-j*7, y), (x-46-(j%2)*11, y-62), 21, 4.79+j*.26,
                      [LEAF, WILLOW, SHORE][(i+j)%3])
        if side < 0:
            flower(p, 1276, 485, 6.5, 46)
            flower(p, 1180, 495, 6.54, 31, PINK)


def wave(p: Part, x: float, y: float, rx: float, ry: float, q: float, color: str) -> None:
    trace(p, arc(x, y, rx, ry, 194, 341, 22), 11, q, color)
    trace(p, arc(x, y, rx, ry, 34, 148, 18), 6.5, q, color)


def swan(rig: Spread) -> None:
    p = rig.a
    oval(p, 0, -217, 306, 82, 4.87, LAGOON, 1.79)
    oval(p, -5, -211, 289, 67, 6.84, AQUA, 1.25)
    wave(p, 0, -201, 253, 63, 8, WAKE)
    # Deliberately hollow curve under the neck.
    a = curve((-63, -41), (180, -4), (-29, 220), (163, 232))
    b = curve(a[-1], (212, 234), (228, 175), (211, 156))
    c = curve((169, 169), (84, 193), (177, 41), (159, -94))
    d = curve(c[-1], (138, -239), (-167, -221), (-213, -6))
    cut(p, a+b[1:]+c+d[1:]+[(-244, 25)], 8.1, MILK, 2.55)
    cut(p, [(-191, -9), (-60, -52), (117, -57), (150, -113), (110, -157),
            (28, -184), (-66, -172), (-148, -109)], 10.64, IVORY)
    cut(p, [(205, 190), (220, 176), (262, 145), (212, 140), (194, 166)], 10.78, SUN)
    cut(p, [(195, 190), (208, 188), (216, 161), (207, 147), (186, 171)], 11.92, NAVY)
    oval(p, 186, 188, 7.6, 7.6, 11.67, INK, 1.12, n=12)
    oval(p, 184, 191, 2.9, 3.1, 12.75, MILK, .67, n=8)
    trace(p, curve((125, 171), (85, 113), (167, 20), (92, -47)), 8, 11.27, OAT)
    feather = rig.part("Feather", p, (61, -121, -12))
    fan = [(0, 0), (-27, 58), (-96, 109), (-283, 153), (-245, 94), (-262, 91),
           (-195, 39), (-216, 34), (-130, -10), (-159, -14), (-86, -39), (-29, -29)]
    cut(feather, fan, 0, MILK, 1.46)
    for i, start in enumerate([(-269, 144), (-237, 87), (-187, 31), (-128, -12)]):
        x, y = start
        facet(feather, [(0, 0, 2.25), (x, y, 1.5), (x+40, y-26, 1.6)], [IVORY, OAT, IVORY, CYAN][i])
    pin(feather, -27, -4, 2.2, 8.7)


def lotus(rig: Spread) -> None:
    p = rig.b
    oval(p, 0, -222, 308, 79, 4.91, PINE, 1.61)
    oval(p, 0, -219, 278, 69, 6.57, TEAL, .99)
    wave(p, 0, -214, 230, 58, 7.61, CYAN)
    for i, x in enumerate([-176, -106, 81, 163]):
        y = (104, 184, 135, 237)[i]
        trace(p, [(x*.47, -225), (x, y)], 12, 7.72+i*.21, PINE)
        oval(p, x, y, 16, 57, 8.55+i*.28, COCOA, 1.21, n=10)
        trace(p, [(x+5, y-32), (x+5, y+28)], 5, 10.7, SUN)
        frond(p, (0, -221), (x*1.53, y-72), 42, 10.84+i*.1, LEAF)
    blossom = rig.part("Lotus", p, (-21, -196, -14))
    for i in range(-3, 4):
        frond(blossom, (0, 0), (54*i, 172-12*i*i), 88, .55+i*.18,
              [PINK, "e96379", "ffb4ad", MILK, "ffc8c0", PINK, "f05e69"][i+3])
    oval(blossom, 0, 2, 53, 18, 3.7, GOLD, 1, n=14)


def make_lake(book: Book) -> None:
    rig = Spread(book, 0, PINE)
    background(rig.left, -1)
    background(rig.right, 1)
    swan(rig)
    lotus(rig)
    p = rig.tray
    oval(p, 0, -213, 375, 92, 5.52, LAGOON, 1.67)
    oval(p, 0, -215, 332, 75, 7.21, TEAL, .86)
    echo = rig.part("Echo", p, (0, -225, -8.2))
    wave(echo, -7, -21, 396, 118, .3, WAKE)
    wave(echo, -7, -31, 294, 87, 1.06, CYAN)
    for x in (-282, -191, 193, 313):
        oval(echo, x, -123+x*.02, 31, 5, 1.97, MILK, .65, n=10)
    body = rig.part("Hull", p, (0, -145, -10.5))
    # Warm paper gussets on the mast and a folded, two-color hull.
    rect(body, -8, 86, 16, 487, 0, COCOA, 2)
    rect(body, -5, 96, 6, 474, 2, GOLD)
    cut(body, [(0, 565), (-96, 556), (-72, 531), (-90, 505), (0, 513)], 2.17, RED, 1.85)
    pin(body, 0, 572, 3, 9.6)
    facet(body, [(-15, 489, 3), (-15, 125, 4), (-326, 126, 2)], BLUE, 2)
    facet(body, [(-15, 489, 3), (-162, 216, 7), (-326, 126, 2)], TEAL, 2)
    facet(body, [(-15, 125, 4), (-162, 216, 7), (-326, 126, 2)], AQUA, 2)
    sail = rig.part("Canvas", body, (17, 118, -3.6))
    facet(sail, [(0, 414, 2), (0, 8, 2), (305, 8, 2)], RED, 2)
    facet(sail, [(0, 414, 2), (68, 76, 7.5), (305, 8, 2)], "fa6240", 1.6)
    facet(sail, [(0, 8, 2), (68, 76, 7.5), (305, 8, 2)], RUST, 1.6)
    trace(sail, [(26, 333), (252, 39)], 7, 5.7, HONEY)
    gleam(sail, 112, 162, 7.22, 43)
    hull = [(-379, 99), (383, 99), (204, -77), (-233, -77)]
    cut(body, hull, 5.72, MILK, 3.11, edge=OAT)
    facet(body, [(-379, 99, 9), (-233, -77, 9), (0, -18, 13)], OAT)
    facet(body, [(383, 99, 9), (204, -77, 9), (0, -18, 13)], IVORY)
    facet(body, [(-233, -77, 9), (204, -77, 9), (0, -18, 13)], SUN)
    facet(body, [(-201, 99, 9), (0, -18, 13), (146, 99, 9)], "ffedbc")
    trace(body, [(-323, 78), (328, 78)], 8, 13.27, RED)
    pin(body, 0, 23, 12.67, 18)
    cut(body, [(-215, -68), (-75, -50), (189, -73), (-69, -86)], 12.64, AQUA, 1.4)
