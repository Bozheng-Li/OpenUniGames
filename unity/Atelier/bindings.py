"""The eleven saddle-stitched bindings and the repair bench share the same die lines as the roads."""
from __future__ import annotations

from math import atan2,degrees,pi,tau,cos,sin
from random import Random

from craft import Book,Part,Vector,X,Y,Z,ATLAS,CREAM,INK,RED,NAVY,GOLD,CORE,CUT,SHADOW,KRAFT,PALE,LEAF,TEAL,MINT,ROSE,SUN,tint
from grounds import valley
from seals import LACQUER,WATERMARK,seal

FACES=("ffde9b","a6d9d9","9edfd3","f6aaa3","d1e1b2","bcd9ef","ffdc78","f4af68","ffbe73","a6d0e7","e9e6da")
STITCH=("228983","3c456f","bb6247")


def jacket(p: Part,i: int,j: int,length: float) -> None:
    """Pressed card with three veneers, clipping notches, a scored valley and a sewn fore edge."""
    rim=LACQUER[i]
    face=tint(FACES[i],.23 if j%2 else .07)
    def edge(w,s):
        return [(-w+.092,s),(w-.092,s),(w,s+.072),(w,length*.5-.13),(w-.048,length*.5),
                (w,length*.5+.13),(w,length-.126),(w-.071,length-s),(-w+.081,length-s),(-w,length-.118),
                (-w,length*.5+.13),(-w+.048,length*.5),(-w,length*.5-.13),(-w,s+.074)]
    p.flat(edge(1.489,.061),-.068,.037,rim,"Kraft",SHADOW,tint(rim,.36))
    p.flat(edge(1.498,.036),-.019,.053,CORE,"Corrugated",KRAFT)
    p.flat(edge(1.49,.011),.001,.028,face,"Card",CUT)
    # Crushed paper in a hinge ends just below the visible upper face.
    p.rod((-1.463,-.021,0),(1.463,-.021,0),.034,PALE,"Card",8)
    for sign in (-1,1):
        x=sign*1.288
        p.rod((x-.109,-.021,0),(x+.109,-.021,0),.047,rim,"Card",8)
        p.disc((x,.018,length-.193),.053,.02,GOLD,"Gold",10)
        p.flat([(x-.038,.099),(x+.038,.099),(x+.014,length-.264),(x-.018,length-.236)],.012,.018,rim,"Card")
        for k in range(12):
            z=.154+k*(length-.312)/11
            x1=sign*(1.391-.225*max(0,.211-abs(z-length*.5)))
            p.beam((x1,.013,z-.03),(x1,.013,z+.029),.021,CREAM,"Card",.011,Y)
            p.beam((sign*1.48,-.054,z),(sign*1.505,-.032,z+.059),.019,CUT,"Card",.014,X)
    for k in range(16):
        x=-1.164+k*.155
        p.beam((x-.051,.012,.068),(x+.05,.012,.068),.022,tint(rim,.21,INK),"Card",.013,Y)
    x=.43 if len(ATLAS["road"][i]["coupling"])>1 else .081
    z=.52*length
    p.local((x,.027,z),(0,-90,0),(.417,.417,.417))
    seal(p,i)
    p.local()
    for k in range(j+1):
        x=.952
        z=(k-.5*j)*.133+length*.5
        p.flat([(x-.088,z-.073),(x,z-.012),(x+.088,z-.073),(x+.088,z-.016),(x,z+.059),(x-.088,z-.016)],.024,.013,rim)


def tie(p: Part,route: dict,index: int) -> None:
    """The visible stitching, arrowheads and reversed pull marks follow exactly the gearbox in the Atlas."""
    w=route["length"]
    for j,link in enumerate(route["coupling"]):
        front=index==link["driver"]
        last=index==link["follower"]
        if index<link["driver"] or index>link["follower"]:
            continue
        reverse=link["sign"]<0
        x=-1.057+j*.337
        tone=STITCH[j]
        a=w*.5 if front else 0
        b=w*.5 if last else w
        y=.033
        p.beam((x,y,a),(x,y,b),.103,tone,"Card",.015,Y)
        for k in range(11):
            z=(k+.5)*w/11
            if z<a+.055 or z>b-.055:continue
            p.beam((x-.041,.045,z+.021),(x+.041,.045,z-.021 if reverse else z+.021),.021,GOLD if reverse else MINT,"Card",.011,Y)
        if front:
            p.disc((x,.061,a),.141,.043,tone,"Card",14,edge=CORE)
            p.ring((x,.069,a),.084,.025,.01,CREAM,"Card",13)
        if last:
            p.flat([(x-.156,b-.141),(x+.156,b-.141),(x,b+.194)],.062,.043,tone,"Card",KRAFT)
            p.beam((x-.068,.077,b-.044),(x+.068,.077,b-.044),.026,CREAM,"Card",.024,Y)
            if not reverse:
                p.beam((x,.079,b-.113),(x,.079,b+.025),.024,CREAM,"Card",.019,Y)


def thumb(p: Part) -> None:
    p.disc((0,.012,0),.231,.047,PALE,"Card",12,edge=KRAFT)
    p.ring((0,.026,0),.213,.066,.019,GOLD,"Gold",12,edge=SUN)
    p.disc((0,.032,0),.138,.029,TEAL,"Card",12)
    for k in (-1,0,1):
        p.beam((-.044,.051,k*.058),(.044,.051,k*.058),.021,PALE,"Card",.028,Y)


def rest(p: Part,height: float,z: float,bottom: float,terminal: bool) -> None:
    """A folded, saddle-shaped support. The far rail indicates the target section even at night."""
    for s in (-1,1):
        x=s*1.687
        r=.137 if terminal else .089
        p.rod((x,bottom,z),(x,height-.186,z),r,SHADOW,"Kraft",8,.061)
        p.rod((x,height-.293,z),(x,height-.119,z),.079,KRAFT,"Kraft",8,.141)
        p.rod((x,height-.142,z),(x,height-.086,z),.148,GOLD,"Gold",8,.126)
        p.rod((x-.09,height,z),(x+.09,height,z),.135,NAVY,"Card",12)
        p.rod((x+.077,height,z),(x+.108,height,z),.103,GOLD,"Gold",12)
        if not terminal:
            for k in range(2):
                p.rod((x,height-.447-.09*k,z),(x,height-.409-.09*k,z),.103,PALE,"Card",7)
        p.beam((x,height-.28,z),(s*1.472,height-.095,z),.088,CORE,"Kraft")


def loom(book: Book,i: int,route: dict) -> None:
    c,axis,span,_=valley(route)
    base=c-axis*span*.5
    unit=book.part(f"Span{i}",base,(0,degrees(atan2(axis.x,axis.z)),0))
    length=route["length"]
    bottom=-1.806 if i in (1,2,10) else -2.46
    aim=book.part(f"Sights{i}",parent=unit)
    cradle=book.part(f"Trestle{i}",parent=unit)
    height,z=0,0
    for j,pitch in enumerate(route["fold"]):
        p=book.part(f"Leaf{i}_{j}",(0,height,z),(-45*pitch,0,0),parent=unit)
        jacket(p,i,j,length)
        tie(p,route,j)
        q=book.part(f"Eye{i}_{j}",(1.172,.051,.49*length),parent=p)
        thumb(q)
        h=height+sin(pitch*pi/4)*length
        end=z+cos(pitch*pi/4)*length
        rest(cradle,h,end,bottom,j==len(route["fold"])-1)
        # A guide strung across the far posts. Its line describes the goal in profile.
        a=Vector((-1.719,height,z))
        b=Vector((-1.719,h,end))
        aim.beam(a,b,.059,NAVY,"Card")
        aim.beam(a+X*.026,b+X*.026,.049,GOLD,"Gold")
        for k in range(6):
            at=a.lerp(b,(k+.5)/6)+X*.028
            aim.rod(at-X*.013,at+X*.048,.063,PALE,"Card",7)
        # Bevelled tunnel walls and a pair of braced under-sills.
        for s in (-1,1):
            left=Vector((s*1.727,height-.34,z))
            right=Vector((s*1.727,h-.34,end))
            cradle.beam(left,right,.071,tint(LACQUER[i],.36,KRAFT),"Card")
            low=left.lerp(right,.5)
            low.y=bottom+.071
            if bottom+.457<min(left.y,right.y):
                cradle.beam(left,low,.047,KRAFT,"Kraft")
                cradle.beam(right,low,.047,KRAFT,"Kraft")
        height,z=h,end
    if route.get("patch"):
        repair(book,unit,route)


def repair(book: Book,unit: Part,route: dict) -> None:
    """The washi sits on the underside of the roller. Each band straddles both lips of a real cut."""
    k=route["patch"]-1
    sign=-1 if k==1 else 1
    piece=book.part(f"Bindery{k}",(0,0,-route["notch"]),(0,0 if sign==1 else 180,0),unit)
    rng=Random(927+k)
    lip=(route["width"]-.054)*.5
    shade=("ffe1c9","ffebb7","ffdfb3")[k]
    rim=("db6a60","208084","ad542e")[k]
    wash=("fb846e","55bbae","ffb34b")[k]
    for s in (-1,1):
        torn=[(-lip+j*lip/25,s*(.208+rng.uniform(-.08,.048))) for j in range(51)]
        outside=[(x,z+s*.095) for x,z in torn]
        piece.flat([*torn,(lip,s*.364),(-lip,s*.364)],.018,.184,CORE,"Torn",SHADOW)
        piece.flat([*outside,(lip,s*.369),(-lip,s*.369)],.029,.037,shade,"Card",CUT)
        for x,z in torn[1:-1]:
            piece.beam((x,.019,z+.023*s),(x+rng.uniform(-.019,.018),.013,z-rng.uniform(.02,.09)*s),.015,CREAM,"Torn",.005,Y)
        piece.beam((s*1.656,.042,-.344),(s*1.656,.042,.344),.079,rim,"Card",.028,Y)
        piece.disc((s*1.658,.067,.003),.107,.033,NAVY,n=12)
        piece.disc((s*1.658,.079,.003),.064,.017,CREAM,n=12)
    piece.slab((0,-.977,0),(lip*2+.084,.196,.883),SHADOW,"Kraft",INK)
    for j in range(13):
        x=(j-6)*.23
        piece.beam((x,-.849,-.321),(x+.187,-.849,.321),.046,CORE,"Kraft")
    w=3.672/24
    for j in range(24):
        strip=book.part(f"Ribbon{k}_{j}",((j-12)*w,.091,0),parent=piece)
        strip.flat([(0,-.389),(w,-.389),(w,.389),(0,.389)],.006,.012,wash,"Card",rim,PALE)
        strip.flat([(.003,-.381),(w-.003,-.381),(w-.003,.381),(.003,.381)],.008,.004,wash,"Washi",rim,PALE)
        for s in (-1,1):
            strip.beam((0,.008,s*.347),(w,.008,s*.347),.037,CREAM,"Washi",.004,Y)
            strip.beam((.041,.009,s*.303),(.111,.009,s*.303),.012,rim,"Washi",.005,Y)
        if j%4<2:
            strip.flat([(.02,-.17),(.074,-.113),(.13,-.181),(.072,.184)],.011,.006,PALE,"Washi")
        elif k==0:
            strip.beam((.036,.011,-.231),(.117,.011,.226),.056,rim,"Washi",.006,Y)
        elif k==1:
            for s in (-1,1):
                strip.disc((.073,.014,s*.158),.054,.009,CREAM,"Washi",9)
        else:
            strip.flat([(.015,0),(.074,-.225),(.139,0),(.089,.201)],.011,.006,rim,"Washi")
    spool=book.part(f"Spool{k}",(-1.811,.367,0),parent=piece)
    spool.rod((0,0,-.443),(0,0,.443),.223,CORE,"Kraft",18)
    for s in (-1,1):
        spool.rod((0,0,.398*s),(0,0,.448*s),.284,rim,"Card",24)
        spool.rod((0,0,.441*s),(0,0,.457*s),.229,CREAM,"Card",24)
        spool.rod((0,0,.451*s),(0,0,.492*s),.119,NAVY,"Card",14)
        spool.rod((0,0,.482*s),(0,0,.511*s),.084,GOLD,"Gold",14)
        for n in range(4):
            a=n*pi/2
            x,y=.17*cos(a),.17*sin(a)
            spool.rod((x,y,.457*s),(x,y,.474*s),.038,rim,"Card",8)


def make() -> None:
    book=Book("Bindings")
    for i,r in enumerate(ATLAS["road"]):
        loom(book,i,r)
    book.save()

