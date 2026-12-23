"""Radial ginkgo pleats, a slipped-in name card and its pencil."""
from __future__ import annotations

from math import cos, sin

from craft import Book, Part, tint
from north_margin_fold import Spread
from north_margin_stock import (
    COCOA, CORE, GOLD, HONEY, INK, IVORY, KRAFT, MILK, OAT, PINK, RED, RUST, SUN, TEAL,
    arc, cut, curve, facet, frond, gleam, oval, pin, place, rect, trace,
)

TANGERINE = "f77924"
VINE = "98342a"
MULBERRY = "6c2a38"
GRAIN = "ffb334"
OLIVE = "858343"

# The crown has two nicked shoulders and a deep central cleft.
RAYS = [(39, 424), (57, 565), (84, 612), (136, 627), (175, 610), (199, 576),
        (209, 543), (221, 571), (286, 540), (337, 476), (336, 438), (354, 461),
        (397, 399), (423, 314), (414, 276), (431, 289), (436, 233), (421, 155),
        (373, 119), (283, 88), (184, 55), (72, 8)]


def fan(p: Part, hue: str, *, major: bool) -> None:
    # Every other rib is a mountain fold. The valleys meet their neighbors exactly.
    shades = [hue, tint(hue,.34,HONEY), tint(hue,.17,RED), tint(hue,.13,OAT)]
    depth = 2.18 if major else .83
    crown = [(-1, -11), (-9, 112), *RAYS]
    cut(p, crown, 0, tint(hue,.58,RUST), 1.43, edge=KRAFT)
    for i, ((u,v),(x,y)) in enumerate(zip(RAYS,RAYS[1:])):
        near = 1.83+depth*(i%2)
        far = 1.83+depth*((i+1)%2)
        facet(p, [(0,0,1.59), (u,v,near), (x,y,far)], shades[i%4], .92)
        if major and i%2==0 and i<18:
            # Each taper is relieved with the same slope as its raised seam.
            facet(p, [(12,19,1.86), (x*.85,y*.85,far-.03),
                      (x*.78+3,y*.78+4,far+.01)], tint(hue,.39,VINE), .41)
    for index in (0,3,7,10,13,16):
        x, y = RAYS[index]
        stroke = curve((0,0), (x*.29,y*.51), (x*.72,y*.79), (x*.91,y*.937), 7)
        trace(p, stroke, 5.5 if major else 10, 1.88+depth,
              tint(hue,.58,VINE) if index%2 else IVORY, .68)
    cut(p, [(0,0),(0,151),(39,424),(84,612)], 1.67, hue, 1.54)
    trace(p, [(3, 0), (4, 247), (39, 424)], 6, 3.89 if major else 2.92, IVORY)


def small_fan(p: Part, x: float, y: float, q: float, angle: float, scale: float, ink: str) -> None:
    with place(p,x,y,q,angle,sx=scale,sy=scale):
        for sign in [-1,1]:
            with place(p,sx=sign):
                cut(p, [(0,0),*RAYS[::2],RAYS[-1]], 0, ink, 1.22)
                for i in [1,7,13]:
                    a,b=RAYS[i]
                    trace(p,[(0,0),(a*.94,b*.94)],11,1.31,tint(ink,.5,VINE))
        trace(p,[(0,0),(-17,-115),(-5,-169)],21,1.12,KRAFT)


def lane(p: Part, side: int) -> None:
    with place(p, sx=side):
        # A red, scalloped mass of trees sets off the yellow fan.
        canopy = [(41,34), (42,552), (71,572), (387,565), (668,503), (838,374),
                  (966,267), (1125,149), (1360,105), (1364,25)]
        cut(p,canopy,.36,VINE,.83)
        cut(p,[(41,45),(42,481),(241,499),(487,435),(625,277),(762,209),
               (934,224),(1133,99),(1181,38)],1.12,MULBERRY,.91)
        for n in range(17):
            x=95+37*n
            y=96+(137*n)%418
            if x+y < 900:
                gleam(p,x,y,2.21,8 if n%3 else 14, HONEY)
        for i in range(7):
            x = 442+i*151
            top = 226+i*29+62*sin(i*3.4)
            cut(p, [(x-10,-75),(x+18,-127),(x-9,top),(x-19,top)], 1.2, "a75c36", 1.24)
            trace(p, [(x,128),(x-57,230),(x-67,361)], 11, 1.38, VINE)
            hue = [RUST, TANGERINE, SUN, VINE][i%4]
            oval(p, x-18, top, 89, 119,2.59, hue,1.2,n=13)
            oval(p, x-55, top+52, 63, 66,3.91, tint(hue,.22,HONEY), .86,n=10)
            trace(p,[(x-61,top+17),(x-4,top-46),(x+3,top-108)],8,4.83,COCOA)
            trace(p,[(x-3,top-57),(x+27,top-31),(x+48,top+8)],6,4.56,VINE)
            for j in range(3):
                dx = 32*j-92
                dy = 32*cos(j*3.2+i)+54
                frond(p, (x+dx,top+dy), (x+dx+29,top+dy+19), 19,5.11+j*.25,HONEY)
        # Two curved walkways meet at the central crease.
        cut(p, [(42,113),(145,132),(660,82),(1445,51),(1445,-510),(1395,-561),(42,-561)],
            4.83, OLIVE, 1.21)
        a=curve((42,59),(279,78),(1013,-98),(1187,-553))
        b=curve((850,-553),(710,-170),(255,35),(42,49))
        cut(p,a+b,6.09,IVORY,1.36)
        a=curve((42,-138),(321,-178),(713,-193),(1424,-57))
        b=curve((1424,-199),(771,-294),(201,-217),(42,-176))
        cut(p,a+b,7.46,OAT,1.32)
        for i in range(5):
            x=263+i*252
            y=-283-i*38
            cut(p,[(x,y),(x+104,y-39),(x+157,y-28),(x+26,y+5)], 8.89,MULBERRY)
        for x,y,scale in [(216,-91,.12),(525,-273,.15),(887,-404,.21),(1354,-466,.16)]:
            small_fan(p,x,y,9.99, side*x*.042,scale,GOLD if x<800 else TANGERINE)
        # Actual cutaway branches carry little fans in the upper corners.
        trace(p, [(1413,493),(1242,453),(1146,378),(928,390)], 18, 5.87,MULBERRY)
        for j, x in enumerate([1305,1185,1042]):
            trace(p, [(x,451-j*34),(x-32,356-j*19)],8,6.28,VINE)
            small_fan(p,x-32,326-j*20,7.4+j*.43,154+j*31,.22,[GOLD,RUST,SUN][j])


def pencil(p: Part) -> None:
    with place(p,angle=59):
        cut(p,[(0,-34),(558,-34),(689,0),(558,34),(0,34),(-9,19),(-9,-19)],0,INK,1.35)
        rect(p,57,-31,501,62,1.5, RED,1.66)
        rect(p,57,10,501,20,3.22,"f4724a",1.18)
        rect(p,57,-31,501,16,3.21,VINE)
        rect(p,82,2,462,5,4.36,HONEY)
        cut(p,[(555,-31),(683,0),(555,31),(549,10),(558,-4)],1.5,OAT,1.4)
        facet(p,[(555,31,3),(683,0,3),(561,5,4.4)],MILK)
        cut(p,[(655,8),(686,0),(655,-8)],3.61,INK,1)
        rect(p,0,-29,44,58,1.47,PINK,1.44)
        rect(p,38,-32,39,64,2.61,GOLD,2.23,grade="Gold")
        for x in [46,63]:
            rect(p,x,-31,4,62,4.86,KRAFT)
        gleam(p,382,-2,4.91,14,MILK)


def sleeve(rig: Spread) -> None:
    p=rig.tray
    # Turn a brass paper clip over the support rail, with two red folded tails.
    cut(p,[(-186,-99),(-72,-131),(-4,-118),(46,-90),(126,-106),(101,-165),
           (142,-238),(60,-250),(-30,-191),(-119,-239),(-210,-200),(-160,-154)],8.44,VINE,1.11)
    cut(p,[(-186,-99),(-91,-138),(4,-148),(-173,-210),(-210,-200),(-160,-154)],9.58,RED,.88)
    cut(p,[(1,-144),(98,-103),(101,-165),(141,-236),(68,-211)],9.58,"e35927",.88)
    trace(p,[(-191,-197),(-109,-209),(-41,-165)],5,10.51,HONEY)
    trace(p,curve((4,-131),(-18,-228),(11,-323),(71,-407)),23,6.1,VINE,2.7)
    trace(p,curve((4,-131),(-18,-229),(11,-325),(71,-407)),7,8.98,HONEY,1)
    # The slip emerges between a pair of scored paper corners.
    slip=rig.part("Slip", p,(0,13,-23.4))
    edge=[(-203,-71),(-200,63),(-162,86),(197,86),(203,-68),(158,-83),(-174,-83)]
    cut(slip,edge,0,TEAL,1.52)
    cut(slip,[(x*.962,y*.921) for x,y in edge],1.58,IVORY,1.46)
    trace(slip,[(-166,-53),(165,-53),(165,58),(-166,58),(-166,-53)],4.6,3.09,CORE)
    trace(slip,[(-119,-18),(51,-18)],5,3.84,KRAFT)
    # Two printed paw indentations stand for the sender and the recipient.
    with place(slip,101,3,3.71,angle=7):
        oval(slip,0,-7,22,15,0,RED,1.17,n=14)
        for j in range(4):
            x=-24+j*16
            oval(slip,x,13+(1-j%3)*2,6,9,0,RED,1,n=9)
    cut(slip,[(-167,-49),(-126,-71),(-174,-69)],3.6,HONEY)
    for side in (-1,1):
        with place(slip,sx=side):
            facet(slip,[(202,39,5.7),(138,83,7.1),(202,86,5.6)],SUN)
            trace(slip,[(158,80),(200,49)],3.7,7.14,VINE)
    trace(slip,[(-120,95),(-120,13),(-136,7),(-146,14),(-146,100),(-135,110),(-108,109),(-98,84)],
          9,5.62,COCOA,1.02)
    trace(slip,[(-120,94),(-120,15),(-136,9),(-146,16),(-146,99),(-135,108),(-108,108),(-98,85)],
          4.5,6.66,GOLD,.82)


def make_vein(book: Book) -> None:
    rig = Spread(book,2,MULBERRY)
    lane(rig.left,-1)
    lane(rig.right,1)
    for key, sign, depth, ink in [("LeafL",-1,12.2,SUN),("LeafR",1,17.5,GOLD)]:
        blade = rig.part(key,rig.tray,(0,-147,-depth))
        with place(blade,sx=sign):
            fan(blade,ink,major=True)
    sleeve(rig)
    oval(rig.tray,0,-148,34,35,23.09,VINE,1.6)
    pin(rig.tray,0,-148,24.81,19)
    a=rig.a
    oval(a,0,-246,307,41,5.1,VINE,1.63)
    cut(a,[(-263,-223),(-181,-122),(143,-97),(242,-192),(82,-279),(-142,-279)],6.81,IVORY,1.26)
    small_fan(a,-60,-175,8,19,.51,GOLD)
    small_fan(a,74,-225,9.99,-42,.33,TANGERINE)
    pencil(rig.part("Nib",a,(-181,-296,-12.35)))
    b=rig.b
    oval(b,0,-248,299,54,5.05,COCOA,1.29)
    fan_a = [( -28,-202,6.7,26,.51,TANGERINE), (66,-151,8.87,-35,.49,HONEY)]
    for x,y,q,angle,size,color in fan_a:
        small_fan(b,x,y,q,angle,size,color)
    # A red keeper loop, folded into a bow around the two petioles.
    trace(b,curve((-7,-158),(74,86),(-49,270),(115,354)),10,9.75,RED,1.64)
    trace(b,arc(94,351,33,23,-67,264),9,10.81,RED,1.68)
    twine=rig.part("Tassel",b,(0,-184,-12.3))
    for sign in [-1,1]:
        with place(twine,sx=sign):
            cut(twine,[(0,-5),(53,49),(115,54),(130,0),(88,-42)],0,VINE,1.68)
            facet(twine,[(0,-5,1.91),(53,49,2),(115,54,3.6)],RED)
            cut(twine,[(0,0),(35,-137),(66,-111),(99,-125),(58,-5)],1.71,RED)
            trace(twine,[(33,-33),(55,-90)],5,2.87,HONEY)
    pin(twine,0,0,3.64,24)
