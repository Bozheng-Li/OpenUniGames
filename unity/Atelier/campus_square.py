"""Civic details, reading stones, flowering paperwork and sporting inlays."""
from __future__ import annotations

from math import cos, sin, tau
from random import Random

import shapely as sh

from campus_detail import canopy_tag
from campus_plan import GROUND, Plan, box_at, merge
from craft import Book, Part, NAVY, CREAM, CUT, KRAFT, SHADOW, GOLD, RED, TEAL, Vector, X, Y, Z
from garden import blossom, CANOPY, CYPRESS, LEMON, BLOOM


def tablet(book: Book, slug: str, x: float, z: float, yaw: float,
           length: float, body: str, stock: str) -> sh.Polygon:
    """Two separate raised folds frame a lettered reading stone."""
    p = book.part("Stone_"+slug,(x,GROUND,z),(0,yaw,0))
    u = length*.5
    p.slab((0,.126,0),(length+.28,.252,.665),NAVY,"Kraft",SHADOW)
    p.cut([(-u,.241),(u,.241),(u,1.063),(u-.11,1.15),
           (-u+.32,1.15),(-u+.27,1.264),(-u,1.28)],-.225,.45,body,"Torn",KRAFT)
    p.slab((-u+.17,.81,-.235),(.114,.804,.024),RED,"Card",CUT)
    p.slab((.12,1.165,0),(length-.35,.034,.471),CREAM)
    canopy_tag(book,p,slug,(.112,.725,-.255),length-.594,.528,stock)
    book.block((0,0,0),length+.28,.665,.251,role="Planter",parent=p)
    book.block((0,.251,0),length,.472,.93,parent=p)
    return box_at(x,z,length+.28,.665,yaw)


def reading_lawn(book: Book, plots: list) -> None:
    """Paper wisteria trellises on the outer serpentine path of Chulan."""
    rng=Random(101)
    for n,(x,z,yaw) in enumerate([(-100.1,14.1,-9),(-90,29.2,169)]):
        p=book.part(f"Trellis_{n}",(x,GROUND,z),(0,yaw,0))
        plots.append(box_at(x,z,4.49,1.91,yaw))
        for side in (-1,1):
            for row in (-1,1):
                a,b=side*1.75,row*.593
                p.slab((a,.175,b),(.299,.35,.299),NAVY,"Kraft",KRAFT)
                p.slab((a,1.48,b),(.16,2.26,.16),"984932","Kraft",SHADOW)
                p.slab((a,2.52,b),(.241,.253,.24),GOLD,"Kraft")
                book.block((a,0,b),.299,.299,2.662,parent=p)
            p.slab((0,2.733,side*.593),(4.31,.17,.218),"a04131","Kraft",CREAM)
        for j in range(13):
            u = (j-6)*.32
            p.slab((u,2.89,0),(.158,.136,1.91),TEAL,"Card",KRAFT)
            for k in range(7):
                v = (k-3)*.253
                q = Vector((u+rng.uniform(-.05,.06),2.956,v))
                p.blade(q,q+X*.364+Y*.13,Z*.13,Y*.048,rng.choice(CANOPY),"Leaf")
            for side in (-1,1):
                if rng.random()<.2:
                    continue
                drop=rng.uniform(.23,.78)
                q=Vector((u,2.865,.872*side))
                r=q-Vector((.066,drop,0))
                p.rod(q,r,.017,CANOPY[1],n=5)
                for k in range(5):
                    point=q.lerp(r,(k+1)*.2)+X*.041*(-1)**k
                    blossom(p,point,.14-k*.013,rng.choice(("ab84b4","d89da3","d8bddb")),
                            forward=(X*(-1)**k+Z*side-Y*.43).normalized(),seed=k)
        book.block((0,2.612,0),4.31,1.85,.424,parent=p)
        p.slab((0,.461,.434),(3.19,.103,.477),KRAFT,"Book",SHADOW)
        for side in (-1,1):
            p.slab((side*1.22,.208,.43),(.16,.415,.387),NAVY,"Kraft")
        book.block((0,0,.428),3.23,.477,.519,role="Bench",parent=p)
    for i,(x,z,yaw) in enumerate([(-103.27,25.6,33),(-91.2,10.2,30),(-89.1,23,-17)]):
        p=book.part(f"FlowerScroll_{i}",(x,GROUND,z),(0,yaw,0))
        # A shallow folded border keeps even the low flowers out of the path.
        p.slab((0,.102,0),(2.81,.204,1.28),"b15340","Kraft",SHADOW)
        p.slab((0,.214,0),(2.94,.02,1.41),"954d37","Kraft",KRAFT)
        for side in (-1,1):
            p.slab((0,.248,.663*side),(2.94,.048,.084),KRAFT,"Card",CUT)
            p.slab((1.428*side,.248,0),(.084,.048,1.242),KRAFT,"Card",CUT)
        book.block((0,0,0),2.94,1.41,.272,role="Planter",parent=p)
        for n in range(12):
            at=Vector(((n%6-2.5)*.444,.232,(n//6-.5)*.54))
            h=rng.uniform(.32,.74)
            tip=at+Y*h+X*rng.uniform(-.093,.093)
            p.rod(at-Y*.036,tip,.021,CYPRESS[1],n=5)
            for side in (-1,1):
                q=at.lerp(tip,.45)
                p.blade(q,q+X*.215*side+Y*.14,Z*.097,Y*.06,LEMON[n%5],"Leaf")
            blossom(p,tip,.177,rng.choice(BLOOM),forward=(Z*rng.uniform(-.77,.73)+Y).normalized(),seed=n)
        plots.append(box_at(x,z,2.94,1.41,yaw))


def street_prints(book: Book, plan: Plan) -> None:
    """Athletics lines and the number of parking bays are separate visual layers."""
    plaza=plan.sites["OldCourt"]
    p=book.part("CentralYard",(plaza.x,GROUND,plaza.z))
    for i in range(4):
        w=plaza.d*.5-i*.361
        oval=[]
        for side in (-1,1):
            for j in range(23):
                a=tau*(j/44-.25)
                oval.append((side*((plaza.w-plaza.d)*.5+w*cos(a)),side*w*sin(a)))
        p.flat(oval,.011+i*.008,.007,"ce7256" if i%2==0 else "e48e64","Kraft",CREAM)
    p.slab((0,.041,0),(13.65,.01,3.79),"508681","Card",CREAM)
    p.ring((0,.058,0),.753,.046,.01,CREAM,n=24)
    p.slab((0,.056,0),(.058,.013,3.73),CREAM)
    for sign in (-1,1):
        p.slab((sign*5.73,.055,0),(2.11,.01,1.82),"e9ac51")
        p.ring((sign*4.67,.062,0),.894,.051,.009,CREAM,n=26)
        for j in range(4):
            p.slab((sign*15.84,.008,(j-1.5)*1.68),(3.65,.011,.066),"ae8e68")
    book.block((0,0,0),13.65,3.79,.053,role="Deck",parent=p)
    p=book.part("MotorYard",(99,GROUND,-8.3))
    p.slab((0,.011,0),(14.2,.017,8.71),"8b908d","Kraft",CREAM)
    for sign in (-1,1):
        for j in range(8):
            x=(j-3.5)*1.84
            p.slab((x,.024,sign*2.73),(.071,.013,2.79),CREAM)
        p.slab((0,.029,sign*4.136),(12.92,.008,.086),GOLD)
    p=book.part("EastRoundel",(126,GROUND,3))
    p.disc((0,.023,0),3.41,.022,"db8555",n=32)
    p.disc((0,.042,0),3.26,.018,"74a576",n=32)
    p.ring((0,.062,0),1.922,.057,.016,"f7e9b8",n=24)
    p.disc((0,.055,0),1.813,.011,NAVY,n=24)
    for j in range(8):
        a=j*tau/8
        p.flat([(.26*cos(a),.26*sin(a)),(.59*cos(a-.38),.59*sin(a-.38)),
                (1.66*cos(a),1.66*sin(a)),(.59*cos(a+.38),.59*sin(a+.38))],
               .064,.008,GOLD if j==2 else CREAM,"Gold")
    p.disc((0,.066,0),.254,.009,RED,n=16)
    book.block((0,0,0),3.692,3.692,.059,role="Deck",parent=p)


def lakeside(book: Book, plan: Plan) -> None:
    """Keep the reed bed in the shallows, clear of the shore path and goose orbits."""
    rng=Random(441)
    p=book.part("Rushes")
    ring=plan.pools["Keming"].buffer(-1.68).exterior
    for i in range(154):
        pt=ring.interpolate(i*ring.length/154)
        if pt.y>-38 or pt.x>-11 or i%9<4 or plan.pavement.distance(pt)<.37:
            continue
        if pt.distance(sh.Point(-19,-39))<5.5 or pt.distance(sh.Point(-9.21,-48.67))<4.6:
            continue
        for k in range(5):
            at=Vector((pt.x+rng.uniform(-.121,.124),-.092,pt.y+rng.uniform(-.128,.134)))
            d=X*rng.uniform(-.177,.177)+Z*rng.uniform(-.162,.165)
            p.blade(at,at+Y*rng.uniform(.26,.742)+d,d.cross(Y).normalized()*.044,
                    Y*.131,rng.choice(LEMON),"Leaf")
            if k%3==0:
                stem=at+Y*rng.uniform(.37,.678)
                p.rod(at,stem,.016,CYPRESS[1],n=5)
                p.rod(stem,stem+Y*.16,.039,KRAFT,n=6)


def squares(book: Book, plan: Plan) -> sh.Geometry:
    plots=[]
    if plan.old:
        plots.append(tablet(book,"OldPark",-91.1,13.9,8,2.36,"bd774f",TEAL))
        plots.append(tablet(book,"BusinessYard",24.5,3.25,-10,3.47,"d18b58",NAVY))
        reading_lawn(book,plots)
        street_prints(book,plan)
    else:
        plots.append(tablet(book,"SpringHall",-74.6,-13.75,0,3.04,"d6a076",NAVY))
        plots.append(tablet(book,"MountainHall",-11.65,-91.89,-32,3.01,"bf6849",NAVY))
        plots.append(tablet(book,"AtKeming",-21.1,-30.85,180,2.32,"dda873",TEAL))
        lakeside(book,plan)
    return merge(plots)
