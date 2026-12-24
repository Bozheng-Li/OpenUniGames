"""Red tile, cream colonnades and the domes of Chenggong."""
from __future__ import annotations

from math import cos, pi, sin, tau

from craft import CORE, CREAM, CUT, GOLD, NAVY, Book, Part, tint

LIME = "fff2d6"
STONE = "ead3af"
BRICK = "c96243"
TILE = "c4432b"
SLATE = "314a60"
IVY = "28756e"


def hip(p: Part, x: float, y: float, z: float, w: float, d: float, h: float,
        dye: str=TILE, lip: float=.23) -> None:
    """Four facets close over a raised spine. Leave a cut edge under each eave."""
    a, b = w/2+lip, d/2+lip
    p.slab((x,y+.091,z),(2*a,.182,2*b),LIME,"Kraft",CORE)
    p.slab((x,y+.211,z),(2*a+.09,.067,2*b+.09),STONE,"Kraft",LIME)
    y+=.25
    mid, top = max(.03,a-b), max(.03,b-a)
    rim = [(x+i*a,y,z+j*b) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    ridge = [(x+i*mid,y+h,z+j*top) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    for j in range(4):
        p.panel([rim[j-1],rim[j],ridge[j],ridge[j-1]],(0,-.071,0),
                tint(dye,(.09,0,.04,.11)[j]),"Origami","963e2f")
        p.beam(rim[j],ridge[j],.094,tint(dye,.21),"Kraft")
    p.slab((x,y+h,z),(2*mid+.143,.125,2*top+.143),tint(dye,.15),"Kraft",CUT)


def arch(p: Part, x: float, z: float, span: float, spring: float, high: float,
         depth: float, brick: str, border: float=.145) -> None:
    """An open voussoir band. The two spandrels actually stop at the arch."""
    radius=span/2
    ring=[(x+radius*cos(j*pi/12),spring+radius*sin(j*pi/12)) for j in range(13)]
    for j in (0,6):
        side=ring[j:j+7]
        p.cut([*side,(side[-1][0],high),(side[0][0],high)],z,depth,brick,"Kraft",CORE)
    for j in range(12):
        a,b=j*pi/12,(j+1)*pi/12
        p.cut([ring[j],ring[j+1],
               (x+(radius+border)*cos(b),spring+(radius+border)*sin(b)),
               (x+(radius+border)*cos(a),spring+(radius+border)*sin(a))],
              z-.047,.049,LIME if j%3 else STONE,"Kraft",CORE)
    p.cut([(x-.09,spring+radius-.04),(x+.09,spring+radius-.04),
           (x+.147,spring+radius+border+.089),(x-.147,spring+radius+border+.089)],
          z-.081,.094,LIME,"Kraft",CORE)


def column(book: Book, p: Part, x: float, z: float, y: float, top: float, r: float) -> None:
    """Stepped square foot, polygonal shaft, two paper rings and an abacus."""
    width=2.76*r
    for at,h,w,c in ((y,.15,width,STONE),(y+.15,.23,width*.88,LIME),
                     (top-.27,.16,width,LIME),(top-.11,.11,width+.11,STONE)):
        p.slab((x,at+h/2,z),(w,h,w),c,"Kraft",CORE)
    p.rod((x,y+.38,z),(x,top-.27,z),r,LIME,"Kraft",12,r*.87)
    for h in (y+.415,top-.344):
        p.disc((x,h+.052,z),r*1.128,.099,STONE,"Kraft",12,edge=CORE)
    book.block((x,y,z),width,width,top-y,parent=p)


def fronton(p: Part, y: float, z: float, w: float, depth: float, h: float) -> None:
    a=w/2
    p.slab((0,y-.19,z+depth/2),(w,.41,depth),LIME,"Kraft",CORE)
    p.slab((0,y-.31,z-.046),(w+.131,.061,.128),STONE)
    p.cut([(-a,y),(a,y),(0,y+h)],z,depth,LIME,"Kraft",STONE)
    p.cut([(-a+.91,y+.126),(a-.91,y+.126),(0,y+h-.218)],z-.018,.031,STONE,"Kraft")
    for side in (-1,1):
        p.panel([(0,y+h,z-.18),(side*(a+.22),y-.052,z-.18),
                 (side*(a+.22),y-.052,z+depth),(0,y+h,z+depth)],
                (0,-.14,0),TILE,"Book",LIME)
        p.beam((0,y+h-.17,z-.14),(side*(a+.06),y-.164,z-.14),.102,CREAM)
    for j in range(-int(a/.36)+1,int(a/.36)):
        p.slab((j*.36,y-.133,z-.062),(.107,.146,.129),CREAM,"Kraft",CORE)


def dome(p: Part, centre, r: float, glass: bool) -> None:
    """Laminated gores on the library. The observatory has a sliding shutter."""
    x,y,z=centre
    n=24
    height=r*(.72 if glass else .93)
    p.disc((x,y,z),r+.21,.32,STONE,"Kraft",32,edge=CORE)
    p.rod((x,y,z),(x,y+.54,z),r,IVY if glass else SLATE,"Kraft",n)
    p.disc((x,y+.61,z),r+.13,.121,CREAM,"Kraft",n,edge=CORE)
    y+=.605

    def at(i: int, j: int, extra: float=0):
        a,b=tau*i/n,pi*j/14
        return (x+(r+extra)*cos(a)*cos(b),y+(height+extra)*sin(b),z+(r+extra)*sin(a)*cos(b))

    for i in range(n):
        for j in range(7):
            shutter=not glass and 16<=i<20
            if glass:
                dye=("3f91a4","4ca9b2","65b4b8","30798f")[(i//2+j)%4]
            else:
                dye=SLATE if shutter else ("f7e9c9","fffbeb","d5dcdb")[i%3]
            surface=[at(i,j),at(i+1,j),at(i+1,j+1)]
            if j<6:
                surface.append(at(i,j+1))
            p.panel(surface,(0,-.054,0),dye,"Window" if glass else "Origami",CORE)
        if glass or i%2==0:
            p.stroke([at(i,j,.02) for j in range(8)],.05 if glass else .07,
                     STONE if glass else "a5b9bf","Kraft")
    if glass:
        for j in (2,4,6):
            p.stroke([at(i,j,.023) for i in range(n+1)],.047,CREAM,"Card")
        p.disc((x,y+height+.11,z),.22,.133,GOLD,"Gold",12)
    else:
        for side in (16,20):
            p.stroke([at(side,j,.061) for j in range(8)],.139,CREAM,"Kraft")
        p.rod((x,y+.75,z-r*.8),(x,y+1.58,z-r*1.02),.426,NAVY,"Book",14,.461)
        p.rod((x,y+1.58,z-r*1.02),(x,y+1.615,z-r*1.03),.381,"52bece","Window",14)
