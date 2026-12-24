"""Shade on the old campus, the Huanshi footbridge, studios and playing fields."""
from __future__ import annotations

from math import atan2, cos, sin, tau
from random import Random

from campus_plan import GROUND, Plan, box_at, merge
from campus_border import hem
from campus_detail import canopy_tag
from campus_ground import substrate
from campus_grove import dress, grove_tree
from campus_margins import city_block
from campus_sport import make_sports, stands
from craft import Book, Part, Vector, X, Y, Z, CREAM, CUT, CORE, GOLD, KRAFT, NAVY, RED, TEAL
from dongfeng_bridge import flower_bridge
from garden import bough, cushion, CANOPY, CYPRESS, blossom
from gdut_gardens import bicycles, palm


def banyan(p: Part) -> None:
    """A flared trunk, long lateral folds and threads of hanging roots."""
    fork=Vector((0,2.92,.071))
    bough(p,[Vector((.07,-.12,0)),Vector((-.09,.58,.08)),Vector((.083,1.84,0)),fork],.52,.3,10)
    for i in range(9):
        t=i*tau/9
        v=X*cos(t)+Z*sin(t)
        p.rod(v*.61,v*.22+Y*(.68+.136*(i%5)),.174,"985942","Kraft",6,.088)
        joint=fork+v*(.99+.31*sin(3*t))+Y*(.64+.046*i)
        tip=fork+v*(2.31+.31*cos(3*t))+Y*(1.42+.176*i)
        bough(p,[fork,joint,tip],.18,.063)
        for j in range(4):
            normal=(v*.61+Y*.74).normalized()
            q=tip+v.cross(Y)*(.63*(j-1.5))+Y*(.41*(j%2))
            cushion(p,q,1.57,.78,(CANOPY if i%2 else CYPRESS)[(i+j)%4],normal,j+i)
            p.blade(q-.33*v,q+1.71*v,v.cross(Y)*.36,Y*.29,"b0c952","Leaf")
        for j in range(3):
            base=joint.lerp(tip,.12*j+.05)
            end=base-Y*(.65+.22*j+.63*(i%2))
            p.rod(base,end,.019,"a36540","Kraft",5,.008)
    for j in range(7):
        t=j*tau/7
        cushion(p,Vector((cos(t),6.37+.41*cos(t*3),sin(t))),1.94,.87,
                CANOPY[2+j%3],Y,j)


def trees(book: Book):
    plots=[]
    cuts={}
    def plant(x,z,kind,scale=1):
        i=len(plots)
        name=f"Crown_Df{i:02}"
        at=(x,GROUND,z)
        rot=(0,i*131,0)
        if kind not in cuts:
            tree=cuts[kind]=book.part(name,at,rot,scale=(scale,)*3)
            if kind=="fig":
                banyan(tree)
            elif kind=="palm":
                palm(tree)
            else:
                grove_tree(tree,4)
        else:
            tree=book.link(cuts[kind],name,at,rot,scale=(scale,)*3)
        r={"fig":1.09,"palm":1.02,"pink":.49}[kind]
        book.block((0,0,0),r,r,3.3,role="Trunk",parent=tree)
        plots.append(box_at(x,z,4 if kind=="fig" else 2.94,3.28,0))

    for side in (-1,1):
        for i,z in enumerate((-101,-91,-84,-76,-67)):
            plant(side*(11.16 if i>=2 else 8.62),z,"fig",1.06+(i%2)*.16)
        for z in (57,67,83,96):
            plant(7+side*4.81,z,"fig",.94)
        for z in (-12.1,-7.86):
            plant(10+side*5.27,z,"palm",1.22)
        for x in (-59,-49,-39,-29,43,56,69,77):
            plant(x,32+side*8.3,"fig",.94)
    for x in (-66,-60,-54,-48,-42,-36):
        plant(x,17.6,"pink",1.11)
    for z in (-64,-54,-43,-33):
        plant(-60,z,"pink")
    # Keep the entrance, reading of the facade and the four stair mouths open.
    plots.extend([box_at(0,-105,27,16,0),box_at(0,-78,21,36,0),box_at(10,-9,24,12,0),
                  box_at(20,32,51,22,0),box_at(-53,16,37,5,0)])
    return merge(plots)


def court(book: Book) -> None:
    """The squared hedge and flag island leave two clear routes to the twin towers."""
    p=book.part("Read_FlagIsland",(0,GROUND,-79))
    p.slab((0,.131,0),(6.16,.262,6.42),"dfad77","Kraft",CORE)
    p.slab((0,.294,0),(6.21,.074,6.48),CREAM,"Card",KRAFT)
    p.slab((0,.36,0),(5.92,.072,6.2),"799741","Leaf")
    book.block((0,0,0),6.21,6.48,.82,role="Planter",parent=p)
    rng=Random(729)
    for j in range(4):
        p.local(rot=(0,j*90,0))
        for k in range(12):
            x=(k-5.5)*.478
            p.slab((x,.576,-2.63),(.482,rng.uniform(.42,.61),.722),
                   ("76a73d","9bbb49","659238")[k%3],"Leaf","538048")
            for n in range(2):
                q=Vector((x+.17*(n-.5),.865+rng.uniform(0,.079),-2.69+.25*n))
                blossom(p,q,.156,("db3b56","fe5573","ff8b85")[(k+j+n)%3],seed=k)
    p.local()
    for k in range(3):
        p.slab((0,.54+k*.199,0),(3.75-.58*k,.212,3.49-.58*k),CUT,"Card",KRAFT)
    p.rod((0,.82,0),(0,9.13,0),.078,CREAM,"Card",9,.044)
    p.disc((0,9.243,0),.102,.118,GOLD,"Gold",n=8)
    book.block((0,.82,0),.22,.22,8.54,parent=p)
    # Keep the stars together on the first fold, visible from either side.
    folds=[(0,8.97,0),(1.11,8.97,.157),(1.57,8.852,-.121),
           (2.07,8.913,.192),(2.52,8.98,-.082)]
    for a,b in zip(folds,folds[1:]):
        p.panel([a,b,Vector(b)-Y*1.68,Vector(a)-Y*1.68],(0,0,.021),"e12e25","Origami")
    for x,y in ((5,5),(10,2),(12,4),(12,7),(10,9)):
        angle=0 if x==5 else atan2(5-x,y-5)
        radius=3 if x==5 else 1
        points=[]
        for j in range(10):
            t=angle+tau*j/10
            r=radius*(.382 if j%2 else 1)
            u=(x+r*sin(t))*.084
            points.append((u,8.97-(y-r*cos(t))*.084,.157*u/1.11-.004))
        p.panel(points,(0,0,.029),"ffda31","Card")
    p=book.part("Read_SevenSteps",(0,GROUND,-62.92))
    for i in range(4):
        # Flank the level entrance with two shallow flights and climbable seats.
        for side in (-1,1):
            x=side*10.6
            h=(i+1)*.161
            z=-1.75+i*.621
            p.slab((x,.5*h,z),(15.48,h,.621),"efc28b","Kraft","ae7149")
            p.slab((x,h+.006,z-.251),(15.48,.011,.104),CREAM)
            book.block((x,0,z),15.48,.621,h,role="Deck",parent=p)
    for side in (-1,1):
        x=side*10.6
        p.slab((x,.322,1.578),(15.48,.644,2.31),"eab783","Kraft",CORE)
        book.block((x,0,1.578),15.48,2.31,.644,role="Deck",parent=p)


def pin_up(book: Book):
    """Plans and sections clipped to a long outdoor review board."""
    p=book.part("Read_Review",(-66.51,0,-20),(0,-90,0))
    for side in (-1,1):
        p.slab((side*3.41,1.18,0),(.118,2.36,.125),TEAL,"Kraft")
        p.slab((side*3.41,.115,0),(.439,.23,.71),KRAFT)
    book.block((0,0,0),7.28,.74,2.44,parent=p)
    p.slab((0,1.385,0),(6.79,1.74,.116),NAVY,"Book")
    p.slab((0,2.347,0),(7.34,.11,.894),"bc4c39","Kraft",CORE)
    canopy_tag(book,p,"DfCrit",(0,2.58,-.289),2.71,.445,TEAL)
    for j in range(5):
        x=(j-2)*1.286
        p.local((x,1.403,-.092),(0,0,3-1.28*j))
        p.slab((0,0,0),(1.16,1.48,.017),"fff7d9","Card")
        p.slab((0,.727,-.014),(.112,.149,.056),GOLD,"Gold")
        for i in range(4):
            h=.14+.082*((i+j)%5)
            p.slab(((i-1.5)*.23,h*.5-.052,-.016),(.207,h,.012),
                   ("de6549","62a48f","50849b","cf953a")[(i+j)%4])
        for i in range(5):
            p.slab((-.037,-.18-.07*i,-.018),(.883-.27*(i%2),.019,.008),NAVY)
    p.local()
    return box_at(-66.51,-20,7.41,1.2,90)


def trolley(p: Part) -> None:
    """Fold the windscreen back over the nose of a parked city bus."""
    glass="214154"
    white="fff0cf"
    p.slab((0,1.067,0),(9.68,1.195,2.121),TEAL,"Kraft")
    p.slab((0,2.064,0),(9.62,1.119,2.102),white)
    p.slab((0,2.682,0),(9.75,.129,2.161),CUT,"Card",CORE)
    p.slab((-.658,2.811,0),(3.318,.136,1.62),white)
    for j in range(10):
        p.slab((-.658+(j-4.5)*.297,2.89,0),(.091,.031,1.14),glass)
    for side in (-1,1):
        p.local(rot=(0,0 if side<0 else 180,0))
        p.slab((0,1.299,-1.074),(9.66,.209,.067),white)
        p.slab((0,1.121,-1.074),(9.66,.113,.067),GOLD)
        for j in range(8):
            u=(j-3.5)*1.163
            p.slab((u,2.054,-1.066),(1.093,.941,.074),glass,"Window")
            p.slab((u,2.281,-1.109),(1.097,.041,.024),white)
            p.cut([(u-.469,1.769),(u-.283,2.179),(u-.16,2.179)],-1.11,.021,"75b2bc")
            if side<0 and j in (3,7):
                p.slab((u,1.087,-1.123),(1.179,1.203,.035),glass)
                p.slab((u,1.492,-1.159),(.038,2.027,.072),white)
                p.slab((u,.567,-1.156),(1.175,.103,.182),GOLD)
        for x in (-3.072,2.832):
            for k,(radius,dye) in enumerate(((.49,NAVY),(.324,white),(.171,KRAFT))):
                p.oval((x,.514,-1.148-k*.027),radius,radius,.122 if k==0 else .03,dye,n=14)
        p.local((4.84*side,0,0),(0,-90*side,0))
        p.slab((0,1.979,0),(2.018,1.184,.115),glass,"Window")
        for k in (-1,1):
            p.slab((.732*k,.909,-.032),(.398,.146,.103),white if side>0 else RED,"Lamplight")
            p.slab((.566*k,2.336,-.077),(.662,.047,.059),"87afb9")
        p.slab((0,.647,-.031),(.544,.197,.097),GOLD)
        p.slab((0,1.191,-.038),(2.086,.108,.115),white)
    p.local()


def street_furniture(book: Book):
    station=book.part("Read_Bus",(-55,0,23.28))
    for k in (-1,0,1):
        station.slab((3.71*k,1.37,0),(.094,2.74,.126),TEAL,edge=CORE)
        if k:
            station.slab((1.87*k,1.437,.017),(3.6,1.984,.05),"aed8cf","Cellophane")
            station.slab((1.87*k,1.711,-.097),(2.935,1.119,.071),CREAM,edge=GOLD)
            for j in range(3):
                z=-.157-j*.005
                station.slab((k*1.87,1.996-.28*j,z),(2.39,.037,.04),(TEAL,RED,NAVY)[j])
                for i in range(8):
                    station.oval((k*1.87+(i-3.5)*.339,1.996-.28*j,z-.03),.049,.049,.022,NAVY,n=7)
    station.slab((0,2.804,0),(8.28,.167,1.725),TEAL,"Kraft",CORE)
    station.slab((0,.516,-.35),(7.057,.113,.56),KRAFT,"Book",CORE)
    for x in (-3.28,-1.19,1.19,3.28):
        station.slab((x,.263,-.37),(.106,.49,.41),TEAL)
    canopy_tag(book,station,"DfBus",(0,2.791,-.897),3.4,.508,NAVY)
    book.block((0,0,-.248),7.65,.912,2.86,role="Bench",parent=station)
    book.block((0,2.71,0),8.28,1.73,.226,parent=station)
    sign=book.part("Post_Huanshi",(46,0,23.69))
    sign.rod((0,0,0),(0,3.064,0),.068,TEAL)
    canopy_tag(book,sign,"DfBridge",(0,2.6,.153),2.79,.684,"196383",180)
    book.block((0,0,0),.18,.18,3.14,parent=sign)
    plots=[box_at(-55,23.28,8.45,1.96,0),box_at(46,23.69,3.1,1,0)]
    for i,(x,z,yaw) in enumerate(((-55,26.49,0),(51,37.55,180))):
        if i==0:
            bus=coach=book.part("Read_BusEast",(x,GROUND,z))
            trolley(bus)
        else:
            coach=book.link(bus,"Read_BusWest",(x,GROUND,z),(0,yaw,0))
        book.block((0,0,0),9.814,2.336,2.915,parent=coach)
        plots.append(box_at(x,z,10.28,2.68,yaw))

    # Three racks share a pleated awning just east of No. 5.
    roof=book.part("Read_BikeShed",(40,GROUND,2.46))
    for k in range(12):
        x=(k-5.5)*.939
        for side in (-1,1):
            u=x+side*.47
            roof.panel([(x,2.688,-1.381),(x,2.688,1.381),(u,2.474,1.381),(u,2.474,-1.381)],
                       (0,-.072,0),TEAL if side<0 else "79b8b1","Origami",CORE)
    for side in (-1,1):
        roof.slab((0,2.412,side*1.116),(11.29,.173,.132),CREAM)
        for dx in (-5.54,-1.81,1.81,5.54):
            roof.slab((dx,1.224,side*1.093),(.092,2.448,.091),NAVY)
            book.block((dx,0,side*1.093),.092,.091,2.46,parent=roof)
    book.block((0,2.326,0),11.28,2.762,.39,parent=roof)
    plots.append(box_at(40,2.46,11.49,2.91,0))
    for i,(x,z,angle) in enumerate(((40,2.46,0),(36.3,2.46,0),(43.7,2.46,0),(34,-66,0),(-22,52.72,0),(77,54,0),(-49,-99,0),(-22,100,0))):
        name=f"Read_DfBikes{i}"
        if i==0:
            bikes=rack=book.part(name,(x,0,z))
            bicycles(bikes)
        else:
            rack=book.link(bikes,name,(x,0,z),(0,angle,0))
        book.block((0,0,0),3.48,1.64,1.05,role="Bench",parent=rack)
        plots.append(box_at(x,z,3.96,2.13,angle))

    # Outdoor seats and the small pergola in the western dormitory court.
    trellis=book.part("Trellis_North",(-12,0,98))
    for side in (-1,1):
        for x in (-4,0,4):
            trellis.slab((x,1.41,side*2),(.17,2.82,.17),KRAFT,"Kraft",CORE)
            book.block((x,0,side*2),.17,.17,2.82,parent=trellis)
        trellis.slab((0,2.93,side*2),(9.24,.22,.22),TEAL,edge=CORE)
    for j in range(18):
        x=(j-8.5)*.52
        trellis.slab((x,3.125,0),(.117,.183,5.25),CREAM,"Kraft",GOLD)
        if j%3:
            for k in range(8):
                q=Vector((x,3.23+.133*cos(k*2),.59*(k-3.5)))
                trellis.blade(q-X*.19,q+X*.387,Z*.21,Y*.21,CANOPY[(k+j)%5],"Leaf")
                if k in (0,7):
                    blossom(trellis,q-Y*.103,.219,"eb4886",forward=Z*(1 if k else -1),seed=j)
    book.block((0,2.82,0),9.24,5.25,.53,parent=trellis)
    plots.append(box_at(-12,98,9.52,5.47,0))
    tables=book.part("Read_Lunch",(15,0,102))
    for y,z,w in ((.76,0,.85),(.43,1,.39),(.43,-1,.39)):
        tables.slab((0,y,z),(4.97,.111,w),KRAFT,"Kraft",CORE)
        for x in (-1.94,0,1.94):
            tables.slab((x,y*.5,z),(.13,y,w*.92),TEAL)
        book.block((0,0,z),4.97,w,y+.056,role="Table" if z==0 else "Seat",parent=tables)
    plots.append(box_at(15,102,5.24,2.84,0))
    # Parcel cubbies near the first bend in the residential avenue.
    post=book.part("Read_Post",(-6.3,0,49.24))
    for j in range(7):
        for k in range(4):
            x=(j-3)*.53
            post.slab((x,.284+k*.466,0),(.521,.458,.746),CREAM if j%3 else TEAL,"Kraft",CORE)
            post.slab((x+.14,.32+k*.466,.388),(.106,.045,.044),NAVY)
    book.block((0,0,0),3.72,.79,1.92,parent=post)
    plots.append(box_at(-6.3,49.24,4,1,0))
    return merge(plots)


def sidelines(book: Book, plan: Plan):
    # The track wall and its lettering face the grass, clear of the perimeter path.
    p=book.part("Read_RunningWall",(72,0,2.02))
    p.slab((0,.946,0),(22.44,1.84,.191),CREAM,"Kraft")
    p.slab((0,.286,-.102),(22.48,.489,.022),TEAL)
    canopy_tag(book,p,"DfLetters",(0,1.153,-.137),11.06,1.24,RED)
    book.block((0,0,0),22.5,.34,1.94,parent=p)
    for j in range(4):
        x=(j-1.5)*5.39
        p.slab((x,4.36,1.278),(5.36,5.99,2.26),("edb341","ffda74")[j%2],"Kraft","de904d")
        for y in (2.83,5.96):
            p.slab((x,y,.114),(4.39,1.674,.087),NAVY,"Window")
            for k in (-1,0,1):
                p.slab((x+1.06*k,y,.046),(.048,1.71,.085),CREAM)
    p.slab((0,7.453,1.226),(22.15,.211,2.93),CUT,"Card",CORE)
    book.block((0,0,1.29),21.58,2.6,7.51,parent=p)
    p=book.part("Grandstand",(87.85,0,-32),(0,90,0))
    stands(book,p,plan.sites["Rostrum"])
    tables=plan.sites["TableTennis"]
    for j in range(3):
        x=tables.x+5.7*(j-1)
        name=f"Read_PingPong{j}"
        if j==0:
            table=desk=book.part(name,(x,GROUND,tables.z))
            table.slab((0,.806,0),(3.1,.073,1.77),"248996","Kraft",NAVY)
            for side in (-1,1):
                table.slab((0,.848,.834*side),(3.04,.008,.025),CREAM)
                table.slab((1.493*side,.848,0),(.025,.008,1.683),CREAM)
                for k in (-1,1):
                    table.slab((side*1.081,.404,k*.659),(.093,.801,.081),NAVY)
            table.slab((0,.848,0),(3.04,.008,.022),CREAM)
            table.slab((0,.943,0),(.048,.193,1.9),NAVY)
            table.slab((0,1.041,0),(.053,.024,1.908),CREAM)
            table.disc((1.178,.875,-.246),.142,.031,RED,n=12,depth=.166)
            table.slab((1.364,.872,-.246),(.213,.038,.074),KRAFT)
            table.disc((.779,.917,-.06),.049,.071,CREAM,n=9)
        else:
            desk=book.link(table,name,(x,GROUND,tables.z))
        book.block((0,0,0),3.1,1.837,1.067,role="Table",parent=desk)
    pitch=book.part("Read_Gateball",(-82,0,90))
    pitch.slab((0,.062,0),(15,.058,15),"79b65d","Leaf",KRAFT)
    for s in (-1,1):
        pitch.slab((s*6.32,.098,0),(.081,.011,12.68),CREAM)
        pitch.slab((0,.098,s*6.32),(12.68,.011,.081),CREAM)
    book.block((0,0,0),15,15,.091,role="Deck",parent=pitch)
    for x,z in ((-4,-3),(4,-3),(0,4)):
        pitch.stroke([(x-.37,.087,z),(x-.37,.62,z),(x+.37,.62,z),(x+.37,.087,z)],.058,RED)
        book.block((x,0,z),.81,.071,.65,parent=pitch)
    return merge([box_at(72,3.15,23,3.54,0),box_at(87.85,-32,5,15,0),box_at(-82,90,16,16,0)])


def skyline(book: Book):
    """Old shopfronts and layers of high-rises outside the playable page."""
    p=book.part("DistantFold")
    p.slab((0,-1.688,4),(366,.601,392),"a4cda4","Torn",CORE)
    rng=Random(1964)
    for side in (-1,1):
        for row in (0,1):
            for j in range(20):
                x=13*(j-9.5)+row*4
                z=(141+row*17+rng.uniform(0,6))*side
                tone=rng.choice(("9aafae","d5caae","acd5d3","dda897","94bdcc"))
                city_block(p,x,z,side,rng.uniform(8,12),rng.uniform(6,19)+row*11,tone,j)
        for j in range(17):
            if j in (9,10):
                continue
            x=side*rng.uniform(119,137)
            z=(j-8)*14
            h=rng.uniform(15,31)
            p.local((x,-1.38,z),(0,side*90,0))
            p.slab((0,h/2,0),(10,h,9),rng.choice(("8fbcc7","b8c3b0","d8cfb9","c3cecc","94b8c0")),"Card")
            for i in range(int(h/2)):
                p.slab((0,2*i+1,-4.53),(9.3,.86,.068),"6793a5")
                p.slab((0,2*i+.49,-4.61),(9.52,.09,.318),CREAM)
    p.local()


def make():
    plan=Plan("GdutDongfeng")
    book=Book(plan.name+"Gardens")
    substrate(book,plan)
    make_sports(book,plan)
    hem(book,plan)
    court(book)
    reserved=merge([flower_bridge(book,plan),trees(book),pin_up(book),street_furniture(book),
                    sidelines(book,plan)])
    dress(book,plan,reserved)
    skyline(book)
    book.save()
