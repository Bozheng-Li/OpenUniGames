"""Fuchun valley, trailing willows and two independently folded birds on Keming."""
from __future__ import annotations

from math import cos, sin, tau
from random import Random

import shapely as sh

from campus_plan import Plan
from campus_margins import copse
from craft import Book, Part, Vector, X, Y, Z, CORE, CREAM, INK, tint
from garden import bough, cushion


def willow(p: Part) -> None:
    """The ends of the pendulous strips are trimmed above the lantern pole."""
    rng=Random(430)
    palette=("437853","658d44","78aa59","a3be64","bcd556")
    stem=[Vector(q) for q in [(0,-.1,0),(-.02,.53,.01),(.075,1.73,0),(-.09,2.51,-.08),
                             (.23,3.31,.01),(.29,4.68,.175)]]
    bough(p,stem,.242,.063)
    for k in range(6):
        a=k*tau/6
        p.rod((.287*cos(a),.012,.287*sin(a)),(-.01,.266,.005),.063,"81452e","Kraft",5,.043)
    for j in range(9):
        angle=j*2.398
        d=X*cos(angle)+Z*sin(angle)
        right=d.cross(Y)
        start=stem[3 if j<4 else 4]
        crown=d*(2.12-.134*j)+Y*(4.011+j*.186)
        arm=start.lerp(crown,.53)+Y*.423
        bough(p,[start,arm,crown],.109,.022,6)
        cushion(p,crown-Y*.116,.831,.694,palette[1+j%3],Y,j+42)
        for k in range(5):
            u=(k-2)*.37
            mid=crown+right*u+d*(.294+rng.random()*.367)+Y*(rng.random()*.395-.12)
            p.rod(crown,mid,.023,palette[0],"Kraft",4,.013)
            low=rng.uniform(2.96,3.665)
            prev=mid
            for i in range(7):
                t=(i+1)/7
                q=mid+d*(.265*sin(t*2.661)) + Y*((low-mid.y)*t) + right*(.097*t*t)
                p.rod(prev,q,.017-.007*t,palette[0],"Leaf",4,.016-.008*t)
                for sign in (-1,1):
                    reach=rng.uniform(.172,.291)
                    delta=d*(.152+.071*t)+right*(sign*reach)-Y*reach
                    p.blade(prev,prev+delta,(right+Y*sign)*.064,d*.06,palette[(i+k)%4+1],"Leaf")
                prev=q


def pleats(p: Part, rows, hue: str, face: str, n: int=10) -> None:
    """A fully closed paper volume swept along the centre of the bird."""
    last=None
    for x,y,h,w in rows:
        ring=[Vector((x,y+h*cos(i*tau/n),w*sin(i*tau/n))) for i in range(n)]
        if last is None:
            p.face(reversed(ring),hue,"Origami")
        else:
            for j in range(n):
                dye=face if j in (0,1,2,n-1) else hue
                p.face([last[j-1],last[j],ring[j],ring[j-1]],tint(dye,-.033*(j%3)),"Origami")
        last=ring
    p.face(last,face,"Origami")


def goose(book: Book, index: int, x: float, z: float, radius: float, scale: float) -> None:
    """The folded stern faces -X. The yoke is the centre of a clear circle."""
    piv=book.part(f"PoolOrbit{index}",(x,-.043,z))
    p=book.part(f"Goose{index}",(0,0,radius),parent=piv,scale=(scale,)*3)
    pleats(p,[(-.63,.233,.012,.085),(-.432,.121,.112,.193),(-.171,.109,.214,.285),
              (.142,.097,.209,.259),(.294,.144,.136,.171),(.382,.148,.049,.058)],
           "e6dece",CREAM)
    for side in (-1,1):
        root=Vector((.152,.183,side*.214))
        end=Vector((-.558,.324,side*.141))
        crease=Vector((-.205,.241,side*.332))
        for a,b,tone in [(root,(-.135,.343,side*.178),"fffbe7"),
                         ((-.135,.343,side*.178),end,"f2efde"),
                         (end,(-.225,.101,side*.294),"e6dfc2"),
                         ((-.225,.101,side*.294),root,"f3eee2")]:
            p.panel([a,b,crease],(0,-.014,-side*.019),tone,"Book","d1c097")
        for i in range(3):
            at=Vector((-.117-.088*i,.191+i*.036,side*(.299-.018*i)))
            p.blade(at,at+Vector((-.27,.034,-.055*side)),Y*.067,Z*(side*.041),CREAM,"Origami")
        # Webbed feet fold into the keel under the waterline.
        p.flat([(-.044,side*.121),(-.252,side*.056),(-.294,side*.208)],-.071,.031,"ee8534")
    neck=book.part(f"GooseNeck{index}",(.214,.204,0),parent=p)
    line=[Vector(t) for t in ((0,-.032,0),(.046,.052,0),(.066,.149,0),(.049,.287,0),
                             (.06,.393,0),(.101,.492,0))]
    rings=[]
    for j,centre in enumerate(line):
        width=(.147,.124,.094,.075,.073,.081)[j]
        ring=[centre+Vector((width*cos(t*tau/9),0,width*sin(t*tau/9))) for t in range(9)]
        if rings:
            for t in range(9):
                neck.face([rings[-1][t-1],ring[t-1],ring[t],rings[-1][t]],tint(CREAM,-.026*(t%3)),"Origami")
        else:
            neck.face(ring,CREAM,"Origami")
        rings.append(ring)
    neck.face(reversed(rings[-1]),CREAM,"Origami")
    head=book.part(f"GooseHead{index}",(.091,.485,0),parent=neck)
    pleats(head,[(-.085,.006,.043,.032),(-.044,.021,.098,.072),(.047,.028,.114,.111),
                 (.134,.003,.079,.082),(.156,-.025,.048,.062)],"f5efd9",CREAM)
    pleats(head,[(.113,-.01,.058,.08),(.182,-.027,.039,.069),(.295,-.067,.012,.044)],
           "d95821","ffab32",8)
    head.rod((.136,.026,0),(.159,.066,0),.041,"f39533",n=7,top=.026)
    for side in (-1,1):
        head.oval((.074,.043,.101*side),.024,.026,.013*side,INK,n=10)
        head.oval((.083,.055,.115*side),.006,.007,.002*side,CREAM,n=8)
        head.oval((.192,-.016,.067*side),.011,.005,.005*side,"a74b28",n=8)
    wake=book.part(f"GooseWake{index}",(0,.023,0),parent=p)
    for i in range(2):
        for sign in (-1,1):
            a,b=(38,158) if sign>0 else (202,322)
            wake.ring((-.123-.229*i,.006*i,0),.615+.279*i,.024,.006,
                      "cefff9" if i==0 else "90e5dc","Washi",n=21,start=a,end=b,ratio=.673)


def flock(book: Book, plan: Plan) -> None:
    # The orbit and heading live on the editable sheet, also read by the Player.
    lake=plan.pools["Keming"]
    homes=[]
    for i,(x,z,r,scale) in enumerate(((-19,-39,3.27,1),(-9.21,-48.67,2.387,.918))):
        room=sh.Point(x,z).buffer(r+1.62)
        if not lake.contains(room) or any(other.intersects(room) for other in homes):
            raise ValueError("Check the goose paths against the cut shoreline")
        homes.append(room)
        goose(book,i,x,z,r,scale)


def hills(p: Part, plan: Plan) -> None:
    """Five adjoining, closed strips trace the landward silhouette of the school."""
    rng=Random(4194)
    leaf=("528765","54836a","658c55","789959","387568","87a85b")
    base=Vector((-26,0,-40))
    grid=[]
    # Each radial starts outside the paper rim, even on the westward dog-leg.
    count=69
    for k in range(count):
        a=1.937+2.501*k/(count-1)
        d=Vector((sin(a),0,cos(a)))
        end=base+380*d
        line=sh.LineString([(base.x,base.z),(end.x,end.z)])
        reach=sh.get_coordinates(line.intersection(plan.edge))
        r=max(line.project(sh.Point(pt)) for pt in reach)+5.6
        fringe=min(1,k/7,(count-1-k)/9)
        depth=.67+.33*fringe
        swell=sin(10.2*a+1)+.256*sin(28*a)
        distant=cos(a*12.64)+.339*sin(23*a+.73)
        row=[]
        for j,(offset,high) in enumerate(((0,-2.31),(11,5.57+2.737*swell),
                                         (26,12.276+4.18*swell),(39,7.217+3.142*swell),
                                         (62,21.65+7.11*distant),(94,34.97+11.76*sin(8.11*a)))):
            pos=base+d*(r+offset*depth+rng.uniform(-2.1,2.1))
            pos.y=high*fringe+rng.uniform(-1.01,1.31) if j else high
            row.append(pos)
        grid.append(row)

    under=Vector((0,-.436,0))
    def facet(a: Vector,b: Vector,c: Vector,tone: str,layer: int):
        if (b-a).cross(c-a).y<0:
            b,c=c,b
        p.face((a,b,c),tone,"Torn")
        p.face((c+under,b+under,a+under),tint(tone,-.23),"Torn")
        if layer>2:
            return
        for _ in range((3,6,2)[layer]):
            u,v=rng.random(),rng.random()
            if u+v>1:
                u,v=1-u,1-v
            q=a+(b-a)*u+(c-a)*v
            if q.y>.924 and plan.edge.distance(sh.Point(q.x,q.z))>2.87:
                copse(p,q.x,q.y-.191,q.z,rng.uniform(2.21,4.35),rng.choice(leaf),rng)
    for u,v in zip(grid,grid[1:]):
        for i,dye in enumerate(("80a465","679864","52826c","538a83","649198")):
            a,b,c,d=u[i],v[i],v[i+1],u[i+1]
            hue=tint(dye,rng.uniform(-.079,.091))
            light=tint(hue,rng.uniform(.039,.156))
            if rng.random()>.42:
                facet(a,b,c,hue,i)
                facet(c,d,a,light,i)
            else:
                facet(a,b,d,light,i)
                facet(d,b,c,hue,i)
    edge=[row[0] for row in grid[:-1]]+grid[-1][:-1]+[row[-1] for row in grid[::-1][:-1]]+grid[0][::-1][:-1]
    for i,b in enumerate(edge):
        a=edge[i-1]
        p.face((a,b,b+under,a+under),CORE,"Kraft")
