"""Pleated fan leaves, crabapple blossom and paper squirrels on Ginkgo Avenue."""
from __future__ import annotations

from math import cos, sin, tau
from random import Random

import shapely as sh
from campus_grove import grove_tree
from campus_plan import Plan, box_at, merge
from craft import CORE, CREAM, NAVY, Book, Part, Vector, X, Y, Z, tint
from garden import bough, cushion
from ynu_arch import IVY
from ynu_botany import patch, tree

AMBER=("d87921","ec9825","ffb627","ffce38","ffe068","ffe99e")


def fan(p: Part, base: Vector, axis: Vector, normal: Vector, size: float, colour: str) -> None:
    """The central notch splits two sets of radial folds."""
    cross=axis.cross(normal).normalized()
    edge=[]
    for i in range(-4,5):
        angle=i*.273
        v=axis*cos(angle)+cross*sin(angle)
        edge.append(base+size*((.63 if i==0 else 1)*v+normal*(.141*(i%2))))
    for j in range(8):
        p.panel([base,edge[j],edge[j+1]],-normal*(size*.024),
                colour if j%2 else tint(colour,.19),"Washi",CORE)


def ginkgo(p: Part, rng: Random) -> None:
    stem=[Vector(v) for v in ((0,-.186,0),(.057,1.259,0),(-.051,2.78,.027),
                              (.084,4.424,0),(-.08,5.891,-.24),(0,7.096,0))]
    bough(p,stem,.266,.047,8)
    for j in range(14):
        a=2.4*j
        d=cos(a)*X+sin(a)*Z
        joint=stem[2+j//5]
        end=d*(2.458-.123*j)+Y*(4.197+.233*j)
        arm=joint.lerp(end,.541)-Y*.331
        bough(p,[joint,arm,end],.111,.033,6)
        side=d.cross(Y)
        for i in range(4):
            pos=arm.lerp(end,.413+.216*i)+side*(.781*(i%2)-.34)+Y*(.243+i*.094)
            normal=(Y*.79+d*.57).normalized()
            shade=AMBER[(i+j*3)%5]
            cushion(p,pos,.943,.869,shade,normal,j+i,"Washi")
            for n in (-1,1):
                u=(d*.596+side*(n*.68)+Y*.321).normalized()
                fan(p,pos+u*.458+normal*.076,u,normal,rng.uniform(.58,.802),rng.choice(AMBER[2:]))


def squirrel(book: Book, index: int, point, yaw: float) -> None:
    """The body pivot rests on a branch. The head and tail have independent pivots."""
    bark,fur,light="783721","c75626","ffb362"
    limb=book.part(f"Trellis_Perch{index}",point,(0,yaw,0))
    bough(limb,[Vector(v) for v in ((0,1.141,0),(0,1.849,-.472),(0,1.919,-1.131),
                                    (0,1.958,-1.776),(0,2.06,-2.319))],.168,.052)
    book.block((0,1.127,-.446),.29,.569,.86,parent=limb)
    body=book.part(f"Squirrel{index}",(0,2.039,-1.73),parent=limb)
    body.rod((0,.078,.018),(0,.49,-.087),.187,fur,"Origami",8,.121)
    body.oval((0,.268,-.187),.133,.181,.076,"ffe2a1","Washi",9)
    for side in (-1,1):
        body.rod((side*.138,.077,.053),(side*.153,.223,.024),.119,fur,"Origami",7,.103)
        body.rod((side*.148,.043,.06),(side*.142,.037,-.169),.064,bark,"Book",7,.036)
        body.rod((side*.138,.372,-.133),(side*.061,.259,-.29),.046,light,"Origami",6,.035)
    body.rod((0,.179,-.291),(0,.309,-.288),.036,"bf8034","Kraft",7,.079)
    body.disc((0,.338,-.29),.085,.052,bark,"Book",8)
    head=book.part(f"Whiskers{index}",(0,.493,-.118),parent=body)
    head.rod((0,.067,.145),(0,.072,-.086),.149,fur,"Origami",8,.193)
    head.rod((0,.072,-.086),(0,.024,-.27),.193,light,"Origami",8,.06)
    head.oval((0,.047,-.305),.043,.027,.052,NAVY,"Book",7)
    for side in (-1,1):
        x=side*.115
        head.cut([(x*.46,.181),(x*1.516,.362),(x*1.463,.121)],-.062,.068,fur,"Origami",bark)
        head.cut([(x*.79,.181),(x*1.391,.296),(x*1.271,.158)],-.073,.023,"ffb991")
        head.oval((x,.111,-.205),.045,.056,.059,NAVY,"Book",10)
        head.oval((x-.01,.134,-.217),.013,.016,.014,CREAM,"Book",7)
    tail=book.part(f"Plume{index}",(0,.111,.103),parent=body)
    # A fan-folded plume curls back towards the ears.
    points=[(.019,0,.053),(.217,.027,.098),(.398,.199,.141),(.443,.417,.182),
            (.373,.634,.205),(.193,.749,.142),(.042,.714,.072),(-.06,.606,.008)]
    for j,(z,y,r) in enumerate(points[1:],1):
        u,v,a=points[j-1]
        tail.rod((0,v,u),(0,y,z),a,("9d3b1d","c85222","d76425","eb873a")[j//2],
                 "Origami",8,r)
        for side in (-1,1):
            tail.blade((side*a*.81,v,u),(side*r*.93,y+.071,z+.045),Z*.058,
                       X*(side*.043),light,"Washi")


def avenues(book: Book, plan: Plan) -> sh.Geometry:
    rng=Random(650102)
    used=[box_at(0,-62,18,61,0),box_at(0,-106,35,27,0),box_at(0,7,16,8,0),
          box_at(0,-27.6,41,9,0),box_at(-33,-14,14,17,0),
          box_at(-152,13,54,4,0),box_at(-29,-64,5,5,0)]
    dies={}
    count=0
    shrubs=0

    def plant(kind,x,z,size=1,turn=None):
        nonlocal count
        q=sh.Point(x,z)
        if (not plan.available.contains(q) or q.distance(plan.beds)<size*2.47 or
                q.distance(plan.guards)<size*2.66 or q.distance(plan.sport)<size*2.23):
            return False
        name=f"Crown_{kind}_{count:03}"
        at=(x,plan.floor(x,z),z)
        rot=(0,rng.uniform(0,360) if turn is None else turn,0)
        if kind in dies:
            trunk=book.link(dies[kind],name,at,rot,scale=(size,)*3)
        else:
            trunk=book.part(name,at,rot,scale=(size,)*3)
            dies[kind]=trunk
            if kind=="Ginkgo":
                ginkgo(trunk,rng)
            elif kind in ("Canopy","Cypress"):
                grove_tree(trunk,0 if kind=="Canopy" else 1)
            else:
                tree(trunk,kind,rng)
        book.block((0,0,0),.513,.517,2.787,role="Trunk",parent=trunk)
        used.append(q.buffer(size*1.85,quad_segs=4))
        count+=1
        return True

    def flower(x,z,scale):
        nonlocal shrubs
        q=sh.Point(x,z)
        if not plan.available.contains(q) or q.distance(plan.pavement)<.381:
            return
        key=shrubs%4
        name=f"Sprig_Rose_{shrubs:03}"
        at=(x,plan.floor(x,z),z)
        turn=(0,rng.uniform(-18,18),0)
        if key in dies:
            book.link(dies[key],name,at,turn,scale=(scale,)*3)
        else:
            dies[key]=book.part(name,at,turn,scale=(scale,)*3)
            patch(dies[key],"Rose",key)
        used.append(q.buffer(.49*scale))
        shrubs+=1

    perches=[(-41,45.6),(-71,54.4),(-96,45.6)]
    for z in (45.6,54.4):
        for x in range(-101,1,5):
            if (x,z) in perches:
                yaw=180 if z<50 else 0
                if not plant("Ginkgo",x,z,1,yaw):
                    raise ValueError("Leave the squirrel's tree clear")
                squirrel(book,perches.index((x,z)),(x,plan.floor(x,z),z),yaw)
            else:
                plant("Ginkgo",x,z,rng.uniform(.864,1.143))
    # Individual folded leaves lie on the actual grade, including on the downhill stretch.
    p=book.part("GinkgoCarpet")
    for i in range(520):
        x,z=rng.uniform(-105,0),50+rng.uniform(-3.97,3.97)
        if abs(z-50)<1.48 and i%3:
            continue
        a=tau*rng.random()
        y=plan.floor(x,z)
        normal=Vector((y-plan.floor(x+.05,z),.05,y-plan.floor(x,z+.05))).normalized()
        axis=Vector((cos(a),0,sin(a)))
        axis=(axis-normal*axis.dot(normal)).normalized()
        fan(p,Vector((x,y+.018,z)),axis,normal,rng.uniform(.087,.158),rng.choice(AMBER))
    for side in (-1,1):
        for j in range(9):
            plant("Gold" if j in (0,7) else "Cherry",side*10.017,-84+j*5.92,rng.uniform(.86,1.07))
        for j in range(24):
            flower(side*8.217,-85+2.106*j,.82)
        for j in range(8):
            plant("Blue",-64+side*4.713,-19+j*8.79,.934)
        for j in range(6):
            plant("Cherry",side*(8.667+j*4.874),-100.571,.898)
        for j in range(8):
            flower(side*8.41,-4+j*1.16,.816)
        for i in range(8):
            for j in range(2):
                flower(-42+side*(3.011+i*.864),15.639+j*1.08,.86)
    for i in range(4):
        for j in range(4):
            plant("Cherry",-94.411+i*6.182,24.034+j*5.724,.898)
    # Darker, taller trees set off the flowering staircase on the two slopes.
    reserved=merge(used)
    for side in (-1,1):
        for row in range(4):
            for i in range(9):
                x=side*(16.8+row*6.424+rng.uniform(-1,1))
                z=-86+i*6.153+row*1.647
                if z<-34 and sh.Point(x,z).distance(reserved)>1.76:
                    plant("Cypress" if (i+row)%3 else "Canopy",x,z,rng.uniform(1.017,1.337))
    bamboo=book.part("Trellis_Bamboo",(-16.741,plan.floor(-16.741,5),5))
    for i in range(20):
        z=(i//2-4.5)*1.149
        if abs(z)<1.814:
            continue
        x=i%2-.5
        height=rng.uniform(3.566,6.482)
        stem=Vector((rng.uniform(-.452,.467),height,rng.uniform(-.296,.296)))
        origin=Vector((x,0,z))
        bamboo.rod(origin,origin+stem,.086,"579556","Leaf",7,.051)
        book.block(origin,.237,.254,2.612,role="Trunk",parent=bamboo)
        for j in range(1,12):
            at=origin+stem*(j/12)
            bamboo.disc(at,.091,.046,"93ac58","Kraft",7)
            if j<5:
                continue
            a=j*2.39+i
            direction=X*cos(a)+Z*sin(a)
            tip=at+direction*.754+Y*.323
            bamboo.rod(at,tip,.017,IVY,"Kraft",5,.013)
            for sign in (-1,1):
                bamboo.blade(tip,tip+direction*.54+direction.cross(Y)*(.31*sign)-Y*.248,
                             direction.cross(Y)*.108,Y*.134,"68a451","Leaf",True)
    used.append(box_at(-16.741,5,3.13,14,0))
    print(plan.name,"avenues",count,"flowers",shrubs)
    return merge(used)
