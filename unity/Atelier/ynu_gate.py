"""The curved entrance loggias, landings on Longmen and the bell lantern."""
from __future__ import annotations

from itertools import pairwise
from math import atan2, degrees, hypot

from campus_detail import canopy_tag
from campus_facades import plaque
from campus_plan import GROUND, Plan, Plot
from craft import CORE, CREAM, GOLD, KRAFT, NAVY, Book, Part
from ynu_arch import BRICK, LIME, SLATE, STONE, TILE, arch, hip


def pier(book: Book, p: Part, x: float, z: float, width: float, h: float) -> None:
    p.slab((x,h*.5,z),(width,h,width),BRICK,"Kraft","ab442c")
    for y,w,thick,dye in ((.19,.18,.38,STONE),(.47,.25,.18,LIME),(.71,.01,.26,STONE),
                          (h-1.59,.24,.15,LIME),(h-1.46,.09,.09,STONE),(h-.11,.09,.21,LIME)):
        p.slab((x,y,z),(width+w,thick,width+w),dye,"Kraft",CORE)
    for yaw in (0,90,180,270):
        p.local((x,0,z),(0,yaw,0))
        f=-width/2-.023
        p.slab((0,h-.82,f),(width*.72,1.18,.063),LIME,"Book")
        for j in (-1,0,1):
            p.slab((j*width*.208,h-.82,f-.035),(width*.157,.802,.032),SLATE,"Window")
        for side in (-1,1):
            p.slab((side*(width/2-.157),h*.5-.336,f),(.118,h-2.41,.075),"e68a5e","Kraft")
    p.local()
    hip(p,x,h,z,width,width,.31*width)
    book.block((x,0,z),width+.134,width+.134,h+.26,parent=p)


def gate(book: Book, s: Plot) -> None:
    p=book.part(s.id,(s.x,GROUND,s.z),(0,s.angle,0))
    if s.id!="YunGate":
        for side in (-1,1):
            pier(book,p,side*(s.w/2-.88),0,1.42,4.8)
        p.slab((0,3.77,0),(s.w-2,.756,1.22),LIME,"Book",KRAFT)
        hip(p,0,4.13,0,s.w-2.21,1.46,.41)
        book.block((0,3.38,0),s.w-2,1.44,1.31,parent=p)
        plaque(book,s,p,(0,3.77,-.631),3.18,NAVY,.649)
        return

    # Each fan starts tangent to the avenue and opens out towards the visitor.
    for sign in (-1,1):
        joints=[(sign*(5.58+13*j/7),1.12-5.04*(j/7)**2) for j in range(8)]
        pier(book,p,*joints[0],2.08,7.88)
        pier(book,p,*joints[-1],1.79,6.34)
        for x,z in joints[1:-1]:
            p.slab((x,1.976,z),(.426,3.951,1.03),BRICK,"Book")
            for y,w,h in ((.24,.63,.48),(.56,.59,.16),(2.61,.57,.17)):
                p.slab((x,y,z),(w,h,1.21),LIME,"Kraft",STONE)
            book.block((x,0,z),.52,1.18,4.01,parent=p)
        for (a,b),(c,d) in pairwise(joints):
            x,z=(a+c)/2,(b+d)/2
            length=hypot(c-a,d-b)
            yaw=degrees(atan2((b-d)*sign,abs(c-a)))
            p.local((x,0,z),(0,yaw,0))
            arch(p,0,-.474,length-.33,2.64,3.97,.948,BRICK,.142)
            p.slab((0,4.014,0),(length+.19,.154,1.22),LIME,"Kraft",CORE)
            p.slab((0,4.173,0),(length+.15,.173,1.096),STONE,"Kraft",CORE)
            for j in range(5):
                p.slab(((j-2)*length*.2,4.438,-.412),(.146,.37,.18),LIME,"Book")
            p.slab((0,4.68,-.419),(length+.108,.129,.323),LIME,"Kraft",CORE)
            p.slab((0,4.762,-.419),(length+.112,.049,.34),TILE)
            book.block((x,2.64,z),length,1.05,2.1,yaw,parent=p)
        p.local()
    # Place the inscribed stone beside the central walk, facing the new arrival.
    x,z=6.16,-6.73
    p.cut([(x-2.94,.09),(x-2.71,1.58),(x-.39,1.804),(x+2.78,1.69),(x+2.97,.07)],
          z-.43,.87,STONE,"Kraft",KRAFT)
    p.slab((x,.118,z),(6.07,.236,1.29),LIME,"Kraft",CORE)
    plaque(book,s,p,(x,.972,z-.462),5.36,"933e30",1.142)
    book.block((x,0,z),5.95,1.22,1.72,parent=p)


def longmen(book: Book, plan: Plan) -> None:
    """Split the ascent at the motto wall. Treads sit on the same two folds as the hill."""
    p=book.part("Stone_Longmen")

    def flight(x: float, w: float, foot: float, end: float, n: int) -> None:
        tread=(foot-end)/n
        start=plan.floor(x,foot)
        finish=plan.floor(x,end)
        rise=(finish-start)/n
        for i in range(n):
            z=foot-(i+.5)*tread
            y=start+i*rise
            p.slab((x,y+rise/2,z),(w,rise,tread),LIME if i%3 else "f1dbb3","Kraft",STONE)
            p.slab((x,y+rise-.021,z+tread/2+.012),(w+.019,.043,.041),CREAM,"Card",KRAFT)
            book.block((x,y,z),w,tread,rise,role="Deck",parent=p)
        for sign in (-1,1):
            a=x+sign*w/2
            for h,thick,width,dye in ((-.06,.39,.38,STONE),(.63,.097,.166,LIME),(.7,.047,.17,TILE)):
                p.panel([(a+u*width/2,y+h,z) for u,y,z in
                         [(-1,start,foot),(1,start,foot),(1,finish,end),(-1,finish,end)]],
                        (0,thick,0),dye,"Kraft",CORE)
            for i in range(n+1):
                y=start+i*rise
                z=foot-i*tread
                wide=.353 if i%4==0 or i==n else .12
                p.slab((a,y+.48,z),(wide,.74,wide),LIME,"Kraft",STONE)
                if wide>.3:
                    p.slab((a,y+.875,z),(.415,.135,.415),STONE,"Kraft",CORE)
                if i<n:
                    book.block((a,y,z-tread/2),.33,tread,.791,role="Rail",parent=p)

    flight(0,14,71,57.8,22)
    for side in (-1,1):
        flight(side*10.5,8.64,55,47,12)
    y=plan.floor(0,55)
    h=plan.floor(0,47)-y
    # A folded retaining wall, with a grass terrace behind the stone facing.
    p.slab((0,y+h/2,50.85),(12.11,h,8.29),STONE,"Kraft","aa794b")
    p.slab((0,y+h+.039,50.85),(12.243,.09,8.43),LIME,"Kraft",CORE)
    p.slab((0,y+h+.094,50.79),(11.54,.052,7.79),"9fbb68","Leaf",CORE)
    book.block((0,y,50.85),12.11,8.29,h+.12,role="Deck",parent=p)
    book.block((0,y,54.91),12.11,.236,h+.108,parent=p)
    canopy_tag(book,p,"YunMotto",(0,y+1.13,55.02),11.42,1.38,"8e4933",180)


def bell_tower(book: Book, s: Plot, p: Part) -> None:
    """A red brick shaft, visible bronze bell and an open folded iron spire."""
    width=s.w-.62
    p.slab((0,6.86,0),(width,13.72,width),BRICK,"Kraft","b64e36")
    book.block((0,0,0),s.w,s.d,14.11,parent=p)
    for y,d,h,c in ((.21,.69,.42,STONE),(1.04,.34,1.25,LIME),(1.74,.53,.15,STONE),
                    (2.01,.47,.36,LIME),(12.12,.25,.262,STONE),(12.46,.39,.331,LIME),
                    (13.45,.52,.33,LIME),(13.77,.74,.31,STONE),(13.985,.83,.135,LIME)):
        p.slab((0,y,0),(width+d,h,width+d),c,"Kraft",CORE)
    for yaw in range(0,360,90):
        p.local(rot=(0,yaw,0))
        z=-width*.5
        for side in (-1,1):
            p.slab((side*(z+.246),7.12,z-.032),(.328,9.76,.18),"d7764e","Book",CORE)
        for j in range(3):
            x=(j-1)*.697
            p.slab((x,7.3,z-.074),(.553,8.56,.163),"a5402c","Kraft")
            for i in range(4):
                p.slab((x,4.21+i*2.087,z-.179),(.409,1.58,.056),SLATE,"Window")
                p.slab((x,3.38+i*2.087,z-.23),(.54,.101,.236),STONE)
        for j in range(-4,5):
            p.slab((j*.482,12.99,z-.032),(.211,.576,.174),STONE,"Kraft",CORE)
        arch(p,0,-2.286,3.026,16.033,17.935,.565,STONE,.186)
        for j in (-1,1):
            p.slab((1.894*j,15.974,-1.902),(.768,3.97,.771),LIME,"Kraft",CORE)
            p.slab((1.894*j,16.04,-1.902),(.892,.148,.862),STONE)
    p.local()
    plaque(book,s,p,(0,1.201,-width/2-.259),2.49,NAVY,.789)
    p.rod((0,15.269,0),(0,16.94,0),.959,"bb8235","Gold",16,.506)
    p.disc((0,15.392,0),1.136,.197,GOLD,"Gold",16)
    p.rod((0,14.941,0),(0,17.977,0),.125,NAVY,"Card")
    for y,w,h,c in ((17.939,4.79,.18,LIME),(18.107,5.233,.16,STONE),(18.288,5.36,.219,LIME)):
        p.slab((0,y,0),(w,h,w),c,"Kraft",CORE)
    for j in range(4):
        p.local(rot=(0,90*j,0))
        for i in range(4):
            lo,hi=18.42+i*1.31,18.42+(i+1)*1.31
            a,b=2.31-i*.523,2.31-(i+1)*.523
            p.beam((-a,lo,-a),(a,lo,-a),.115,SLATE)
            p.beam((-a,lo,-a),(-b,hi,-b),.135,SLATE)
            for sign in (-1,1):
                p.beam((a*sign,lo,-a),(-b*sign,hi,-b),.065,SLATE)
    p.local()
    p.rod((0,23.59,0),(0,24.63,0),.32,SLATE,"Kraft",8,.03)
    p.disc((0,24.64,0),.119,.18,GOLD,"Gold",8)
    book.block((0,14.11,0),4.58,4.58,4.32,parent=p)
