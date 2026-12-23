"""Paper joinery at the scale of the campus. All wall faces look towards -Z in their own frames."""
from __future__ import annotations

from math import atan2,cos,degrees,sin,tau
from random import Random
from craft import Book,Part,P,Vector,Matrix,X,Y,Z,ZERO,arc
from craft import turn,CREAM,CUT,CORE,SHADOW,KRAFT,GOLD,RED,TEAL,NAVY,PALE,INK,MINT,ROSE,SUN,LEAF,tint,bezier
from fixtures import handrail

SAND="f0c999"
PUTTY="e1c5a6"
SILL="eec58d"
BLUE_GREY="356379"
SHUTTER="1e425c"
WINDOWS=("306880","447688","39637a","3b7685","427b86","2a596e","548892")
WOOD=("9e542f","c07947","e8994c","ca7245","b16b34")
SPINES=("e88347","294362","ebad4e","3a917f","a23f38","f7725f","8f698e","567995","ffe4a6","377979","a95b4b","ca5059")


def wall(p: Part,x: float,y: float,z: float,w: float,h: float,d: float,c: str=CREAM,stock: str="Card",
         edge: str=CORE,back: str=PALE) -> None:
    p.cut([(x-w*.5,y-h*.5),(x+w*.5,y-h*.5),(x+w*.5,y+h*.5),(x-w*.5,y+h*.5)],z,d,c,stock,edge,back)


def arc_frame(p: Part,a: P|Vector,b: P|Vector,hinge: P|Vector=ZERO) -> tuple[float,float]:
    a,b=Vector(a),Vector(b)
    yaw=-degrees(atan2(b.z-a.z,b.x-a.x))
    p.local((a+b)*.5-Vector(hinge),(0,yaw,0))
    return (a-b).length,yaw


def glass(p: Part,w: float,h: float,x: float,y: float,z: float,seed: int,columns: int=3,night: bool=False,
          timber: str=SHUTTER,clear: bool=False,open_height: float=.674) -> None:
    """Recessed reveals, a raised sill, a clerestory and separately glazed lights."""
    if not clear:
        wall(p,x,y,z+.036,w,h,.069,SHUTTER,"Card",PUTTY,CREAM)
    ww=w/columns
    for i in range(columns):
        q=x+(i+.5)*ww-.5*w
        k=seed*3+i*11
        dye=WINDOWS[k%len(WINDOWS)] if not clear else ("92c4c1","9fdad1","96cbc6")[i%3]
        stock="Cellophane" if clear else ("Window" if night and k%7 not in (0,2,3) else "Card")
        wall(p,q,y,z+.019,ww-.024,h-.027,.014,dye,stock,dye,dye)
        if not clear and k%3!=0:
            x0=q-ww*.439
            high=y+h*.477
            p.face([(x0,high,z+.011),(x0+ww*.417,high,z+.011),(x0+ww*.864,high-.43*h,z+.011),
                    (x0+ww*.663,high-.43*h,z+.011)],tint(dye,.137),stock)
        if i:
            wall(p,q-ww*.5,y,z-.027,.035,h,.078,timber,"Card",timber,timber)
    for side in (-1,1):
        wall(p,x+side*(w*.5-.017),y,z-.027,.047,h,.081,timber,"Card",timber,timber)
        wall(p,x,y+side*(h*.5-.024),z-.027,w,.044,.082,timber,"Card",timber,timber)
    if open_height>0:
        wall(p,x,y+(open_height-.5)*h,z-.031,w,.032,.072,timber,"Card",timber,timber)
    p.slab((x,y-.5*h-.033,z-.052),(w+.039,.073,.194),CREAM,"Card",SILL)


def column(p: Part,base: P|Vector,h: float,width: float=.211,c: str=CREAM,reed: bool=True) -> None:
    q=Vector(base)
    w=width*.5
    if reed:
        p.rod(q,q+Y*h,w*1.14,c,n=8,top=w*1.04)
        for j in range(4):
            d=Vector((cos(j*tau/4),0,sin(j*tau/4)))
            p.beam(q+Y*.241+d*w*1.085,q+Y*(h-.24)+d*w,.017,SILL)
    else:
        p.slab(q+Y*h*.5,(width,h,width),c,"Card",c)
        for i in (-1,1):
            p.beam(q+X*w*i-Y*.013-Z*w,q+X*w*i+Y*h-Z*w,.024,SILL)
    for y,k,thick,c in [(.077,1.43,.172,SHUTTER),(.191,1.323,.069,CORE),(h-.206,1.179,.041,CORE),(h-.091,1.47,.183,SAND)]:
        p.slab(q+Y*y,(width*k,thick,width*k),c,"Card",c)


def arch(p: Part,w: float,h: float,y: float,z: float,c: str=CREAM,frame: str=TEAL) -> None:
    """Lintel with rolled shoulders. The arch and its paper backing are both open."""
    for side in (-1,1):
        def curve(t: float) -> list[Vector]:
            return bezier((side*(w*.5+t),y+h-.617,z),(side*(w*.5+t),y+h-.249+t,z),
                          (side*(w*.5-.194+t),y+h+t,z),(side*(w*.5-.657),y+h+t,z),8)
        p.band(curve(0),curve(.18),(0,0,.221),c,"Card",SILL)
        p.stroke([v-Z*.013 for v in curve(.047)],.038,frame)
        wall(p,side*(w*.5+.09),y+(h-.617)*.5,z,.18,h-.617,.221,c,"Card",CORE)
        wall(p,side*(w*.5+.044),y+(h-.617)*.5,z-.021,.027,h-.617,.041,frame,"Card",frame)
    wall(p,0,y+h+.09,z,w-1.306,.18,.221,c,"Card",CORE)
    wall(p,0,y+h+.047,z-.032,w-1.306,.031,.041,frame,"Card",frame)


def stairs(book: Book,p: Part,at: P,w: float,n: int,run: float,rise: float,yaw: float=0,
           c: str=CREAM,railing: bool=True,base: float=0) -> None:
    """A scored flight with closed risers and a matching walkable inclined proxy."""
    p.local(at,(0,yaw,0))
    for i in range(n):
        z=(i+.5)*run/n
        height=rise*(i+1)/n
        p.slab((0,height*.5,z),(w,height,run/n+.001),c,"Card",SILL)
        p.slab((0,height-.019,z-.017),(w+.064,.052,run/n+.026),c,"Card",c)
        p.slab((0,height+.011,z-run/n*.347),(w-.066,.008,.022),KRAFT,"Kraft",KRAFT)
    if railing:
        for side in (-1,1):
            a,b=(side*w*.475,rise/n*.89,run*.022),(side*w*.475,rise,run*.97)
            handrail(p,a,b,1.29,.79)
            for i in range(n//3+1):
                u=i/max(1,n//3)
                rail=Vector(at)+turn(0,yaw,0) @ Vector((side*w*.475,rise*u,run*u))
                book.block(rail,.069,.121,.87,yaw,"Rail")
    p.local()
    centre=Vector(at)+turn(0,yaw,0) @ Vector((0,base,run*.5))
    book.block(centre,w,run,.015,yaw,"Ramp",rise=rise)


def bookshelf(p: Part,w: float,seed: int,rows: int=4) -> None:
    """Spine tapes and gilt series bands stand proud of the shelf face."""
    rng=Random(seed)
    h=.511*rows+.177
    wall(p,0,h*.5,.187,w,h,.037,"704334","Kraft",CORE,"b57549")
    for sign in (-1,1):
        wall(p,(w-.071)*.5*sign,h*.5,-.248,.079,h,.474,"974b36","Kraft",SILL,SHADOW)
        wall(p,(w-.071)*.5*sign,h*.5,-.253,.032,h-.08,.013,GOLD,"Gold",CORE)
    p.slab((0,.061,0),(w+.035,.114,.49),SHADOW,"Kraft",NAVY)
    for row in range(rows):
        y=row*.511+.141
        p.slab((0,y,0),(w-.066,.059,.489),KRAFT,"Kraft","a64b2a")
        total=round((w-.16)/.113)
        for i in range(total):
            x=-w*.5+.082+(i+.5)*(w-.164)/total
            width=(w-.173)/total*rng.uniform(.741,.978)
            r=round(rng.uniform(.28,.456),3)
            z=rng.uniform(-.232,-.175)
            c=rng.choice(SPINES)
            cy=y+.031+r*.5
            wall(p,x,cy,z,width,r,.302,c,"Book",tint(c,.276),SHADOW)
            if i%3!=0:
                for band in (.135,.84):
                    wall(p,x,y+.031+r*band,z-.005,width*.946,.015,.009,CUT if i%2 else GOLD,"Book",CUT)
            elif i%4:
                wall(p,x,cy+.04,z-.004,width*.628,r*.236,.008,CUT,"Book",CUT)
            if i%7==1:
                wall(p,x,cy+.069,z-.007,.015,r*.353,.009,NAVY,"Book",NAVY)
    for row in range(rows):
        y=row*.511+.146
        for i in range(round(w/.139)):
            width=(w-.069)/round(w/.139)
            x=-.5*w+.038+(i+.5)*width
            height=rng.uniform(.284,.427)
            c=rng.choice(SPINES)
            wall(p,x,y+height*.5,.223,width*.956,height,.047,c,"Book",CORE,c)
            wall(p,x,y+height*.746,.272,width*.614,.042,.009,PALE,"Book",KRAFT,PALE)
            if i%3:
                wall(p,x,y+.046,.272,width*.916,.016,.01,GOLD,"Book",KRAFT,GOLD)
        p.slab((0,y-.039,.244),(w,.053,.107),KRAFT,"Kraft",SAND)
    p.slab((0,h-.017,0),(w+.087,.079,.541),KRAFT,"Kraft","b97341")
    p.slab((0,h+.021,0),(w+.06,.018,.53),CUT,"Card",CORE)


def stool(p: Part,width: float=.543) -> None:
    p.slab((0,.571,0),(width,.086,.493),"b77143","Kraft",SHADOW)
    for x in (-.199,.199):
        for z in (-.172,.172):
            p.beam((x,.56,z),(x*1.221,0,z*1.287),.049,NAVY)
        p.beam((x,.54,-.21),(x,1.156,-.286),.043,TEAL)
    for j in range(2):
        wall(p,0,.931+.151*j,-.282-.017*j,width,.119,.057,"cf8344","Kraft",CORE)

