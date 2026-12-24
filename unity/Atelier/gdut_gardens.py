"""Folded palms, cricket oval, Tuanjie lakeside and the university town skyline."""
from __future__ import annotations

from math import cos, degrees, radians, sin, tan, tau
from random import Random

from campus_plan import Plan, Plot, box_at, merge
import shapely as sh
from campus_border import hem
from campus_ground import crossing, substrate
from campus_grove import dress
from campus_margins import city_block
from campus_sport import make_sports
from craft import Book, Part, Vector, CORE, CREAM, CUT, GOLD, KRAFT, NAVY, RED, TEAL
from garden import blossom


def oval(book: Book, s: Plot) -> None:
    """Cricket pitch, boundary rope, popping creases and two sets of wickets."""
    p=book.part(s.id,(s.x,0,s.z))
    a,b=s.w*.5,s.d*.5
    p.disc((0,.052,0),a,.029,"659964","Leaf",64,b)
    for i in range(5):
        r=a*(1-i*.186)
        p.ring((0,.059,0),r,.087*b,.009,"7fa857","Leaf",64,ratio=b/a)
    p.ring((0,.067,0),a-.56,.098,.012,CREAM,n=64,ratio=(b-.56)/(a-.56))
    p.slab((0,.071,0),(10,.026,1.93),"e9b768","Kraft",CUT)
    for side in (-1,1):
        for x in (3.47,4.18):
            p.slab((x*side,.092,0),(.048,.016,2.22 if x<4 else 1.81),CREAM)
        for z in (-.88,.88):
            p.slab((4.174*side,.093,z),(1.49,.017,.041),CREAM)
        for z in (-.145,0,.145):
            p.rod((4.18*side,.085,z),(4.18*side,.82,z),.036,RED,n=6)
        p.rod((4.18*side,.835,-.18),(4.18*side,.835,.18),.031,CREAM,n=6)
        book.block((4.18*side,.08,0),.084,.361,.78,parent=p)
    book.block((0,0,0),10,1.93,.084,role="Deck",parent=p)


def lanes(book: Book, s: Plot) -> None:
    p=book.part(s.id,(s.x,0,s.z))
    # Alternate red end markers and lap floats on the shared water surface.
    for i in range(1,8):
        z=s.d*(i/8-.5)
        for j in range(30):
            x=s.w*(j/30-.5)
            dye=RED if j<4 or j>=26 else (CREAM if j%2 else "ecbf42" if i in (3,4,5) else "348aca")
            p.rod((x,.012,z),(x+s.w/30-.018,.012,z),.06,dye,n=6)
    for side in (-1,1):
        x=side*(s.w/2-.15)
        for i in range(8):
            z=s.d*((i+.5)/8-.5)
            p.slab((x,.117,z),(.4,.288,.42),CREAM,edge=CORE)
            p.slab((x,.28,z),(.59,.072,.58),"367fc6",edge=NAVY)
        x*=.7
        for z in (-s.d/2,s.d/2):
            p.rod((x,0,z),(x,2.11,z),.051,NAVY,n=6)
            book.block((x,0,z),.115,.115,2.11,parent=p)
        p.rod((x,2.06,-s.d/2),(x,2.06,s.d/2),.018,KRAFT,n=5)
        for i in range(24):
            z=s.d*((i+.5)/24-.5)
            p.panel([(x,2.06,z-.215),(x,2.06,z+.215),(x,1.696,z)],(.026,0,0),CREAM if i%2 else RED)


def steps(book: Book, s: Plot) -> None:
    """The eastern side of the square folds upward into three curved seats."""
    p=book.part("Diligence",(s.x-2.54,0,s.z))
    for i in range(6):
        p.ring((0,.041,0),1.46+i*.665,.11,.016,"ce7855" if i%2 else "e9ac6d",
               n=40,start=-85,end=85)
    half=radians(4)
    for tier in range(3):
        r=4.04+tier*.532
        h=.209+tier*.173
        for j in range(-4,5):
            t=2*j*half
            arc=[(d*cos(t)-k*d*tan(half)*sin(t),d*sin(t)+k*d*tan(half)*cos(t))
                 for d,k in ((r-.266,-1),(r+.266,-1),(r+.266,1),(r-.266,1))]
            p.flat(arc,h,h-.029,"fcd89d" if j%2 else "ffe8bd","Card","c57655")
            book.block((r*cos(t),0,r*sin(t)),.532,r*2*tan(half),h,-degrees(t),"Deck",p)


def palm(p: Part) -> None:
    """Score each palm frond lengthways to catch two shades of light."""
    p.disc((0,.201,0),.623,.18,"c76a48","Kraft",12,edge="a44e38")
    p.disc((0,.247,0),.531,.062,"809846","Leaf",12)
    p.rod((0,.2,0),(0,4.06,0),.198,"ad7649","Kraft",8,.131)
    for j in range(11):
        y=.49+j*.31
        p.rod((0,y,0),(0,y+.084,0),.21-j*.006,"ddb06a","Kraft",8)
    for j in range(11):
        p.local(rot=(0,j*137,0))
        length=1.83-.072*j
        apex=4.2+.064*j
        base=(0,3.78,0)
        tip=(length,3.12+.147*j,0)
        keel=(length*.52,apex,0)
        for side in (-1,1):
            lip=(length*.58,apex-.27,.24*side)
            dye=("427d54","64a44c","75b44e","94c051")[(j+side)%4]
            for end in (base,tip):
                p.panel([end,keel,lip],(0,-.035,0),dye,"Leaf")
    p.local()


def bicycles(p: Part) -> None:
    # One rack of linked city bikes. Local X follows the hub-to-hub line.
    for i,dye in enumerate((TEAL,GOLD,RED,"49a8ca",GOLD)):
        p.local(((i-2)*.71,0,0),(0,76+3*(i%2),0))
        for x in (-.48,.48):
            p.stroke([(x+.303*cos(tau*j/16),.347+.303*sin(tau*j/16),0) for j in range(17)],.048,NAVY)
            for k in range(4):
                t=k*tau/8
                p.beam((x-.284*cos(t),.347-.284*sin(t),0),(x+.284*cos(t),.347+.284*sin(t),0),.014,CREAM)
        p.stroke([(-.48,.347,0),(-.207,.808,0),(-.06,.333,0),(-.48,.347,0)],.047,dye)
        p.stroke([(-.06,.333,0),(.349,.71,0),(.48,.347,0)],.052,dye)
        p.beam((.348,.71,0),(-.207,.74,0),.048,dye)
        p.beam((.348,.71,0),(.274,1.023,0),.036,CORE)
        p.rod((.274,1.023,-.213),(.274,1.023,.213),.027,NAVY,n=6)
        p.slab((-.207,.855,0),(.225,.086,.141),NAVY)
        p.oval((-.06,.333,-.068),.092,.092,.05,KRAFT,n=10)
        p.slab((.52,.801,0),(.231,.181,.261),dye,"Kraft",CORE)
    p.local()


def avenues(book: Book):
    # Sight lines used at arrival and when approaching the library by skiff.
    reserve=[box_at(0,-19,21,5,0),box_at(-29,55,16,7.6,0)]
    palms=[(sign*14.85,z) for sign in (-1,1) for z in (-9,-4,1)]
    palms.extend((side*3.865,z) for z in (9,14,19) for side in (-1,1))
    palms.extend((-3.865,z) for z in (24,29,34,39,46,51,59,64))
    for i,(x,z) in enumerate(palms):
        name=f"Crown_Palm{i:02}"
        if i==0:
            palm_tree=tree=book.part(name,(x,0,z))
            palm(tree)
        else:
            tree=book.link(palm_tree,name,(x,0,z),(0,i*71,0))
        book.block((0,0,0),.96,.96,4.07,role="Trunk",parent=tree)
        reserve.append(box_at(x,z,2.56,2.56,0))
    for i,(x,z,angle) in enumerate(((20,92.8,0),(28,92.8,0),(-68,92.3,90),(-144,125.5,0),
                                    (-137,144.3,90),(-182,142.8,0),(-85,149.2,0),(-68,149.7,0),
                                    (-47.5,149.3,0),(-39.5,149.3,0),(-46,179.3,0))):
        name=f"Read_Bikes{i:02}"
        if i==0:
            rack=bikes=book.part(name,(x,0,z))
            bicycles(rack)
        else:
            rack=book.link(bikes,name,(x,0,z),(0,angle,0))
        book.block((0,0,0),3.48,1.64,1.05,role="Bench",parent=rack)
        reserve.append(box_at(x,z,3.71,1.86,angle))
    return merge(reserve)


def lake(book: Book, plan: Plan) -> None:
    # Keep the launch point and both openings under the bridge clear of reeds.
    patch=book.part("TuanjieLotus")
    rng=Random(1958)
    shore=plan.pools["Tuanjie"]
    fringe=shore.buffer(-.29) - shore.buffer(-1.18) - plan.guards - plan.signs
    for _ in range(1800):
        x,z=rng.uniform(-74,-9),rng.uniform(2,52)
        if not sh.contains_xy(fringe,x,z):
            continue
        r=rng.uniform(.103,.252)
        patch.disc((x,-.017,z),r,.017,rng.choice(("62a95a","449972","84b847")),"Leaf",9)
        if rng.random()<.39:
            at=Vector((x,.118,z))
            patch.rod((x,-.025,z),at,.018,TEAL,"Leaf",5)
            blossom(patch,at,.135,rng.choice((CREAM,"ff9793","f17370")),7,2,seed=x)


def margins(book: Book) -> None:
    p=book.part("DistantFold")
    rng=Random(2004)
    p.slab((-52,-1.712,95),(457,.53,383),"78c3c6","Torn",CORE)
    for j in range(83):
        x,z=rng.uniform(-264,162),rng.uniform(-88,228)
        p.disc((x,-1.421,z),rng.uniform(2,9),.017,"b5e0dc","Washi",8,depth=.19)
    p.slab((-52,-1.42,257),(454,.079,55),"b4c995","Card")
    for i in range(32):
        x=-243+i*12
        if abs(x+173)<12:
            continue
        h=rng.uniform(9,33)
        city_block(p,x,rng.uniform(237,260),1,rng.uniform(7,11),h,
                   rng.choice(("92bfc2","ced8cd","94b6c4","dbbf9c")),i)
    # Two rotated polygons and straight ribs form the pinched waist of the
    # Guangzhou skyline. The horizon sits off the page, outside the flight map.
    p.local((-173,-1.38,244))
    for j in range(16):
        t=tau*j/16
        p.rod((7.6*cos(t),0,7.6*sin(t)),(4.8*cos(t+2.55),57,4.8*sin(t+2.55)),.198,CREAM,n=6)
    for j in range(19):
        f=j/18
        radius=abs(7.6*(1-f)+4.8*f*complex(cos(2.55),sin(2.55)))
        p.ring((0,57*f+.21,0),radius+.15,.32,.309,CREAM,n=16)
    p.rod((0,0,0),(0,57,0),1.44,"69a0b1","Card",10)
    p.rod((0,51,0),(0,56,0),3.23,"40829e","Card",16,4.14)
    p.disc((0,57.65,0),4.986,.619,"ffd08a",n=16)
    p.rod((0,57.6,0),(0,78,0),.79,CREAM,n=8,top=.127)
    for y in (60,63,66):
        p.disc((0,y,0),.946,.67,RED,n=8)


def make() -> None:
    plan=Plan("GdutDxc")
    plan.check_streets()
    book=Book(plan.name+"Gardens")
    substrate(book,plan)
    crossing(book,plan)
    make_sports(book,plan)
    oval(book,plan.sites["Cricket"])
    lanes(book,plan.sites["Swimming"])
    steps(book,plan.sites["Diligence"])
    lake(book,plan)
    hem(book,plan)
    dress(book,plan,avenues(book))
    margins(book)
    book.save()
