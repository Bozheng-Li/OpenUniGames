"""A low boardwalk, water lilies and two folded mallards on Dongping Lake."""
from __future__ import annotations

from math import cos, sin, tau
from random import Random

from campus_plan import Plan
import shapely as sh
from campus_river import pleats
from craft import Book, CORE, CREAM, GOLD, NAVY, TEAL, Vector, Y, Z, tint
from garden import blossom


def mallard(book: Book, index: int, x: float, z: float, radius: float, scale: float) -> None:
    # KemingFlock controls these pivots. The folded bill points down local +X.
    orbit=book.part(f"PoolOrbit{index}",(x,-.043,z))
    body=book.part(f"Goose{index}",(0,0,radius),parent=orbit,scale=(scale,)*3)
    pleats(body,[(-.607,.236,.013,.062),(-.38,.114,.151,.216),(-.17,.102,.187,.269),
                 (.14,.129,.206,.262),(.313,.166,.169,.197),(.415,.182,.099,.106),(.451,.201,.031,.036)],
           "e8d7bb","937357")
    for side in (-1,1):
        # Blue secondaries tucked between two pale stripes and a curling tail.
        for k,dye in enumerate(("beac88",CREAM,"237aa0",CREAM,"a67e58")):
            a=Vector((.194-.013*k,.095+.043*k,side*.204))
            tip=(-.516+.05*k,.174+.051*k,side*.196)
            body.blade(a,tip,Y*.06,Z*(side*.1),dye,fold=tint(dye,-.105))
        body.blade((-.381,.208,0),(-.674,.402,.069*side),Z*.084,Y*.042,NAVY)
        body.flat([(-.024,.093*side),(-.269,.057*side),(-.271,.183*side)],-.073,.014,"ef8b32")
    neck=book.part(f"GooseNeck{index}",(.231,.169,0),parent=body)
    neck.rod((0,-.031,0),(.04,.19,0),.153,"944631","Origami",10,.13)
    neck.rod((.04,.18,0),(.056,.239,0),.129,CREAM,"Kraft",10,.126)
    neck.rod((.056,.238,0),(.064,.331,0),.126,"116253","Origami",10,.117)
    head=book.part(f"GooseHead{index}",(.086,.357,0),parent=neck)
    pleats(head,[(-.172,.022,.04,.041),(-.103,.046,.136,.123),
                 (.031,.043,.166,.153),(.133,.021,.116,.115),(.163,0,.057,.066)],
           "15594d","21856b")
    # A flat bill, black nail and folded eyelids stay legible from the boat.
    pleats(head,[(.106,-.033,.061,.088),(.218,-.042,.034,.106),(.318,-.055,.024,.061)],
           "dd7230","ffc13c",8)
    head.disc((.297,-.031,0),.023,.009,NAVY,n=8)
    for side in (-1,1):
        head.oval((.074,.07,side*.132),.035,.036,.024*side,GOLD,n=10)
        head.oval((.076,.069,side*.157),.028,.028,.008*side,NAVY,n=10)
        head.oval((.084,.077,side*.166),.009,.009,.006*side,CREAM,n=8)
    wake=book.part(f"GooseWake{index}",(0,.018,0),parent=body)
    for i in range(2):
        for a in (31,205):
            wake.ring((-.122-.195*i,.007*i,0),.584+.265*i,.027,.008,
                      ("e0ffec","adf1df")[i],"Washi",n=22,start=a,end=a+121,ratio=.691)


def water_garden(book: Book, plan: Plan) -> None:
    for i,(x,z,r,scale) in enumerate(((-53,-44,5.74,1.18),(-15,-77,5.1,1.08))):
        if not plan.pools["Dongping"].contains(sh.Point(x,z).buffer(r+1.37)):
            raise ValueError("Duck orbit touches the bank")
        mallard(book,i,x,z,r,scale)
    rng=Random(161)
    for name,basin in plan.pools.items():
        p=book.part("Lilies_"+name)
        fringe=(basin.buffer(-.32)-basin.buffer(-1.05))-plan.guards-plan.signs
        for i in range(int(basin.length*1.8)):
            point=basin.exterior.interpolate(rng.random(),normalized=True)
            x=point.x+rng.uniform(-1,1)
            z=point.y+rng.uniform(-1,1)
            if not sh.contains_xy(fringe,x,z):
                continue
            radius=rng.uniform(.132,.321)
            a=rng.random()*tau
            p.flat([(x,z)]+[(x+radius*cos(a+j*.49),z+radius*sin(a+j*.49)) for j in range(13)],
                   -.024+rng.random()*.011,.012,rng.choice(("55945c","9db854","368066")),"Leaf",CORE)
            if rng.random()<.28:
                at=Vector((x,.185,z))
                p.rod((x,-.04,z),at,.016,TEAL,"Leaf",5)
                blossom(p,at,.184,rng.choice(("f78886","ffb9af",CREAM)),8,2,seed=x)
        # Stem clusters stay behind the two launch points and out of the skiff lane.
        for i in range(18):
            point=basin.exterior.interpolate(i/18,normalized=True)
            if min(plan.guards.distance(point),plan.signs.distance(point),plan.pavement.distance(point))<1.4:
                continue
            for j in range(16):
                a=tau*j/16
                x,z=point.x+.22*cos(a),point.y+.22*sin(a)
                h=rng.uniform(.39,.99)
                p.blade((x,-.095,z),(x+.31*cos(a),h,z+.31*sin(a)),
                        (-.049*sin(a),0,.049*cos(a)),Y*.14,"79a341","Leaf")
                if j%7==0:
                    p.rod((x,-.091,z),(x,h,z),.016,TEAL,"Leaf",5)
                    p.rod((x,h,z),(x,h+.216,z),.042,"ad6042","Kraft",6)


def pier(book: Book) -> None:
    p=book.part("Read_Lake",(-55,0,-22))
    # Shallow curved steps lead to the launch on the settlement side.
    for i in range(2):
        p.disc((0,.073+i*.062,0),7.12-i*.65,.067,"dfac72" if not i else "ffdf9f",
               "Kraft",48,depth=3.7-i*.33,edge="99593c")
    for j in range(-7,8):
        p.slab((j*.794,.142,0),(.036,.009,6.56*(1-(j/8)**2)**.5),"c89360")
    for i in range(6):
        # Rectangle union follows the elliptical deck and keeps the approaches level.
        span=(i+1)/7
        book.block((0,0,0),13*span,6.74*(1-span*span)**.5,.136,role="Deck",parent=p)
    for side in (-1,1):
        x=side*4.64
        for j in range(-1,2):
            p.slab((x,.549,1.49+j*.178),(2.168,.097,.161),"af5c3c","Kraft",CORE)
        for j in (-1,1):
            p.slab((x+j*.907,.326,1.49),(.121,.383,.49),TEAL)
        book.block((x,.135,1.49),2.184,.588,.465,role="Bench",parent=p)
