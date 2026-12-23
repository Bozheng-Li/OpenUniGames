"""The eastern gardens and the centennial arch on the axis of the Innovation Building.

Garden photographs guide proportion, lighting, details and planted edges. Every pierced
opening, petal and brick in the edition is original editable geometry. No photographic
plates or seals are imported.
"""
from __future__ import annotations

from math import ceil,cos,sin,radians,atan2,degrees,tau,pi,sqrt
from random import Random
from craft import Book,Part,P,Vector,X,Y,Z,tint,turn,arc,bezier
from craft import CREAM,NAVY,TEAL,INK,CORE,CUT,SHADOW,RED,LEAF,PALE,SUN,GOLD,MINT,KRAFT
from joinery import wall,column,stairs,SAND,PUTTY,SHUTTER,SILL,BLUE_GREY
from fixtures import handrail,bench
from lettering import capitals,mail_plane
from lamps import lantern
from lake import willow,lotus,rock,reeds,WATER
from garden import bough,blossom,cushion,tuft,flower_bed,tree,CANOPY,LEMON,CYPRESS,BLOOM
from xiasha import MEASURE as M
from shorelines import moon_bay, lotus_garden

CINNABAR="ad4130"
ROSE="e7837e"
COBALT="305479"
ROOF="3c6272"
IVORY="fcf5df"
STONE="d9c8ab"
RUST="a65d40"
REED="9abb6c"
WET="7ed0c9"
JADE="529483"
HONEY="d79444"
TAN="e0b277"
MYRTLE="426348"
GRAPE=("7666af","9683bd","b49ada","dac5ed","f0d9fb")


def engraved(book: Book,at: P,w: float,height: float=.411) -> None:
    x,y,z=at
    p=book.part("Waypost",at)
    p.rod((0,-y,0),(0,.369,0),.072,SHUTTER,n=7)
    p.disc((0,-y+.105,0),.182,.192,TEAL,"Card",8)
    p.cut([(-w*.5,-.5*height),(.5*w,-.5*height),(.5*w+.099,-height*.061),
           (.5*w,.5*height),(-w*.5,.5*height),(-.5*w-.089,0)],-.088,.164,ROOF,"Card",GOLD)
    book.part("Sign",(x,y,z-.113))
    book.block((x,0,z),.227,.292,y+.338,role="Trunk")


def lanterns(book: Book,coords: list[P]) -> None:
    initial=None
    scale=M["lamp"]/3.303
    for j,q in enumerate(coords):
        name=f"Light{j}"
        if initial is None:
            initial=book.part(name,q,scale=(1,scale,1))
            lantern(initial)
        else:book.link(initial,name,q,scale=(1,scale,1))
        book.block(q,.302,.301,M["lamp"],role="Trunk")


def pond(book: Book,p: Part,edge: list[Vector],centre: Vector) -> None:
    rim=book.part("RippleSheet")
    trace=edge+[edge[0]]
    p.panel(edge,(0,-.181,0),"449b9c","Card",CORE)
    water=[v+Y*(WATER-v.y) for v in edge]
    rim.face(reversed(water),WET,"Ripple")
    def inset(k: float,y: float) -> list[Vector]:
        return [v+Y*(y-v.y)+Vector((v.x-centre.x,0,v.z-centre.z)).normalized()*k for v in trace]
    for a,b,y,thickness,dye in [(-.384,-.213,.12,.027,"5fbbb4"),(-.196,-.067,.132,.017,"a7e2cd"),
                (-.071,.08,.164,.096,JADE),(.054,.29,.218,.214,STONE),(.29,.442,.154,.168,REED)]:
        p.band(inset(a,y),inset(b,y),(0,-thickness,0),dye,"Card",SILL)
    for j in range(0,len(edge),2):
        a,b=inset(.06,.221)[j],inset(.28,.222)[j]
        p.beam(a,b,.022,IVORY,depth=.028,normal=Y)


def moon() -> None:
    book=Book("MoonBay")
    p=book.part("CurvedTerrace")
    # The path opens out above the western margin. Straight retaining walls bound the eastern reach.
    edge=[Vector((x,.091,z)) for x,z in moon_bay()]
    pond(book,p,edge,Vector((0,0,.2)))
    # Volumes follow the surface at the two feet of the bridge. The bridge is the dry strip.
    for side in (-1,1):
        for i in range(11):
            x=(1.19+i*.446)*side
            coords=[v.z for v in edge if abs(v.x-x)<.637]
            lo,hi=min(coords),max(coords)
            if side<0:
                lo=max(lo,-2.82+sqrt(max(0,2.458**2-(x+4.213)**2))*.657)
            book.block((x,.0,(lo+hi)*.5),.448,hi-lo-.025,2.193,role="Water")
    for y,r,t,c in [(.137,2.51,.189,SHADOW),(.218,2.427,.101,CORE),(.246,2.368,.038,IVORY)]:
        p.disc((-4.213,y,-2.82),r,t,c,"Card",58,r*.699,STONE)
    for i in range(11):
        x=(i-5)*.397
        d=2*sqrt(2.357**2-x*x)*.693
        book.block((-4.213+x,.025,-2.82),.425,d,.214,role="Deck")
    for i in range(17):
        a=i*pi/16
        p.beam((-4.213+.311*cos(a),.254,-2.82+.227*sin(a)),(-4.213+2.299*cos(a),.254,-2.82+1.599*sin(a)),
               .018,SAND,"Kraft",.017,Y)
    for n,r in enumerate([.715,1.585,2.263]):
        p.ring((-4.213,.261,-2.82),r,.02,.019,TAN,n=34,ratio=.698)
    for k,(x,z,yaw,height) in enumerate([(-4.931,-3.068,185,.256),(4.369,-2.942,169,.056),(-3.077,3.631,5,.041)]):
        seat=book.part(f"Waterside{k}",(x,height,z),(0,yaw,0))
        bench(seat,SHADOW,TEAL)
        book.block((x,height,z),2.083,.628,1.157,yaw,"Seat")
    s=book.part("Reeds")
    for i in range(4,70,2):
        q=edge[i]
        if abs(q.x)<1.25 or q.z<1.3 and q.x<0:continue
        reeds(s,q,i)
        if i%3==1:
            lotus(s,q*.823,.285+.07*sin(i),i,i%4==0)
        if i%4==2:
            rock(s,q*1.028,.355,.312,STONE,i)
    initial=None
    for i,(x,z,angle) in enumerate([(-5.436,3.133,-66),(-2.023,3.467,15),(1.924,3.663,75),(5.074,3.633,-15),(6.535,-.471,128)]):
        at=(x,.009,z)
        size=1.12+.09*cos(i*4)
        if i<2:
            initial=book.part(f"Willow{i}",at,(0,angle,0),scale=(size,size*1.16,size))
            willow(initial,i+534)
        else:book.link(initial,f"Willow{i}",at,(0,angle,0),scale=(size,size*1.16,size))
        book.block(at,.464,.466,4.2,role="Trunk")
    lanterns(book,[(-5.987,.028,2.138),(3.061,.04,3.405),(6.309,.024,-2.271)])
    # A scored strip rolls over two cheek pieces. The ramp samples use the same heights as each joint.
    q=book.part("LowBridge")
    def height(z: float) -> float:
        return .161+.449*(1-(z/3.314)**2)
    for i in range(26):
        a=(i-13)*.251
        b=a+.25
        ha,hb=height(a),height(b)
        q.panel([(-1.017,ha,a),(1.017,ha,a),(1.017,hb,b),(-1.017,hb,b)],(0,-.099,0),
                ("c47847","de9354","d98b55")[i%3],"Kraft",SHADOW)
        book.block((0,ha,(a+b)*.5),2.021,.254,.024,role="Ramp",rise=hb-ha)
        for x in (-.963,.963):
            q.disc((x,ha+.012,a+.071),.026,.01,NAVY,n=6)
    for side in (-1,1):
        zline=[(j-4)*.807 for j in range(9)]
        rail=[Vector((.973*side,height(z),z)) for z in zline]
        for a,b in zip(rail,rail[1:]):
            handrail(q,a,b,.851,.882,SHUTTER)
        for j,a in enumerate(rail):
            q.slab(a+Y*.412,(.107,1.026,.131),IVORY,"Card",SILL)
            q.disc(a+Y*.978,.101,.095,GOLD,"Gold",7)
            book.block(a-Z*.008,.101,.787,.959,role="Rail")
    t=book.part("Exhibit",(1.059,1.891,.323),(0,-43,0))
    t.oval((0,0,0),.531,.531,.071,ROOF,"Kraft",32,edge=SILL)
    t.oval((0,0,-.029),.469,.469,.097,NAVY,"Card",32)
    for j in range(8):
        a=j*tau/8
        x,y=.327*cos(a),.327*sin(a)
        t.oval((x,y,-.057),.102,.102,.031,CUT,"Lamplight",12)
        if j!=0:t.oval((x+.087*cos(a),y+.087*sin(a),-.067),.088,.088,.021,NAVY,"Card",14)
    t.oval((0,0,-.087),.093,.093,.072,GOLD,"Gold",12)
    q.rod((1.028,1.489,.339),(1.028,1.913,.339),.052,TEAL,n=7)
    engraved(book,(-1.953,1.282,-3.478),1.477)
    book.save()


def glider(p: Part,main: str,fold: str) -> None:
    """A dart folded from corner to corner. Local +Z is the heading."""
    for s in (-1,1):
        p.panel([(0,0,.784),(s*.131,.056,-.419),(0,-.19,-.509)],(.019*s,0,0),
                fold,"Origami",CORE,RUST)
        p.panel([(0,0,.784),(s*.675,.198,-.733),(s*.13,.052,-.423)],(0,-.026,0),
                main,"Origami",SILL,tint(main,.11,fold))
        p.stroke([(0,.023,.742),(.134*s,.075,-.421),(.661*s,.213,-.723)],.019,GOLD,"Gold")
        p.panel([(s*.433,.136,-.225),(s*.138,.074,-.269),(s*.206,.071,-.341),(s*.479,.152,-.327)],
                (0,-.009,0),fold,"Stationery",SAND)
        p.panel([(s*.587,.183,-.541),(s*.697,.387,-.667),(s*.668,.2,-.719)],(.019*s,0,0),
                TEAL,"Origami",CORE)
    p.beam((0,-.179,-.507),(0,-.021,.774),.036,fold)


def youth() -> None:
    """Keep the radial plan of the former square. The historical brick arch now stands east."""
    book=Book("YouthSquare")
    p=book.part("TreeRings")
    for r,y,thick,c in [(6.43,.082,.127,TAN),(5.74,.133,.071,CORE),(4.891,.158,.047,IVORY),
                        (3.874,.177,.05,"e29768"),(3.697,.191,.049,"ebc391")]:
        p.disc((0,y,0),r,thick,c,"Card",62,edge=RUST)
    for k in range(24):
        a=k*15-7.34
        for r,w,h,c in [(6.31,.56,.099,TAN if k%4 else HONEY),(5.72,.777,.149,"f7cb9b" if k%3 else STONE),
                       (4.86,.947,.171,"f3e5c6" if k%2 else "efc2a5")]:
            p.ring((0,h,0),r,w,.071,c,"Kraft",3,a,a+14.671,edge=CORE)
        p.ring((0,.198,0),3.6,1.623,.022,"fce5bb" if k%3 else IVORY,"Stationery",3,a,a+14.67,edge=TAN)
    for i in range(18):
        z=(i-8.5)*.702
        x=sqrt(6.421**2-z*z)
        book.block((0,.015,z),2*x,.707,.097,role="Deck")
        for r,y in ((5.719,.131),(4.823,.176),(3.681,.19)):
            if abs(z)<r:book.block((0,0,z),2*sqrt(r*r-z*z),.711,y,role="Deck")
    for j in range(8):
        a=45*j
        x,z=5.312*cos(radians(a)),5.312*sin(radians(a))
        if j%2==0:continue
        p.ring((0,.472,0),5.957,1.384,.355,TEAL,"Corrugated",11,a-16,a+16,edge=RUST)
        p.ring((0,.493,0),5.856,1.114,.059,REED,"Card",12,a-15.41,a+15.462)
        p.ring((0,.563,0),4.746,.239,.137,IVORY,"Kraft",11,a-16.14,a+16.14,edge=CORE)
        for i in range(5):
            v=radians(a-12+i*6)
            t=Vector((cos(v),0,sin(v)))
            tuft(p,t*5.212+Y*.486,.417+.163*sin(i+j),CANOPY,271*j+i)
            blossom(p,t*5.186+Y*.871,.289,(SUN,RED,CUT,BLOOM[2])[(i+j)%4],6,2,Y,i)
        book.block((x,.081,z),2.979,1.32,.449,90-a,"Planter")
        q=book.part(f"Shade{j}",(x,.362,z),(0,a,0),scale=(.76,.847,.76))
        tree(q,j+460,CANOPY,False)
        book.block((x,.423,z),.389,.405,4.946,role="Trunk")
    # A folded aerodynamic diagram climbs out of the cut ring at the centre.
    p=book.part("FlightStand")
    for r,y,h,dye in [(1.284,.222,.044,TAN),(1.127,.302,.099,RUST),(.936,.341,.062,GOLD),(.69,.579,.27,IVORY)]:
        p.disc((0,y,0),r,h,dye,"Card",36,edge=CORE)
    book.block((0,.203,0),1.412,1.459,1.85,role="Pavilion")
    for j in range(3):
        angle=j*tau/3
        d=Vector((cos(angle),0,sin(angle)))
        color=(TEAL,RED,COBALT)[j]
        q=Y*.53+d*.404
        v=q.lerp(Y*1.981,.57)+d.cross(Y)*.458
        p.blade(q,Y*1.972-d*.223,d.cross(Y)*.357,d*.233,color,"Kraft",True)
        p.stroke([q,v,Y*1.928],.041,GOLD,"Gold")
    p.disc((0,1.986,0),.29,.161,TEAL,"Card",15,edge=GOLD)
    glider(book.part("Exhibit",(0,2.177,0),(-16,31,-9)),IVORY,RED)
    for j in range(2):
        y=.891+j*.426
        m=book.part(f"Soaring{j}",((j*2-1)*.591,y,.221),(-39+j*8,123-199*j,36-72*j),
                    scale=(.617,.617,.617))
        glider(m,(RED,TEAL)[j],IVORY)
    for n,s in enumerate((-1,1)):
        bench(book.part(f"StoneBench{n}",(s*5.329,.155,0),(0,s*90,0)),RUST)
        book.block((s*5.329,.14,0),.619,2.033,1.244,role="Bench")
    lanterns(book,[(-1.477,.122,5.267),(1.743,.103,-5.512)])
    engraved(book,(-2.463,1.38,-4.69),2.075)
    book.save()


BRICKS=("a8563f","ac5434","b86141","bf7051","b45633","b66344","b45635","a55c45")


def coursing(p: Part,l: float,r: float,y0: float,y1: float,z: float,seed: int) -> None:
    """Individual red leaves at the edges and a staggered stretcher bond across the facade."""
    rng=Random(seed)
    rows=ceil((y1-y0)/.167)
    dh=(y1-y0)/rows
    unit=.411
    for j in range(rows):
        x=l
        j0=0
        while x<r-.008:
            xx=min(r,x+(unit*.5 if not j0 and j%2 else unit))
            if r-xx<.105:xx=r
            dye=BRICKS[rng.randrange(len(BRICKS))]
            y=y0+dh*j
            offset=rng.random()*.013
            if j%9==0 or j0==0 or xx>=r-.012:
                wall(p,(x+xx)*.5,y+dh*.5,z-offset,xx-x-.018,dh-.014,.038,dye,"Kraft",RUST)
            else:
                p.face([(x+.009,y+.006,z-offset),(x+.009,y+dh-.006,z-offset),
                        (xx-.009,y+dh-.006,z-offset),(xx-.009,y+.006,z-offset)],dye,"Kraft")
            x=xx
            j0+=1


def lintel(p: Part,spring: float,r: float,z: float,deep: float) -> None:
    for j in range(33):
        a,b=pi*j/33,pi*(j+1)/33
        def xy(angle: float,k: float) -> tuple:
            return cos(angle)*k,spring+sin(angle)*k
        r2=r+(.66 if j==16 else .393)
        p.cut([xy(a+.002,r),xy(b-.002,r),xy(b-.001,r2),xy(a+.001,r2)],z,deep,
              BRICKS[(j+4)%8] if j!=16 else HONEY,"Kraft",RUST)
    for d,t,color in ((.013,.037,RUST),(.37,.049,"824434"),(.4,.032,TAN)):
        p.stroke([((r+d)*cos(j*pi/39),spring+(r+d)*sin(j*pi/39),z-.018) for j in range(40)],t,color)


def centenary() -> None:
    book=Book("EastGate")
    axis=book.part("FacingEast",(0,0,0),(0,-90,0))
    base=book.part("Memorial")
    spring=3.363
    w=1.408
    # The barrel has a real opening and separate intrados, voussoirs and recessed reveal.
    for s in (-1,1):
        wall(base,s*(5.82+w)*.5,(spring+.091)*.5,-.663,5.82-w,spring-.091,1.326,RUST,"Corrugated",SAND)
        book.block((s*3.69,.011,0),4.562,1.975,8.828)
    inner=[(cos(a*pi/36)*w,spring+w*sin(a*pi/36)) for a in range(37)]
    base.cut([(-5.82,spring),(-5.82,8.778),(5.82,8.778),(5.82,spring)]+inner,
             -.666,1.332,RUST,"Corrugated",SAND)
    for j in range(36):
        a,b=inner[j],inner[j+1]
        base.panel([(a[0],a[1],-.82),(a[0],a[1],.82),(b[0],b[1],.82),(b[0],b[1],-.82)],
                   ((a[0]+b[0])*.031,.04,0),BRICKS[(j*3+1)%8],"Kraft",CORE)
    for face in range(2):
        gateway=book.part("GardenFront" if face else "AvenueFront",(0,0,0),(0,180*face,0))
        facework=book.part("Sunset" if face else "Dawn",parent=gateway)
        lintel(gateway,spring,w,-.812,.323)
        for s in (-1,1):
            for x,h,span,z in [(s*1.605,spring,.396,-.791),(s*1.927,5.69,.269,-.808),
                 (s*2.602,5.697,1.075,-1.041),(s*3.841,5.674,1.455,-.881),(s*5.238,5.749,1.341,-.993)]:
                wall(gateway,x,.5*h,z,span,h,abs(z)-.576,BRICKS[0],"Corrugated",TAN)
                coursing(facework,x-span*.5,x+span*.5,.142,h-.031,z-.031,round(x*242)+111)
            # A belt of small corbels carries three stepped, pale paper mouldings.
            for i in range(11):
                x=s*(2.152+i*.343)
                gateway.cut([(x-.091,5.21),(x+.087,5.21),(x+.142,5.636),(x-.14,5.636)],
                            -1.173,.419,CUT,"Card",SILL)
                gateway.slab((x,5.434,-1.14),(.303,.322,.143),IVORY,"Card",STONE)
            for j,(tall,wide,deep) in enumerate(((.086,4.022,.284),(.121,4.176,.34),(.101,4.231,.44),(.083,4.3,.49))):
                gateway.slab((s*3.991,5.597+j*.103,-1.029),(wide,tall,deep),CREAM if j%2 else IVORY,"Card",STONE)
            for k in range(2):
                gateway.slab((s*2.613,6.017+.116*k,-1.115),(1.419+.147*k,.126,.589+.067*k),IVORY,"Card",STONE)
            gateway.slab((s*3.907,.207,-.921),(4.131,.225,.446),RUST,"Card",SHADOW)
            for c in range(4):
                wall(gateway,s*(1.404+.057*c),1.734,-.743-.027*c,.057,3.32,.111,BRICKS[2*c],"Kraft",CORE)
        # Continuous stepped cornice and keystone above the post. There is no school crest.
        for side in (-1,1):
            path=bezier((side*2.991,5.94,-.91),(side*2.283,6.373,-.91),
                        (side*.972,6.903,-.91),(0,6.903,-.91),19)
            across=[q+Y*.622 for q in path]
            gateway.band(path,across,(0,0,.194),IVORY,"Card",STONE)
            for j in range(5):gateway.stroke([q+Y*(.012+j*.139)-Z*(.026+j*.087) for q in path],
                                            .091 if j%2 else .132,IVORY if j%2 else CREAM,depth=.143)
        gateway.cut([(-.322,6.798),(.322,6.798),(.435,7.681),(-.435,7.681)],-1.497,.771,CREAM,"Card",STONE)
        gateway.cut([(-.212,6.921),(.212,6.921),(.29,7.547),(-.289,7.547)],-1.545,.084,STONE,"Card",SILL)
        gateway.cut([(-.167,7.006),(.151,7.006),(.21,7.502),(-.205,7.502)],-1.572,.108,IVORY,"Card",SAND)
        for lo,hi,l,r in [(5.165,5.751,-1.925,1.925),(5.747,8.741,-5.791,5.791),
                          (3.397,5.161,-1.994,-1.832),(3.397,5.161,1.832,1.994)]:
            coursing(facework,l,r,lo,hi,-.696,round((lo+l)*113))
        for j in range(3):
            gateway.slab((0,8.746+.129*j,-.665),(11.818+.177*j,.132,.328+j*.149),
                         IVORY if j%2 else CREAM,"Card",SAND)
            for edge in (-1,1):
                gateway.slab((edge*3.914,8.748+.132*j,-.902),(.982+.081*j,.131,.627),IVORY,"Card",SAND)
        capitals(gateway,"POST",(0,6.072,-.803),.474,INK)
        book.part("DedicationEast" if not face else "DedicationWest",(0,8.092,-.808),parent=gateway)
    base.slab((0,9.078,0),(12.271,.158,1.876),STONE,"Corrugated",SAND)
    base.slab((0,9.164,0),(12.066,.062,1.638),IVORY,"Card",SILL)
    for s in (-1,1):
        side=book.part(f"RevealSide{s}",(s*5.814,0,0),(0,-s*90,0))
        coursing(side,-.66,.66,.179,8.671,-.042,s*1995)
        for y in (5.721,8.936):
            side.slab((0,y,-.068),(1.958,.212,.383),IVORY,"Card",SILL)
        for j in range(3):
            base.slab((s*(7.221+j*.744),.435,0),(.271,.863,.361),ROOF,"Card",SAND)
            base.slab((s*(7.221+j*.744),.822,0),(.283,.062,.382),GOLD,"Gold")
            book.block((s*(7.221+j*.744),.032,0),.299,.396,.835,role="Trunk")
    # An open book in the inner reveal faces the person leaving campus.
    p=book.part("YearPost",(1.354,.115,1.356),(0,154,0))
    p.slab((0,.573,.136),(.415,1.117,.226),RUST,"Kraft",SILL)
    p.slab((0,1.091,.033),(.628,.093,.379),IVORY,"Card",TAN)
    p.slab((0,1.414,.108),(.631,.607,.146),ROOF,"Card",CORE)
    capitals(p,"2025",(0,1.416,-.025),.139,CUT)
    book.block((1.354,.035,1.356),.423,.473,1.793,154)
    q=book.part("Exhibit",(1.354,1.828,1.356),(0,154,0))
    q.slab((0,-.31,-.114),(.654,.609,.068),IVORY,"Stationery",SAND)
    q.slab((0,-.088,-.156),(.661,.165,.031),RED)
    capitals(q,"POST",(0,-.362,-.179),.137,NAVY)
    for s in (-1,1):
        q.rod((s*.207,-.047,-.162),(s*.207,.031,.112),.023,GOLD,"Gold",6)
    paving=book.part("Threshold")
    paving.slab((0,.043,0),(14.398,.122,4.418),TAN,"Card",SAND)
    for i in range(31):
        for j in range(9):
            x,z=(i-15)*.46,(j-4)*.478
            paving.slab((x,.104,z),(.454,.017,.466),STONE if i%6!=0 and j%5 else IVORY,"Card",CORE)
    book.block((0,.005,0),14.417,4.421,.103,role="Deck")
    lanterns(book,[(-6.142,.105,1.701),(6.428,.105,1.634)])
    for child in book.parts[1:]:
        if child.parent is None:child.parent=axis
    book.save()


def lattice(p: Part,x: float) -> None:
    p.local((x,.94,0))
    w,h=.502,1.837
    for j in (-1,1):
        p.slab((w*j,h*.5,.104),(.091,h,.352),RUST,"Kraft",PALE)
        p.slab((0,(.5+j*.5)*h,.104),(w*2+.119,.098,.337),RUST,"Kraft",CORE)
        p.slab((.31*j,h*.5,.104),(.037,h*.754,.121),RUST)
        p.stroke([(.251*j,0,.081),(.251*j,.257,.081),(-.316*j,.257,.081),
                  (-.316*j,.603,.081),(-.503*j,.603,.081)],.049,RUST)
        p.stroke([(.251*j,h,.081),(.251*j,h-.28,.081),(-.311*j,h-.28,.081),
                  (-.311*j,h-.683,.081),(-.501*j,h-.683,.081)],.047,RUST)
        p.slab((.181*j,.918,.061),(.073,1.032,.14),RUST,"Kraft",SILL)
        p.slab((0,.914+j*.531,.061),(.431,.062,.135),RUST,"Kraft",SILL)
    p.local()


def wisteria(p: Part,seed: int) -> None:
    rng=Random(seed)
    # Tendrils bend over the pierced leaf and fall from the canopy in drooping racemes.
    for side in (-1,1):
        path=bezier((side*3.765,.035,.149),(side*4.153,3.847,.346),(side*2.885,4.561,.127),
                    (side*.192,4.214,-.246),14)
        bough(p,path,.142,.037,7)
        vine=[q+Vector((.171*sin(j*2.261),.188*cos(j*1.49),.228*cos(j*2.261))) for j,q in enumerate(path)]
        bough(p,vine,.063,.017,6)
        for i in range(9,20):
            t=i*.05
            q=path[min(14,round(14*t))]
            d=Vector((side*rng.uniform(-.927,.817),rng.uniform(.19,.742),rng.uniform(-1.229,-.164)))
            r=q+d
            p.rod(q,r,.039,SHADOW,n=5,top=.017)
            for k in range(7):
                v=q.lerp(r,.181+.121*k)
                towards=Vector((cos(k*1.67),.147,sin(k*1.67)))
                p.blade(v,v+towards*.475,Y*.12+towards.cross(Y)*.155,Y*.129,CANOPY[(k+i)%5],"Leaf",True)
            for n in range(2):
                raceme=r-X*.253*n
                end=raceme+Vector((rng.uniform(-.076,.104),rng.uniform(-1.323,-.44),-.217))
                if abs(raceme.x)<1 and end.y<3.983:end.y=3.983
                p.beam(raceme,end,.021,MYRTLE)
                for j in range(11):
                    a=tau*j/3.764
                    radius=.144-.008*j
                    q1=raceme.lerp(end,j*.086)
                    spoke=Vector((cos(a),0,sin(a)))
                    for s in (-1,1):
                        q2=q1+spoke*radius-Y*.133+spoke.cross(Y)*s*.036
                        p.blade(q1,q2,spoke.cross(Y)*radius*.499,spoke*.064,
                                GRAPE[min(4,(j+rng.randrange(3))//3)],"Leaf")


def moon_gate(book: Book) -> None:
    depth=-4.761
    p=book.part("RoundWindow",(0,0,depth))
    w=1.486
    center=1.697
    for s in (-1,1):
        for x,y,width,height in [(1.857,2.049,.486,4.04),(2.731,.442,1.263,.887),
                                  (2.731,3.391,1.262,1.298),(3.51,2.039,.328,4.048)]:
            wall(p,x*s,y,0,width,height,.371,IVORY,"Card",STONE)
        lattice(p,2.723*s)
        book.block((2.341*s,0,depth+.131),2.527,.42,4.184)
        # Side spandrels sweep to a true cut opening. The diameter remains clear at head height.
        curve=[Vector((s*w*cos(a),center+w*sin(a),0)) for a in
               (radians(-44+134*j/28) for j in range(29))]
        edge=[Vector((1.622*s,v.y,0)) for v in curve]
        p.band(curve,edge,(0,0,.372),IVORY,"Card",STONE)
        wall(p,s*1.334,.346,0,.587,.681,.373,IVORY,"Card",STONE)
        for i,(r,span,tinting) in enumerate(((1.476,.143,"bb7b72"),(1.587,.042,RUST),(1.454,.044,CUT))):
            z=-.038-.028*i
            inner=[Vector((q.x*r/w,center+(q.y-center)*r/w,z)) for q in curve]
            outer=[Vector((q.x*(r+span)/w,center+(q.y-center)*(r+span)/w,z)) for q in curve]
            p.band(inner,outer,(0,0,.126),tinting,"Kraft",CORE)
            p.beam(inner[0],(inner[0].x,.059,z),span,tinting,depth=.096)
            if i==0:
                for k in range(2,len(inner)-1,2):
                    v=inner[k].lerp(outer[k],.341)-Z*.063
                    a=inner[k-1].lerp(outer[k-1],.341)-Z*.063
                    p.stroke([a,v,outer[k]-Z*.039,outer[k+1]-Z*.039],.019,"924f49")
    wall(p,0,3.612,0,3.244,.874,.371,IVORY,"Card",STONE)
    for j in range(2):
        p.slab((0,4.056+j*.088,.163),(7.532+.146*j,.117,.631+.176*j),ROOF if j else STONE,"Card",CORE)
    p.slab((0,3.666,-.092),(1.834,.622,.116),RUST,"Kraft",GOLD)
    p.slab((0,3.672,-.161),(1.743,.538,.034),HONEY,"Kraft",IVORY)
    book.part("Sign",(0,3.686,depth-.186))
    p.slab((0,.068,.262),(2.126,.122,1.036),TAN,"Card",CORE)
    book.block((0,.002,depth+.262),2.112,1.069,.132,role="Deck")
    wisteria(book.part("Racemes",(0,0,depth)),1952)


def pavilion(book: Book,at: P,name: str,tiles: str,double: bool) -> None:
    q=Vector(at)
    p=book.part(name,q)
    n=6 if double else 4
    delta=pi/n
    # Two lifted eaves. Each sheet curves towards its ridge and flicks upwards at the corner.
    def radial(i: float,r: float) -> Vector:
        a=(i-.5)*tau/n-pi*.5
        return Vector((r*cos(a),0,r*sin(a)))
    floor_radius=2.117
    deck=.334
    for y,r,thickness,c in [(deck,2.117,.316,STONE),(.355,2.046,.063,IVORY)]:
        plate=[radial(j,r)+Y*y for j in range(n)]
        p.panel(plate,(0,-thickness,0),c,"Card",TAN)
    reach=2.046*cos(delta)
    for i in range(13):
        z=(i-6)*2*reach/13
        width=2*min(1.941,2.044-abs(z)*.577) if n==6 else 2.879
        book.block(q+Z*z,width,2*reach/13+.007,.352,role="Deck")
    for j in range(n):
        a=radial(j,1.881)
        b=radial(j+1,1.881)
        p.rod(a+Y*deck,a+Y*2.997,.098,CINNABAR,"Kraft",9,.086)
        p.rod(a+Y*.296,a+Y*.626,.176,STONE,n=7,top=.132)
        p.rod(a+Y*.611,a+Y*.668,.153,GOLD,"Gold",7)
        p.rod(a+Y*2.718,a+Y*2.978,.142,RUST,n=8,top=.182)
        p.beam(a+Y*2.877,b+Y*2.877,.169,RUST)
        for u,v in ((a,b),(b,a)):
            p.stroke([u+Y*2.461,u.lerp(v,.195)+Y*2.624,u.lerp(v,.237)+Y*2.88],.086,SAND)
            p.beam(u+Y*2.759,u.lerp(v,.291)+Y*2.773,.042,GOLD,"Gold")
        book.block(q+a,.213,.213,2.934,role="Trunk")
        if j in (0,n//2):continue
        p.beam(a+Y*.739,b+Y*.739,.199,TAN,"Kraft",.103,Y)
        handrail(p,a+Y*.329,b+Y*.329,.313,.817,CINNABAR)
        yaw=-degrees(atan2(b.z-a.z,b.x-a.x))
        book.block(q+(a+b)*.5,(a-b).length,.139,1.109,yaw,role="Rail")
    for j in (0,n//2):
        reach=1.985*cos(delta)
        outward=-1 if j==0 else 1
        stairs(book,book.part(name+"Flight"+str(j)),q+Z*(outward*(reach+.586)),1.396,2,.717,.337,0 if not j else 180,CUT,False)
    def roof(level: int,r: float,start: float,h: float,point: float) -> None:
        hull=book.part(f"{name}Tile{level}",q)
        for j in range(n):
            def curl(k: float,t: float) -> Vector:
                spread=point+(r-point)*t
                lip=t**4*(.191+(2*k-1)**4*.396)
                bend=(1-t)**2*h+lip
                return radial(j,spread).lerp(radial(j+1,spread),k)+Y*(start+bend)
            for i in range(9):
                u,v=i/9,(i+1)/9
                left=[curl(u,k/6) for k in range(7)]
                right=[curl(v,k/6) for k in range(7)]
                hue=tiles if i%2 else tint(tiles,.121)
                hull.band(left,right,(0,-.094,0),hue,"Kraft",TAN,RUST)
                hull.stroke([pt+Y*.019 for pt in left],.043,IVORY if j%3==0 else TAN)
                hull.beam(left[-1]-Y*.099,right[-1]-Y*.099,.083,CINNABAR,"Kraft")
                tip=left[-1]+Y*.014
                extra=tip+radial(j+.5,.082)
                hull.rod(tip,extra,.04,TAN,"Kraft",7,top=.054)
            start_ridge=curl(0,.0)+Y*.099
            tip=curl(0,1)
            hull.stroke([curl(0,k/7)+Y*.077 for k in range(8)]+
                    [tip+radial(j,.13)+Y*.351,tip+radial(j,.154)+Y*.596],.084,HONEY,"Gold")
            hull.stroke([start_ridge-Y*.188,curl(0,.668)-Y*.219,tip-Y*.173],.157,CINNABAR)
            if level==0:
                hook=tip-Y*.083
                hull.beam(hook,hook-Y*.258,.018,SHADOW)
                for k in range(8):
                    a=k*pi*.25
                    x=Vector((cos(a),0,sin(a)))
                    hull.beam(hook-Y*.235+x*.053,hook-Y*.398+x*.132,.047,GOLD,"Gold")
                hull.rod(hook-Y*.341,hook-Y*.579,.03,RED,"Kraft",7)
    roof(0,2.574,2.897,1.627,.773 if double else .084)
    if double:
        p.rod((0,4.32,0),(0,4.722,0),.899,CINNABAR,n=6,top=.993)
        p.disc((0,4.651,0),.992,.061,GOLD,"Gold",6)
        roof(1,1.645,4.673,1.021,.068)
    peak=5.652 if double else 4.492
    for i,(r,y) in enumerate([(.211,.09),(.071,.149),(.119,.253),(.036,.387)]):
        p.rod((0,peak+y-.095,0),(0,peak+y+.067,0),r,GOLD if i%2 else ROOF,n=8,top=r*.891)
    p.slab((0,2.796,-1.881*cos(delta)-.081),(1.002,.363,.137),ROOF,"Card",GOLD)
    book.part(name+"Sign",q+Vector((0,2.794,-1.881*cos(delta)-.181)))



def strings(book: Book) -> None:
    at=Vector((1.967,.148,-1.454))
    p=book.part("Guqin",at,(0,6,0))
    p.flat([(-.251,-1.058),(.228,-1.167),(.384,-.834),(.326,.74),(.235,1.167),
            (-.284,1.172),(-.339,.76),(-.383,-.761)],.83,.11,RUST,"Kraft",TAN)
    for n,s in enumerate((-1,1)):
        p.slab((0,.366,.831*s),(.555,.742,.078),RUST,"Kraft",CORE)
        p.slab((0,.041,.831*s),(.69,.095,.181),RUST,"Kraft",TAN)
        p.slab((0,.882,.849*s),(.512,.108,.056),NAVY,"Card",SILL)
    p.oval((0,.777,-1.121),.092,.058,.078,GOLD,"Gold",10)
    book.block(at,.722,2.229,.825,6,"Table")
    concert=book.part("Exhibit",at+Y*.954,(0,6,0))
    for i in range(7):
        x=(i-3)*.053
        q=book.part(f"String{i}",(x,0,0),parent=concert)
        q.stroke([(0,0,-.878),(0,.012,-.047),(0,.001,.904)],.011,CUT if i%2 else GOLD)
        q.rod((0,.003,-.964),(0,.022,-.928),.018,HONEY,"Gold",8)
    for i in range(13):p.disc((.237,.842,-.723+.124*i),.022,.009,CREAM,n=7)
    rest=book.part("GuqinSeat",(2.854,.145,-1.297))
    rest.disc((0,.471,0),.283,.123,TAN,"Kraft",12,edge=SHADOW)
    for j in range(4):
        d=Vector((cos(j*pi*.5),0,sin(j*pi*.5)))
        rest.rod(d*.212,d*.144+Y*.413,.027,RUST,n=7)
    book.block((2.854,.037,-1.297),.45,.448,.513,role="Seat")


def chulan() -> None:
    book=Book("Chulan")
    moon_gate(book)
    pavilion(book,(-5.834,0,1.038),"Taozhu","c8834b",True)
    pavilion(book,(5.823,0,1.449),"SouthPool","5b8284",False)
    strings(book)
    p=book.part("GardenPath")
    rng=Random(1082)
    for j in range(7):
        z=-3.896+.502*j
        for i in range(4):
            p.slab(((i-1.5)*.547,.103,z),(.532,.106,.485),rng.choice((PUTTY,STONE,TAN,CUT)),"Card",CORE)
    book.block((0,.032,-2.396),2.18,3.616,.121,role="Deck")
    for i in range(19):
        x=(i-9)*.692
        z=-1.021-.727*cos(x*.449)
        p.local((x,0,z),(0,-13*sin(x*.441),0))
        p.flat([(-.381,-.67),(.298,-.661),(.392,.713),(-.37,.661)],.141,.113,
               rng.choice((TAN,PUTTY,STONE,IVORY)),"Card",CORE)
        p.local()
        book.block((x,.021,z),.697,1.361,.117,role="Deck")
    # A pair of stone curbs leaves stepped approaches at the pavilion doors.
    q=book.part("LotusGarden")
    origin=Vector((0,0,2.411))
    edge=[Vector((x,.088,z)) for x,z in lotus_garden()]
    pond(book,q,edge,origin)
    for j in range(15):
        x=(j-7)*.397
        coords=[v.z for v in edge if abs(v.x-x)<.511]
        book.block((x,0,(max(coords)+min(coords))*.5),.416,max(coords)-min(coords),1.827,role="Water")
    for i in range(12):
        a=i*tau/12
        at=Vector((2.71*cos(a),.133,2.398+1.636*sin(a)))
        lotus(q,at,.263+rng.random()*.194,i,i%3!=0)
        if i%2==0:reeds(q,at+.11*Z,i*4)
    # Slabs accumulated by successive graduating classes.
    at=Vector((-2.39,0,-1.967))
    p=book.part("MerchantRock",at)
    p.cut([(-.821,0),(.889,0),(.992,.341),(.798,1.187),(.272,1.49),
           (-.477,1.37),(-.792,1.103),(-.957,.61)],-.395,.743,"c1ad91","Torn",STONE)
    rock(p,(-.839,.096,-.403),.322,.41,STONE,23)
    rock(p,(.991,.062,-.281),.292,.274,TAN,39)
    book.part("MerchantName",at+Vector((0,.788,-.433)))
    book.block(at,1.758,.865,1.465,role="Planter")
    for j in range(9):
        tuft(p,(-1.06+j*.255,.153,-.419),.353+.102*cos(j),LEMON,j,8)
    for s in (-1,1):
        m=book.part("PetalsEast" if s<0 else "PetalsWest")
        line=[(7.553*s,-2.524),(5.737*s,-3.368),(4.491*s,4.263),(7.887*s,3.972)]
        for i,(x,z) in enumerate(line):
            flower_bed(m,(x,.03,z),.936,.648,(IVORY,BLOOM[1],"bc6f98"),591*i+s,14)
            book.block((x,.03,z),1.62,1.163,.646,role="Planter")
        at=(s*8.399,0,.721)
        tree(book.part("PagodaTree"+str(s),at),s*862,CYPRESS)
        book.block(at,.441,.441,4.37,role="Trunk")
    lanterns(book,[(-4.197,.101,-1.843),(4.171,.101,-2.69)])
    book.save()


def make() -> None:
    moon()
    youth()
    centenary()
    chulan()

