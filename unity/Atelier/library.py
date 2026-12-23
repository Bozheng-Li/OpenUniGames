"""The concave reading hall. The forecourt and winter visit use the same book cover."""
from __future__ import annotations

from math import cos,sin,pi,tau,sqrt,degrees,atan2
from random import Random

from craft import Part,Book,Vector,P,ZERO,X,Y,Z,arc,bezier,tint,CREAM,CORE,CUT,PALE,NAVY,TEAL,KRAFT,RED,GOLD,SHADOW,INK,MINT,ROSE,SUN
from fixtures import bench,open_book,table_lamp,handrail
from joinery import column,arch,glass,wall,bookshelf,stool,stairs,arc_frame,SAND,PUTTY,SHUTTER,BLUE_GREY,SPINES
from garden import flower_bed,tuft,CANOPY,CYPRESS
from lettering import capitals,mail_plane
from xiasha import MEASURE


LINTEL=2.864
SPINE=Vector((0,LINTEL,4.24))
PITCH=1.223
TOP=LINTEL+PITCH*4
PARCHMENT="fff5de"
SILL="f2cca6"
RUBY="be4636"
BRICK="d78961"
BAY=1.18


def bend(x: float) -> float:
    return sqrt(15.63**2-x*x)-15.63-3.21


def at(x: float,y: float,z: float=0) -> Vector:
    return Vector((x,y,bend(x)+z))


def levels(book: Book,hinge: Part) -> None:
    f=book.part("CurvedStacks",parent=hinge)
    for j in range(12):
        x=(j-6)*BAY
        a,b=at(x,LINTEL),at(x+BAY,LINTEL)
        width,yaw=arc_frame(f,a,b,SPINE)
        for floor in range(4):
            h=PITCH*floor
            shade=BLUE_GREY if floor%2 else SHUTTER
            glass(f,width-.115,.854,0,h+.633,.091,j*4+floor,4,True,shade)
            wall(f,0,h+.046,-.172,width+.016,.325,.39,CREAM,"Card",SILL,PALE)
            wall(f,0,h-.126,-.18,width+.018,.024,.116,"be8054","Kraft",KRAFT)
            wall(f,0,h+.119,-.19,width+.016,.028,.041,CUT,"Card",CUT)
            wall(f,-.5*width+.011,h+.633,-.092,.148,.918,.329,SAND,"Card",CORE,CREAM)
            if j%2==0:
                wall(f,-.5*width+.014,h+.711,-.113,.076,1.015,.126,PALE,"Card",CORE)
            # Folded interior valances behind the night windows.
            for sign in (-1,1):
                wall(f,sign*width*.401,h+.571,.034,.104,.651,.073,shade,"Card",NAVY)
        wall(f,0,4*PITCH-.011,-.193,width+.023,.324,.434,PARCHMENT,"Card",CORE)
        wall(f,0,4*PITCH+.164,-.221,width+.022,.073,.501,CUT,"Card",CORE)
        f.local()
        for k in range(5):
            u=x+.006
            v=x+BAY+.005
            y=LINTEL+k*PITCH+.031
            a1,b1=at(u,y,.14)-SPINE,at(v,y,.14)-SPINE
            f.panel([a1,b1,(v,y-LINTEL,-.11),(u,y-LINTEL,-.11)],(0,-.12,0),("f5cfaa" if k<4 else SAND),"Card",CORE,"ffecd0")
        if j%3==1:
            column(f,at(x+.031,LINTEL,.424)-SPINE,4*PITCH,.141,PALE)
    roof=book.part("RoofVeranda",parent=hinge)
    roof.local(-SPINE)
    for sign in (-1,1):
        for n in range(4):
            u=sign*(1.45+1.297*n)
            roof.slab((u,TOP+.081,-2.039),(1.223,.134,.924),KRAFT,"Card",CORE)
            roof.panel([(u-.602,TOP+.136,-2.52),(u+.602,TOP+.136,-2.52),(u+.602,TOP+.418,-1.568),(u-.602,TOP+.418,-1.568)],(0,-.081,0),TEAL,"Card",PALE)
            for j in range(3):
                x=u+(j-1)*.343
                roof.beam((x,TOP+.153,-2.521),(x,TOP+.423,-1.563),.014,CUT)
    for n in range(6):
        step=-2.395+n*.966
        roof.slab((step,TOP+.082,.428),(.928,.136,2.33),CUT,"Corrugated",CORE)
        for sign in (-1,1):
            roof.panel([(step-.42,TOP+.148,.426+sign*1.11),(step+.42,TOP+.148,.426+sign*1.11),
                        (step+.42,TOP+.513,.426),(step-.42,TOP+.513,.426)],(0,-.021,0),"8ec2bd","Frost",SILL)
            roof.beam((step-.424,TOP+.154,.426+sign*1.128),(step-.424,TOP+.523,.426),.038,CUT)
    handrail(roof,(-6.91,TOP+.06,3.907),(6.91,TOP+.06,3.907),1.02,.339,SHUTTER)
    for sign in (-1,1):
        handrail(roof,(6.884*sign,TOP+.06,3.91),(6.884*sign,TOP+.06,-4.712),1.011,.339,SHUTTER)
        for j in range(3):
            x=sign*(3.51+.734*j)
            roof.slab((x,TOP+.282,2.452),(.589,.422,.784),PARCHMENT,"Card",CORE)
            roof.disc((x,TOP+.503,2.452),.238,.044,SHUTTER,n=14,edge=CORE)
            for k in range(6):
                angle=tau*k/6
                roof.beam((x,TOP+.546,2.452),(x+.208*cos(angle),TOP+.546,2.452+.208*sin(angle)),.019,PALE)


def rear_range(book: Book,hinge: Part) -> None:
    p=book.part("EasternAndWesternBays",parent=hinge)
    for side in (-1,1):
        p.local(Vector((side*7.076,LINTEL,-.37))-SPINE,(0,-90*side,0))
        for j in range(7):
            q=(j-3)*1.287
            for k in range(4):
                h=k*PITCH
                wall(p,q,h+.078,-.012,1.298,.231,.291,PARCHMENT,"Card",CORE)
                wall(p,q-.568,h+.68,-.02,.17,1.11,.332,PALE,"Card",SILL)
                glass(p,1.059,.879,q+.063,h+.648,.063,41+j*3+k,3,True)
        wall(p,0,4*PITCH,-.012,9.04,.31,.315,PARCHMENT,"Card",CORE)
    p.local((0,0,-.086),(0,180,0))
    for b in range(11):
        x=(b-5)*1.293
        for k in range(4):
            h=k*PITCH
            wall(p,x,h+.071,-.162,1.295,.273,.253,CREAM,"Card",SILL)
            glass(p,1.128,.868,x,h+.646,.049,3*b+k,3,True)
            wall(p,x-.599,h+.642,-.12,.112,1.095,.224,PARCHMENT,"Card",SILL)
    wall(p,0,PITCH*4,-.19,14.412,.368,.326,CREAM,"Card",CORE)
    wall(p,0,PITCH*4+.2,-.2,14.433,.062,.349,TEAL,"Card",NAVY)
    p.local()
    # A folded elbow with the vertical library lettering on the west end.
    elbow=book.part("WestEnd",Vector((-7.347,0,-4.711))-SPINE,(0,-11,0),hinge)
    wall(elbow,0,4.122,-.638,1.786,7.982,2.133,PARCHMENT,"Card",SAND,CUT)
    for k in range(7):
        for side in (-1,1):
            x=side*(.653+k*.026)
            wall(elbow,x,4.178,-.664,.009,7.881,.04,SILL,"Kraft")
    for j in range(15):
        wall(elbow,0,.253+j*.535,-.645,1.78,.011,.021,SAND,"Kraft",CORE)
    wall(elbow,0,8.13,-.681,1.896,.139,2.221,CREAM,"Card",CORE)
    wall(elbow,0,.266,-.678,1.913,.293,2.286,TEAL,"Card",SHUTTER)
    for side in (-1,1):
        elbow.local((side*.915,0,.349),(0,-90*side,0))
        for k in range(6):
            glass(elbow,.76,.872,0,1.08+k*1.211,-.031,k,2,True)
    elbow.local()
    elbow.slab((0,3.79,-.739),(1.021,.065,.107),GOLD,"Gold",KRAFT)
    book.block((-7.357,.086,-4.384),1.851,2.257,8.2,-11)
    for side in (-1,1):
        # Fixed end walls frame the turning cover.
        p=book.part(f"SideWindow{side}",(side*6.974,0,.007),(0,-90*side,0))
        for k in range(7):
            q=(k-3)*1.182
            wall(p,q,.41,-.082,1.191,.783,.248,SAND,"Card",SILL)
            wall(p,q,2.601,-.082,1.191,.312,.247,CREAM,"Card",SILL)
            glass(p,1.066,1.662,q,1.601,-.025,9*k,3,True,clear=True)
            wall(p,q-.573,1.578,-.103,.112,2.323,.282,PALE,"Card",CORE)
        book.block((side*6.974,.051,0),.257,8.19,2.828)


def drum(book: Book,hinge: Part) -> None:
    center=Vector((5.986,0,-4.225))
    tower=book.part("GlassRotunda",center-SPINE,parent=hinge)
    n=26
    for i in range(n):
        a,b=arc(ZERO,1.151,1,360*i/n,360*(i+1)/n)
        w,yaw=arc_frame(tower,a,b)
        for k in range(6):
            y=.21+1.237*k
            color=("76acb4","82bcb8","71a9b6","68a1a9")[i%4]
            stock="Window" if (k*9+i)%7<3 else "Card"
            wall(tower,0,y+.62,.018,w+.004,1.243,.071,color,stock,CUT)
            wall(tower,w*.49,y+.63,-.028,.019,1.237,.081,SHUTTER,"Card",BLUE_GREY)
            wall(tower,0,y+.56,-.018,w+.013,.024,.05,CUT,"Card",TEAL)
            wall(tower,0,y+.029,-.039,w+.026,.069,.05,PALE,"Card",SAND)
    tower.local()
    tower.disc((0,.278,0),1.231,.239,PALE,"Card",n,edge=CORE)
    tower.disc((0,7.79,0),1.303,.209,CUT,"Card",n,edge=CREAM)
    tower.disc((0,7.872,0),1.344,.099,SAND,"Card",n,edge=GOLD)
    tower.ring((0,8.111,0),.916,.152,.274,CUT,"Card",n,edge=CORE)
    tower.disc((0,7.944,0),.812,.082,"8ec8bf","Window",n)
    book.block(center,2.043,2.08,8.081)


def foyer(book: Book,hinge: Part) -> None:
    floor=book.part("Terrazzo")
    floor.slab((0,.016,0),(13.924,.187,8.443),CREAM,"Corrugated",CORE)
    for i in range(23):
        x=(i-11)*.589
        for j in range(12):
            z=(j-5.5)*.674
            if z<bend(x)+.134:
                continue
            floor.slab((x,.113,z),(.582,.022,.667),("ffd89d","ffdfb2","ffebc8","f8d3a6")[(3*i+j*2)%4],"Card",SAND)
    floor.slab((0,.136,.459),(2.327,.021,7.549),RUBY,"Stationery",SHADOW)
    for sign in (-1,1):
        floor.slab((1.067*sign,.152,.459),(.031,.009,7.513),GOLD,"Gold")
        for i in range(33):
            z=i*.226-3.114
            floor.slab((1.126*sign,.15,z),(.027,.012,.118),CORE,"Kraft")
    for i in range(8):
        z=i*.827-2.548
        for s in (-1,1):
            floor.beam((0,.156,z),(s*.272,.156,z-.143),.022,"f9c073",normal=Y,depth=.007)
    book.block((0,.04,0),13.84,8.467,.11,role="Deck")
    # The rear vestibule is the first arrival from the science building.
    rear=book.part("ReturnEntrance",(0,0,4.023),(0,180,0))
    for side in (-1,1):
        for k in range(4):
            x=side*(2.267+k*1.303)
            glass(rear,1.211,1.829,x,1.523,-.051,k+3,3,True,clear=True)
            wall(rear,x,.343,-.171,1.311,.576,.284,SAND,"Card",CORE)
            wall(rear,x,2.623,-.166,1.316,.357,.23,PARCHMENT,"Card",SILL)
            wall(rear,side*(1.634+1.301*k),1.456,-.141,.139,2.556,.269,CREAM,"Card",SAND)
        book.block((side*4.254,.036,4.083),5.411,.29,2.766)
        column(rear,(side*1.536,.132,-.172),2.633,.17,PALE,False)
        book.block((side*1.536,0,4.219),.24,.26,2.831)
    # The portico is a single die cut, carried by the same counter-fold as the front arcade.
    # Keep the jambs, side walls and stair on the ground.
    if hinge.name=="VestibuleCarrier":
        rear=book.part("ReturnPortico",Vector((0,0,4.023))-SPINE,(0,180,0),parent=hinge)
    arch(rear,2.866,2.351,.124,-.21)
    rear.slab((0,2.731,-.476),(4.078,.132,1.597),CREAM,"Card",TEAL)
    wall(rear,0,2.661,-1.283,4.079,.312,.107,NAVY,"Card",TEAL)
    capitals(rear,"NIGHT READING",(0,2.661,-1.321),.166,PALE)
    for k in range(7):
        rear.disc(((k-3)*.531,2.669,-.817),.101,.059,"ffd379","Lamplight",8)
    stairs(book,book.part("ReturnSteps"),(0,0,4.872),3.087,2,.635,.141,180,PALE,False)
    # Front colonnade and sloped glass vestibule are attached to the moving book cover.
    front=book.part("FrontDoors",parent=hinge)
    for j in range(12):
        u=(j-6)*BAY
        width,yaw=arc_frame(front,at(u,.113),at(u+BAY,.113),SPINE)
        if j not in (5,6):
            wall(front,0,.246,.013,width+.03,.523,.269,CUT,"Card",CORE,PALE)
            glass(front,width-.081,1.954,0,1.476,.04,41+j,3,True,clear=True)
            wall(front,0,2.581,-.016,width+.021,.21,.218,NAVY,"Card",CORE)
        front.local()
        if j not in (6,11):
            column(front,at(u,.095,-.312)-SPINE,2.657,.196,CREAM,False)
        if j not in (5,6):
            pos=(at(u,.095)+at(u+BAY,.095))*.5
            book.block(pos,width,.271,2.706,yaw)
            if j!=11:
                book.block(at(u,0,-.312),.204,.217,2.701)
    front.local(-SPINE)
    arch(front,2.243,2.394,.127,-3.473)
    front.slab((0,2.696,-3.502),(3.392,.106,.713),CUT,"Card",CORE)
    wall(front,0,2.626,-3.892,3.173,.326,.086,TEAL,"Card",NAVY)
    capitals(front,"LIBRARY",(0,2.623,-3.904),.186,CREAM)
    front.local()
    stairs(book,book.part("FrontSteps"),(0,0,-3.918),3.22,2,.7,.146,0,CREAM,False)
    for sign in (-1,1):
        p=book.part(f"ClockBorder{sign}")
        flower_bed(p,(sign*3.164,.03,-4.577),1.253,.489,("be3f49",CREAM,"ff9766"),sign*58,18)
        book.block((sign*3.164,0,-4.577),2.081,.826,.351,role="Planter")
    for k in range(12):
        sx=(k-5.5)*1.196
        front.rod((sx,2.897-LINTEL,-.013),(sx+.961,2.897-LINTEL,-.013),.049,GOLD,"Gold",8)
    # Short gallery over the west stacks. The stair flight hugs the end wall.
    m=book.part("Mezzanine")
    stairs(book,m,(-5.969,.15,2.813),1.346,10,4.716,1.863,180,PALE)
    m.slab((-5.218,1.954,-2.749),(2.983,.123,1.804),SAND,"Card",KRAFT)
    m.slab((-5.218,2.021,-2.749),(2.964,.044,1.765),PALE,"Card",SAND)
    handrail(m,(-3.778,2.052,-1.869),(-3.778,2.052,-3.55),.8,.535)
    handrail(m,(-3.778,2.052,-3.567),(-6.31,2.052,-3.567),1.128,.535)
    book.block((-5.218,1.869,-2.749),2.994,1.799,.172,role="Deck")
    book.block((-3.778,2.036,-2.729),.141,1.611,.563,role="Rail")
    book.block((-5.039,2.036,-3.586),2.66,.119,.722,role="Rail")
    book.block((-5.969,.149,.403),1.42,4.621,1.76,role="Pavilion")
    for x in (-6.491,-4.051):
        column(m,(x,.125,-3.123),1.796,.128,TEAL,False)
        book.block((x,.125,-3.123),.131,.138,1.794)
    open_book(book.part("LookoutBook",(-4.198,2.046,-2.899),(0,23,0)),.62,TEAL)


def scallops(step: Part, rng: Random, h: float) -> None:
    """Strips and snow caps share a firm base but never cover the adjacent hinge."""
    step.slab((0,h*.5,-.205),(2.33,h,.412),"cef1fb","Snow","96c7de")
    step.slab((0,h+.016,-.208),(2.385,.031,.403),"effcff","Snow","daf5fe")
    step.slab((0,h+.0375,-.381),(2.263,.011,.018),GOLD,"Gold")
    for side in (-1,1):
        for j in range(4):
            x = side*(.666+j*.143+rng.uniform(-.006,.006))
            depth = .12 if j%2==0 else .266
            height = rng.uniform(.008,.024)
            step.disc((x,h+.032+height,-depth+rng.uniform(-.01,.01)),
                      rng.uniform(.061,.081),height,CREAM,"Snow",11)


def reading_room(book: Book) -> None:
    items=[(-4.647,.522,-90,2.093,4),(-4.36,2.946,0,1.4,4),(-2.832,2.937,0,1.574,4),
           (-2.511,.913,0,2.051,4),(2.64,.911,0,2.226,4),(3.211,3.093,0,2.916,4),
           (5.482,3.093,0,1.556,4),(6.296,1.37,90,2.012,5),(4.993,.334,0,1.846,4),
           (5.943,-1.019,90,1.578,4)]
    for i,(x,z,yaw,w,rows) in enumerate(items):
        t=book.part(f"Collection{i}",(x,.149,z),(0,yaw,0))
        bookshelf(t,w,931+i*1127,rows)
        book.block((x,.13,z),w+.059,.509,.511*rows+.217,yaw)
    for j,s in enumerate((-1,1)):
        x=s*2.646
        z=-1.457
        table=book.part(f"Desk{j}",(x,.149,z))
        table.slab((0,.708,0),(1.931,.084,.867),"9e5330","Kraft","7c3822")
        table.slab((0,.759,0),(1.937,.031,.827),"d5995b","Kraft",CORE)
        table.slab((0,.777,0),(1.767,.019,.758),"6b806d","Stationery",PALE)
        for i in (-1,1):
            for v in (-1,1):
                table.beam((i*.83,0,v*.309),(i*.793,.708,v*.302),.062,SHUTTER)
            table.beam((i*.81,.401,-.329),(i*.81,.401,.327),.037,GOLD,"Gold")
        book.block((x,.131,z),1.923,.842,.817,role="Table")
        open_book(book.part(f"ReadingBook{j}",(x,.949,z),(0,s*6,0)),.636,RUBY)
        table_lamp(book.part(f"DeskLantern{j}",(x+s*.621,.949,z+.18)))
        for n in range(3):
            table.slab((-s*.605,.811+n*.079,.107),(.292,.077,.451),SPINES[(2+n*4+j)%12],"Book",PALE)
            table.slab((-s*.605,.854+n*.079,.107),(.309,.014,.457),SPINES[(2+n*4+j)%12],"Book",KRAFT)
        seat=book.part(f"WoodChair{j}",(x,.143,z-.719),(0,-s*11,0))
        stool(seat)
        book.block((x,.141,z-.719),.51,.482,.957,-s*11,"Seat")
        for k in range(2):
            wall(table,0,.503+k*.091,-.352,1.527,.051,.055,KRAFT,"Kraft",SHADOW)
    for j,s in enumerate((-1,1)):
        at=(s*1.19,.154,1.348)
        p=book.part(f"BookLight{j}",at)
        p.disc((0,.044,0),.208,.069,TEAL,"Card",12,edge=NAVY)
        p.rod((0,.041,0),(0,1.629,0),.035,TEAL,"Card",8)
        p.rod((0,1.626,0),(0,1.341,0),.095,"ffcf7a","Lamplight",12,.226)
        p.disc((0,1.661,0),.119,.04,RED,"Card",10)
        p.ring((0,1.346,0),.233,.032,.028,GOLD,"Gold",12)
        book.block(at,.227,.227,1.661,role="Trunk")
    # The reverse face of the check-out card retains the reader's winter sentence.
    slip=book.part("WinterLine",(1.986,1.662,.576),(0,-14,0))
    wall(slip,0,0,-.04,2.048,.391,.073,CREAM,"Stationery",CORE)
    for x in (-.891,.891):
        wall(slip,x,.191,-.062,.187,.099,.042,RED,"Washi",CORE)
    # Paper snowfall mounds: scored risers unfold from their own north edges.
    rng=Random(184)
    for k,h in enumerate(MEASURE["snowRise"]):
        step=book.part(f"SnowFold{k}",(0,.155,-MEASURE["snowOrigin"]-k*MEASURE["snowTread"]))
        scallops(step,rng,h)
    mark=book.part("SnowBookmark",(0,.17,1.197))
    for j in range(2):
        mark.ring((0,.027+.013*j,0),.518-.14*j,.044,.022,GOLD if j else PALE,"Gold",32)
    for i in range(8):
        a=i*tau/8
        mark.beam((.173*cos(a),.032,.173*sin(a)),(.326*cos(a),.032,.326*sin(a)),.036,CREAM)
    # Small glass pendant lanterns along the rear gallery.
    for i in range(7):
        x=(i-3)*1.793
        z=2.207+.207*cos(i*pi)
        p=book.part(f"ReadingStar{i}",(x,2.719,z))
        p.rod((0,0,0),(0,-.302,0),.013,NAVY,n=5)
        p.disc((0,-.305,0),.205,.068,TEAL,n=7,edge=GOLD)
        p.rod((0,-.336,0),(0,-.579,0),.149,"ffc963","Lamplight",7,.12)
        p.disc((0,-.572,0),.141,.043,GOLD,"Gold",7)
        p.rod((0,-.612,0),(0,-.695,0),.048,RED,n=5,top=.027)


def make() -> None:
    book=Book("Library")
    hinge=book.part("ReadingCover",SPINE)
    levels(book,hinge)
    rear_range(book,hinge)
    drum(book,hinge)
    foyer(book,hinge)
    reading_room(book)
    book.save()

