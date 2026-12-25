"""Cabinets, reading rooms, examination desks and a teaching loom in Donglu."""
from __future__ import annotations

from math import cos, sin, tau

from campus_detail import canopy_tag
from campus_life import service
from campus_plan import Plot
from campus_rooms import Room
from craft import CORE, CREAM, GOLD, KRAFT, NAVY, RED, TEAL, Book, Part, Y, Z
from donglu_arch import BLUE, CINNABAR, JADE, LACQUER
from fixtures import open_book
from garden import blossom
from north_stock import DESK
from ynu_arch import IVY, LIME, SLATE, STONE
from ynu_rooms import clinic, optics, stage, study, teahouse


def title(r: Room, span: float = 3.81, y: float = 2.831, z: float = .393) -> None:
    canopy_tag(r.book,r.p,"DlRoom"+r.site.id,(0,y,r.z-z),span,.527,LACQUER)


def case(r: Room, x: float, z: float, w: float, d: float, h: float) -> None:
    r.turn(x,z)
    r.solid(0,0,w,d,h,"Table")
    p=r.p
    p.slab((0,.453,0),(w-.144,.86,d-.093),"985033","Kraft",CORE)
    p.slab((0,.918,0),(w,.117,d),LIME,"Kraft",CORE)
    p.slab((0,.991,0),(w*.957,.04,d*.931),IVY,"Book",GOLD)


def history(r: Room) -> None:
    """The bronze tablet sits between two timber stair returns. No implied upper-floor exit."""
    p=r.p
    z=r.z
    p.slab((0,1.73,z-.154),(5.36,3.447,.268),"854329","Kraft",CORE)
    p.slab((0,1.479,z-.327),(2.164,2.274,.111),"c38635","Gold",KRAFT)
    p.slab((0,1.479,z-.393),(1.964,2.094,.057),"914f27","Kraft")
    r.solid(0,z-.183,5.357,.454,3.458)
    for j in range(15):
        for i in range(13-(3*j%7 if j in (0,1,7,14) else 0)):
            p.slab(((j-7)*.113,2.349-.141*i,z-.433),(.063,.088,.023),GOLD,"Gold")
    title(r,3.75,2.993,.446)
    for side in (-1,1):
        r.turn(0,0)
        for j in range(10):
            x=side*(2.859+j*.342)
            y=.212*(j+1)
            p.slab((x,y/2,z-1.274),(.343,y,2.283),"b47344","Kraft","733d2a")
            p.slab((x,y+.027,z-1.274),(.36,.062,2.317),"dd965d","Kraft",CORE)
            p.rod((x,y,z-2.331),(x,y+.806,z-2.331),.046,LACQUER,"Kraft",6)
        r.solid(side*4.396,z-1.274,3.442,2.31,2.189)
        p.beam((side*2.746,.961,z-2.331),(side*6.107,3.035,z-2.331),.105,LACQUER,"Book")
        p.slab((side*6.553,1.092,z-1.274),(.945,2.184,2.289),"975936","Kraft",CORE)
        r.solid(side*6.553,z-1.274,.952,2.29,2.184)
        for j in range(3):
            x=side*(8.451+j*3.896)
            r.shelf(x,z-.337,3.397,0,5)
            case(r,x,.18,2.674,1.312,1.627)
            for k in range(4):
                # Four folded letters with their envelopes held open.
                u=(k-1.5)*.58
                p.slab((u,1.061,.063),(.478,.069,.538),STONE,"Book",CREAM)
                p.cut([(u-.213,1.091),(u,1.357),(u+.213,1.091)],.302,.024,LIME,"Kraft")
                p.oval((u,1.14,.283),.047,.047,.013,RED,"Book",9)
            p.slab((0,1.303,-.621),(2.642,.524,.019),"b2dfdf","Cellophane")
        for x in (3.476,6.7):
            study(r,side*x,-1.619,"lamp",2.468)


def speech(r: Room) -> None:
    p=r.p
    z=r.z-1.411
    p.slab((0,.098,z),(14.218,.176,2.618),"ac5331","Kraft",GOLD)
    r.solid(0,z,14.218,2.618,.186,"Deck")
    p.slab((0,1.723,z+1.153),(6.96,3.219,.174),"702b20","Book",CORE)
    r.solid(0,z+1.153,6.96,.187,3.31)
    for i in range(-12,13):
        p.slab((i*.268,1.728,z+.984),(.086,3.073,.171),CINNABAR,"Book")
    title(r,4.43,2.658,.59)
    r.turn(0,z-.098)
    r.solid(0,0,2.014,.888,1.259,"Table")
    p.slab((0,.704,0),(1.822,1.05,.776),"92402c","Kraft",CORE)
    p.slab((0,.731,-.405),(1.61,.754,.059),LACQUER,"Kraft",GOLD)
    p.slab((0,1.245,0),(2.014,.111,.888),"be7b46","Kraft",CORE)
    p.rod((.718,1.302,-.205),(.718,1.526,-.205),.083,LIME,"Card",10,.095)
    p.disc((.718,1.527,-.205),.081,.008,"74b8be","Frost",10)
    for side in (-1,1):
        p.rod((.704*side,1.291,.19),(.471*side,1.719,.098),.023,NAVY,n=6)
        p.rod((.471*side,1.719,.113),(.39*side,1.751,-.073),.064,SLATE,n=8)
    p.local((0,1.306,z-.091),(0,173,0))
    open_book(p,.646,LIME)
    for side in (-1,1):
        for i in range(4):
            u=side*(3.742+i*1.572)
            r.turn(u,z+1.07)
            p.rod((0,0,0),(0,3.47,0),.113,LACQUER,"Book",10)
            r.solid(0,0,.243,.243,3.477)
            if i%2:
                continue
            p.rod((0,2.588,-.496),(0,3.462,-.496),.024,GOLD,"Gold",6)
            p.rod((0,2.456,-.496),(0,2.997,-.496),.264,RED,"Lamplight",8,.316)
            for h in (2.477,3.029):
                p.disc((0,h,-.496),.281,.058,GOLD,"Gold",8)
        for j in range(3):
            for k in range(5):
                r.chair(side*(1.547+k*1.319),.77-j*1.632,180)


def cells(r: Room) -> None:
    """Two loose planks, a water pot, an ink stone and a brush at each station."""
    p=r.p
    title(r)
    for side in (-1,1):
        for i in range(4):
            x=side*(1.869+i*1.751)
            r.turn(x,1.431)
            r.solid(0,0,1.713,2.756,2.558)
            p.slab((0,1.269,1.247),(1.733,2.518,.149),"dfbc88","Kraft",CORE)
            p.slab((side*.821,1.311,0),(.137,2.581,2.694),"c5834d","Kraft",CORE)
            p.slab((0,2.542,-1.251),(1.733,.144,.174),LACQUER,"Book",GOLD)
            for y,z in ((.421,-.582),(.864,.411)):
                p.slab((0,y,z),(1.624,.097,.714),"8b4932","Kraft",CORE)
            p.slab((-.12,.933,.424),(.722,.012,.53),CREAM,"Washi")
            p.slab((.451,.942,.278),(.231,.071,.209),SLATE)
            p.rod((.428,.919,.587),(.428,1.131,.587),.104,JADE,"Kraft",9,.111)
            for j in (-1,1):
                p.rod((.429,1.083,.587),(.447+j*.103,1.471,.583),.018,KRAFT,n=6)
            for j in range(3):
                p.slab((-.297+j*.123,.943,.462),(.017,.005,.337),NAVY,"Book")


def loom(r: Room) -> None:
    """Two heddles, an open shed and a shuttle, with a short piece of finished cloth."""
    p=r.p
    case(r,0,1.149,4.171,2.349,2.971)
    for j in (-1,1):
        x=j*1.563
        for side in (-1,1):
            p.slab((x,1.858,side*.769),(.161,1.689,.148),KRAFT,"Kraft",CORE)
        p.slab((x,2.713,0),(.188,.166,1.814),LACQUER,"Kraft",CORE)
        p.beam((x,1.109,.868),(x,2.681,-.845),.104,"954022","Kraft")
        p.rod((-1.814,1.543,j*.762),(1.814,1.543,j*.762),.132,"be7744","Kraft",10)
        p.rod((-1.676,2.708,j*.224),(1.676,2.708,j*.224),.079,KRAFT,n=8)
    for i in range(33):
        x=(i-16)*.074
        y=1.821 if i%2 else 1.547
        c=(LIME,"e29148",LIME,RED)[(i//3)%4]
        p.stroke([(x,1.64,-.772),(x,y,.093),(x,1.64,.783)],.021,c,"Washi")
        p.rod((x,y,.093),(x,2.715,.224 if i%2 else -.224),.006,CREAM,"Washi",4)
    p.slab((.35,1.706,-.264),(1.117,.062,.112),GOLD,"Gold")
    p.slab((0,1.383,-.894),(2.441,.526,.035),BLUE,"Book",CORE)
    for i in range(11):
        x=(i-5)*.211
        p.cut([(x-.096,1.388),(x,1.568),(x+.096,1.388),(x,1.211)],-.929,.016,
              RED if i%2 else STONE,"Book")
    title(r,4.5)
    for sign in (-1,1):
        case(r,4.331*sign,1.534,2.253,1.305,2.147)
        for j in (-1,0,1):
            x=j*.691
            dye=(RED,TEAL,GOLD)[j]
            p.rod((x,1.011,0),(x,1.42,0),.188,dye,"Kraft",10,.309)
            p.rod((x,1.421,0),(x,1.752,0),.309,dye,"Kraft",10,.154)
            p.disc((x,1.814,0),.181,.11,SLATE,"Book",10)
            p.ring((x,1.435,0),.322,.033,.066,LIME,"Kraft",10)


def laboratory(r: Room) -> None:
    title(r,4.184)
    p=r.p
    biology=r.site.room=="botany"
    for side in (-1,1):
        n=3 if r.x>12 else 2
        for j in range(n):
            x=side*(2.896+j*3.835)
            study(r,x,-2.172,"desk",2.526)
            case(r,x,1.053,2.92,1.399,2.326)
            if biology:
                for i in range(3):
                    u=(i-1)*.819
                    p.rod((u,1.011,0),(u,1.301,0),.167,CINNABAR,"Kraft",9,.244)
                    p.disc((u,1.315,0),.248,.056,KRAFT,"Kraft",9)
                    h=1.8+(i+j)%3*.097
                    p.rod((u,1.318,0),(u,h,0),.024,IVY,"Leaf",5)
                    for sign in (-1,1):
                        p.blade((u,1.452,0),(u+sign*.363,1.668,.068),Z*.114,Y*.088,"76a74b","Leaf",True)
                    blossom(p,(u,h,0),.265,(RED,GOLD,"fbafc4")[i],5,2,(Y-Z).normalized(),i+j)
            else:
                # A folded ball-and-stick model on a brass post.
                p.disc((0,1.087,0),.497,.079,SLATE,"Kraft",12)
                p.rod((0,1.065,0),(0,1.758,0),.044,GOLD,"Gold",8)
                count=5+j
                for k in range(count):
                    a=k*tau/count
                    b=(k+1)*tau/count
                    u=.731*cos(a)
                    v=1.749+.546*sin(a)
                    z=.195*(-1)**k
                    p.rod((u,v,z),(.731*cos(b),1.749+.546*sin(b),-.195 if k%2==0 and k<count-1 else .195),
                          .037,STONE,n=6)
                    p.rod((u,v-.108,z),(u,v+.108,z),.149,(RED,TEAL,LIME)[k%3],"Origami",7,.108)
        r.shelf(side*(r.x-.38),1.547,3.692,side*90,5)


def seminar(r: Room) -> None:
    p=r.p
    title(r)
    p.slab((0,1.797,r.z-.159),(8.43,1.962,.122),"225650","Book",CORE)
    r.solid(0,r.z-.156,8.48,.182,2.794)
    # A field sketch, a meridian and a pin marking the old campus.
    for j in (-1,0,1):
        p.stroke([(-3.867+k*.322,1.769+j*.32+sin(k*.67+j)*.31,r.z-.237) for k in range(25)],
                 .025,CREAM if j else GOLD,"Washi")
    for x in (-2.297,2.366):
        p.beam((x,1.065,r.z-.236),(x,2.535,r.z-.236),.034,LIME)
    for side in (-1,1):
        count=int((r.x-.911)/2.95)
        for j in range(count):
            for k in range(int((r.z-.622)/1.11)):
                study(r,side*(2.123+j*2.993),r.z-2.489-2.239*k,
                      "lamp" if r.site.room=="lecture" else "desk",2.137)


def reading(r: Room) -> None:
    r.library()
    n=int((r.x-1)/3.553)
    for j in range(-n,n+1):
        r.shelf(j*3.488,r.z-.343,3.159,0,5)
    title(r,4.83,2.67,.591)
    if r.site.room=="library":
        for sign in (-1,1):
            for j in (-1,0,1):
                study(r,3.112*sign,j*4.568,"lamp",2.45)
                r.shelf(11.018*sign,j*4.151,3.244,90*sign,4)


def dining(r: Room) -> None:
    service(r)
    # Leave a full cross-aisle between the door and the first pair of chairs.
    for x in (-3.41,3.41):
        for z in ((-3.18,.81) if r.site.id=="Dining" else (-.936,)):
            r.table(x,z,2.46,"dining")
            r.chair(x,z-.971,180)
            r.chair(x,z+.971)


def furnish(book: Book, s: Plot, root: Part) -> None:
    r=Room(book,s,root)
    r.mat()
    if s.room=="huize":
        history(r)
    elif s.room=="speech":
        speech(r)
    elif s.room=="exam":
        cells(r)
    elif s.room=="exhibit":
        loom(r)
    elif s.room=="physics":
        optics(r)
    elif s.room in ("botany","chemistry","lab"):
        laboratory(r)
    elif s.room in ("class","lecture"):
        seminar(r)
    elif s.room in ("books","library","archive"):
        reading(r)
    elif s.room in ("lounge","desk"):
        r.lounge()
        title(r)
        if s.room=="desk":
            # A pressed flower sits on the last leaf of a notebook.
            r.turn(-r.x*.48,0)
            r.p.slab((-.817,DESK+.016,0),(.464,.03,.604),CREAM,"Washi",CORE)
            r.p.beam((-.945,DESK+.039,-.228),(-.74,DESK+.04,.134),.014,IVY,normal=Y)
            blossom(r.p,(-.74,DESK+.05,.134),.11,"ef7a63",5,1,Y,4)
            r.turn(0,r.z-.188)
            r.p.slab((0,1.715,0),(4.48,1.395,.147),IVY,"Book",GOLD)
            for j in range(2):
                r.p.stroke([(-2+.103*i,1.64+.435*sin(i*.276+j),-.093) for i in range(39)],.019,CREAM)
            r.solid(0,0,4.489,.157,2.422)
    elif s.room=="stage":
        stage(r,False)
    elif s.room in ("tea","cafe"):
        teahouse(r,s.room=="cafe")
        if s.room=="cafe":
            for side in (-1,1):
                for x in (2.96,9.94):
                    study(r,side*x,.356,"lamp",2.319)
                r.shelf(side*(r.x-.311),.386,3.622,side*90,4)
    elif s.room=="clinic":
        clinic(r)
    elif s.room=="canteen":
        dining(r)
    else:
        raise ValueError(f"Unfurnished room at {s.id}")
