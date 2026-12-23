"""Die-cut gears, hinged pointers and heat-pressed axles."""
from __future__ import annotations

from math import sin,cos,tau
from craft import Part,Vector,X,Y,Z,GOLD,CUT,CORE,KRAFT,SHADOW,CREAM,NAVY,INK,tint,arc


def gear(p: Part,r: float,teeth: int,c: str,stock: str="Gold",spokes: int=6) -> None:
    p.ring((0,.019,0),r*.966,r*.169,.095,c,stock,teeth*2,edge=KRAFT)
    p.ring((0,.033,0),r*.911,r*.031,.014,tint(c,.51),stock,teeth*2,edge=CORE)
    p.ring((0,.021,0),r*.788,r*.051,.081,CORE,"Card",teeth*2,edge=SHADOW)
    for j in range(teeth):
        t=j*tau/teeth
        def tip(w: float,q: float) -> tuple[float,float]:
            return (r*cos(t+w*tau/teeth)*q,r*sin(t+w*tau/teeth)*q)
        p.flat([tip(-.331,.93),tip(-.172,1.096),tip(.161,1.096),tip(.344,.93)],.018,.102,c,stock,SHADOW)
    for j in range(spokes):
        a=tau*j/spokes
        u=Vector((cos(a),0,sin(a)))
        n=Y.cross(u)
        p.panel([(u*d+n*width)*r+Y*.017 for d,width in ((.088,-.108),(.779,-.058),(.779,.061),(.088,.117))],
                (0,-.081,0),c,stock,KRAFT)
        p.disc(u*r*.654+Y*.037,.031*r,.021,CUT,"Card",7)
    p.disc((0,.047,0),r*.269,.122,tint(c,.134),stock,14,edge=CORE)
    p.ring((0,.069,0),r*.216,r*.103,.044,NAVY,"Card",14,edge=SHADOW)
    p.disc((0,.074,0),r*.096,.034,GOLD,"Gold",9)


def needle(p: Part,r: float,w: float,c: str) -> None:
    shape=[(-w*.83,-.443),(w*.83,-.443),(w*.49,r-.354),(w,r-.31),(0,r),(-w,r-.31),(-w*.49,r-.354)]
    p.flat(shape,0,.045,c,"Card",SHADOW)
    p.flat([(-w*.5,-.417),(0,-.418),(0,r-.226),(-w*.3,r-.344)],.009,.013,tint(c,.34),"Origami",CORE)
    p.ring((0,.014,-.433),w*1.031,w*.49,.064,c,"Card",18,edge=CORE)
    p.disc((0,.041,0),w*1.31,.112,KRAFT,"Gold",16)
    p.disc((0,.057,0),w*.83,.034,CUT,"Card",12)

