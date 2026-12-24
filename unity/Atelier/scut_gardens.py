"""GZIC's covered lake crossing, kapok, palm avenues and athletics grounds."""
from __future__ import annotations

from math import cos, sin
from random import Random

from campus_plan import Plan, box_at, merge
import shapely as sh
from campus_border import hem
from campus_detail import canopy_tag
from campus_ground import crossing, substrate
from campus_grove import dress
from campus_margins import city_block
from campus_sport import make_sports
from craft import Book, Part, Vector, CORE, CREAM, CUT, GOLD, KRAFT, NAVY, RED, TEAL, tint
from garden import BLOOM, CANOPY, CYPRESS, EMBER, LEMON, Y, blossom, bough, cushion

TILE, SHADE, CLAY = "27695c", "193e45", "b74733"


def gallery(book: Book, plan: Plan) -> None:
    """The canopy shares the exact axis and ends of the walkable bridge."""
    site = plan.sites["CoreBridge"]
    p = book.part("RainGallery", (site.x,0,site.z), (0,site.angle,0))
    half, edge = site.w/2, site.d/2-.14
    bays = 10
    for side in (-1,1):
        z = edge*side
        p.slab((0,3.26,z),(site.w+.51,.23,.19),CLAY,"Kraft",CORE)
        p.slab((0,3.137,z),(site.w+.32,.052,.088),"ffe889","Lamplight")
        p.slab((0,1.221,z),(site.w,.071,.157),GOLD,"Gold",CORE)
        for j in range(bays+1):
            x = (j/bays-.5)*(site.w-.45)
            p.slab((x,2.174,z),(.144,2.192,.17),CREAM,"Kraft",CORE)
            book.block((x,1.11,z),.15,.19,2.27,parent=p)
            for i in (-1,1):
                if 0 <= j+i <= bays:
                    p.beam((x,2.42,z),(x+.59*i,3.17,z),.101,GOLD)
            if j in (2,5,8):
                p.slab((x,-.13,z),(.626,.411,.56),"9c8d71",edge=CORE)
                p.slab((x,1.278,z),(.424,.114,.39),CLAY,"Kraft",CORE)
        for j in range(bays):
            a,b = (j/bays-.5)*site.w, ((j+1)/bays-.5)*site.w
            edge_z = z+side*.392
            p.panel([(a,3.53,edge_z),(a,4.365,0),(b,4.365,0),(b,3.53,edge_z)],
                    (0,-.18,0),tint(TILE,.028*(j%3)),"Origami",SHADE)
            for k in range(6):
                u = a+(k+.5)*(b-a)/6
                p.beam((u,3.545,edge_z),(u,4.386,0),.057,"458671")
        p.slab((0,3.434,z+side*.398),(site.w+.11,.151,.088),CUT,edge=KRAFT)
    p.slab((0,4.428,0),(site.w+.11,.171,.213),TILE,"Kraft",GOLD)
    for j in range(bays+1):
        x = (j/bays-.5)*(site.w-.45)
        p.slab((x,3.286,0),(.159,.183,edge*2+.19),CLAY,edge=CORE)
        if 0<j<bays:
            p.rod((x,3.008,0),(x,3.21,0),.038,GOLD,n=5)
            p.rod((x,2.642,0),(x,3.017,0),.173,"ffe397","Lamplight",8,.214)
            p.disc((x,2.656,0),.192,.06,RED,n=8)
    book.block((0,3.087,0),site.w+.33,site.d+.52,1.42,parent=p)
    for j,side in enumerate((-1,1)):
        canopy_tag(book,p,"GzicRain"+str(j),(half*side,3.273,0),3.01,.456,SHADE,-90*side)


def lilies(book: Book, plan: Plan) -> None:
    basin = plan.pools["CampusLake"]
    fringe = basin.buffer(-.381) - basin.buffer(-1.31) - plan.guards.buffer(.37) - plan.signs.buffer(1.7)
    sh.prepare(fringe)
    p = book.part("FoldedLotus")
    rng = Random(777)
    for n in range(2100):
        x,z = rng.uniform(-72,74),rng.uniform(-14,14)
        if not sh.contains_xy(fringe,x,z):
            continue
        r = rng.uniform(.14,.316)
        # Each lily pad has a triangular slit cut towards the current.
        p.flat([(x,z)]+[(x+r*cos(t*.59),z+r*sin(t*.59)) for t in range(11)],
               -.017+.0003*(n%11),.014,rng.choice(("43875a","77bb69","4c9c7d")),"Leaf",CORE)
        if n%4 == 1:
            top=Vector((x,.14,z))
            p.rod((x,-.06,z),top,.012,TEAL,"Leaf",5)
            blossom(p,top,.238,("ffc2b5","fff8df","ef7f7f")[n%3],seed=n)


def banyan(p: Part, index: int) -> None:
    """Two layers of broad leaves on each fork, with a few hanging roots."""
    rng = Random(901+index)
    palette = (CANOPY, CYPRESS, LEMON, EMBER, BLOOM, CANOPY)[index]
    trunk = [Vector(q) for q in ((0,-.05,0),(.02,.5,-.01),(-.06,1.66,.01),
                                 (.05,2.45,0),(.12,3.12,0),(-.12,4.52,.19))]
    bough(p,trunk,.244,.044,6)
    for j in range(7):
        a = j*2.39996
        radial = Vector((cos(a),0,sin(a)))
        across = Vector((-sin(a),0,cos(a)))
        tip = radial*rng.uniform(1.31,1.65)*(1-j/9)+Y*(3.41+j*.329)
        root = trunk[3+j//4]
        joint = root.lerp(tip,.57)-Y*.19
        bough(p,[root,joint,tip],.108,.038,5)
        if j<3:
            p.rod(joint,joint-Y*rng.uniform(.44,.98),.028,"955136","Kraft",4,.011)
        for k in range(2):
            normal = (radial*(1.1-.6*k)+Y*(.64+.84*k)).normalized()
            at = tip+across*(.44*k-.22)+Y*(k*.39-.11)
            cushion(p,at,rng.uniform(1.08,1.36),.88,palette[(j+k)%5],normal,2*j+k)
        for sign in (-1,1):
            edge = tip+radial*.84+across*(sign*.44)
            p.blade(edge,edge+radial*.46+Y*.17,across*.22,Y*.136,palette[2+j%3],"Leaf")
        if index==4 and j%2==0:
            blossom(p,tip+radial*1.07,.246,palette[3],forward=(radial+Y).normalized(),seed=j)


def palm(p: Part) -> None:
    p.rod((0,0,0),(0,5.1,0),.235,"985631","Kraft",7,.113)
    for j in range(12):
        p.disc((0,.43+j*.367,0),.241-.009*j,.061,"bd8554","Kraft",7)
    for j in range(11):
        a = j*2.39996
        d = Vector((cos(a),0,sin(a)))
        lateral = Vector((-sin(a),0,cos(a)))
        start=Vector((0,4.96,0))
        t = .411*(j%3)
        middle = start+d*.84+Vector((0,.57+t*.38,0))
        tip = start+d*(1.9-t*.77)+Vector((0,-.277+t*1.62,0))
        for side in (-1,1):
            fold=middle+side*.355*lateral-Vector((0,.24,0))
            p.panel([start,middle,fold],(0,-.026,0),"78b864" if side>0 else "4f975a","Leaf",TILE)
            p.panel([middle,tip,fold],(0,-.023,0),"9dca5b" if side>0 else "639850","Leaf",TILE)


def kapok(p: Part) -> None:
    """Leafless red silk-cotton flowers on a tiered crown in the spring garden."""
    rng = Random(403)
    up = Vector((0,1,0))
    p.rod((0,0,0),(0,5,0),.223,"8d5041","Kraft",7,.077)
    for i in range(12):
        a = 2.4*i
        h = 2.2+i*.235
        radial = Vector((cos(a),0,sin(a)))
        across = Vector((-sin(a),0,cos(a)))
        root = up*h
        fork = root+radial*(1.19-i*.048)+up*.46
        p.rod(root,fork,.09,"8d5041","Kraft",6,.055)
        for side in (-1,1):
            tip = fork+radial*(.9-i*.042)+across*(side*.48)+up*rng.uniform(.3,.73)
            p.rod(fork,tip,.059,"834436","Kraft",5,.027)
            for offset in (-1,0,1):
                point = tip+across*(offset*.226)+up*rng.uniform(-.12,.19)
                if offset:
                    p.rod(tip,point,.029,"854438","Kraft",5,.019)
                blossom(p,point,rng.uniform(.176,.247),rng.choice(("ce3624","ed4d22","ee652e")),
                        forward=radial+up*.68+across*offset,seed=a+side)
    for i in range(9):
        a = 2.4*i
        r = rng.uniform(.4,1.92)
        blossom(p,(cos(a)*r,.028,sin(a)*r),.151,"ea4225",seed=a)


def path_details(book: Book, plan: Plan):
    # Keep both gate inscriptions clear from the south approach.
    space = [box_at(0,-121.5,24,4,0)]
    master = None
    for side in (-1,1):
        for j,z in enumerate((-105,-96,-88,-79,-70,-61)):
            x = side*7.5
            if master is None:
                master = tree = book.part("Palm_0",(x,.029,z))
                palm(tree)
            else:
                tree = book.link(master,"Palm_%d_%d"%(side,j),(x,.029,z),(0,j*53+side*31,0))
            book.block((0,0,0),.51,.51,4.9,role="Trunk",parent=tree)
            space.append(sh.Point(x,z).buffer(2))
    space.append(box_at(0,-85,15.5,63,0))
    # Roofed stop at the D5 dorms. A route plate faces the bus lane.
    stop = book.part("PaperBusStop",(-27,0,68),(0,180,0))
    for side in (-1,1):
        stop.slab((side*2.26,1.54,0),(.16,3.08,.176),TILE,edge=CORE)
    stop.slab((0,.51,0),(4.68,.16,.631),CLAY,edge=CORE)
    stop.slab((0,1.58,.233),(4.39,1.8,.044),"88ccca","Cellophane")
    stop.slab((0,3.109,-.239),(5.8,.214,1.96),TILE,"Kraft",CORE)
    canopy_tag(book,stop,"GzicBus",(0,2.746,-.28),4.07,.45,NAVY)
    book.block((0,0,0),4.8,.64,3.23,role="Bench",parent=stop)
    space.append(box_at(-27,68,5.98,2.24,0))
    # A short landing on dry ground leaves the open water free of obstacles.
    x,z = plan.sites["Bank"].front
    pier = book.part("PaperLanding",(x,0,z))
    for j in range(16):
        pier.slab(((j-7.5)*.317,.022,.213),(.302,.063,2.346),
                  ("b77244","dd9b5c","d18c59")[j%3],"Kraft",CORE)
    book.block((0,0,.213),5.072,2.346,.0535,role="Deck",parent=pier)
    for side in (-1,1):
        u = side*2.252
        pier.rod((u,0,1.183),(u,.441,1.183),.106,NAVY,n=8)
        pier.disc((u,.479,1.183),.168,.092,GOLD,"Gold",8)
        book.block((u,0,1.183),.33,.33,.53,parent=pier)
    space.append(box_at(x,z+.213,5.21,2.51,0))
    for i,(x,z) in enumerate(((36,97),(44,99),(39,87.6))):
        if not sh.contains_xy(plan.available,x,z):
            raise ValueError("Leave the kapok grove walkable")
        if i==0:
            stem = tree = book.part("Crown_Kapok",(x,.029,z))
            kapok(tree)
        else:
            tree = book.link(stem,"Crown_Kapok"+str(i),(x,.029,z),(0,41*i,0))
        book.block((0,0,0),.49,.49,4.85,role="Trunk",parent=tree)
        space.append(sh.Point(x,z).buffer(2.43))
    # Outdoor steps on either side of the central aisle below E3.
    paper = book.part("LibrarySteps",(1,0,-27))
    for side in (-1,1):
        x=side*6.6
        for i in range(3):
            z=-2.32+i*.647
            h=.29*(3-i)
            paper.slab((x,h*.5,z),(4.631,h,.63),"d37746","Kraft",CORE)
            paper.slab((x,h+.015,z),(4.684,.037,.657),CUT,"Book",KRAFT)
            book.block((x,.021,z),4.69,.643,h+.029,role="Bench",parent=paper)
        space.append(box_at(x+1,-28.6,5.1,2.32,0))
    return merge(space)


def backdrop(book: Book) -> None:
    """A separate board under the deck carries the paper hills beyond Panyu."""
    p = book.part("DistantFold")
    rng = Random(1952)
    p.slab((-31,-1.781,0),(423,.522,415),"a3c79b","Torn",CORE)
    p.slab((-31,-1.478,167),(422,.063,34),"73babc","Washi",TILE)
    for j in range(96):
        p.disc((rng.uniform(-230,172),-1.43,rng.uniform(151,182)),rng.uniform(1,4),
               .009,"c4e2d5","Washi",8,depth=.17)
    for i in range(24):
        x=-184+i*14
        city_block(p,x, rng.uniform(191,200),1,rng.uniform(6,11),rng.uniform(7,26),
                   rng.choice(("b4bfa9","94b9bc","dfbb99","90acb2")),i)
    for j in range(18):
        x = -212+j*22
        h = rng.uniform(13,35)
        z = -174-rng.uniform(0,12)
        p.rod((x,-2.21,z),(x,h,z),rng.uniform(27,34),
              ("8db792","a7cbab","7eaaa1")[j%3],"Origami",7,rng.uniform(1,6))


def make() -> None:
    plan = Plan("ScutGzic")
    book = Book(plan.name+"Gardens")
    substrate(book,plan)
    crossing(book,plan)
    gallery(book,plan)
    make_sports(book,plan)
    lilies(book,plan)
    hem(book,plan)
    dress(book,plan,path_details(book,plan),tree=banyan)
    backdrop(book)
    book.save()
