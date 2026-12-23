"""Last-light study lamp, moving reading ribbon, brass clock and glasses."""
from __future__ import annotations

from math import cos, sin

from craft import Book, Part
from north_margin_fold import Spread
from north_margin_stock import (
    AQUA, BLUE, CORE, CYAN, GOLD, HONEY, INK, IVORY, KRAFT, MILK, NAVY, OAT, PINE, RED,
    RUST, SUN, TEAL, arc, cut, curve, facet, gleam, oval, pin, place, rect, trace,
)

TWILIGHT = "263956"
COBALT = "2d577d"
GLASS = "4b829f"
COPPER = "b76237"
WOOD = "79432c"
DARK = "192c45"
RUBY = "8b313b"


def windows(p: Part, side: int) -> None:
    with place(p, sx=side):
        panel=[(46,-556),(1401,-556),(1432,-523),(1432,563),(1406,589),(46,589)]
        cut(p, panel, .86, TWILIGHT, 1.43)
        # Five sheets of dusk, punched down to the wainscot.
        cut(p, [(48,211),(1403,465),(1403,-130),(48,-130)], 2.38,COBALT)
        cut(p, [(48,93),(1403,254),(1403,-130),(48,-130)], 3.53,GLASS)
        if side>0:
            oval(p,616,348,96,96,3.75,HONEY,1.13,n=32,grade="Lamplight")
            oval(p,649,372,83,83,4.91,COBALT,1.15,n=32)
        for i in range(15):
            x = 97+(271*i)%1110
            y = 215+(113*i)%335
            if side<0 or abs(638-x)>122:
                if i%4==0:
                    gleam(p,x,y,4.91,15+(i%3)*6, GOLD)
                else:
                    oval(p,x,y,6,6,4.85,MILK,.7,n=9,grade="Lamplight")
        for j in range(13):
            x = 46+j*94
            rows = 2+((j*7)%4)
            rect(p,x,-93,96,54+rows*38,4.67, [DARK,BLUE,PINE][j%3], 1.74)
            for k in range(rows):
                for ix in range(2):
                    color = [GOLD, GLASS, SUN, BLUE, GLASS][(ix+3*k+j)%5]
                    rect(p,x+16+ix*39,-61+k*38,19,20,6.44,color,.85,
                         grade="Lamplight" if color in (GOLD,SUN) else "Card")
        for x in [57,390,840,1198]:
            rect(p,x,-130,21,715,7.45, DARK,1.17)
            rect(p,x+3,-109,4,679,8.68, GLASS,.82)
        for y in [-103,189,514]:
            rect(p,46,y,1237,18,7.49,NAVY,1.49)
            rect(p,56,y+9,1222,3,9,GLASS,.6)
        # Stacked books at the edge of the dark window.
        rect(p,1199,-198,223,757,6.12,WOOD,2.86)
        for row in range(3):
            y = -87+211*row
            rect(p,1201,y,216,14,9.03,CORE,.96)
            for i in range(5):
                height=126+((i*31+row*27)%54)
                x=1209+40*i
                color=[RED,TEAL,OAT,BLUE,RUBY][(i+row)%5]
                rect(p,x,y+15,35,height,9.38,color,1.26)
                for h in [33,height-7]:
                    rect(p,x+3,y+h,29,5,10.66,HONEY,.85)
        # A fan of planks in dark cherry and vellum.
        cut(p,[(46,-105),(1431,-105),(1431,-517),(1396,-551),(46,-551)],
            9.49, WOOD,1.27)
        for i in range(5):
            y = -153-i*82
            trace(p,[(57,y),(1412,y)],7.5,10.85,DARK,.72)
            for k in range(3):
                x = 116+k*401+(i%3)*42
                trace(p, curve((x,y-30),(x+76,y-6),(x+115,y-48),(x+241,y-21)),
                    4.54,10.97,COPPER,.62)
        cut(p,[(46,-144),(88,-133),(897,-405),(57,-389)],11.65,"b57342",1.08)
        cut(p,[(50,-171),(367,-305),(50,-332)],12.98,OAT,.81)
        gleam(p,534,-406,11.86,20)


def desk(p: Part) -> None:
    cut(p,[(-369,-51),(360,-51),(412,-244),(364,-295),(-359,-295),(-413,-250)],
        5.97,DARK,2.87)
    cut(p,[(-366,-51),(355,-51),(402,-239),(-398,-239)], 9.03,CORE,1.56)
    rect(p,-377,-268,753,16,9.13,COPPER,1.44)
    rect(p,-337,-285,685,8,9.18,GOLD,1.63)
    for s in [-1,1]:
        with place(p,sx=s):
            cut(p, [(306,-256),(350,-257),(341,-373),(293,-376)], 9.01,WOOD,2.23)
            rect(p,301,-365,9,79,11.28,CORE,1.03)
            rect(p,286,-381,67,17,11.29,GOLD,1.47)
    oval(p,-242,-88,109,41,11.04,INK,1.92)
    oval(p,-242,-79,106,37,12.95,SUN,1.64)
    oval(p,-242,-73,79,25,14.62,GOLD,1.33,grade="Gold")


def joint(p: Part, a: tuple[int,int], b: tuple[int,int], w: int) -> None:
    trace(p,[a,b],w,0,INK,1.53)
    trace(p,[a,b],w*.77,1.55,KRAFT,1.46)
    trace(p,[a,b],w*.34,3.06,GOLD,1.19,grade="Gold")


def lamp(rig: Spread) -> None:
    # A folded two-segment arm and a counter-turning shade.
    arm=rig.part("Shoulder",rig.tray,(-242,-66,-9.76))
    joint(arm,(0,0),(-77,374),49)
    pin(arm,0,0,4.32,34)
    elbow=rig.part("Elbow",arm,(-77,374,-6.65))
    joint(elbow,(0,0),(344,169),37)
    pin(elbow,0,0,4.36,33)
    head=rig.part("Shade",elbow,(344,169,-3.7))
    pin(head,0,0,4.34,24)
    # This translucent fan is behind the hardcover when the arm descends.
    cut(head,[(-51,-119),(51,-119),(216,-575),(-221,-575)],-3.8,"ffcb56",.32,
        grade="Frost",edge=HONEY)
    cut(head,[(-17,-120),(21,-120),(83,-551),(-102,-551)],-3.45,"ffd173",.25,
        grade="Frost",edge=SUN)
    for i in [-1,1]:
        with place(head,sx=i):
            trace(head,[(51,-132),(188,-518)],4.86,-3.16, GOLD,.19)
    shape=[(-191,-144),(-172,-83),(-120,-37),(-44,-14),(-36,6),(39,6),
           (45,-14),(129,-43),(177,-93),(193,-144)]
    cut(head,shape,0, PINE,2.5)
    cut(head,[(-181,-136),(-157,-82),(-109,-41),(-30,-21),(33,-20),
              (112,-47),(162,-90),(178,-136)],2.52,TEAL,1.47)
    facet(head,[(-171,-136,4),(-122,-52,4),(-64,-32,6)],AQUA)
    facet(head,[(-171,-136,4),(-64,-32,6),(-6,-135,4)],"349d91")
    trace(head,[(-121,-72),(-89,-49),(-43,-37)],7.4,6.12,CYAN)
    cut(head,[(-44,-6),(-42,16),(40,16),(43,-10)],4.19,SUN,1.32,grade="Gold")
    rect(head,-192,-151,386,24,4.18,GOLD,1.38,grade="Gold")
    oval(head,0,-161,59,31,2.35,HONEY,1.81,grade="Lamplight")
    oval(head,0,-156,45,23,4.18,MILK,1.67,grade="Lamplight")
    for x,y in [(-85,-237),(65,-316),(-55,-371)]:
        cut(head,[(x,y+19),(x+10,y),(x,y-19),(x-10,y)],-3.11,IVORY,.22)


def volume(rig: Spread) -> None:
    p = rig.tray
    # Central book opened across a warm, gilt-edged spine.
    with place(p,37,-145):
        for s in [-1,1]:
            with place(p,sx=s):
                cut(p,[(0,-100),(0,61),(200,114),(269,101),(316,-64),(138,-66)],
                    17.52, DARK,2.36)
                cut(p,[(0,-84),(2,69),(166,108),(239,99),(277,-43),(97,-42)],
                    19.95, OAT,1.63)
                cut(p,[(0,-68),(0,77),(147,122),(229,108),(271,-22),(124,-26)],
                    21.68, IVORY,1.48)
                facet(p,[(0,-67,23.29),(0,77,23.39),(158,121,26.4)],MILK,2)
                facet(p,[(0,-67,23.29),(158,121,26.4),(140,-25,24.21)],HONEY,1)
                facet(p,[(158,121,26.4),(231,108,23.32),(268,-22,23.33)],MILK,1.5)
                for j,w in enumerate([114,133,122,78]):
                    y=52-22*j
                    trace(p,[(48+j*3,y),(98,y+14),(43+w,y+26)],4.82,26.5,CORE)
                trace(p,[(26,-77),(118,-50),(284,-45)],5,21.41,KRAFT)
        trace(p,[(0,71),(0,-72)],8.2,25.6,KRAFT,1.4)
        pin(p,0,-82,26.03,13)
    ribbon=rig.part("Ribbon",p,(102,-105,-29.25))
    cut(ribbon,[(-23,11),(23,12),(34,-241),(0,-213),(-30,-241)],0,RUST,1.61)
    cut(ribbon,[(-20,7),(18,9),(28,-228),(0,-206),(-23,-229)],1.65,RED,1.74)
    cut(ribbon,[(-20,6),(5,6),(1,-206),(-22,-229)],3.49,"f86638")
    gleam(ribbon,1,-163,4.62,19)
    trace(ribbon,[(-17,-37),(-18,-121)],3.54,4.68,HONEY)
    pin(ribbon,0,0,4.43,11)


def pile(p: Part, x: float, y: float, q: float, colors: list[str]) -> None:
    for i,ink in enumerate(colors):
        w=449+int(44*cos(i*2.3))
        with place(p,x-w*.5+sin(i*7)*28,y+74*i,q+i*.43):
            cut(p,[(0,0),(w,0),(w,72),(0,72),(-16,53),(-16,16)],0,ink,2.31)
            rect(p,49,13,w-54,46,2.46,IVORY,1.43)
            rect(p,27,5,11,61,2.86,GOLD,1.21)
            for j in range(3):
                trace(p,[(112+j*48,23+j*11),(w-20,23+j*11)],3.39,3.91,CORE)


def spectacles(p: Part) -> None:
    for sign in [-1,1]:
        with place(p,sx=sign):
            trace(p,[(177,-29),(256,44),(193,119),(66,98)],14,8.9,INK,1.39)
            oval(p,103,-19,93,75,10.39,GLASS,1.02,n=28,grade="Frost")
            trace(p,arc(103,-19,91,73,0,360,30),15,11.53,INK,1.21)
            trace(p,arc(103,-19,91,73,19,143,15),5.7,12.78,GOLD,1.11)
            trace(p,[(81,-55),(131,13)],10.74,13.07,CYAN)
            trace(p,[(109,-57),(153,1)],5.17,13.14,MILK)
    trace(p,[(-17,-7),(0,8),(17,-7)],14,12.45,INK)


def clock(rig: Spread) -> None:
    p=rig.b
    pile(p,0,-291,4.9,[RUBY,TEAL,NAVY])
    for s in [-1,1]:
        with place(p,sx=s):
            cut(p,[(72,-18),(109,0),(138,-64),(69,-64)],9.44,KRAFT,1.44)
            cut(p,[(82,233),(170,151),(214,199),(183,240),(133,266)],8.07,SUN,1.74)
            trace(p,[(80,227),(171,151)],12,9.99,INK)
    oval(p,0,94,183,183,8.74,INK,2.41,n=44)
    oval(p,0,94,169,169,11.18,SUN,1.5,n=44)
    oval(p,0,94,148,148,12.75,IVORY,1.19,n=44)
    for i in range(12):
        with place(p,0,94,14,angle=30*i):
            rect(p,-6,107 if i%3==0 else 121,12,29 if i%3==0 else 15,0,INK)
    minute=rig.part("Minute",p,(0,94,-15.51))
    hour=rig.part("Hour",p,(0,94,-17.11))
    cut(minute,[(-8,-24),(8,-24),(6,113),(0,125),(-6,113)],0,RED,1.43)
    cut(hour,[(-11,-7),(11,-7),(10,77),(0,92),(-10,77)],0,NAVY,1.52)
    pin(hour,0,0,1.62,15.1)


def make_light(book: Book) -> None:
    rig=Spread(book,3,NAVY)
    windows(rig.left,-1)
    windows(rig.right,1)
    desk(rig.tray)
    lamp(rig)
    volume(rig)
    pile(rig.a,-9,-284,4.9,[NAVY,RED,TEAL,BLUE])
    with place(rig.a,0,57,angle=-12):
        spectacles(rig.a)
    gleam(rig.a,-148,165,12.11,28)
    clock(rig)
