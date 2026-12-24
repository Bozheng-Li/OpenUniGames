"""Four flights of stairs, two landings and the flowering span over Huanshi East."""
from __future__ import annotations

from math import ceil, cos, sin, tau
from random import Random

from campus_plan import GROUND, Plan, box_at, merge
from craft import Book, Part, Vector, Y, CUT, CORE, GOLD, KRAFT, NAVY, TEAL
from fixtures import handrail

FERN = "377f64"
PORCELAIN = "f8e8c8"


def planter(p: Part, seed: int) -> None:
    """A strip of folded bracts. Three magenta leaves clasp a tiny ivory flower."""
    rng = Random(seed)
    p.slab((0,0,0),(.48,.24,1.18),FERN,"Kraft","215847")
    p.slab((0,.112,0),(.52,.064,1.2),"83a858","Leaf")
    for i in range(13):
        a = i*2.4
        x,z = .24*cos(a),rng.uniform(-.57,.57)
        tip = Vector((x*1.6,rng.uniform(-.32,.23),z))
        p.blade((0,.145,z*.97),tip,(0,0,.118),(.04,.071,0),
                ("387757","52913d","8db541")[i%3],"Leaf")
    for i in range(10):
        a = i*2.4
        q = Vector((.29*cos(a),.185+rng.uniform(-.07,.13),.105*(i-4.5)))
        normal = Vector((cos(a),1.07,sin(a))).normalized()
        axis = normal.cross(Y).normalized()
        other = axis.cross(normal)
        for j in range(3):
            t = j*tau/3+i
            mid = q + normal*.064
            end = mid+.17*(axis*cos(t)+other*sin(t))
            p.blade(q,end,(end-q).cross(normal)*.58,normal*.026,
                    ("c72565","eb367a","ff729b","bc285d","f65c8c")[(j+i+seed)%5],"Leaf")
        p.rod(q,q+.108*normal,.025,"fff0bd","Card",5,.041)


def stairs(book: Book, p: Part, side: int, landing: float, half: float,
           reach: float, rise: float) -> None:
    """The exposed edges step up. A matching continuous incline carries the walker."""
    level = GROUND+rise
    run = reach-half
    a,b = landing-half,landing+half
    p.cut([(side*reach,GROUND),(side*half,GROUND),(side*half,level-.06)],
          a,2*half,"d5b791","Corrugated","c58358")
    book.block((side*(half+run/2),GROUND,landing),2*half,run,rise,-90*side,"Ramp",p,rise)
    book.block((side*(half+.08),GROUND,landing),.16,2*half,rise-.36,parent=p)
    count=ceil(run/.39)
    for j in range(count):
        x0=side*(reach-run*j/count)
        x1=x0-side*run/count
        y0=GROUND+rise*j/count
        y1=y0+rise/count
        p.panel([(x0,y0,a+.06),(x0,y0,b-.06),(x1,y1,b-.06),(x1,y1,a+.06)],
                (0,-.067,0),("e9bd80","f4d297")[j%2],"Kraft",CORE)
        p.beam((x0,y0+.005,a+.06),(x0,y0+.005,b-.06),.039,CUT,depth=.015,normal=Y)
    for z in (a+.079,b-.079):
        lo = Vector((side*(reach-.07),GROUND+.07*rise/run,z))
        hi = Vector((side*half,level,z))
        handrail(p,lo,hi,.91,h=1.02,c=TEAL,shared_end=True)
        p.beam(lo+Y*.119,hi+Y*.119,.182,FERN,"Kraft",depth=.17)
        p.beam(lo+Y*.579,hi+Y*.579,.085,PORCELAIN)
        for j in range(15):
            f=(j+.5)/15
            book.block((side*(reach-run*f),GROUND,z),run/15,.17,rise*f+1.04,role="Rail",parent=p)


def flower_bridge(book: Book, plan: Plan):
    s = plan.sites["Crossing"]
    span,rise,stock = plan.overpass
    half = s.d*.5
    landing = span-half
    reach = s.x-plan.sites["SouthSteps"].x-1
    if s.angle!=-90 or s.w!=2*span or reach<=half:
        raise ValueError("Check the length and orientation of the Huanshi span")
    p = book.part("Overpass",(s.x,0,s.z))
    y = GROUND+rise
    p.slab((0,y-(stock+.052)*.5,0),(s.d,stock-.052,span*2),PORCELAIN,"Corrugated","d49865")
    p.slab((0,y-.026,0),(s.d-.02,.052,span*2),"f7d699","Kraft",CUT)
    book.block((0,y-stock,0),s.d,span*2,stock,role="Deck",parent=p)
    for i in range(1,33):
        z=span*(i/16-1)
        p.slab((0,y+.003,z),(s.d-.08,.005,.019),"ce965a")
    slots=round(2*(span-s.d)/1.2)
    strips={}
    for side in (-1,1):
        x = side*(half-.079)
        # At both ends the railing stops at the stair opening.
        lip = span-s.d+.079
        handrail(p,(x,y,-lip),(x,y,lip),.8,h=1.02,c=FERN)
        p.slab((x,y+.54,0),(.086,.125,lip*2),TEAL)
        p.slab((side*half,y-.173,0),(.076,.113,span*2),FERN)
        book.block((x,y,0),.165,2*lip,1.07,role="Rail",parent=p)
        for j in range(slots):
            z=(span-s.d)*(2*(j+.5)/slots-1)
            key=(j+side)%4
            name=f"FlowerBox_{side+1}_{j:02}"
            at=(side*(half+.171),y+.735,z)
            if key not in strips:
                strips[key]=book.part(name,at,parent=p)
                planter(strips[key],1948+key)
            else:
                book.link(strips[key],name,at,parent=p)
        z=side*(span-.079)
        handrail(p,(-half,y,z),(half,y,z),.78,1.02,TEAL)
        p.slab((0,y+.52,z),(s.d,.182,.086),PORCELAIN)
        book.block((0,y,z),s.d,.168,1.06,role="Rail",parent=p)
        for k in (-1,1):
            stairs(book,p,k,side*landing,half,reach,rise)
            at=(k*1.43,GROUND,side*7.71)
            p.rod(at,(at[0],y-stock,at[2]),.31,"f4d4a9","Kraft",10,.486)
            p.disc((at[0],.39,at[2]),.419,.36,TEAL,n=10)
            book.block(at,.83,.83,rise-stock,parent=p)
    # The low median divides two walkable streets. It cannot be crossed at
    # grade, even at the paper edge. Leave the full upper deck unobstructed.
    x0,_,x1,_=plan.edge.bounds
    centre=(x0+x1)*.5
    median=book.part("RoadMedian",(centre,0,s.z))
    median.slab((0,.19,0),(x1-x0,.32,.74),KRAFT,"Corrugated",CORE)
    for i in range(101):
        x=((i+.5)/101-.5)*(x1-x0)
        median.slab((x,.544,0),((x1-x0)/101-.024,.385,.76),
                    ("57964b","7da440","599551")[i%3],"Leaf",FERN)
        if i%3==0:
            median.rod((x,.56,0),(x,.953,0),.051,NAVY,n=5)
            median.disc((x,.993,0),.097,.052,GOLD,"Gold",n=6)
    book.block((0,0,0),x1-x0,.76,.74,role="Rail",parent=median)
    return merge([box_at(s.x,s.z+k*landing,2*reach+1,s.d+1.2,0) for k in (-1,1)] +
                 [box_at(centre,s.z,x1-x0,.83,0)])
