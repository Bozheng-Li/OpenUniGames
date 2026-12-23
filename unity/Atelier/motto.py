"""Four original, unoutlined ink cuts. Geometry on either side of a fold shares the fold line."""
from __future__ import annotations

from collections.abc import Callable
from math import atan2,cos,floor,pi,sin,tau
from random import Random
from craft import Book,Part,P,Vector,ZERO,X,Y,Z,CUT,KRAFT,CREAM,CORE,NAVY,INK,TEAL,RED,GOLD,PALE,SHADOW,turn,ATLAS,point
from joinery import wall
from gears import gear

# 32-unit cells. Width, centreline anchor pairs. One path for each pen lift.
GLYPHS=(
    ((2.4,(9,10,16,4,16,28)),(2.2,(7,28,25,28))),
    ((2.3,(6,9,11,4,21,4,26,9,25,14,6,28,27,28)),),
    ((2.3,(6,4,25,4,14,15,22,15,26,19,26,24,22,28,10,28,6,24)),),
    ((2.4,(21,29,21,4,4,21,29,21)),),
)
SNOW="c2eff9"
BACK="d38339"
CINNABAR="a02f27"
START=1.175
PITCH=.238
SLANT=.103


def split(poly: list[Vector],line: Callable[[Vector],float]) -> list[list[Vector]]:
    plus,minus=[],[]
    q=poly[-1]
    a=line(q)
    for v in poly:
        b=line(v)
        if a*b<0:
            pt=q.lerp(v,a/(a-b))
            plus.append(pt)
            minus.append(pt)
        if b>=0:
            plus.append(v)
        if b<=0:
            minus.append(v)
        a,q=b,v
    return [chain for chain in (plus,minus) if len(chain)>=3]


def phases(poly: list[Vector],index: int) -> list[list[Vector]]:
    """Split each printed face at all the true ridges, including any crossing the character."""
    if index==0:
        return split(poly,lambda v:v.y-.122)
    if index!=1:
        return [poly]
    pitch=.324
    low=floor(min(v.y for v in poly)/pitch)
    high=floor(max(v.y for v in poly)/pitch)
    rows=[poly]
    for j in range(low+1,high+1):
        rows=[piece for row in rows for piece in split(row,lambda v:v.y-j*pitch)]
    def warp(v: Vector) -> float:
        u=abs((v.y/pitch+1)%2-1)
        return v.x-(u-.5)*SLANT
    final=[]
    for row in rows:
        lo=floor(min(warp(v) for v in row)/PITCH)
        hi=floor(max(warp(v) for v in row)/PITCH)
        pieces=[row]
        for i in range(lo+1,hi+1):
            pieces=[q for part in pieces for q in split(part,lambda v:warp(v)-i*PITCH)]
        final+=pieces
    return final


def applique(p: Part,index: int,xy: list[tuple[float,float]],z: float,thick: float,c: str,stock: str,edge: str,back: str) -> None:
    pieces=phases([Vector((x,y,z)) for x,y in xy],index)
    for piece in pieces:
        p.panel(piece,(0,0,thick),c,stock,edge,back)


def ink(p: Part,index: int) -> None:
    s=1.272/32
    for j,(w,points) in enumerate(GLYPHS[index]):
        path=[Vector(((points[i]-16+.029*(16-points[i+1]))*s,(16-points[i+1])*s)) for i in range(0,len(points),2)]
        axis=(path[-1]-path[-2]).normalized()
        path.append(path[-1]+axis*s*.38)
        left=[]
        right=[]
        for k,q in enumerate(path):
            a=(q-path[k-1]).normalized() if k>0 else (path[1]-q).normalized()
            b=(path[k+1]-q).normalized() if k<len(path)-1 else a
            u=(a+b).normalized()
            width=.501*w*s/max(.713,u.dot(a))
            wgt=.839 if k==0 else .692 if k==len(path)-1 else 1.0
            perp=Vector((-u.y,u.x))*width*wgt
            left.append(q+perp)
            right.append(q-perp)
        for k in range(len(left)-1):
            outline=[left[k],left[k+1],right[k+1],right[k]]
            applique(p,index,outline,-.0135-j*.00039,.012,CINNABAR,"Stationery",CINNABAR,CINNABAR)


def edge(p: Part,index: int) -> None:
    perimeter=[(-.784,-.807),(.713,-.807),(.793,-.724),(.793,.739),(.727,.816),(-.723,.816),(-.787,.754)]
    applique(p,index,perimeter,0,.038,CREAM,"Stationery",CORE,"ffc269")
    for side in (-1,1):
        for j in range(10):
            x=side*.742
            y=(j-4.5)*.156
            if index==0 and abs(y-.122)<.04:
                continue
            applique(p,index,[(x-.018,y),(x+.018,y),(x+.018,y+.031),(x-.018,y+.031)],-.005,.006,
                     BACK,"Punched",BACK,BACK)
        for j in range(7):
            x=(j-3)*.201
            y=side*.745
            applique(p,index,[(x-.051,y),(x+.051,y),(x+.041,y+.021),(x-.063,y+.021)],-.004,.006,
                     CORE,"Stationery",CORE,CORE)
    ink(p,index)
    if index==0:
        applique(p,index,[(-.732,.118),(.75,.118),(.75,.132),(-.732,.132)],-.004,.005,"e1bb7a","Washi",CORE,CORE)
        p.cut([(.309,.811),(.668,.811),(.553,1.039),(.405,1.046)],.017,.033,RED,"Washi",CORE)
        p.oval((.48,.924,.002),.042,.038,.047,CUT,"Gold",10)


def fastener(book: Book,holder: Part) -> None:
    p=book.part("Pin",(.592,.432,-.104),parent=holder)
    p.rod((0,0,-.121),(0,0,.379),.059,TEAL,"Card",11)
    p.oval((0,0,-.143),.164,.165,.091,NAVY,"Kraft",14,edge=CORE)
    p.oval((0,0,-.161),.126,.126,.029,GOLD,"Gold",14)
    p.beam((-.078,-.073,-.172),(.076,.076,-.172),.039,RED)
    p.local(ZERO,(-90,0,0))
    gear(p,.297,8,"e3a045",spokes=4)
    p.local()
    p.cut([(-.102,.247),(0,.423),(.102,.247)],-.193,.041,RED,"Card",CORE)
    p.rod((-.198,-.046,-.137),(-.194,-.048,-.278),.042,TEAL,n=8)
    for i in range(8):
        a=tau*i/8
        holder.oval((.592+.371*sin(a),.432+.371*cos(a),-.056),.029,.029,.035,GOLD if i>0 else RED,"Gold",9)
    holder.cut([(.556,.859),(.59,.776),(.684,.859)],-.041,.034,RED,"Origami",KRAFT)


def ice(book: Book,holder: Part) -> None:
    rng=Random(1223)
    count=16
    strip=1.664/count
    sheet=book.part("Rime",(-.816,0,-.057),parent=holder)
    for i in range(count):
        p=book.part(f"Hail{i}",(i*strip,0,0),parent=sheet)
        bl=.638+sin(i*.857)*.089
        br=.638+sin((i+1)*.857)*.089
        tl=.731+cos(i*.62)*.082
        tr=.731+cos((i+1)*.62)*.082
        p.cut([(0,-bl),(strip,-br),(strip,tr),(0,tl)],0,.026,"e7f6f2","Snow","86bcca",SNOW)
        for j in range(15):
            h=-.617+j*.092
            r=rng.uniform(.034,.069)
            p.oval((strip*.5,h,-.013),r,.081,.015,rng.choice((SNOW,CREAM,"e4f6f3","e8f8ff")),"Snow",9,edge=PALE)
        if i==count-1:
            p.cut([(-.04,.438),(.151,.428),(.221,.641),(-.049,.701)],-.066,.039,RED,"Washi",CORE)
            p.beam((.026,.488,-.073),(.131,.587,-.073),.033,CREAM)
            p.beam((.026,.488,-.073),(.105,.485,-.073),.033,CREAM)
            p.beam((.026,.488,-.073),(.014,.567,-.073),.033,CREAM)


def mount(book: Book) -> None:
    for i,info in enumerate(ATLAS["motto"]):
        v=point(info)
        base=book.part(f"Plinth{i}",v)
        b=Vector((v.x,0,v.z+.367))
        book.block(b,1.742,.983,1.977,role="Wall")
        # Rear triangular easels recall the low six stones on the real south lawn.
        for side in (-1,1):
            base.local((side*.798,0,0),(0,-90*side,0))
            base.cut([(.071*side,.238),(.777*side,.238),(.203*side,1.89),(.119*side,1.89)],-.027,.053,
                     PALE,"Corrugated",KRAFT)
            base.local()
        for j in range(3):
            h=.092-j*.016
            base.slab((0,.086+j*.079,.346),(1.872-j*.082,h,1.245-.106*j),("985932","ecad67","f9d799")[j],"Kraft",KRAFT)
        wall(base,0,1.061,.172,1.678,1.738,.087,TEAL,"Card",CORE,PALE)
        wall(base,0,1.078,.126,1.616,1.648,.068,"f5ac52","Kraft",KRAFT)
        base.rod((-.874,.326,.012),(.874,.326,.012),.049,NAVY,"Card",8)
        holder=book.part(f"CardFrame{i}",(0,1.122,0),parent=base)
        p=book.part(f"Word{i}",parent=holder)
        edge(p,i)
        for side in (-1,1):
            base.oval((side*.833,.325,-.044),.057,.056,.121,GOLD,"Gold",8)
        if i==2:
            fastener(book,holder)
        if i==3:
            ice(book,holder)

