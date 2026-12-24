"""Orchards, flowering avenues and brushable furrows of purple on the summit."""
from __future__ import annotations

from math import cos, sin, tau
from random import Random

import shapely as sh
from campus_plan import Plan, box_at, merge
from campus_river import willow
from craft import Book, Part, Vector, X, Y, Z
from garden import blossom, bough, cushion

PETALS = {
    "Cherry": ("bc5474","e76986","f997ad","ffbdc5","ffe0dc"),
    "Blue": ("53529a","6d66bf","8681de","a7a0ee","c6bff8"),
    "Gold": ("a47832","c6943c","eca53d","f9c951","ffe87c"),
}
ROSE = ("c23247","e9505b","fe7d7d","ffac94","fff3c5")
LAVENDER = ("583c94","6950ae","815abf","a780d3","bc91eb")
LEAVES = ("458355","7d9e41","aec354","608b41")


def tree(p: Part, kind: str, rng: Random) -> None:
    """Several branches share a low fork. Cut both large rosettes and single flowers."""
    colours=PETALS[kind]
    stem=[Vector(v) for v in [(0,-.192,0),(.041,.69,.023),(-.076,2.01,.048),(.05,2.81,0),(.19,3.567,.195)]]
    bough(p,stem,.241,.065)
    for j in range(10):
        a=j*2.401
        d=X*cos(a)+Z*sin(a)
        tip=d*(2.162-.125*j)+Y*(3.265+.229*j)
        joint=stem[2 if j<5 else 3]
        bough(p,[joint,joint.lerp(tip,.538)-Y*.22,tip],.117,.026,6)
        for i in range(4):
            u=tip+d.cross(Y)*((i%2)*.72-.37)+Y*(i//2)*.421
            dye=colours[1+(i+j*2)%4]
            side=(d*.57+Y*.733).normalized()
            cushion(p,u,rng.uniform(.824,1.112),.836,dye,side,13*i+j,"Washi")
            if kind!="Gold":
                for k in range(2):
                    q=u+side*.269+d.cross(Y)*(.568*k-.311)
                    blossom(p,q,rng.uniform(.162,.311),rng.choice(colours[2:]),5,1,side,j+i+k)
    for j in range(19):
        d=X*cos(j*2.39)+Z*sin(j*2.39)
        a=d*rng.uniform(.522,2.227)
        p.blade(a+Y*.019,a+d*.159+Y*.019,Y.cross(d)*.057,Y*.021,rng.choice(colours[2:]),"Washi")


def patch(p: Part, kind: str, seed: int) -> None:
    rng=Random(927+seed)
    flowers=ROSE if kind=="Rose" else LAVENDER
    # A low scalloped underlayer joins the individual spikes in a distant view.
    cushion(p,(0,.237,0),.779,.706,LEAVES[1],Y,seed)
    cushion(p,(0,.331,0),.684,.673,flowers[1],Y,seed+2,"Washi")
    for j in range(14):
        a=tau*j/13
        d=X*cos(a)+Z*sin(a)
        base=d*rng.uniform(.069,.571)-Y*.073
        tip=base+d*.109+Y*rng.uniform(.419,.728)
        p.rod(base,tip,.016,LEAVES[0],"Leaf",4,.011)
        p.blade(base+Y*.198,tip+d*.211,Y.cross(d)*.114,Y*.068,LEAVES[j%4],"Leaf")
        if kind=="Rose":
            blossom(p,tip,.172,flowers[j%5],6,2,(Y+d).normalized(),j)
        else:
            p.rod(tip-Y*.106,tip+Y*.123,.064,flowers[j%3],"Origami",5,.037)
            p.rod(tip+Y*.037,tip+Y*.162,.048,flowers[2+j%3],"Washi",5,.015)


def plantings(book: Book, plan: Plan) -> sh.Geometry:
    """Use linked cuts for repeating rows. Reserve clear stairs, sight lines and entry."""
    rng=Random(650504)
    used=[box_at(0,106,45,33,0),box_at(0,60.5,32,27,0),box_at(0,83,15,26,0),
          box_at(-12,-61,34,13,0),box_at(-105,0,35,22,0),box_at(41,12,15,13,0)]
    dies={}
    count=0
    beds=0

    def plant(kind: str, x: float, z: float, s: float) -> None:
        nonlocal count
        q=sh.Point(x,z)
        if (not plan.available.contains(q) or plan.beds.distance(q)<s*2.75 or
                plan.guards.distance(q)<s*2.51 or plan.sport.distance(q)<2.05):
            return
        name=f"Crown_{kind}_{count:03}"
        at=(x,plan.floor(x,z),z)
        turn=(0,rng.uniform(0,360),0)
        if kind in dies:
            p=book.link(dies[kind],name,at,turn,scale=(s,)*3)
        else:
            p=book.part(name,at,turn,scale=(s,)*3)
            dies[kind]=p
            if kind=="Willow":
                willow(p)
            else:
                tree(p,kind,rng)
        book.block((0,0,0),.491,.489,2.603,role="Trunk",parent=p)
        used.append(q.buffer(1.76*s,quad_segs=4))
        count+=1

    def bed(kind: str, x: float, z: float, scale: float=1) -> None:
        nonlocal beds
        q=sh.Point(x,z)
        if not plan.available.contains(q) or q.distance(plan.pavement)<.553 or q.distance(plan.beds)<1.296:
            return
        name=f"Sprig_{kind}_{beds:03}"
        t=(0,rng.uniform(-16,16),0)
        v=scale*rng.uniform(.893,1.116)
        pos=(x,plan.floor(x,z),z)
        key=(kind,beds%4)
        if key in dies:
            book.link(dies[key],name,pos,t,scale=(v,)*3)
        else:
            dies[key]=book.part(name,pos,t,scale=(v,)*3)
            patch(dies[key],kind,beds%4)
        beds+=1

    for sign in (-1,1):
        for j in range(8):
            plant("Cherry",sign*(11.6+3.938*j),95.46+.499*cos(j),rng.uniform(.834,1.137))
        for j in range(3):
            plant("Cherry",sign*(11.14+4.442*j),109.34,.862)
        for j in range(5):
            plant("Cherry",sign*(23.3+4.325*j),101.69+.53*sin(j),rng.uniform(.961,1.173))
        for j in range(6):
            plant("Blue",sign*17.487,49.58+4.831*j,.983)
        for j in range(4):
            plant("Gold",-149.58+j*6.55,sign*4.731,1.143)
        for j in range(6):
            plant("Blue",sign*(17.344+4.263*j)-12,-61.19,.913)
        for j in range(5):
            plant("Gold",-86.11+j*4.21,52.128+sign*3.174,.929)
        for j in range(5):
            plant("Blue",sign*6.72+109,33.758+j*4.115,1)
        for j in range(6):
            plant("Cherry",sign*5.233,76.531+j*4.839,.849)
        for j in range(6):
            plant("Gold",sign*(3.91+1.538*cos(j)),4.007*j+4.186,.836)
    for x,z in [(-103.7,83.3),(-97,88),(-98.5,61),(-91,58.9),(-83,59.5),(-76,62),
                (-73,72),(-80,77),(-68.75,74),(-61,72.8),(-50,76.97),(-40.5,81.4),
                (-40.7,87.55),(-52.06,94.106),(-65.32,105.598)]:
        plant("Willow",x,z,.961)
    used.extend([box_at(-25.3,13,31.71,24,0),box_at(-109,72,13,12,0)])
    for row in range(19):
        for i in range(24):
            x=-39.087+i*1.201
            z=2.12+row*1.253+.072*(x+24)+.852*sin(x*.211)
            bed("Lavender",x,z,.984)
    for i in range(11):
        for j in range(9):
            bed("Rose",-115.08+i*1.21,66.89+j*1.24,.959)
    for sign in (-1,1):
        for i in range(12):
            bed("Rose",sign*(3.994+i*1.02),105.47,.913)
        for i in range(10):
            bed("Rose",sign*8.381,58.189+i*1.239)
        for i in range(6):
            bed("Rose",sign*(9.471+i*1.19),-62.989)
        for j in range(4):
            for k in range(6):
                x,z=sign*(.747+j*1.327),48.314+k*1.034
                pos=(x,plan.floor(0,47)+.116,z)
                book.link(dies["Rose",(j+k)%4],f"Sprig_Parterre_{beds:03}",pos,(0,j*24,0))
                beds+=1
    print(plan.name,"orchard",count,"flower beds",beds)
    return merge(used)
