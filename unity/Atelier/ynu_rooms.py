"""Science exhibits, reading tables and public rooms on the Chenggong page."""
from __future__ import annotations

from itertools import pairwise
from math import cos, pi, sin, tau

from campus_detail import canopy_tag
from campus_life import lesson, score_sheet
from campus_plan import Plot
from campus_rooms import Room
from campus_seminars import scales
from craft import CORE, CREAM, GOLD, KRAFT, NAVY, RED, TEAL, Book, Part
from north_stock import DESK
from ynu_arch import IVY, LIME, SLATE, STONE, TILE, hip


def nameplate(r: Room, width: float, height=2.737, colour=NAVY, depth=.252) -> None:
    canopy_tag(r.book,r.p,"Yun"+r.site.id,(0,height,r.z-depth),width,.517,colour)


def study(r: Room, x: float, z: float, kind="desk", width=2.12) -> None:
    r.table(x,z,width,kind)
    r.chair(x,z-.915,180)
    if kind=="lamp":
        r.chair(x,z+.915)


def library(r: Room) -> None:
    r.library()
    # Three reading aisles run between the two outer walls of periodicals.
    for side in (-1,1):
        for k in range(-1,2):
            r.shelf(14.24*side,4.381*k,3.24,90*side,4)
            study(r,3.93*side,4.381*k,"lamp",3.14)
            r.shelf((2.275+k*4.24+4.24)*side,r.z-.312,3.84,0,5)
    r.turn(0,0)
    nameplate(r,4.62,2.84,IVY,.645)
    for sign in (-1,1):
        r.p.rod((sign*1.88,2.936,r.z-.641),(sign*1.88,3.515,r.z-.641),.021,KRAFT,n=6)


def telescope(r: Room) -> None:
    """An open truss reflector, a fork mount and a wall chart beside the observing desk."""
    p=r.p
    z=r.z-.121
    p.slab((0,1.736,z),(9.616,3.412,.166),"17365b","Book")
    r.solid(0,z,9.616,.21,3.45)
    for _ in range(92):
        a,b=r.rng.uniform(-4.66,4.66),r.rng.uniform(.246,3.347)
        radius=r.rng.uniform(.014,.042)
        p.oval((a,b,z-.096),radius,radius,.014,CREAM,"Lamplight",6)
    for path in (
            [(-4,2.88),(-3.21,2.627),(-2.889,1.931),(-3.86,1.658),(-4,2.88)],
            [(-2.889,1.931),(-2.1,1.458),(-1.275,1.384),(-.81,.845)],
            [(1.52,1.644),(2.29,2.105),(2.759,1.257),(3.467,2.493),(4.079,2.214)]):
        p.stroke([(a,b,z-.131) for a,b in path],.022,"61b5d2")
        for a,b in path[:-1]:
            p.oval((a,b,z-.159),.077,.077,.026,GOLD,"Lamplight",8)
    nameplate(r,3.316,2.939,"254e72",.31)
    r.turn(0,1.607)
    r.solid(0,0,2.74,1.817,3.113)
    p.disc((0,.226,0),1.067,.2,SLATE,"Kraft",24,edge=CORE)
    p.rod((0,.227,0),(0,.984,0),.602,STONE,"Book",16,.487)
    p.disc((0,1.113,0),.798,.145,"28639e","Kraft",20,edge=CORE)
    p.rod((0,1.813,-.898),(0,1.813,.898),.22,GOLD,"Gold",12)
    for sign in (-1,1):
        p.cut([(-.48,1.071),(.48,1.071),(.271,1.83),(.141,2.029),(-.24,1.965)],
              sign*.718-.092,.182,"367bb6","Kraft",SLATE)
        p.oval((0,1.813,sign*.833-.035),.178,.178,.076,LIME,n=12)
    p.local((0,1.813,1.607),(0,19,34))
    for u,w,rad,ink in ((-1.24,.429,.549,"256195"),(-1.26,.109,.598,LIME),(-.783,.138,.591,LIME),
                        (1.18,.257,.566,"3076aa"),(1.423,.109,.606,LIME),(1.52,.045,.494,SLATE),
                        (1.56,.04,.385,"5dcacc")):
        p.rod((u,0,0),(u+w,0,0),rad,ink,"Window" if u>1.55 else "Kraft",16)
    for i in range(8):
        a,b=tau*i/8,tau*(i+1)/8
        for v in (a,b):
            p.rod((-.708,.502*cos(a),.502*sin(a)),(1.191,.502*cos(v),.502*sin(v)),
                  .029,CREAM if a==v else "437eb1","Kraft",6)
    for side in (-1,1):
        study(r,side*4.47,.09,"screen")
        r.shelf(side*(r.x-.3),2.006,3.121,side*90,4)
    r.turn(0,0)


def fossil(r: Room, x: float, shell: bool) -> None:
    p=r.p
    r.turn(x,1.104)
    r.solid(0,0,2.615,1.249,2.473)
    p.slab((0,.451,0),(2.609,.869,1.249),IVY,"Book")
    p.slab((0,.888,0),(2.658,.112,1.284),LIME,"Kraft")
    p.slab((0,.529,-.639),(1.186,.415,.05),STONE,"Kraft",CORE)
    for j in range(3):
        p.slab((-.07,.629-.106*j,-.672),(.521+.118*j,.043,.026),SLATE)
    p.cut([(-1.141,1.04),(-.852,2.163),(-.193,2.443),(.989,2.07),(1.077,1.181),(.68,.943),
           (-.88,.943)],-.14,.393,"ae7858","Torn","7c5742")
    if shell:
        curve=[]
        for j in range(70):
            a,radius=j*pi/14,.061+.009*j
            curve.append((cos(a)*radius,1.677+sin(a)*radius,-.172))
            if j%2==1:
                p.beam(curve[-1],(cos(a)*radius*.631,1.677+sin(a)*radius*.631,-.178),.05,"edb778")
        for a,b in pairwise(curve):
            p.rod(a,b,.051,LIME,"Kraft",6)
    else:
        for j in range(11):
            y=1.62+.098*(j-5)
            w=.29+.19*cos((j-4)*.337)
            p.oval((0,y,-.196),w,.079,.071,STONE,"Kraft",10,CORE)
            p.oval((0,y,-.236),w*.298,.086,.061,LIME,n=8)
        p.oval((0,2.076,-.261),.477,.189,.084,LIME,n=12)
        for side in (-1,1):
            p.oval((side*.212,2.131,-.27),.058,.044,.034,KRAFT,n=8)
            p.beam((side*.449,2.04,-.254),(side*.624,1.73,-.254),.042,LIME)
    study(r,x,-1.637)
    r.turn(0,0)


def optics(r: Room) -> None:
    p=r.p
    z=r.z-.187
    p.slab((0,1.744,z),(10.161,3.297,.19),SLATE,"Book")
    r.solid(0,z,10.161,.23,3.42)
    nameplate(r,3.192,2.951,IVY,.371)
    p.cut([(-1.117,.538),(1.117,.538),(0,2.598)],z-.169,.067,"87ced3","Window",CORE)
    p.beam((-4.663,1.05,z-.21),(-.692,1.291,z-.21),.089,LIME,"Lamplight")
    p.beam((-.692,1.291,z-.21),(.574,1.597,z-.21),.086,LIME,"Lamplight")
    for i,colour in enumerate(("e65036","f79c41","f9da5b","76ca7c","5acdd6","799ddb","bf87ed")):
        p.beam((.556,1.615-i*.013,z-.212),(4.696,2.52-i*.286,z-.21),.102,colour,"Book")
    for side in (-1,1):
        for x in (3.588,8.926):
            for zz in (-2.492,1.385):
                study(r,x*side,zz)
                r.turn(x*side,zz)
                p.cut([(.227,DESK),(.786,DESK),(.502,DESK+.483)],-.126,.357,"84d5d8","Cellophane",LIME)
        r.shelf((r.x-.267)*side,1.711,3.359,90*side,4)
    r.turn(0,0)


def stage(r: Room, film: bool) -> None:
    """A raked paper mountain on the screen and a walkable apron on the live stage."""
    p=r.p
    z=r.z-.17
    a=3.92 if film else 6.228
    p.slab((0,1.773,z),(2*a,3.249,.147),SLATE,"Book")
    r.solid(0,z,2*a,.224,3.391)
    p.slab((0,1.66,z-.088),(a*1.761,2.697,.094),"77bbd1","Card")
    p.oval((a*.311,1.926,z-.172),.578,.578,.051,GOLD,"Lamplight",24)
    for j in range(3):
        k=1.944-j*.4
        ridge=[(-.885*a,.381),(-.885*a,k-.56)]
        for i in range(1,9):
            ridge.append(((i*.193-.884)*a,k+r.rng.uniform(-.482,.429)))
        ridge.extend([(.885*a,k-.359),(.885*a,.381)])
        p.cut(ridge,z-.218-.052*j,.051,("60849c","347e86","256065")[j],"Torn",CORE)
    if not film:
        p.slab((0,.109,z-1.773),(a*2.02,.195,3.418),"c58251","Kraft",STONE)
        r.solid(0,z-1.773,a*2.02,3.418,.207,"Deck")
        p.slab((0,3.169,z-.513),(a*2.04,.524,.668),RED,"Book")
        for sign in (-1,1):
            for j in range(8):
                x=sign*(a-1.63+.204*j)
                p.cut([(x-.137,.209),(x+.137,.209),(x+.241,3.049),(x-.241,3.049)],
                      z-.689-.071*(j%2),.093,RED if j%2 else "a22f2d","Origami",GOLD)
            r.solid((a-.913)*sign,z-.478,1.919,.773,2.893)
    nameplate(r,3.725,3.075,SLATE,.437 if film else 1.022)
    for side in (-1,1):
        for j in range(3 if film else 5):
            for k in range(3 if film else 5):
                r.chair(side*(1.431+j*1.217),(1.488 if film else 1.792)-1.678*k,180)
    r.turn(0,0)

def teahouse(r: Room, cafe: bool) -> None:
    p=r.p
    nameplate(r,3.312,2.468,"803f2e",.211)
    for side in (-1,1):
        x=side*r.x*.497
        r.shelf(x,r.z-.291,2.787,0,4)
        r.turn(x,-.327)
        r.solid(0,0,2.277,1.252,.768,"Table")
        p.slab((0,.709,0),(2.276,.118,1.251),"ac5b36","Kraft",CORE)
        for i in (-1,1):
            p.slab((.867*i,.338,0),(.095,.674,1.026),KRAFT,"Kraft")
        p.slab((0,.782,0),(1.45,.042,.863),IVY,"Book",CORE)
        for j in (-1,1):
            p.rod((0,.801,j*.26),(0,.947,j*.26),.081,LIME,"Kraft",12,.121)
            p.disc((0,.951,j*.26),.111,.009,"6f412b" if cafe else "cc943d",n=12)
        p.rod((.421,.803,0),(.421,1.061,0),.195,"9a4d2b","Kraft",12,.131)
        p.rod((.33,.873,0),(.119,1.067,0),.068,"9a4d2b","Kraft",10,.042)
        p.disc((.421,1.102,0),.15,.052,STONE,"Kraft",12)
        p.disc((-.405,.829,0),.253,.033,LIME,n=12)
        for j in range(6):
            a=tau*j/6
            p.rod((-.405+cos(a)*.137,.824,sin(a)*.138),(-.405+cos(a)*.137,.968,sin(a)*.138),
                  .071,"da933e" if cafe else "efa932","Kraft",7,.04)
        r.chair(x,-1.437,180)
        r.chair(x,.768)
    r.turn(0,0)


def lobby(r: Room) -> None:
    """A cabinet of campus miniatures, architectural plates and a chronology."""
    p=r.p
    z=r.z
    nameplate(r,4.122,2.613,"843d2e")
    for side in (-1,1):
        count=max(1,int((r.x-1.1)/4.483))
        for k in range(count):
            x=side*(3.226+k*4.483)
            r.turn(x,z-.196)
            r.solid(0,0,3.69,.246,2.994)
            p.slab((0,1.664,0),(3.678,2.645,.19),IVY,"Book")
            p.slab((0,1.721,-.122),(3.275,2.213,.087),LIME,"Kraft")
            for j in range(5):
                u=(j-2)*.547
                p.slab((u,1.813,-.184),(.421,r.rng.uniform(.63,1.221),.084),
                       (TILE,STONE,"e9b963",TEAL,SLATE)[(j+k)%5],"Book",CORE)
                p.slab((u,.919,-.19),(.431,.068,.039),SLATE)
            r.turn(x,.133)
            r.solid(0,0,2.668,1.36,1.999,"Table")
            p.slab((0,.482,0),(2.668,.871,1.363),"97462f","Kraft")
            p.slab((0,.912,0),(2.727,.088,1.418),LIME,"Kraft")
            p.slab((0,.967,0),(2.523,.07,1.225),"8db36d","Leaf")
            for j in (-1,0,1):
                height=.289+.149*((k+j)%3)
                p.slab((j*.732,1+height/2,0),(.696,height,.669),STONE,"Book",KRAFT)
                hip(p,j*.732,1+height,0,.702,.712,.158,TILE,.026)
                for d in (-1,0,1):
                    p.slab((j*.732+d*.163,1+height/2,-.352),(.109,height*.76,.046),SLATE)
            if r.x>10:
                study(r,x,-3.182,"lamp")
    r.turn(0,0)


def clinic(r: Room) -> None:
    p=r.p
    z=r.z
    nameplate(r,3.535,2.593,IVY)
    for sign in (-1,1):
        x=sign*3.244
        study(r,x,-1.553,"screen")
        r.turn(x,z-.423)
        r.solid(0,0,2.726,.553,2.468)
        p.slab((0,1.223,0),(2.722,2.434,.552),LIME,"Kraft")
        for j in range(4):
            p.slab((-.828,j*.48+.49,-.28),(.811,.412,.137),"8fc9c8","Book")
            p.slab((-.828,j*.48+.491,-.378),(.22,.062,.071),SLATE)
        for w,h in ((1.095,.299),(.299,1.095)):
            p.slab((.423,1.223,-.299),(w,h,.082),TEAL)
        r.turn(x,1.337)
        r.solid(0,0,2.497,1.051,.74,"Table")
        p.slab((0,.307,0),(2.47,.564,1.032),TEAL,"Kraft")
        p.slab((0,.635,0),(2.524,.13,1.097),LIME,"Book",CORE)
        p.slab((-.803,.769,0),(.641,.116,.846),"c1e0cf","Book",CORE)
    r.turn(0,0)


def courtroom(r: Room) -> None:
    p=r.p
    z=r.z
    p.slab((0,1.698,z-.172),(6.129,3.288,.208),SLATE,"Book")
    r.solid(0,z-.172,6.129,.242,3.342)
    p.local((0,1.818,z-.303),scale=(1.377,1.377,1))
    scales(p)
    r.turn(0,0)
    nameplate(r,3.627,2.862,"89352e",.364)
    p.slab((0,.535,z-2.116),(8.48,1.048,.933),"9d4d36","Book")
    p.slab((0,1.076,z-2.116),(8.567,.079,.981),STONE,"Kraft",CORE)
    r.solid(0,z-2.116,8.478,.988,1.123,"Table")
    for x in (-2.224,0,2.224):
        r.chair(x,z-1.109)
    for sign in (-1,1):
        for j in range(2):
            study(r,sign*(2.332+3.31*j),-.152)
            for k in (-1,1):
                r.chair(sign*(2.314+3.31*j+.547*k),-2.667,180)
    r.turn(0,0)


def furnish(book: Book, s: Plot, root: Part) -> None:
    r=Room(book,s,root)
    r.mat()
    if s.room=="stars":
        telescope(r)
    elif s.room=="fossils":
        nameplate(r,4.813)
        for sign in (-1,1):
            fossil(r,sign*3.639,sign>0)
            r.shelf(sign*(r.x-.343),.22,3.23,90*sign,4)
    elif s.room=="prism":
        optics(r)
    elif s.room=="stacks":
        library(r)
    elif s.room in ("screen","stage"):
        stage(r,s.room=="screen")
    elif s.room in ("gallery","history","careers"):
        lobby(r)
    elif s.room=="courtroom":
        courtroom(r)
    elif s.room in ("coffee","tea"):
        teahouse(r,s.room=="coffee")
    elif s.room=="clinic":
        clinic(r)
    elif s.room in ("class","studio"):
        r.classroom()
        if s.w>20:
            for sign in (-1,1):
                for x in (2.998,r.x-1.932):
                    for z in (-2.356,.047,2.471):
                        study(r,sign*x,z)
        lesson(r)
    elif s.room=="canteen":
        r.canteen()
    elif s.room=="lounge":
        r.lounge()
        nameplate(r,3.518)
    elif s.room=="basket":
        r.gym()
        score_sheet(r)
    else:
        raise ValueError(f"Unfurnished room at {s.id}")
