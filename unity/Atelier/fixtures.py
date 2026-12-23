"""Shared hand cut furniture and paper fittings, at full cat scale."""
from __future__ import annotations

from math import cos,sin,pi,tau
from random import Random
from craft import Book,Part,P,Vector,Matrix,ZERO,X,Y,Z,CREAM,NAVY,INK,GOLD,CUT,CORE,RED,TEAL,KRAFT,SHADOW,SUN,PALE,LEAF,ROSE,tint,arc,turn
from lettering import mail_plane


def bench(p: Part,red: str="bc5d33",frame: str=NAVY) -> None:
    for s in (-1,1):
        x=.765*s
        p.cut([(x-.04,.091),(x+.04,.091),(x+.07,.533),(x-.051,.53)],.199,.109,frame,"Card",TEAL)
        p.rod((x,.041,-.227),(x,.496,-.194),.064,frame,n=6,top=.047)
        p.rod((x,.026,.253),(x,.496,.184),.064,frame,n=6,top=.047)
        p.beam((x,.449,-.268),(x,.449,.344),.089,frame)
        p.beam((x,.481,.231),(x,1.253,.389),.086,frame)
        p.beam((x,.721,-.179),(x,.784,.312),.071,frame)
        p.rod((x,.717,-.182),(x,.472,-.182),.044,frame,n=6)
        for z in (-.226,.251):
            p.disc((x,.08,z),.091,.108,frame,n=8)
    for j in range(3):
        dye=tint(red,j*.15)
        z=-.203+j*.188
        p.slab((0,.544,z),(2.079,.088,.172),dye,"Kraft",SHADOW)
        y=.734+.187*j
        p.panel([(-1.044,y-.081,.224+.038*j),(1.044,y-.081,.224+.038*j),(1.044,y+.08,.252+.038*j),(-1.044,y+.08,.252+.038*j)],(0,0,.054),dye,"Kraft",KRAFT,red)
        for s in (-1,1):
            p.oval((s*.873,y,.214+.038*j),.027,.027,.047,GOLD,"Gold",8)
            p.disc((s*.868,.597,z),.026,.011,GOLD,"Gold",8)


def bicycle(p: Part,c: str=RED) -> None:
    for side in (-1,1):
        hub=Vector((side*.561,.376,0))
        p.local(hub,(90,0,0))
        p.ring((0,.042,0),.368,.054,.079,INK,"Card",32,edge="66484a")
        p.ring((0,.046,0),.325,.029,.087,CUT,"Card",32,edge=CORE)
        p.local()
        p.rod(hub-Z*.091,hub+Z*.091,.057,NAVY,n=10)
        for j in range(14):
            a=tau*j/14
            outer=hub+Vector((.303*cos(a),.303*sin(a),0))
            p.beam(hub,outer,.009,CREAM)
        p.oval(hub-Z*.098,.038,.038,.01,GOLD,"Gold",8)
    back,front=Vector((-.561,.376,-.061)),Vector((.561,.376,-.061))
    saddle,neck,axle=Vector((-.172,.868,-.081)),Vector((.403,.869,-.082)),Vector((.021,.346,-.073))
    p.stroke([back,saddle,axle,back],.046,c)
    p.stroke([saddle,axle,neck,saddle],.069,c)
    p.beam((-.168,.73,-.077),(.454,.822,-.068),.021,GOLD,"Gold")
    p.stroke([front,neck,(.354,1.124,-.076)],.047,NAVY)
    p.beam(saddle,(-.22,1.036,-.079),.051,NAVY)
    p.disc((-.248,1.046,-.079),.153,.05,SHADOW,"Kraft",12,.098,CORE)
    p.oval((.021,.346,-.117),.107,.107,.066,TEAL,"Card",12)
    p.oval((.021,.346,-.128),.064,.064,.015,CUT,"Card",12)
    p.beam((.021,.346,-.134),(-.056,.247,-.132),.019,NAVY)
    p.slab((-.056,.247,-.189),(.116,.043,.121),SHADOW)
    p.stroke([(.245,1.129,-.371),(.372,1.121,-.294),(.372,1.121,.172),(.245,1.127,.263)],.041,NAVY)
    p.rod((.597,.768,-.042),(.586,1.013,-.046),.15,KRAFT,"Kraft",8,.216)
    for n in range(5):
        p.ring((.597,.811+n*.048,-.047),.172+n*.013,.017,.013,CUT,"Card",12)
    p.rod((-.034,.361,.068),(-.229,0,.173),.021,NAVY,n=5)


def handrail(p: Part,a: P|Vector,b: P|Vector,spacing: float=.98,h: float=.772,c: str=TEAL,
             *, shared_end: bool=False) -> None:
    a,b=Vector(a),Vector(b)
    count=max(1,round((a-b).length/spacing))
    for i in range(count if shared_end else count+1):
        q=a.lerp(b,i/count)
        p.rod(q,q+Y*h,.046,c,n=6)
        p.rod(q+Y*(h-.068),q+Y*(h+.047),.067,c,n=6)
        p.disc(q+Y*(h+.064),.061,.035,GOLD,"Gold",6)
        p.disc(q+Y*.107,.078,.102,c,n=6)
    for y,r in ((.267,.021),(.947,.049)):
        p.beam(a+Y*h*y,b+Y*h*y,r,c)


def open_book(p: Part,w: float=.691,cover: str=RED,writing: bool=True) -> None:
    for s in (-1,1):
        def page(layer: float,dy: float,dz: float) -> Vector:
            return Vector((w*s*layer,w*(dy+.174*layer),dz*w))
        for i,(width,z,dy,thick,col) in enumerate(((.512,.376,.054,.038,cover),(.481,.357,.094,.056,PALE),(.463,.353,.118,.013,CREAM))):
            p.panel([page(0,dy,-z),page(width,dy,-z),page(width,dy,z),page(0,dy,z)],(0,-w*thick,0),col,"Book",CORE if i else SHADOW)
        if writing:
            for j in range(7):
                u=.077*j-.21
                p.beam(page(.071,.123,u),page(.388-.062*(j%3),.123,u),.012*w,cover if j==6 else NAVY,"Book",.004*w,Y)
    p.rod((0,w*.056,-w*.376),(0,w*.056,w*.376),.043*w,cover,"Book",6)
    p.beam((.016*w,.136*w,-w*.147),(.017*w,.127*w,-w*.461),.051*w,GOLD,"Gold",.014*w,Y)


def table_lamp(p: Part,c: str=TEAL) -> None:
    p.disc((0,.047,0),.149,.059,c,n=12,edge=NAVY)
    p.disc((0,.073,0),.112,.026,CORE,"Gold",12)
    p.stroke([(0,.065,0),(0,.426,.125),(0,.698,-.003)],.036,NAVY)
    p.rod((0,.706,-.024),(0,.461,-.124),.103,c,"Card",12,.231)
    p.rod((0,.497,-.109),(0,.45,-.132),.211,"ffdc77","Lamplight",12,.235)
    p.rod((0,.469,-.117),(0,.456,-.132),.231,GOLD,"Gold",12,.253)
    p.rod((0,.466,-.139),(0,.39,-.152),.093,"ffe895","Lamplight",8,.046)

