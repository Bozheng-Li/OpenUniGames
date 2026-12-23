"""Concave administration building, open west crossing and a glass-paper prism on the spring court."""
from __future__ import annotations

from math import asin,atan2,cos,degrees,pi,sin,sqrt,tau
from random import Random
from craft import Part,Book,Vector,P,ZERO,X,Y,Z,arc,turn,tint,bezier,CUT,PALE,CREAM,CORE,KRAFT,SHADOW,NAVY,RED,ROSE,TEAL,GOLD,MINT,SUN,LEAF,INK
from joinery import glass,wall,column,stairs,arch,arc_frame,SHUTTER,SAND,PUTTY,WINDOWS,BLUE_GREY
from lettering import capitals,mail_plane
from garden import canopy,cushion,blossom,flower_bed,CANOPY,CYPRESS,BLOOM
from fixtures import bench,bicycle,open_book,handrail


BAY=1.112
PITCH=.779
START=2.438
CROWN=START+9*PITCH
OFFSET=Vector((1.112,2.391,8.176))
SHELL="fff2db"
UMBRA="9d6037"
GLASS="315d71"
MOSS="469483"
PEAK=degrees(asin(1.55/3.16))
TOP=.34+sqrt(3.16**2-1.55**2)
PADS=(-90,0,90,180)
GLINT=("ef6954","e6a332","388c91","945d8c")


def front(x: float,z: float=0) -> Vector:
    return Vector((x,0,5.378-.0291*x*x+z))


def clerestory(p: Part,w: float,z: float,seed: int) -> None:
    for j in range(3):
        x=(j-1)*(w-.072)/3
        wall(p,x,CROWN+.472,z,(w-.086)/3,.927,.046,WINDOWS[(j+seed)%6],"Card",SAND)
        wall(p,x,CROWN+.571,z-.028,.019,1.11,.057,CUT,"Card",PUTTY)
    wall(p,0,CROWN+.279,z-.026,w-.056,.024,.06,GLASS,"Card",TEAL)


def crown_truss(p: Part,w: float,k: int) -> None:
    """The separated ribbons leave a continuous slot between the front and back roof rails."""
    wall(p,0,CROWN+1.073,-.661,w+.096,.108,.499,PALE,"Card",CORE)
    wall(p,0,CROWN+1.031,-.662,w+.096,.036,.524,TEAL,"Card",NAVY)
    wall(p,0,CROWN+1.061,2.682,w+.029,.137,.5,CREAM,"Card",SAND)
    for x in (-w*.36,w*.21):
        p.slab((x,CROWN+1.111,1.277),(.109,.127,3.762),CREAM,"Card",KRAFT)
    p.slab((-w*.5,CROWN+.558,.066),(.104,1.2,.151),PALE,"Card",SAND)
    p.beam((-w*.5,CROWN+.416,.045),(-w*.5,CROWN+1.045,-.471),.071,SHUTTER)
    p.slab((-w*.5,CROWN+.498,2.758),(.111,1.059,.151),PALE,"Card",CORE)
    if k%4:
        clerestory(p,w,1.038,k)
    p.slab((0,CROWN+.033,1.325),(w+.051,.147,3.226),CREAM,"Card",SAND)


def bay(p: Part,top: Part,j: int,tinting: int,offset: Vector) -> None:
    a=front(j*BAY)
    b=front((j+1)*BAY)
    width,yaw=arc_frame(p,a,b,offset)
    middle=j in (0,1)
    courtyard=j in (-6,-5,-4)
    for n in range(9):
        if courtyard and n<2:
            continue
        y=START+n*PITCH
        color=WINDOWS[(n*7+tinting)%len(WINDOWS)]
        if not middle:
            glass(p,width-.063,.554,0,y+.412,.113,j+n,3,False,SHUTTER,False,.735)
            wall(p,0,y+.011,-.111,width+.023,.184,.33,CREAM,"Card",SAND)
            wall(p,0,y+.127,-.108,width+.025,.035,.36,SHELL,"Card",PUTTY)
            wall(p,0,y-.092,-.111,width+.028,.035,.33,UMBRA,"Kraft",CORE)
            wall(p,-width*.5,y+.411,-.08,.078,.607,.23,SHELL,"Card",PUTTY)
            # A recessed folded shadow below each deep balcony.
            wall(p,0,y+.656,.052,width-.089,.048,.143,"245067","Card",NAVY)
        else:
            for k in range(3):
                x=(k-1)*(width/3)
                wall(p,x,y+.383,.126,width/3-.008,.795,.08,"225573" if (n+k)%3 else "2f677d","Card",NAVY)
                wall(p,x-.17,y+.387,.087,.022,.79,.061,GLASS,"Card",BLUE_GREY)
                p.face([(x-.15,y+.709,.081),(x+.144,y+.698,.081),(x+.157,y+.292,.081)],"487686","Card")
            wall(p,0,y+.018,.017,width+.021,.054,.149,TEAL,"Card",SAND)
        # The same floor passes from the front ribbon to the back facade.
        p.local()
        a1,b1=front(j*BAY,0)-offset,front((j+1)*BAY,0)-offset
        p.panel([a1+Y*y,b1+Y*y,b1+Y*y+Z*2.879,a1+Y*y+Z*2.879],(0,-.126,0),SAND,"Card",CORE,CUT)
        width,yaw=arc_frame(p,a,b,offset)
    if courtyard:
        wall(p,0,START+2*PITCH,-.146,width+.028,.327,.42,"91a3a0","Card",CORE)
        p.slab((0,START+2*PITCH-.159,1.36),(width+.022,.151,2.936),SAND,"Card",CORE)
    arc_frame(top,a,b,offset)
    crown_truss(top,width,j)
    p.local()
    # Northern face uses cantilevered sun breakers and deep window boxes.
    a+=Z*2.713
    b+=Z*2.713
    width,_=arc_frame(p,b,a,offset)
    for k in range(9):
        if courtyard and k<2:
            continue
        y=START+k*PITCH
        wall(p,0,y+.027,-.077,width+.043,.221,.262,SHELL,"Card",SILL_BACK)
        glass(p,width-.12,.52,0,y+.417,.017,11*j+k,2)
        wall(p,width*.455,y+.421,-.088,.119,.619,.162,PUTTY,"Card",SILL_BACK)
    p.local()


SILL_BACK="dbb995"


def crescent(book: Book) -> None:
    outer=book.part("FlaredWings")
    lid=book.part("AtriumFold",OFFSET)
    middle=book.part("SkyOffice",parent=lid)
    cap=book.part("Crown")
    cap_lid=book.part("RoofPanel",parent=lid)
    for j in range(-8,8):
        inner=-2<=j<4
        bay(middle if inner else outer,cap_lid if inner else cap,j,(j+8)*23,OFFSET if inner else Vector(ZERO))
    # Long, open undercroft on the west side, with a high-cut hanging bridge above.
    gate=book.part("WestCrossing")
    for j in (-6,-3):
        a=front(j*BAY)
        for d in (.161,2.351):
            column(gate,a+Z*d,3.911,.44,CUT,False)
            book.block(a+Z*d,.496,.507,3.95)
        gate.slab(a+Z*1.328+Y*3.607,(.495,.502,2.409),SAND,"Card",PALE)
    x=-4.997
    gate.local((x,0,4.421),(0,-15,0))
    arch(gate,2.413,3.327,.096,.087,PALE,TEAL)
    capitals(gate,"CAMPUS",(0,3.746,-.052),.159,NAVY)
    for k in range(3):
        gate.slab((0,3.72,.151+k*.877),(3.373,.075,.224),CREAM,"Card",TEAL)
        gate.disc((0,3.564,.137+k*.877),.196,.127,CORE,"Lamplight",9)
    gate.local()
    # Ends of the arc are wrapped by two distinct towers.
    for side in (-1,1):
        centre=front(8*BAY*side)
        p=book.part(f"Shoulder{side}",centre,(0,side*28,0))
        w=1.635 if side<0 else 1.217
        wall(p,side*w/2,4.922,-.186,w,9.844,3.109,SHELL,"Card",SAND,PALE)
        for i in range(3):
            x=side*(.288+.172*i)
            wall(p,x,4.95,-.211,.013,9.734,.043,PUTTY,"Kraft")
        for n in range(10):
            wall(p,side*w/2,n*.918+.484,-.207,w,.011,.051,PUTTY,"Kraft")
        wall(p,side*w/2,.388,-.321,w+.024,.697,3.234,TEAL,"Card",NAVY,TEAL)
        p.local((side*w,0,1.2),(0,-90*side,0))
        for k in range(10):
            glass(p,2.197,.584,0,1.77+k*.786,-.063,6*k,4)
        p.local()
        p.slab((side*w*.5,10.547,1.236),(w+.641,.22,4.053),CREAM,"Card",TEAL)
        p.slab((side*w*.5,10.401,1.236),(w+.386,.11,3.684),SAND,"Card",CORE)
        for j in range(4):
            column(p,(side*(.112+(j%2)*w*.86),9.691,.032+2.54*(j//2)),.761,.114)
        glass(p,w-.133,.647,side*w*.5,10.048,.195,11,5)
        book.block(centre+turn(0,side*28,0)@Vector((side*w*.5,0,1.326)),w,3.054,10,side*28)
        if side<0:
            wing=book.part("WesternFin",centre,(0,-54,0))
            for j in range(3):
                x=-.522-j*1.193
                for k in range(11):
                    y=1.12+.823*k
                    glass(wing,1.046,.62,x,y,.03,6*k+j,3)
                    wall(wing,x,y-.406,-.084,1.212,.218,.35,PALE,"Card",SAND)
                    wall(wing,x-.543,y,-.063,.147,.768,.241,CUT,"Card",SAND)
                    wall(wing,x,y-.11,2.028,1.206,.851,.177,CREAM,"Card",CORE,PALE)
                wall(wing,x,.32,-.136,1.194,.75,2.142,TEAL,"Card",SHUTTER)
            wall(wing,-3.611,4.977,-.142,.198,10,2.412,CREAM,"Card",SAND)
            wing.slab((-1.814,9.816,1.083),(3.942,.211,2.76),PALE,"Card",SAND)
            wing.slab((-1.847,10.571,1.083),(4.344,.182,3.112),CREAM,"Card",TEAL)
            for i in range(4):
                wing.rod((-3.522+i*1.122,9.711,.282),(-3.522+i*1.122,10.563,.282),.052,TEAL,n=6)
            book.block(centre+turn(0,-54,0)@Vector((-1.824,0,1.059)),3.619,2.15,10,-54)
    # Long ribs reach from the west gate head to the roof ribbon.
    for i in (-3,4):
        p=book.part(f"SandstoneRib{i}",front(i*BAY),(0,i*3.46,0))
        wall(p,0,5.021,-.214,.547,9.023,.488,PALE,"Card",PUTTY)
        wall(p,-.191,5.015,-.249,.079,9.037,.171,CUT,"Card",CORE)
        book.block(front(i*BAY),.527,.471,9.373,i*3.46)


def concourse(book: Book) -> None:
    p=book.part("Gallery")
    for j in range(-8,8):
        if j in (-6,-5,-4):
            continue
        a,b=front(j*BAY),front((j+1)*BAY)
        p.panel([a+Y*.209,b+Y*.209,b+Y*.209+Z*2.829,a+Y*.209+Z*2.829],(0,-.237,0),CUT,"Card",SAND)
        mid=(a+b)*.5
        width,yaw=arc_frame(p,a,b)
        book.block(mid+Z*1.412,width+.077,2.813,.223,yaw,role="Deck")
        if j not in (0,1):
            wall(p,0,.501,.011,width+.036,.667,.255,PALE,"Card",SAND)
            glass(p,width-.076,1.302,0,1.471,.052,12+j,3,True,clear=True)
            wall(p,0,2.202,-.117,width+.027,.311,.359,CREAM,"Card",CORE)
            wall(p,-width*.5,1.141,-.062,.136,2.262,.279,CREAM,"Card",SAND)
            book.block(mid,width,.249,2.337,yaw)
        p.local()
        if j not in (0,1,6):
            column(p,a-Z*.233,2.364,.177,CUT,False)
            book.block(a-Z*.233,.211,.228,2.341)
        a+=Z*2.651
        b+=Z*2.651
        mid=(a+b)*.5
        width,yaw=arc_frame(p,b,a)
        if j not in (0,1):
            wall(p,0,.526,-.161,width+.062,.875,.308,TEAL,"Card",SAND)
            glass(p,width-.052,1.271,0,1.593,.017,4+j,3,False,clear=abs(j)<4)
            column(p,(-.498*width,.116,-.101),2.159,.13)
            book.block(mid,width,.291,2.413,yaw)
        p.local()
    for j in (-8,-6,-3,8):
        p.local(front(j*BAY,1.391),(0,-90,0))
        wall(p,0,1.223,0,2.751,2.388,.161,PALE,"Card",SAND)
        glass(p,2.513,.811,0,1.453,-.119,j,5)
        p.local()
        book.block(front(j*BAY,1.391),.146,2.814,2.369)
    # A second, sheltered entrance behind the ribbon.
    lid=next(t for t in book.parts if t.name=="AtriumFold")
    p=book.part("RainLip",Vector((1.109,0,5.291))-OFFSET,parent=lid)
    arch(p,2.016,1.926,.205,-.079)
    p.slab((0,2.37,-.129),(3.554,.107,1.346),TEAL,"Card",SHUTTER)
    p.slab((0,2.431,-.147),(3.579,.061,1.364),CUT,"Card",SAND)
    wall(p,0,2.273,-.814,3.389,.251,.147,NAVY,"Card",TEAL)
    capitals(p,"ASSEMBLY",(0,2.273,-.836),.145,CUT)
    for side in (-1,1):
        column(p,(side*1.49,0,-.56),2.431,.191,CREAM,False)
        book.block((1.109+side*1.49,0,4.731),.231,.24,2.419)
    p.local()
    stairs(book,book.part("FoyerSteps"),(1.1,0,4.687),2.63,3,.683,.218,0,CREAM,False)
    stairs(book,book.part("ExitSteps"),(1.121,0,8.54),2.03,2,.538,.215,180,PALE,False)
    # Student services inside the accessible lower concourse.
    p=book.part("Enquiries",(-1.321,.215,6.511))
    p.slab((0,.38,0),(1.785,.813,.517),TEAL,"Card",TEAL)
    p.slab((0,.803,0),(1.961,.085,.657),CORE,"Kraft",SAND)
    wall(p,0,.582,-.273,1.566,.279,.061,PALE,"Card",SAND)
    mail_plane(p,(0,.577,-.296),.191,RED)
    book.block((-1.307,.218,6.524),1.859,.581,.906,role="Table")
    open_book(book.part("Register",(-1.473,1.085,6.518),(0,162,0)),.599)
    bench(book.part("Visitors",(3.517,.229,6.751),(0,77,0)),TEAL)
    book.block((3.517,.229,6.751),2.072,.502,1.168,77,"Bench")
    for j in range(4):
        x=j*1.079-1.098
        lamp=book.part(f"PorticoLight{j}",(x,2.209,6.962))
        lamp.rod((0,-.117,0),(0,.087,0),.118,"ffe59c","Lamplight",7,.23)
        lamp.disc((0,.12,0),.265,.061,NAVY,n=8)


def prism_face(p: Part,i: int) -> None:
    """A double diagonal lattice built from separately scored rhombi."""
    bright="27899b" if i%2==0 else "439dba"
    ink="205275"
    p.panel([(-1.55,0,0),(1.55,0,0),(0,3.16,0)],(0,0,.036),bright,"Cellophane","afdbe5","7dbaca")
    def pt(k: float,j: float,z: float) -> Vector:
        return Vector((-1.55+(2*k+j)*1.55/7,3.16*j/7,z))
    for j in range(7):
        for k in range(7-j):
            color=("70ccca","6cc4d8","75d4df","56b5cb","84c3d5")[(k*7+j*11+i)%5]
            tile=[pt(k,j,-.016),pt(k+1,j,-.016),pt(k,j+1,-.016)]
            if (i+j+k)%3==0:
                p.panel(tile,(0,0,.015),color,"Frost",MINT)
            else:
                p.face(tile,color,"Cellophane")
            if (i+j+k*2)%4==2:
                a,b,c=tile
                p.face([v-Z*.013 for v in (a.lerp(b,.201),a.lerp(b,.341),a.lerp(c,.741),a.lerp(c,.611))],CREAM,"Cellophane")
        p.beam(pt(0,j,-.036),pt(7-j,j,-.036),.022,ink)
        # Stop both diagonal rods under the crown's wider frame.
        left=pt(j,7-j,-.044)
        right=pt(0,j+1,-.046)
        if j==0: left+=Vector((-.084*1.55/3.16,-.084,0))
        if j==6: right+=Vector((.084*1.55/3.16,-.084,0))
        p.beam(pt(j,0,-.044),left,.026,TEAL if j%2 else ink)
        p.beam(pt(j+1,0,-.046),right,.019,TEAL)
    p.beam((-1.55,0,-.064),(1.55,0,-.064),.081,CUT)
    for side in (-1,1):
        p.beam((side*1.55,0,-.039),(0,3.16,-.039),.061,BLUE_GREY)
        p.beam((side*1.54,0,-.071),(0,3.16,-.071),.017,GOLD,"Gold")
        p.beam((side*1.076,.068,.039),(0,2.421,.039),.063,PALE)
        for k in range(5):
            z=.49+k*.201
            p.rod((side*z,0,-.039),(side*(z+.154),0,-.039),.073,CORE,"Kraft",8)
    p.oval((0,2.791,-.131),.114,.114,.074,GLINT[i],"Card",10,CORE)
    p.oval((0,2.791,-.148),.051,.051,.022,CREAM,"Card",8)
    # Mitre the outside of the foot rail where two leaves close together.
    # Keep the nominal tip as a registration mark inside the octagonal collar.
    # Move the glass outboard of the frame and leave the lip below the collar.
    p.vertices = [(x*.974*(.969 if abs(x)>1.5 and z<-.019 else 1),z-.087,.124+.894*y)
                  for x,z,y in p.vertices]
    p.lookup.clear()
    for x in (-.366,.299):
        p.panel([(x,.001,0),(x,.0876,-.114),(x,.0876,-.179)],(.067,0,0),GOLD,"Gold",CORE)


def vent(flap: Part, i: int) -> None:
    # The inward edges stay within their own quadrant at the closed angle.
    flap.cut([(-.174,0),(.174,0),(.134,.146),(0,.367),(-.134,.146)],
             -.018,.039,PALE if i%2 else GOLD,"Gold",KRAFT)
    flap.cut([(-.121,.047),(.121,.047),(0,.306)],-.042,.023,"fff5b3","Lamplight",CORE)
    flap.slab((0,.016,-.0275),(.326,.027,.018),NAVY)


def vent_seats(p: Part) -> None:
    """Four stepped tabs sit on the octagonal cap and carry the independent hinges."""
    for yaw in PADS:
        p.local(rot=(0,yaw,0))
        p.slab((0,.058,-.209),(.096,.053,.033),CORE,"Kraft")
        p.slab((0,.087,-.219),(.088,.005,.024),GOLD,"Gold")
        p.slab((0,.0925,-.229),(.068,.0055,.003),NAVY)
    p.local()


def spring_supports(base: Part) -> None:
    # Cut the upper ends of the truss to the underside of the octagonal collar.
    def height(y: float) -> float:
        return y-.1095 if y>TOP-.15 else y
    base.vertices = [(x,z,height(y)) for x,z,y in base.vertices]
    base.lookup.clear()


def bud(flower: Part) -> None:
    blossom(flower,ZERO,.417,"ff8686",5,2,Vector((0,1,-.631)),.25)
    flower.rod((0,-.18674,0),(0,-.00756,0),.019,TEAL,"Card",8,0)


def pyramid(book: Book) -> None:
    base=book.part("SpringCourt")
    base.disc((0,.033,0),5.942,.128,"fbddc2","Card",72,4.861,CORE)
    for radius,w,c in [(5.81,.088,SAND),(5.407,.033,KRAFT),(5.211,.051,CUT),(4.491,.252,"c7a98b"),(4.172,.039,CORE)]:
        base.ring((0,.051,0),radius,w,.023,c,"Kraft",72,ratio=.826,edge=CORE)
    for k in range(58):
        a=k*tau/58
        base.beam((cos(a)*3.878,.057,sin(a)*3.184),(cos(a)*5.812,.057,sin(a)*4.788),.011,tint(CORE,.27),normal=Y,depth=.009)
    # The sheets deliberately miss register towards the north-east.
    for k,(w,y,c) in enumerate(((7.21,.137,"f8b09b"),(6.62,.244,SAND),(6.042,.34,"ffe6c4"))):
        r=w*.5
        x=(k-1)*.116
        z=(k-1)*.077
        outline=[(x+u*r,z+v*r) for u,v in ((-.734,-1),(.734,-1),(1,-.734),(1,.734),(.734,1),(-.734,1),(-1,.734),(-1,-.734))]
        base.flat(outline,y-.033,.073,c,"Corrugated","b96b47")
        base.flat(outline,y,.036,CREAM if k==2 else c,"Card",CORE)
        book.block((x,0,z),w,w,y,role="Deck")
    base.ring((0,.358,0),2.328,.117,.038,TEAL,"Card",52)
    base.ring((0,.36,0),2.122,.021,.032,GOLD,"Gold",52)
    base.disc((0,.37,0),1.444,.079,"63bcb1","Frost",32)
    base.disc((0,.358,0),1.193,.028,"83b6ca","Card",32)
    for n in range(16):
        a=n*tau/16
        base.beam((0,.389,0),(.878*cos(a),.389,.878*sin(a)),.024,CUT,normal=Y)
    for side in (-1,1):
        for v in (-1,1):
            start=Vector((side*1.524,.374,v*1.524))
            base.beam(start,(0,TOP-.014,0),.064,SHUTTER)
            base.beam(start-Y*.011,(0,1.514,0),.047,TEAL)
            base.beam(start-Vector((.48*side,0,.48*v)),(0,TOP-.084,0),.034,CUT)
            base.disc(start+Y*.044,.133,.066,GOLD,"Gold",12)
    base.rod((0,.361,0),(0,TOP,0),.064,TEAL,n=8,top=.039)
    spring_supports(base)
    for i,yaw in enumerate(PADS):
        root=book.part(f"Axis{i}",(0,.34,0),(0,yaw,0))
        # Local +Z must always point inwards. Order east, south, west, north.
        pivot=book.part(f"Pane{i}",(0,0,-1.55),(PEAK,0,0),root)
        prism_face(pivot,i)
        pad=book.part(f"Pad{i}",(0,.022,-2.606),parent=root)
        pad.disc((0,.017,0),.472,.061,GLINT[i],"Card",32,edge=CORE)
        pad.ring((0,.04,0),.436,.029,.02,GOLD,"Gold",32)
        pad.flat([(-.1,.371),(.1,.371),(0,.556)],.044,.021,GOLD,"Gold",CORE)
        for n in range(7):
            pad.disc(((n-3)*.09,.058,-.267),.024,.012,CUT,"Card",6)
        flap=book.part(f"Vane{i}",(0,TOP-.34+.10,-.233),parent=root)
        vent(flap,i)
    crown=book.part("Skylight",(0,TOP,0))
    crown.disc((0,.031,0),.243,.126,GOLD,"Gold",8,edge=CORE)
    vent_seats(book.part("VentSeats",parent=crown))
    crown.rod((0,.021,0),(0,.179,0),.187,"ffdc8b","Lamplight",8,.144)
    flower=book.part("April",(0,.366,0),parent=crown)
    bud(flower)
    for n in range(24):
        # Match the first animated pose instead of stacking all petals at the pin.
        u=n*.481%1
        a=n*2.398+u*3.37
        r=.588+sqrt(u)*(2.391+.827*sin(3*n))
        pos=(r*cos(a),.884+.889*sin(pi*u)-3.132*u,r*sin(a))
        petals=book.part(f"Fall{n}",pos,(u*452,n*37,u*172+n*71),parent=crown)
        v=(n%5)*.031+.067
        petals.blade(ZERO,(0,v*1.36,0),X*v*.56,-Z*.035,BLOOM[(n%4)+1],"Origami")
    for s in (-1,1):
        p=book.part(f"Parterre{s}")
        for k in range(11):
            a=(k-5)*.152
            pos=(s*5.329*cos(a),.136,4.076*sin(a))
            p.disc(pos,.448,.126,"68904e","Card",14,edge=KRAFT)
            cushion(p,Vector(pos)+Y*.211,.462,.813,CANOPY[2+k%2],Vector((0,1,-.43)).normalized(),k)
            if k%3==0:
                blossom(p,Vector(pos)+Y*.39,.198,BLOOM[1+k%4],6)
        bench(book.part(f"Rest{s}",(s*3.581,.049,-4.281),(0,s*-34,0)))
        book.block((s*3.581,0,-4.281),2.074,.591,1.099,s*-34,"Bench")
    bicycle(book.part("SpringCycle",(-5.744,.019,-2.636),(0,-55,0)),RED)
    book.block((-5.744,0,-2.636),1.74,.375,1.049,-55,"Rail")


def make() -> None:
    book=Book("Assembly")
    crescent(book)
    concourse(book)
    pyramid(book)
    book.save()

