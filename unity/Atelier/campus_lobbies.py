"""Different folded accents for each study hall, dining counter and student home."""
from __future__ import annotations

from typing import TYPE_CHECKING

from campus_detail import canopy_tag
from campus_seminars import BINDING, MINT, valley
from craft import CREAM, NAVY, CORE, GOLD, CUT, RED, SHADOW, KRAFT, PALE
from joinery import wall, SPINES

if TYPE_CHECKING:
    from campus_rooms import Room


def letters(room: Room, w: float) -> None:
    """Five rows of brass slots, with returned letters peeking through."""
    p = room.p
    step = w/6
    for j in range(5):
        for i in range(6):
            a = (i-2.5)*step
            h = .422+j*.352
            wall(p,a,h,-.242,step-.044,.319,.036,("df9b5b","c8824e")[(i+j)%2],edge=SHADOW)
            wall(p,a,h+.035,-.252,step*.6,.035,.011,SHADOW)
            p.oval((a,h-.068,-.258),.027,.027,.013,GOLD,"Gold",n=6)
            if (i+j*11)%12==0:
                p.cut([(a-.101,h+.029),(a+.108,h+.029),(a+.106,h+.136),(a-.074,h+.136)],
                      -.272,.018,CREAM,"Book",CORE)


def noticeboard(room: Room, w: float) -> None:
    """A shared shelf and a week of reading cards for the spring hall."""
    p = room.p
    wall(p,0,1.514,-.23,w-.14,1.325,.024,"b16b41",edge=CORE)
    for row in range(2):
        for j in range(6):
            u, v = (j-2.5)*(w-.21)/6, 1.183+row*.65
            hue = (PALE,MINT,"ffd37e","ffc4bf")[(j+row)%4]
            p.cut([(u-.2,v-.256),(u+.124,v-.256),(u+.2,v-.18),(u+.2,v+.26),
                   (u-.2,v+.26)],-.246,.016,hue,"Book",CORE)
            p.cut([(u+.124,v-.256),(u+.124,v-.18),(u+.20,v-.18)],-.25,.016,CUT)
            p.oval((u,v+.2,-.265),.031,.031,.019,RED,n=7)
            for k in range(3):
                wall(p,u-.019*k,v+.046-k*.075,-.253,.262-k*.037,.023,.007,NAVY)
    for j in range(24):
        u = (j-11.5)*(w-.25)/24
        h = room.rng.uniform(.29,.456)
        wall(p,u,.24+h/2,-.254,(w-.25)/24-.009,h,.047,SPINES[(7*j)%len(SPINES)])
        wall(p,u,.329,-.264,.094,.035,.01,PALE)
    wall(p,0,.2,-.271,w-.04,.079,.065,KRAFT)


def riverside(room: Room, width: float) -> None:
    """A deep paper window behind the reading table, on the river page."""
    p = room.p
    w = width-.17
    wall(p,0,1.261,-.224,w,1.794,.018,"255474")
    room.p.local((0,1.276,room.z-.496),scale=(w/2.57,1.36,1.62))
    valley(p)
    room.turn(0,room.z-.272)
    for side in (-1,1):
        wall(p,side*(w-.074)/2,1.261,-.261,.074,1.792,.037,KRAFT)
        wall(p,0,1.26+side*.869,-.262,w-.155,.057,.038,KRAFT)
    for j in range(3):
        x = (j-1)*.813
        wall(p,x,1.926,-.231,.361,.033,.007,CUT)
        wall(p,x+.152,1.86,-.231,.267,.024,.007,CREAM)


def parcels(room: Room, width: float) -> None:
    """A run of open pigeonholes. The little stamped parcels stay on the shelf."""
    p = room.p
    w = width-.15
    wall(p,0,1.18,-.218,w,1.998,.012,"603c35")
    for i in range(5):
        wall(p,(-.5+.25*i)*w,1.18,-.272,.048,2.039,.054,"cf8448")
    for j in range(4):
        y = .21+.646*j
        for i in range(4):
            x = (i-1.5)*w/4
            wall(p,x,y,-.271,w/4-.049,.047,.053,"d3915a")
            if j==3 or (i+j)%4==0:
                continue
            h = room.rng.uniform(.242,.481)
            a = room.rng.uniform(.356,.68)
            box = ("efa860",CREAM,"af653c",MINT)[(2*i+j)%4]
            wall(p,x,y+.024+h*.5,-.252,a,h,.034,box,edge=CORE)
            wall(p,x-a*.092,y+.024+h*.5,-.26,.075,h,.008,KRAFT)
            wall(p,x+a*.208,y+.094,-.261,.082,.071,.009,PALE)


def hall(room: Room) -> None:
    p = room.p
    site = room.site.id
    dye = BINDING[site]
    z = room.z
    w = min(room.x*.395,3.46)
    room.turn(0,z-.272)
    p.slab((0,1.158,0),(w,2.303,.413),dye,"Kraft","8e5836")
    room.solid(0,-.034,w,.484,2.36)
    designs = {"House3":letters,"House5":noticeboard,"House7":parcels,"WangjiangHall":riverside}
    designs[site](room,w)
    p.slab((0,2.354,.009),(w+.093,.087,.515),KRAFT,"Kraft",CORE)
    for side in (-1,1):
        p.slab((side*w*.321,2.589,.021),(.061,.382,.071),KRAFT)
        p.beam((side*w*.321,2.586,0),(side*w*.321,2.586,-.265),.037,KRAFT)
    canopy_tag(room.book,p,"Hall"+site,(0,2.618,z-.572),w-.111,.414,dye)
    room.turn(0,0)


def valance(room: Room, width: float) -> None:
    """Scalloped fronts at the old canteens and scored fins in the new halls."""
    p = room.p
    site = room.site.id
    dye = BINDING[site]
    room.turn(0,room.z-.68)
    if site in ("EastFood","WestCanteen"):
        count = max(7, int(width/.55))
        step = width/count
        for i in range(count):
            x = (i+.5)*step-width/2
            a, b = x-step*.49, x+step*.49
            p.cut([(a,2.604),(a,2.778),(b,2.778),(b,2.604),(x,2.531)],
                  -.594,.0375,dye if i%2 else CREAM,"Book",CORE)
            p.slab((x,2.68,-.483),(.038,.151,.148),KRAFT)
        wall(p,0,2.815,-.548,width+.093,.074,.123,KRAFT,edge=GOLD)
        for side in (-1,1):
            p.rod((side*width*.38,2.852,-.477),(side*width*.38,3.535,-.477),.015,NAVY,n=6)
    else:
        wall(p,0,2.71,-.578,width+.046,.211,.04,dye,edge=CORE)
        for side in (-1,1):
            p.slab((side*width*.38,2.662,-.501),(.06,.188,.095),KRAFT)
        for i in range(23):
            x = (i-11)*width/23
            p.cut([(x-.101,2.636),(x-.02,2.78),(x+.101,2.78),(x+.02,2.636)],
                  -.594,.016,CREAM if i%2 else GOLD,"Book",CORE)
    room.turn(0,0)
