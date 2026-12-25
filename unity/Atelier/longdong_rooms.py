"""Small rooms for Longdong, each with an open aisle back to the door."""
from __future__ import annotations

from math import cos, sin, tau

from campus_detail import canopy_tag
from campus_plan import Plot
from campus_rooms import Room
from craft import Book, Part, CORE, CUT, GOLD, KRAFT, NAVY, RED, TEAL
from fixtures import open_book

WHITE = "fff3d6"
SAND = "edc889"
RUSSET = "a74532"


def nameplate(room: Room, key: str, y: float=2.85, span: float=3.84) -> None:
    canopy_tag(room.book,room.p,"Ld"+key,(0,y,room.z-.389),span,.467,NAVY)


def probability(room: Room) -> None:
    """A Galton board. Each successive row of pins creates one more channel."""
    p=room.p
    nameplate(room,"Math",3.05)
    room.turn(0,room.z-.68)
    room.solid(0,0,5.7,.91,2.68)
    p.slab((0,1.36,0),(5.68,2.641,.49),TEAL,"Book",KRAFT)
    for side in (-1,1):
        p.slab((side*2.791,1.359,-.266),(.109,2.67,.375),KRAFT,"Kraft",CUT)
    for j in range(6):
        for k in range(j+1):
            x=(k-.5*j)*.702
            p.oval((x,2.56-.219*j,-.351),.064,.064,.119,WHITE,"Card",9)
    for j,count in enumerate((1,2,4,8,5,2,1)):
        x=(j-3)*.702
        p.slab((x-.351,.671,-.313),(.031,1.21,.186),GOLD)
        for k in range(count):
            p.oval((x,.164+.14*k,-.393),.177,.064,.159,("f5aa3e","ed7562")[k%2],"Origami",8)
    p.slab((2.457,.671,-.313),(.031,1.21,.186),GOLD)
    p.slab((0,.066,-.265),(5.54,.102,.44),SAND,"Kraft",CUT)
    for side in (-1,1):
        room.table(side*2.54,-.43,2.63,"desk")
        room.chair(side*2.54,-1.37,180)
        room.chair(side*2.54,.53)


def courtroom(room: Room) -> None:
    p=room.p
    nameplate(room,"Law",2.54,4.96)
    room.turn(0,room.z-1.872)
    p.slab((0,.087,0),(8.12,.157,3.54),KRAFT,"Kraft",CORE)
    room.solid(0,0,8.12,3.54,.166,"Deck")
    room.solid(0,-.71,6.56,.816,1.296,"Table")
    p.slab((0,.704,-.71),(6.51,1.108,.67),"893d2d","Book",KRAFT)
    p.slab((0,1.248,-.71),(6.56,.097,.816),RUSSET,"Kraft",GOLD)
    for j in range(-4,5):
        p.slab((.706*j,.73,-1.056),(.61,.83,.036),"ad5c37","Kraft",GOLD)
    # Three high bench backs, a block and a gavel.
    for x in (-1.85,0,1.85):
        p.slab((x,1.111,.523),(.834,1.886,.189),NAVY,"Kraft",SAND)
        p.slab((x,2.048,.523),(.917,.072,.21),GOLD)
        room.solid(x,.52,.941,.687,2.1,"Seat")
    p.disc((0,1.372,-.71),.203,.073,GOLD,n=12)
    p.rod((0,1.466,-.84),(0,1.466,-.58),.097,KRAFT,n=8)
    p.rod((0,1.469,-.715),(.467,1.385,-.715),.033,NAVY,n=8)
    for sign in (-1,1):
        for z in (-.18,-2.54):
            room.table(sign*2.67,z,2.7,"desk")
            for j in (-1,1):
                room.chair(sign*2.67+j*.674,z-.867,180)


def town(room: Room) -> None:
    """A management sand table with a river, two bridges and a removable green plot."""
    p=room.p
    nameplate(room,"Sand")
    room.turn(0,1.86)
    room.solid(0,0,5.5,3.27,1.32,"Table")
    for x in (-2.43,2.43):
        for z in (-1.38,1.38):
            p.slab((x,.417,z),(.23,.792,.23),KRAFT)
    p.slab((0,.795,0),(5.5,.177,3.27),NAVY,"Book",KRAFT)
    p.slab((0,.895,0),(5.32,.034,3.08),"9eb86e","Leaf",WHITE)
    p.slab((0,.929,0),(5.32,.03,.51),"54b6bf","Washi")
    for x in (-1.76,1.76):
        p.slab((x,.966,0),(.282,.05,3.05),WHITE,"Card",SAND)
    for j in range(7):
        for side in (-1,1):
            x,z=(j-3)*.739,side*.89
            if j==3 and side<0:
                for k in (-1,0,1):
                    p.rod((x+k*.19,.91,z),(x+k*.19,1.25,z),.126,TEAL,"Leaf",6,.014)
                continue
            h=.151+.081*((j*2+side)%4)
            p.slab((x,.913+h*.5,z),(.497,h,.735),WHITE,"Kraft",KRAFT)
            p.slab((x,.943+h,z),(.511,.079,.772),(RED,GOLD,TEAL)[j%3])
    for side in (-1,1):
        for z in (-2,.55,3.15):
            room.table(side*4.226,z,2.17,"screen")
            room.chair(side*4.226,z-.902,180)


def counter(room: Room) -> None:
    p=room.p
    nameplate(room,"Letter")
    room.turn(0,room.z-.44)
    room.solid(0,0,6.48,.78,2.41)
    p.slab((0,1.21,0),(6.48,2.39,.74),TEAL,"Kraft",KRAFT)
    for i in range(9):
        for j in range(4):
            x=(i-4)*.71
            y=.337+j*.561
            p.slab((x,y,-.384),(.672,.526,.054),(SAND,WHITE,"f4b770")[(i+j)%3],"Kraft",CUT)
            p.slab((x,y+.132,-.417),(.437,.039,.025),NAVY)
            if (i*2+j)%5==0:
                p.slab((x,y+.059,-.441),(.382,.139,.034),WHITE)
                p.stroke([(x+a,y+b,-.461) for a,b in ((-.19,.115),(0,.026),(.19,.115))],.016,RED)
    for side in (-1,1):
        room.table(side*2.66,0,2.221,"desk")
        room.chair(side*2.66,.881)


def exhibition(room: Room) -> None:
    p=room.p
    nameplate(room,"Art" if room.site.room=="club" else "Gallery")
    for side in (-1,1):
        x=side*room.x*.596
        room.turn(x,.48)
        p.slab((0,.543,0),(1.656,1.073,1.551),RUSSET,"Kraft",CUT)
        p.slab((0,1.101,0),(1.736,.106,1.638),SAND,"Book",GOLD)
        room.solid(0,0,1.74,1.647,1.33,"Table")
        p.local((x,1.163,.48),(0,-19*side,0))
        open_book(p,1.12,NAVY,False)
        room.turn(x,room.z-.33)
        p.slab((0,1.62,0),(2.689,2.34,.145),TEAL,"Book",CORE)
        room.solid(0,0,2.691,.248,2.8)
        for k in range(4):
            u=(k%2-.5)*1.237
            y=.646+(k//2)*1.014
            p.slab((u,y+.395,-.109),(1.084,.878,.097),WHITE,"Kraft",GOLD)
            p.slab((u,y+.653,-.173),(.757,.126,.036),(RED,GOLD)[k%2])
            for j in range(3):
                p.slab((u-.028*j,y+.43-.112*j,-.17),(.847-.068*j,.052,.029),NAVY)
    if room.site.room=="club":
        room.turn(0,0)
        p.stroke([(-4.8,3.17,1.37),(0,2.77,1.37),(4.8,3.17,1.37)],.026,KRAFT)
        for j in range(-7,8):
            x=j*.562
            y=2.77+abs(x)/12
            p.cut([(x-.227,y),(x+.227,y),(x,y-.322)],1.365,.023,(TEAL,GOLD,RED,WHITE)[j%4])


def lecture(room: Room) -> None:
    """Three stepped rows of seating. Keep the centre aisle at the entrance level."""
    p=room.p
    nameplate(room,"Stage")
    p.slab((0,1.54,room.z-.135),(7.78,1.77,.129),NAVY,"Book",TEAL)
    for i in range(4):
        p.slab((-.94,1.97-i*.271,room.z-.216),(3.76-.48*i,.052,.052),WHITE)
        p.slab((1.83+i*.374,1.203+i*.121,room.z-.226),(.247,.624+i*.212,.079),
               (GOLD,RED,WHITE,TEAL)[i])
    for side in (-1,1):
        x=side*3.25
        for j in range(3):
            z=.794-j*1.29
            level=.144*(j+1)
            p.slab((x,level/2,z),(4.081,level,1.29),KRAFT,"Kraft",SAND)
            room.solid(x,z,4.081,1.29,level,"Deck")
            p.slab((x,level+.72,z+.35),(3.886,.091,.444),TEAL,"Kraft",CUT)
            room.solid(x,z+.35,3.886,.444,.77,"Table",level)
            for i in range(-2,3):
                u=x+i*.752
                p.slab((u,level+.401,z-.226),(.617,.111,.471),RUSSET,"Book",KRAFT)
                p.slab((u,level+.721,z-.464),(.617,.567,.068),RUSSET,"Book",KRAFT)
                p.slab((u,level+.183,z-.23),(.155,.366,.252),NAVY)
                p.slab((u,level+.363,z+.35),(.064,.718,.269),NAVY)
                room.solid(u,z-.226,.617,.541,1.02,"Seat",level)


def lesson(room: Room) -> None:
    room.classroom()
    nameplate(room,{"class":"Class","studio":"Lab"}[room.site.room])
    p=room.p
    # Chalked curves and a pie diagram on the two classroom boards.
    x=max(1.96,room.x*.53)
    z=room.z-.142
    for j in range(3):
        p.stroke([(-x+.088*(i-11),1.39+.281*sin(i*.32+j*.79)+.14*j,z) for i in range(23)],
                 .029,(SAND,WHITE,"83d6d6")[j])
    p.oval((x,1.48,z),.49,.49,.032,WHITE,n=24)
    for i,dye in enumerate((GOLD,RED,TEAL)):
        a,b=(0,.19,.58,1)[i:i+2]
        points=[(x+.462*cos((a+(b-a)*j/10)*tau),1.48+.462*sin((a+(b-a)*j/10)*tau)) for j in range(11)]
        p.cut([(x,1.48),*points],z-.021,.022,dye)


def furnish(book: Book, site: Plot, root: Part) -> None:
    room=Room(book,site,root)
    room.mat()
    if site.room=="stacks":
        room.library()
        room.shelf(0,room.z-.34,7.1,rows=5)
        nameplate(room,"Book",2.665,4.56)
    elif site.room=="basket":
        room.gym()
        nameplate(room,"Score",4.05)
    elif site.room=="lounge":
        room.lounge()
        if site.form=="admin":
            nameplate(room,"School")
    elif site.room=="canteen":
        room.canteen()
    else:
        draw={"lecture":lecture,"studio":lesson,"class":lesson,"courtroom":courtroom,"math":probability,
              "management":town,"post":counter,"club":exhibition,"exhibit":exhibition}
        draw[site.room](room)
