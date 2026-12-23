"""One continuous sheet with eleven die-cut valleys. All road centrelines come from CampusAtlas."""
from __future__ import annotations

from math import atan2,ceil,cos,degrees,floor,pi,sin,sqrt,tau
from random import Random

from craft import Book,Part,Vector,P,ZERO,X,Y,Z,ATLAS,point,site,bezier,arc,CREAM,INK,RED,NAVY,GOLD,CORE,CUT,SHADOW,KRAFT,PALE,LEAF,TEAL,MINT,ROSE,SUN,tint
from garden import BLOOM,CANOPY,CYPRESS,EMBER,LEMON,FROST,tree,flower_bed,tuft,wildflowers,cushion
from lamps import lantern
from paper_paths import die
from lettering import capitals,mail_plane

EDGE=("d88a76","d89077","ca7c72","ea9474","e2a555","deb466","e6ab57","c5784b","ca643a","70acb4","66a9b2")
PATH=("ffe8cb","f1cab2","ffdac1","ffe1c9","ffebc4","ffebb7","ffdab3","fbcc8e","ffdfb3","d2dfdb","ddf2eb")
LAWN_X=(-265,204)
LAWN_Z=(-67,218)


def valley(road: dict) -> tuple[Vector,Vector,float,float]:
    q=point(road["centre"])
    axis=point(road["axis"]).normalized()
    span=sum(cos(a*pi/4)*road["length"] for a in road["fold"])
    return q,axis,span,road["channel"]


def lawn(book: Book) -> None:
    cuts=[]
    for route in ATLAS["road"]:
        c,d,length,w=valley(route)
        r=Vector((d.z,0,-d.x))
        e=d*length*.5+r*w*.5
        cuts.append((round(c.x-abs(e.x),5),round(c.x+abs(e.x),5),round(c.z-abs(e.z),5),round(c.z+abs(e.z),5)))
        if route.get("patch"):
            tear=c-d*(length*.5+route["notch"])
            e=d*.26+r*(route["width"]*.5-.051)
            cuts.append((round(tear.x-abs(e.x),5),round(tear.x+abs(e.x),5),
                         round(tear.z-abs(e.z),5),round(tear.z+abs(e.z),5)))
    zlist=sorted(set([*LAWN_Z,*[v for slot in cuts for v in slot[2:]]]))
    p=book.part("Meadow")
    for z,zz in zip(zlist,zlist[1:]):
        last=LAWN_X[0]
        for x,xx,a,b in sorted(cuts)+[(LAWN_X[1],LAWN_X[1],-500,500)]:
            if not a<=(z+zz)*.5<=b:
                continue
            p.face([(last,-.047,z),(last,-.047,zz),(x,-.047,zz),(x,-.047,z)],"b2cc84","Card")
            last=xx
    p.slab((-30.5,-3.294,75.5),(469,.61,285),"618e6b","Kraft",CORE)
    for x,xx,z,zz in cuts:
        corner=[(x,z),(x,zz),(xx,zz),(xx,z)]
        for y,yy,c in [(-.047,-.178,"91ac5d"),(-.178,-.261,CORE),(-.261,-.327,CUT),(-.327,-2.985,"9a5236")]:
            for i,(u,v) in enumerate(corner):
                a,b=corner[i-1]
                p.face([(a,y,b),(a,yy,b),(u,yy,v),(u,y,v)],c,"Kraft")
    rng=Random(1911)
    prints=[]
    for row in range(12):
        for col in range(20):
            p=book.part(f"Watermark{row}_{col}",(-183+18*col,-.043,-7+16*row))
            for _ in range(25):
                u,v=rng.uniform(-8.86,8.86),rng.uniform(-7.95,7.95)
                x,z=u-183+18*col,v-7+16*row
                if z<-2.47 or any(a-2<x<b+2 and c-2<z<d+2 for a,b,c,d in cuts):
                    continue
                # A single inlaid layer. Reject intersecting ellipses instead
                # of spraying near-coplanar patches over the lawn.
                h=floor(rng.random()*3)*.001
                rx,rz=rng.uniform(.51,2.31),rng.uniform(.18,.89)
                colour=rng.choice(["accc78","b9d386","aaca7d","bed489","aec675"])
                if any(abs(x-a)<rx+w and abs(z-b)<rz+t for a,b,w,t in prints):
                    continue
                prints.append((x,z,rx,rz))
                p.face(reversed(arc((u,h,v),rx,8,depth=rz)[:-1]),colour,"Card")


def soften(points: list[Vector],step: float=.486) -> list[Vector]:
    """Round the hand-placed corners without moving the ends or cutting through a station."""
    track=[points[0]]
    for a,b,c in zip(points,points[1:],points[2:]):
        dist=min(1.41,(a-b).length*.29,(b-c).length*.29)
        if dist<.084:
            continue
        u=b+(a-b).normalized()*dist
        v=b+(c-b).normalized()*dist
        track.extend(bezier(u,b.lerp(u,.27),b.lerp(v,.27),v,6))
    track.append(points[-1])
    res=[track[0]]
    for a,b in zip(track,track[1:]):
        d=(b-a).length
        if d<.021:
            continue
        n=max(1,ceil(d/step))
        res.extend(a.lerp(b,j/n) for j in range(1,n+1))
    return res


def strips(curve: list[Vector]) -> list[Vector]:
    return [Y.cross((curve[min(i+1,len(curve)-1)]-curve[max(i-1,0)]).normalized()) for i in range(len(curve))]


def roadsides(p: Part,line: list[Vector],r: float,y: float,track: str,trim: str,paint: bool,seed: int) -> None:
    right=strips(line)
    press=die.start(line)
    press.cut(p,r+.108,0,y-.033,.13,"aa6749","Kraft",SHADOW)
    press.cut(p,r,0,y,.059,track,"Card",trim)
    if r<.96:
        return
    width=r*.25 if paint else .126
    press.cut(p,r-.008,r-width,y+.022,.036,tint(track,.28,CREAM),"Card",trim)
    press.cut(p,r-.038,r-.061,y+.029,.008,trim,"Card")
    if paint:
        press.cut(p,r-width-.081,r-width-.124,y+.008,.008,tint(trim,.34),"Card")
    for sign in (-1,1):
        prev=-1
        for i,(q,side) in enumerate(zip(line,right)):
            if i==0 or i==len(line)-1 or (prev>=0 and (q-line[prev]).length<.64):
                continue
            prev=i
            start=q+Y*(y+.025)+side*sign*(r-.004)
            if not press.clear(start,r,.048):
                continue
            p.beam(start,start-side*sign*(width-.011),.011,tint(trim,.26),normal=Y,depth=.006)
            if paint and i%3==0:
                a=q+side*sign*(r-.476)+Y*(y+.009)
                p.beam(a,a+side.cross(Y)*.144,.044,CREAM,normal=Y,depth=.006)


def split(road: dict) -> tuple[list[Vector],list[Vector]]:
    q,axis,span,width=valley(road)
    points=[Vector((a["x"],0,a["z"])) for a in road["points"]]
    for i,(a,b) in enumerate(zip(points,points[1:])):
        if (a-q).dot(axis)<=0<=(b-q).dot(axis) and (a-q).cross(axis).length<.12 and (b-q).cross(axis).length<.12:
            return points[:i+1]+[q-axis*(span*.5+.008)], [q+axis*(span*.5+.008)]+points[i+1:]
    raise ValueError(f"Missing straight landing at {q}")


def gutter(book: Book,i: int) -> None:
    road=ATLAS["road"][i]
    c,d,span,w=valley(road)
    p=book.part(f"Gutter{i}",c,(0,degrees(atan2(d.x,d.z)),0))
    water=i in (1,2,10)
    bottom=-1.793 if water else -2.41
    p.slab((0,bottom-.098,0),(w+.04,.19,span+.04),"479ba1" if water else "916545","Card",SHADOW)
    rng=Random(i*66)
    if water:
        p.slab((0,bottom+.013,0),(w-.009,.02,span-.006),"91ded2","Ripple")
        for j in range(23):
            x,z=rng.uniform(-w*.41,w*.41),rng.uniform(-span*.47,span*.47)
            p.disc((x,bottom+.038,z),rng.uniform(.066,.298),.006,MINT if j%2 else CREAM,"Cellophane",8,.023)
    for sign in (-1,1):
        z=sign*(span/2+.091)
        p.slab((0,-.073,z),(min(w,road["width"]+.081),.156,.192),PALE,"Corrugated",KRAFT)
        p.slab((0,.023,z),(3.192,.03,.147),GOLD,"Gold",CORE)
        for s in (-1,1):
            x=s*1.796
            p.slab((x,-1.089,z),(.198,2.769,.39),KRAFT,"Corrugated",CUT)
            p.slab((x,.394,z),(.269,.517,.29),TEAL if water else RED,"Card",SHADOW)
            p.disc((x,.691,z),.201,.073,GOLD,"Gold",8,edge=KRAFT)
            p.rod((x,.689,z),(x,.801,z),.129,CUT,"Origami",6,.031)
            for j in range(4):
                p.slab((x,.162+.098*j,z),(.213,.024,.326),GOLD,"Gold")
        for j in range(6):
            x=.42+j*.223
            p.beam((sign*x,.047,z-.069),(sign*x-.046,.047,z+.069),.051,RED,"Card",.008,Y)
        side=sign*(w/2-.083)
        for k in range(4):
            p.slab((side,bottom+.39+k*.364,0),(.205,.039,span-.02),CORE if k%2 else KRAFT,"Corrugated",CUT)
        for k in range(7):
            zc=(k-3)*span/7
            tuft(p,(sign*(w*.5-.311),bottom-.029,zc),.397+rng.random()*.457,CYPRESS if water else CANOPY,i+k)
            if k%2==0:
                wildflowers(p,(sign*(w*.5-.432),bottom+.053,zc),rng.uniform(.366,.748),[ROSE,SUN,CREAM][i%3],k)
    for n,points in enumerate(split(road)):
        a=book.part(f"Way{i}_{n}")
        segments=[points]
        if n==0 and road.get("patch"):
            lip=c-d*(span*.5+road["notch"])
            # Trim away the part that was torn out so the lawn and path share a hole.
            keep=len(points)-1
            while keep>1 and (points[keep-1]-lip).dot(d)>-1.259:
                keep-=1
            segments=[points[:keep]+[lip-d*1.189,lip-d*.682,lip-d*.311],[lip+d*.311,points[-1]]]
        for section in segments:
            roadsides(a,soften(section),road["width"]*.5,(-.01095,-.00976,-.00836,-.00717,-.00566,-.00449,-.00321,-.00186,-.00046,.00091,.00227)[i],PATH[i],EDGE[i],i in (0,3,5,7,8),i)
    # A punched direction tab readable on either end of the valley.
    for side in (-1,1):
        x=side*(w*.5+(.622 if i!=1 else 2.16))
        # Leave the parallel bike lane on Huayuan Road clear at the east end.
        offset=3.862 if i==4 and side>0 else (.61 if i==1 else 1.14)
        z=side*(span*.5+offset)
        # Reverse signs sit on dry paper clear of the library colonnade
        # (its approach axis points south) and the south bank of Yueya.
        if i==8 and side<0:
            x=-2.083
        if i==10 and side<0:
            x,z=-3.55,-1.438
        guide=book.part(f"Finger{i}_{side}",(x,0,z),parent=p)
        guide.rod((0,-.061,0),(0,1.469,0),.078,KRAFT,n=7,top=.063)
        guide.rod((0,1.432,0),(0,1.561,0),.084,GOLD,n=7,top=.032)
        guide.slab((0,.09,0),(.286,.246,.252),TEAL)
        guide.cut([(-.83,.844),(.625,.844),(.864,1.113),(.625,1.382),(-.83,1.382)],-.124,.139,CREAM,"Card",CORE,PALE)
        guide.cut([(-.832,1.298),(.688,1.298),(.622,1.388),(-.832,1.388)],-.139,.019,RED,"Origami")
        for k in range(3):
            guide.cut([(.651-.03*k,1.113),(.499-.03*k,1.032),(.499-.03*k,1.194)],-.146,.013,RED,"Origami")
        book.block((x,0,z),.234,.194,1.441,role="Trunk",parent=p)


SIDE_PATHS=[(lane["width"]*.5,[(q["x"],q["z"]) for q in lane["points"]]) for lane in ATLAS["side"]]


def strip_point(line: list[Vector],side: list[Vector],j: int,r: float,y: float) -> Vector:
    return line[j]+side[j]*r+Y*y


class Pavement:
    """Give intersecting cuts distinct levels, including their two inlaid rules."""
    def __init__(self):
        self.occupied = {}

    def level(self, lane: dict, line: list[Vector], radius: float) -> float:
        keys = set()
        for at in line:
            for x in range(floor((at.x-radius-.65)/2),floor((at.x+radius+.65)/2)+1):
                for z in range(floor((at.z-radius-.65)/2),floor((at.z+radius+.65)/2)+1):
                    keys.add((x,z))
        used = {y for key in keys for y in self.occupied.get(key,())}
        levels = (-.0378,-.0351,-.0324,-.0297,-.027,-.0243,-.0216,-.0189) if lane["grade"]=="Lane" else (-.01695,-.01353,-.0117,-.0092,-.0067,-.0042,-.0017)
        level = next(y for y in levels if y not in used)
        for key in keys:
            self.occupied.setdefault(key,[]).append(level)
        return level


def secondary(book: Book) -> None:
    pavement=Pavement()
    for i,(r,points) in enumerate(SIDE_PATHS):
        lane=ATLAS["side"][i]
        line=soften([Vector((x,0,z)) for x,z in points],1.117)
        p=book.part(f"SidePath{i}")
        kind=lane["grade"]
        if kind=="Deck":
            continue
        if kind=="Lane":
            shade=("e5ac77","f1ba8b","edb483","f4be8c","efc28f")[i%5]
            y=pavement.level(lane,line,r)
            right=strips(line)
            stroke=die.start(line)
            stroke.cut(p,r,0,y,.093,shade,"Kraft","cc7c56")
            stroke.cut(p,r-.042,r-.103,y+.009,.025,PALE,"Card")
            for sign in (-1,1):
                for j in range(2,len(line),4):
                    if not stroke.clear(line[j]+right[j]*sign*r,r,.058):
                        continue
                    p.beam(strip_point(line,right,j,sign*(r-.142),y+.018),
                           strip_point(line,right,j,sign*(r-.249),y+.018),.031,CREAM,normal=Y,depth=.008)
        else:
            track,trim={"Avenue":("dfb092","b0674f"),"Boulevard":("a99287","cb724d"),
                        "Cycle":("83bb9a","496f67")}[kind]
            roadsides(p,line,r,pavement.level(lane,line,r),track,trim,True,i)
            if kind=="Boulevard":
                previous=None
                for j in range(1,len(line),2):
                    q=line[j].copy()
                    if previous is not None and (previous-q).length<1.44:
                        continue
                    previous=q.copy()
                    q.y=.004
                    p.beam(q,q+(line[j-1]-line[j]).normalized()*.96,.068,CUT,normal=Y,depth=.011)
                for x,z in [(-147.74,110.12),(-119.4,110.15),(-66.09,110.56),(-19,110.19),
                            (38.66,109.2),(66,109.1),(86.94,109.1)]:
                    for n in range(-6,7):
                        p.slab((x,.015,z+n*.389),(2.74,.013,.211),CREAM if abs(n)<6 else GOLD)
    # South street, bicycle path and ivory zebra crossing.
    p=book.part("SouthEsplanade")
    p.slab((2.079,-.122,-6.806),(271.83,.18,3.932),"9b9191","Kraft",KRAFT)
    p.slab((2.079,-.078,-4.054),(271.83,.114,1.569),"e7b47c","Card",PALE)
    p.slab((0,-.06,-2.952),(28,.094,1.726),"f3ce9d","Card",KRAFT)
    for i in range(235):
        x=(i-117)*1.13
        if not -3<x<5:
            p.slab((x,-.027,-6.767),(.692,.014,.069),CUT)
            p.slab((x,-.014,-4.763),(.681,.014,.034),GOLD)
    for i in range(11):
        p.slab((84.2,.018,-5.035-.344*i),(2.011,.013,.196),PALE,"Card",CORE)
        p.slab((2.288,-.016,-5.035-.344*i),(2.01,.013,.196),PALE,"Card",CORE)
    for r,dy,c in [(5.44,-.008,"e19164"),(5.33,-.002,"ffe3bf"),(4.725,.004,"ffd39d"),(4.65,.009,"ffdfb5")]:
        p.disc((.22,dy,.223),r,.061,c,"Card",52,r*.857,KRAFT)
    for k in range(17):
        x=(k-8)*.604
        for s in (-1,1):
            if abs(x)>3.42:
                continue
            p.slab((x,.013,-3.59+s*.222),(.586,.006,.386),("ffe0b7","ffdfba","ffdbb2")[(k+s)%3])
    for s in (-1,1):
        for n in range(14):
            x=s*(4.101+.551*n)
            p.slab((x,-.015,-4.919),(.54,.061,.114),CREAM if n%2 else TEAL)


def entrance_gardens(book: Book) -> None:
    p=book.part("SpringBorders")
    for s in (-1,1):
        for j,(x,z,r,d) in enumerate([(5.541,-2.044,1.173,.647),(7.79,-1.24,1.068,.872),(10.273,-.972,1.155,.712),(7.541,2.684,.921,.577)]):
            flower_bed(p,(x*s,0,z),r,d,(RED,ROSE,CREAM,"ff685a",GOLD),j+s*13,22)
            book.block((x*s,0,z),1.58*r,1.441*d,.329,role="Planter")
    for i in range(18):
        a=i*2.39996
        x,z=sin(a)*4.63,cos(a)*3.876
        if z<-.48 and abs(x)>2.82:
            p.blade((x,.047,z),(x+.146,.03,z+.091),(-.062,0,.067),(0,.014,0),BLOOM[i%5],"Origami")
    # The brass postbox. Slots and sill leave a visible opening.
    p=book.part("FirstLetter",(-2.81,.428,-1.428))
    p.disc((0,.106,0),.32,.106,NAVY,"Card",16,edge=CORE)
    p.rod((0,.096,0),(0,.711,0),.166,RED,n=10,top=.134)
    for y in (.238,.575):
        p.disc((0,y,0),.181,.032,GOLD,"Gold",16)
    p.slab((0,.966,.083),(.724,.752,.344),"ae3833","Card",RED)
    cap=[(-.386,1.282),(-.386,1.178),(.386,1.178),(.386,1.282)]
    for i in range(13):
        a=pi*i/12
        cap.append((.386*cos(a),1.293+.271*sin(a)))
    p.cut(cap,-.337,.624,RED,"Card","a82d29")
    p.cut([(-.364,.563),(.364,.563),(.364,1.038),(-.364,1.038)],-.316,.225,RED,"Card",SHADOW)
    for s in (-1,1):
        p.slab((s*.326,1.097,-.199),(.08,.17,.194),RED,"Card",SHADOW)
    p.slab((0,1.115,-.105),(.58,.147,.024),INK)
    p.slab((0,1.179,-.343),(.677,.033,.142),GOLD,"Gold")
    mail_plane(p,(0,.774,-.351),.302)
    p.oval((0,1.314,-.363),.103,.103,.039,NAVY,"Card")
    p.oval((0,1.314,-.387),.083,.083,.039,GOLD,"Gold")
    book.block((-2.81,.421,-1.428),.699,.648,1.53,role="Trunk")
    board=book.part("CampusGuide",(3.76,0,-3.002),(0,26,0))
    for x in (-.44,.44):
        board.rod((x,0,0),(x,2.06,0),.065,NAVY,n=6)
        board.disc((x,2.06,0),.094,.097,GOLD,"Gold",8)
        board.slab((x,.086,0),(.214,.231,.266),TEAL)
    board.cut([(-.61,.606),(.611,.606),(.611,1.893),(.473,2.007),(-.61,2.007)],-.177,.14,TEAL,"Kraft",CORE)
    board.cut([(-.548,.672),(.547,.672),(.547,1.687),(-.548,1.687)],-.192,.024,PALE,"Card")
    capitals(board,"CAMPUS",(0,1.854,-.205),.139,CREAM)
    board.oval((-.233,1.306,-.225),.211,.112,.022,"72c3c3")
    for k in range(4):
        x=.044+k*.118
        board.beam((x,1.38,-.225),(x,1.517,-.225),.082,RED)
        board.beam((x-.027,.874,-.222),(x-.027,1.157,-.222),.061,KRAFT)
    board.beam((-.257,.791,-.224),(-.257,1.074,-.224),.11,ROSE)
    board.beam((-.374,1.19,-.244),(.427,1.317,-.244),.021,NAVY)
    board.beam((-.049,.755,-.244),(-.027,1.514,-.244),.022,NAVY)
    book.block((3.76,0,-3.002),1.203,.268,1.981,26,role="Trunk")


def make() -> None:
    book=Book("Grounds")
    lawn(book)
    secondary(book)
    for i in range(11):
        gutter(book,i)
    from walls import perimeter
    perimeter(book)
    entrance_gardens(book)
    from planting import engrave
    engrave(book)
    from xiasha_margin import trim
    trim(book)
    book.save()
    die.save()

