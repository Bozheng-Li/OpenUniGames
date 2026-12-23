"""Non-playable scenery beyond the cut margin. No extra addresses on the map."""
from __future__ import annotations

from math import cos, sin, tau
from random import Random

import shapely as sh

from campus_ground import stock
from campus_plan import Plan
from craft import Part, CORE, CREAM, TEAL, NAVY, KRAFT, Vector, tint


def copse(p: Part, x: float, y: float, z: float, h: float, leaf: str, rng: Random) -> None:
    """A small cut-out canopy read both from the street and from an aircraft."""
    base = Vector((x,y,z))
    crown = Vector((x+rng.uniform(-.5,.5),y+h*.71,z+rng.uniform(-.4,.4)))
    p.rod(base,crown,h*.045,"81623e","Kraft",5,h*.017)
    join = base.lerp(crown,.65)
    for j in range(3):
        a = tau*(j+rng.uniform(.01,.126))/3
        tip = crown+Vector((cos(a),.36*(j-1),sin(a)))*(h*.192)
        p.rod(join,tip,h*.024,"865638","Kraft",4,h*.012)
        dye = tint(leaf,.051*j)
        foot = tip+Vector((0,-.149*h,0))
        peak = tip+Vector((0,h*(.196+j*.034),0))
        ring = []
        for i in range(7):
            angle = i*tau/7+a
            r = h*(.246-.052*(i%2))
            ring.append(tip+Vector((r*cos(angle),.18*r*(i%3),r*sin(angle))))
        for i,q in enumerate(ring):
            p.face([ring[i-1],q,foot],tint(dye,-.11),"Leaf")
            p.face([peak,q,ring[i-1]],tint(dye,.042*(i%3)),"Leaf")


def barge(p: Part, x: float, z: float, angle: float) -> None:
    """Fold the stern and bow up out of a common keel."""
    p.local((x,-1.265,z),(0,angle,0))
    p.cut([(-4.4,.94),(-3.06,-.045),(2.817,-.045),(4.33,1.022),(2.34,.79),(-2.68,.79)],
          -.904,1.808,NAVY,"Kraft",KRAFT)
    p.slab((-.719,1.31,0),(3.684,1.046,1.4),CREAM,"Kraft",CORE)
    p.slab((-.719,1.909,0),(4,.152,1.62),TEAL,"Kraft",CORE)
    for s in (-1,1):
        for i in range(5):
            p.slab((-2.12+i*.691,1.374,.72*s),(.51,.58,.04),"658d9a")
        for n in range(2):
            p.flat([(4.05,.78*s),(8.45+n*4,(1.91+n)*s),(10.5+n*4,(2.429+n)*s)],
                   .075+n*.023,.02,"dcf3eb")
    p.rod((.622,1.912,0),(.622,3.45,0),.067,KRAFT,n=5)
    p.cut([(.656,2.775),(.656,3.418),(1.545,3.13)],-.042,.084,"ce5c3b","Book")
    p.local()


def river_valley(p: Part, plan: Plan, rng: Random) -> None:
    """Frame the northeast gate with trees, folds of farmland and a pale river."""
    bank = sh.LineString([(-264,-62),(-140,62),(-78,105),(89,150),(189,177)])
    water = sh.Polygon([*bank.coords,(193,239),(-304,239),(-304,-67)])
    rim = plan.edge.buffer(.2,join_style="mitre")
    land = sh.box(-253,-183,185,154)-rim-water
    verge = (rim.buffer(10.3,quad_segs=6)-rim) & land
    stock(p,verge,lambda *_:-1.044,"91b574","Origami")
    stock(p,verge.boundary.buffer(.122,quad_segs=2) & land,lambda *_:-.976,"e6c588","Kraft")
    # The boundary remains at its full surveyed length. The much smaller
    # grain in the outer register suggests depth over the paper frame.
    for i in range(3):
        dye=("76aa97","a5bf71","d5c284")[i]
        patch=(bank.buffer(11.7-i*3.36,quad_segs=3) & land)-rim.buffer(10.31)
        stock(p,patch,lambda *_,j=i:-1.223+.054*j,dye,"Torn")
    fields=land & sh.box(-155,-102,177,138)
    fields-=rim.buffer(10.5)
    fields-=bank.buffer(11.8)
    paths=sh.union_all([sh.LineString([(-120,77),(-43,61),(26,46),(102,16),(143,4)]),
                        sh.LineString([(139,94),(78,80),(0,86),(-53,102),(-84,101)]),
                        sh.LineString([(17,113),(3,61),(1,26)]),
                        sh.LineString([(171,18),(148,12),(122,-10),(92,-94)])])
    stock(p,paths.buffer(1.63,quad_segs=3) & fields,lambda *_:-2.004,"e5c884","Kraft")
    stock(p,paths.buffer(.92,quad_segs=3) & fields,lambda *_:-1.957,"ae9782","Kraft")
    fields-=paths.buffer(1.72)
    seeds=sh.MultiPoint([(rng.uniform(-160,188),rng.uniform(-124,145)) for _ in range(196)])
    pieces=sh.get_parts(sh.voronoi_polygons(seeds))
    shades=("bacc80","97ba77","bdb968","86a867","c2ce82","86b77f","c7bb76")
    for n,shape in enumerate(pieces):
        plot=(shape & fields).buffer(-.22,join_style="mitre")
        if plot.is_empty:
            continue
        stock(p,plot,lambda *_,k=n:-2.386+.014*(k%12),rng.choice(shades),"Origami")
        if plot.area>94 and n%3==1:
            rows=sh.MultiLineString([[(x,156),(x-59,-139)] for x in range(-140,237,3)])
            stock(p,plot & rows.buffer(.209),lambda *_:-2.108,"c4ce88","Kraft")
    for _ in range(128):
        parent=sh.Point(rng.uniform(-183,157),rng.uniform(-142,118))
        if parent.distance(plan.edge)>33 and parent.distance(bank)>19 and parent.distance(paths)>4:
            continue
        hue=rng.choice(("54926d","658764","749e65","809d5b","497f71","abb85d"))
        for j in range(4):
            q=sh.Point(parent.x+rng.uniform(-6,6),parent.y+rng.uniform(-7,7))
            if not land.contains(q) or q.distance(plan.edge)<3.55 or q.distance(paths)<2.86:
                continue
            copse(p,q.x,-3.299,q.y,rng.uniform(5.73,10.16),hue,rng)
    for i in range(53):
        x=-89+i*3.93
        z=49.4+min(0,x+84)*.18-max(0,x+84)*.177-max(0,x+7)*.135
        q=sh.Point(x,z+5.42)
        if not verge.contains(q) or plan.edge.distance(q)<3.1:
            continue
        copse(p,q.x,-1.05,q.y,rng.uniform(4.376,7.38),rng.choice(("708d6b","6aaf75","bc9b5a")),rng)
    for values in [(-152,63,-42),(-88,114,-29),(-47,125,-13),(38,146,-11)]:
        barge(p,*values)


def old_lane(p: Part, plan: Plan, rng: Random) -> None:
    """Sidewalk, street trees, shop awnings and zebra stripes at the road ends."""
    cut = plan.edge.buffer(.12,join_style="mitre")
    blocks = sh.box(-124,-76,230,78)-cut
    streets = sh.union_all([sh.box(-4,-83,4,87),sh.box(214,-81,220,88),sh.box(-151,-55.3,253,-46.7)])
    paved = (streets.buffer(2.27,join_style="mitre") & blocks) - streets
    stock(p,paved,lambda *_:-1.127,"e3c498","Kraft")
    stock(p,paved.boundary.buffer(.124,join_style="mitre") & paved,lambda *_:-1.062,CREAM,"Card")
    rear=(cut.buffer(4.271,join_style="mitre")-streets.buffer(2.29,join_style="mitre")) & blocks
    stock(p,rear,lambda *_:-1.185,"97a865","Torn")
    for x in (-6.37,6.37,210.93,223.09):
        for j in range(8):
            p.slab((x,-1.048,-54.29+.929*j),(.354,.009,.621),CREAM)
    for i in range(-22,44):
        x=i*5.28
        if abs(x)<7 or abs(x-217)<6.93:
            continue
        mid=sh.Point(x,-45.58)
        if paved.contains(mid):
            copse(p,x,-1.15,mid.y,rng.uniform(4.44,6.29),rng.choice(("609569","839c60","b89d55")),rng)
    for ring in sh.get_parts(plan.edge.buffer(2.6,join_style="mitre").boundary):
        for step in range(3,int(ring.length),5):
            q=ring.interpolate(step)
            if not rear.contains(q) or streets.distance(q)<3.92 or q.distance(plan.edge)<2.46:
                continue
            copse(p,q.x,-1.245,q.y,rng.uniform(4.39,7.76),rng.choice(("639265","6f9e76","749155","a0b762")),rng)


def city_block(p: Part, x: float, z: float, side: int, width: float, h: float,
               dye: str, index: int) -> None:
    """Pitched roofs and little strips of sun shade viewed over the older streets."""
    p.local((x,-1.38,z),(0,0 if side>0 else 180,0))
    w=width*.5
    p.slab((0,h*.5,0),(width,h,7.1),dye,"Torn",tint(dye,.36))
    p.slab((0,h+.186,0),(width+.292,.372,7.44),CREAM,"Card",CORE)
    if index%3:
        tone=("766250","925344","806967","855d4a")[index%4]
        for sign in (-1,1):
            p.panel([(-w+.87,h+1.617,0),(w-.87,h+1.617,0),(w+.084,h+.393,3.627*sign),
                     (-w-.084,h+.393,3.627*sign)],(0,-.106,0),tone,"Kraft",CORE)
            p.panel([((w+.084)*sign,h+.393,3.627),((w-.87)*sign,h+1.617,0),
                     ((w+.084)*sign,h+.393,-3.627)],(-.106*sign,0,0),tint(tone,-.092),"Kraft",CORE)
        p.slab((0,h+1.66,0),(width-1.462,.111,.183),CORE)
    else:
        p.slab((.581,h+.852,.917),(3.34,.96,2.33),tint(dye,.13),"Kraft")
        p.slab((.581,h+1.374,.917),(3.52,.084,2.54),CREAM)
    bays=4 if width>8.34 else 3
    for y in range(2,int(h),3):
        for k in range(bays):
            dx=width*((k+.5)/bays-.5)
            p.slab((dx,y,-3.586),(width*.662/bays,1.253,.072),"647d8b","Kraft",CORE)
            p.slab((dx,y,-3.635),(.091,1.252,.046),CREAM)
        p.slab((0,y-.664,-3.69),(width-.283,.1,.288),tint(dye,.35))
    shade=("537881","a45642","578876","c38443")[index%4]
    p.panel([(-w*.87,3.23,-3.554),(w*.87,3.23,-3.554),(w*.87,2.896,-4.866),
             (-w*.87,2.896,-4.866)],(0,-.155,0),shade,"Kraft",CREAM)
    p.local()

