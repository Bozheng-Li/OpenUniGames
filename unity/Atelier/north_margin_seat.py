"""A saved place, two corresponding ticket halves, and the pigeon holding one."""
from __future__ import annotations

from math import cos, sin

from craft import Book, Part, Matrix
from north_margin_fold import Spread
from north_margin_stock import (
    AQUA, BLUE, COCOA, CORE, CYAN, GOLD, IVORY, KRAFT, LEAF, MILK, NAVY, OAT, PINE, RED,
    RUST, SUN, TEAL, arc, cut, curve, facet, flower, frond, gleam, oval, perforated, pin,
    place, rect, trace,
)

PLANK = "b95c35"
LIGHT = "e7924a"
GREEN = "4a7654"
BLUEGREY = "8facc0"
SLATE = "516d86"
DOVE = "b2d2da"


def plaza(p: Part, side: int) -> None:
    with place(p, sx=side):
        # Sunlit paving in perspective. Lime trees lean in from the outer edges.
        cut(p, [(44, -562), (1390, -562), (1431, -525), (1431, 85), (44, 85)], .8, OAT, 1.3)
        for i in range(5):
            x = 76+i*141
            u = x+81+i*183
            cut(p, [(x, 83), (x+72, 83), (min(1421, u+196), -556), (u, -556)],
                2.2, "f8dba5", .84)
        for y in [73, 35, -32, -125, -268, -470]:
            trace(p, [(46, y), (1420, y)], 5.6, 3.15, KRAFT)
        cut(p, [(48, 42), (545, 110), (918, 57), (1431, 172), (1430, -45),
                (878, 22), (418, 52)], 3.92, "aec76e")
        rect(p, 235, 92, 707, 117, 2.92, "dfb274")
        rect(p, 239, 204, 696, 16, 4.1, MILK)
        for x in range(244, 904, 83):
            rect(p, x, 116, 63, 74, 4.83, SLATE)
            rect(p, x+28, 116, 5, 74, 5.88, IVORY)
        for i in range(10):
            x = 116+i*131
            oval(p, x, 81, 81, 51+31*cos(i), 6+i%2*.4, (LEAF, GREEN)[i%2], 1.12, n=11)
        for i in range(2):
            x = 1113+i*238
            y = 175+i*109
            with place(p, x, y, sx=.8+i*.32, sy=.8+i*.32):
                cut(p, [(-33,-318), (24,-318), (9,6), (103,74), (83,104), (-6,38),
                        (-91,102), (-95,74), (-12,-4)], 7.6, COCOA, 1.62)
                trace(p, [(13, -283), (3, -7), (81, 79)], 8, 9.12, CORE)
                for n, (u, v, r) in enumerate([(-91,101,114), (2,164,102), (1,47,120),
                                                 (45,111,101), (-133,177,76)]):
                    oval(p, u, v, min(110, r), r, 8.0+n*.53, (GREEN, LEAF, GREEN,
                         "91ba54", "aec66f")[n], 1.2, n=11)
                    for j in range(4):
                        oval(p, u-31-j*13, v+r*.56-j*12, 12, 7, 9.41+n*.53,
                             "ece694", .7, n=6)
        if side > 0:
            oval(p, 674, 376, 116, 116, .64, "ffac4f", 1.4, n=32)
            rect(p, 572, 292, 343, 9, 2.1, MILK)
            rect(p, 630, 276, 205, 7, 2.1, MILK)
        for j in range(3 if side < 0 else 1):
            with place(p, 439+j*178, 330+123*sin(2.4*j), angle=22*j-9, sx=.61+j*.12, sy=.75):
                cut(p, [(-92, 52), (-34, 41), (1, 8), (31, 32), (89, 31), (37, 11),
                        (14, -12), (0, -27), (-23, -9), (-42, 19)], 3.3, SLATE, 1.4)
                cut(p, [(-90, 51), (-27, 14), (0, -24), (-17, 20)], 4.86, MILK)
        for x, y, r in [(151,-433,32), (653,-346,24), (734,-405,34), (1272,-481,24)]:
            with place(p, x, y, angle=side*24):
                frond(p, (-r, -r*.5), (r, r*.5), r*.79, 5.8, LEAF if r<30 else LIGHT)


def ticket(p: Part, side: int) -> None:
    # The split is a shared sawtooth, the circles continue across it.
    seam = [((11 if j%2 else 0)*side, -98+j*19.6) for j in range(11)]
    shape = seam+[(172,98), (192,78), (192,21), (176,10), (176,-10),
                  (192,-21), (192,-78), (172,-98)]
    with place(p, sx=side):
        cut(p, shape, 0, RUST, 1.85)
        cut(p, [(x*.96, y*.94) for x,y in shape], 1.9, IVORY, 1.69)
        rect(p, 138, -89, 17, 178, 3.61, TEAL)
        rect(p, 157, -87, 6, 174, 3.62, GOLD)
        perforated(p, (12,-86), (116,172), 3.68, KRAFT)
        cut(p, arc(0, 0, 51, 51, -78, 78, 16), 3.78, RED, 1.23)
        trace(p, arc(0,0,60,60,-77,77), 4.2, 4.01, RED)
        gleam(p, 95, 2, 3.86, 30, SUN)
        for y in [49, -49]:
            rect(p,77,y,37,4.6,3.9, CORE)


def bench(rig: Spread) -> None:
    p = rig.tray
    oval(p, 0, -306, 384, 53, 5.94, "bd7847", 1.4, n=26)
    for sign in (-1,1):
        with place(p, sx=sign):
            cut(p, [(216, -321), (270, -319), (237,-128), (274,222), (231,226), (198,-105)],
                7.03, NAVY, 2.1)
            cut(p, [(238,-134),(263,-314),(293,-313),(268,-125)], 7.04, BLUE, 1.56)
            rect(p, 204, -325, 99, 17, 9.1, PINE, 1.68)
            trace(p, [(246,-130), (230,-291)], 6, 10.88, AQUA)
            trace(p, [(275,-111),(354,-126),(370,19),(352,35),(296,35),(286,11)], 19, 10.91, PINE, 2)
            trace(p, [(293,22),(349,22),(359,10),(349,-105)], 4.6, 12.8, AQUA)
    for i in range(4):
        y = -44+i*71
        rect(p, -321, y, 642, 57, 9.71, COCOA, 1.86)
        rect(p, -319, y+8, 638, 50, 11.62, PLANK if i%2 else LIGHT, 1.44)
        rect(p, -317, y+51, 634, 8, 12.99, OAT)
        for x in [-248, 248]:
            pin(p, x, y+31, 13.14, 9.7)
        for j in range(4):
            x = -253+j*146+27*cos(j+i)
            trace(p, curve((x,y+29),(x+21,y+18),(x+58,y+36),(x+93,y+23),5), 3.4, 13.18,
                  COCOA if i%2 else OAT)
    cut(p, [(-333,-54),(333,-54),(381,-115),(364,-159),(-364,-159),(-381,-116)],
        12.74, COCOA, 2.16)
    cut(p, [(-333,-54),(333,-54),(381,-115),(-381,-115)], 14.89, LIGHT, 1.6)
    for y in [-72,-96]:
        trace(p, [(-345,y),(345,y)], 5, 16.64, COCOA)
    rect(p,-364,-153,728,23,15.33,PLANK)
    # A blue scarf marks the unoccupied place.
    cut(p, [(-252,-44),(-182,-45),(-147,-129),(-161,-225),(-182,-212),(-209,-239),
            (-231,-134)], 17.1, NAVY, 1.9)
    cut(p, [(-250,-44),(-184,-45),(-148,-128),(-230,-128)], 18.97, BLUE)
    for y in [-190,-174]:
        trace(p, [(-214,y-6),(-157,y+3)], 7,19.1, MILK)
    first = rig.part("FirstHalf", p, (103,37,-17.7))
    ticket(first,-1)
    pin(first, -152, 60, 5.2, 9)


def pigeon(p: Part, jade: bool) -> None:
    # A card crease runs into the dove's blue-grey tail, separated by two pale bars.
    cut(p, [(-99,-109),(-299,-148),(-306,-175),(-242,-184),(-225,-202),
            (-71,-163)], 6.32, NAVY, 1.35)
    for x in (-233,-204):
        trace(p, [(x,-139),(x+12,-182)], 11, 7.78, DOVE)
    body = curve((-210,-92),(-42,44),(48,98),(139,15))
    body += curve(body[-1],(276,-134),(39,-214),(-73,-181))[1:]
    cut(p, body, 7.95, DOVE, 2)
    cut(p, [(-206,-91),(-79,-179),(29,-184),(83,-170),(-42,-147)], 9.91, BLUEGREY)
    for x in (-45, 63):
        trace(p, [(x,-167),(x+6,-216),(x+48,-223)], 11, 9.38, RUST)
        trace(p, [(x+6,-216),(x-16,-225)], 8, 9.48, RUST)
    if jade:
        cut(p, [(32,11),(124,40),(173,-21),(140,-49),(67,-35)], 9.92, TEAL, 1.44)


def head(p: Part) -> None:
    crest=curve((-59,-65),(-72,63),(-62,128),(13,126))
    crest+=curve(crest[-1],(78,122),(61,68),(77,47))[1:]
    crest+=curve(crest[-1],(65,-6),(91,-52),(76,-81))[1:]
    cut(p,crest,0,SLATE,1.51)
    cut(p,[(-52,62),(-39,109),(6,122),(44,106),(58,86),(5,99)],1.57,BLUEGREY)
    cut(p,[(-55,-17),(8,-38),(70,-16),(78,-55),(11,-82),(-46,-60)],1.57, TEAL,1.4)
    trace(p,[(-47,-47),(9,-68),(73,-43)],8,3.16,CYAN)
    cut(p,[(47,73),(80,65),(125,45),(82,35),(57,38)],2.56,SUN,1.68)
    cut(p,[(60,43),(125,45),(76,36)],4.17, COCOA)
    oval(p,13,71,21,22,1.88,GOLD,1.65,n=13)
    oval(p,16,73,15,16,3.61,NAVY,1.14,n=15)
    oval(p,20,78,6,6,4.87,MILK,.76,n=8)


def wing(p: Part) -> None:
    cut(p,[(0,0),(-63,46),(-204,59),(-257,40),(-229,7),(-257,1),(-203,-37),
           (-208,-45),(-125,-67),(-38,-42)],0,BLUEGREY,1.74)
    for k in range(3):
        x,y = (-251+28*k,40-44*k)
        facet(p,[(0,0,2.9),(x,y,1.86),(x+56,y-35,2.15)],(MILK,DOVE,BLUE)[k])
        trace(p,[(x+89,y+4),(x+109,y-26)],11,3.45,NAVY)


def perch(p: Part, side: int) -> None:
    oval(p,0,-262,338,46,4.84,"b56c43",1.58)
    rect(p,-281,-269,562,52,6.46,CORE,1.2)
    rect(p,-277,-245,554,26,7.73,IVORY,1.15)
    for x in (-187, 93, 234):
        rect(p,x,-268,7,45,8.94,KRAFT)
    with place(p, sx=side):
        frond(p,(-251,-241),(-350,-171),44,8.92, GREEN)
        frond(p,(-251,-241),(-204,-162),29,8.91, LEAF)
        flower(p,-280,-201,9.87,32)


def make_seat(book: Book) -> None:
    rig = Spread(book,1,COCOA)
    plaza(rig.left,-1)
    plaza(rig.right,1)
    bench(rig)
    perch(rig.a,1)
    pigeon(rig.a,False)
    with place(rig.a,104,36,10.42,angle=8):
        head(rig.a)
    wing_a = rig.part("Flight",rig.a,(38,-40,-11.13))
    wing(wing_a)
    perch(rig.b,-1)
    with place(rig.b,sx=-1):
        pigeon(rig.b,True)
        with place(rig.b,39,-44,11.04,angle=6):
            wing(rig.b)
    neck=rig.part("Neck",rig.b,(-113,21,-12.24))
    with place(neck,sx=-1):
        head(neck)
    second=rig.part("SecondHalf",neck,(-110,43,-4.3))
    # A thinner ticket passes between the seat and the closed cover.
    second.frame = second.frame @ Matrix.Diagonal((1, 1, .58, 1))
    with place(second,-148,-83,0,sx=.82,sy=.82):
        ticket(second,1)
    pin(second,-5,-18,5.17,8)
