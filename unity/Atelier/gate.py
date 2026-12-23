"""The flying gate. The feather skins and depth ribs pivot around two brass scores."""
from __future__ import annotations

from math import cos, sin, pi, sqrt, radians
from craft import Book, Part, Vector, X, Y, Z, SHADOW, CORE, CUT, KRAFT, CREAM, PALE, GOLD, NAVY, RED, TEAL, GLASS, LEAF, MINT, ROSE, SUN, INK, tint, arc, bezier
from lettering import letter_stamp,capitals,mail_plane

SKIN="fff5db"
SEAM="b97346"
VIOL="523547"
RIB="966344"
TILE="f5c891"
ROOT=1.74
JOINT=2.52
TIP=8.36
WING=TIP-ROOT


def span(p: Part,sign: int) -> None:
    """A scalloped shoulder flowing into parallel, tapering feather scores."""
    def x(u: float) -> float:
        return u*WING
    def low(u: float) -> float:
        return .454*sqrt(max(u*19,0)) if u<.055 else .453+(u-.055)*2.738
    def peak(u: float) -> float:
        return 1.454+1.928*u+.118*u*u
    def pt(u: float,top: bool,z: float=0) -> Vector:
        return Vector((sign*x(u),peak(u) if top else low(u),z+.33*u))
    cuts=[0,.007,.018,.034]+[i/18 for i in range(1,19)]
    # Front and back skins. Open interleaved edges show the laminated paper core.
    p.band([pt(f,True,-.46) for f in cuts],[pt(f,False,-.46) for f in cuts],(0,0,1.04),RIB,"Corrugated",KRAFT,PALE)
    for k,(u,v) in enumerate(zip(cuts,cuts[1:])):
        a=u+.0008
        b=v-.0008
        bright=("fffbed","fff6df","fff3d3","ffefc9")[max(0,k-3)%4]
        for z,thick,c in [(-.514,.055,bright),(.622,-.05,tint(bright,.065,SHADOW))]:
            p.panel([pt(a,False,z),pt(a,True,z),pt(b,True,z),pt(b,False,z)],(0,0,thick),c,"Card",CORE,CUT)
        for line in [False,True]:
            p.beam(pt(u,line,-.523),pt(v,line,-.523),.023,GOLD if line else RIB,"Gold")
        if k>2:
            for y in (pt(v,True,-.53)-Y*.069,pt(v,False,-.53)+Y*.094):
                p.oval(y,.013,.013,.014,"be8450","Kraft",8)
            p.beam(pt(v,True,-.52),pt(v,False,-.52),.013,SEAM,depth=.009)
    for n in range(6):
        d=-.46+.202*n
        a=[pt(f,False,d)-Y*.013 for f in cuts]
        b=[pt(f,False,d)-Y*(.074+.029*(n%2)) for f in cuts]
        p.band(a,b,(0,0,.075),VIOL if n%2 else RIB,"Kraft","633f3a",CORE)
        p.stroke([pt(f,False,d)-Y*(.074+.029*(n%2)) for f in cuts],.017,GOLD,"Gold")
        p.stroke([pt(f,True,d)+Y*.013 for f in cuts],.027,CUT, "Card")
    # Rolled outer edge and a little double diamond pin at the root.
    for u in (.171,.49,.81):
        bottom=pt(u,False,-.047)-Y*.1
        p.rod(bottom,bottom-Y*.036,.122,SEAM,n=12)
        p.disc(bottom-Y*.041,.084,.017,"fff1bb","Lamplight",12)
    p.beam(pt(1,True,-.52),pt(1,False,-.52),.056,"b34c31","Kraft")
    p.beam(pt(1,True,-.52),pt(1,True,.624),.052,RED)
    p.beam(pt(1,False,-.52),pt(1,False,.624),.046,CORE)
    p.rod((0,0,-.599),(0,0,.658),.104,SHADOW,"Kraft",12)
    p.oval((0,0,-.611),.086,.086,.019,GOLD,"Gold",12)
    p.oval((0,0,-.622),.03,.03,.019,VIOL,"Kraft",8)


def pier(book: Book) -> None:
    p=book.part("Plinth")
    p.slab((0,.536,.04),(3.605,.233,1.33),"653636","Kraft",SHADOW)
    p.slab((0,.667,.04),(3.557,.033,1.304),"db9951","Gold",SHADOW)
    p.slab((0,1.54,.066),(3.438,1.717,1.041),PALE,"Card",PALE)
    top=[]
    for i in range(13):
        u=(i-6)/6
        top.append((u*ROOT,JOINT+1.454-(1-abs(u)**1.52)*.348))
    p.cut([(-ROOT,2.395),(ROOT,2.395)]+top[::-1],-.455,1.034,RIB,"Corrugated",CORE,CUT)
    p.slab((0,1.663,-.5),(3.46,2.014,.095),CREAM,"Card",SKIN)
    for i,((x,y),(xx,yy)) in enumerate(zip(top,top[1:])):
        for z,d in ((-.515,.059),(.63,-.06)):
            p.cut([(x+.006,2.433),(xx-.006,2.433),(xx-.006,yy),(x+.006,y)],z,d,CREAM if i%2 else SKIN,"Card",CORE)
            p.beam((x,y,z),(xx,yy,z),.027,GOLD,"Gold")
            p.beam((x,2.444,z-.007),(xx,2.444,z-.007),.014,RIB,"Kraft")
        p.panel([(x,y,-.53),(xx,yy,-.53),(xx,yy,.644),(x,y,.644)],(0,-.031,0),PALE,"Card",SEAM)
        for z in (-.546,.593):
            p.beam((x,2.39,z),(x,.67,z),.012,CORE,"Kraft")
    for sign in (-1,1):
        for i in range(6):
            p.slab((sign*1.736,1.52,-.427+i*.199),(.054,1.862,.139),SKIN,"Card",CORE)
        p.slab((sign*1.738,1.541,-.523),(.054,1.705,.061),SEAM,"Kraft")
        p.slab((sign*1.739,1.583,.62),(.061,1.788,.055),RIB,"Kraft")
        p.slab((sign*1.734,2.469,.047),(.072,.173,1.118),SHADOW,"Corrugated")
    p.slab((0,1.461,.59),(3.468,1.606,.077),PALE,"Card",CREAM)
    p.cut([(-1.601,1.114),(1.602,1.114),(1.602,2.11),(-1.601,2.11)],.639,.028,"445e65","Card",CUT)
    for i in range(10):
        x=-1.427+i*.312
        p.slab((x,1.477,.695),(.012,.632,.04),CORE)
        p.slab((x,1.854,.695),(.178,.108,.04),ROSE if i%2 else SUN)
    for j in range(4):
        p.slab((0,1.22+j*.151,.719),(2.77,.013,.007),PALE)
    p.cut([(-.56,2.804),(0,3.283),(.56,2.804),(0,2.319)],.647,.036,RED,"Origami",SHADOW)
    turned=book.part("ReversePost",at=(0,2.796,.697),rot=(0,180,0))
    mail_plane(turned,(0,0,-.021),.449)
    p.slab((0,1.36,-.573),(3.457,1.36,.056),"ffeaca","Card","fff1d7")
    for i in range(6):
        x=(i-2.5)*.535
        glyph=book.part(f"Hand{i}",(x,1.536+.019*sin(i*4),-.627),(0,0,2.2*cos(i*5)))
        letter_stamp(glyph,i,.53)
        if i>0:
            cover=book.part(f"Reveal{i}",(x,1.902,-.683))
            cover.cut([(-.267,.004),(.267,.004),(.267,-.673),(.203,-.736),(-.267,-.736)],-.014,.026,SKIN,"Stationery",CORE,CREAM)
            for j in range(3):
                cover.beam((-.253,-.047-j*.015,-.019),(.254,-.047-j*.015,-.019),.005,"cf9255","Kraft")
            cover.cut([(.192,-.735),(.267,-.664),(.187,-.658)],-.023,.01,GOLD,"Gold")
    p.slab((0,.742,-.623),(3.436,.019,.023),SEAM)
    p.slab((0,1.959,-.623),(3.436,.016,.023),SEAM)
    capitals(p,"PAPER POST",(0,.946,-.624),.111,"a76531","Gold",.905)
    book.block((0,.411,.037),3.512,1.24,3.49)
    for s,code in ((-1,"West"),(1,"East")):
        joint=book.part(f"{code}Wing",(s*ROOT,JOINT,0))
        span(joint,s)
        for j in range(6):
            fan=book.part(f"{code}Gusset{j}",(s*ROOT,JOINT,0))
            # Each scored gusset has a distinct kerf even at zero angle.
            fan.cut([(0,0),(0,1.44),(s*.168,1.44)],-.549+j*.014,.011,("ecb575","fff3d6")[j%2],"Origami",CORE)


def desk(p: Part) -> None:
    p.slab((0,.925,.485),(1.256,.06,.485),"ba7053","Kraft",CUT)
    for x in (-.48,.48):
        p.slab((x,.476,.482),(.051,.877,.302),TEAL)
    p.slab((-.25,1.11,.397),(.435,.293,.043),NAVY,"Card",CORE)
    p.slab((-.25,1.116,.422),(.364,.216,.013),MINT,"Frost")
    p.slab((-.25,.978,.615),(.311,.033,.153),PALE)
    for i in range(4):
        p.slab((.302,.991+i*.057,.432),(.341,.051,.197),(RED,TEAL,PALE,NAVY)[i],"Book",CUT)
    p.rod((.532,.94,.616),(.532,1.168,.616),.063,RED,n=9)
    p.rod((.537,1.019,.61),(.496,1.354,.608),.014,CUT,n=5)
    p.disc((-.166,.48,-.23),.236,.089,"a96b46",n=12,edge=CUT)
    p.rod((-.166,0,-.23),(-.166,.46,-.23),.102,NAVY,n=8,top=.045)
    p.disc((-.166,.041,-.23),.236,.057,TEAL,n=12)


def lodge(book: Book,sign: int) -> None:
    suffix="West" if sign<0 else "East"
    root=book.part(suffix+"Lodge",(sign*5.268,0,2.24))
    p=book.part(suffix+"Office",parent=root)
    footprint=[(-.95,-.751),(-.717,-.988),(.728,-.988),(.95,-.751),(.95,1.083),(-.95,1.083)]
    p.flat(footprint,.08,.102,NAVY,"Card",KRAFT)
    for k,(a,b) in enumerate(zip(footprint,footprint[1:]+footprint[:1])):
        x,z=a
        axis=Vector((b[0]-a[0],0,b[1]-a[1]))
        side=Vector((x,0,z))
        perp=axis.normalized().cross(Y)*.057
        p.slab((x,1.179,z),(.082,2.27,.082),TEAL,"Card",NAVY)
        def pane(low: float,high: float,c: str,stock: str="Card",u: float=0,v: float=1) -> None:
            # A real rebate inside the mullion leaves the corner post exposed.
            inset=.044/axis.length
            u,v=max(inset,u),min(1-inset,v)
            p.panel([side+axis*u+Y*low,side+axis*v+Y*low,side+axis*v+Y*high,side+axis*u+Y*high],perp,c,stock,CORE,PALE if stock!="Cellophane" else c)
        if k!=4:
            pane(.08,.836,TEAL)
            pane(.846,.912,CORE,"Kraft")
            pane(.926,2.073,"9ad7d6","Cellophane",.017,.983)
            for u in (.33,.66):
                if axis.length>.44:
                    p.beam(side+axis*u+Y*.906,side+axis*u+Y*2.123,.038,CREAM)
        else:
            pane(.08,.937,TEAL,u=.0,v=.219)
            pane(.08,.937,TEAL,u=.781,v=1)
            pane(.953,2.067,"acdfe3","Cellophane",.0,.219)
            pane(.953,2.067,"acdfe3","Cellophane",.781,1)
            for u in (.216,.784):
                p.beam(side+axis*u+Y*.08,side+axis*u+Y*2.123,.052,CREAM)
        pane(2.084,2.216,NAVY)
        p.beam(side+axis.normalized()*.043+Y*2.071,side+axis-axis.normalized()*.043+Y*2.071,.044,CUT,depth=.083,normal=perp.normalized())
    desk(p)
    top=book.part(suffix+"Hood",(0,2.224,1.118),parent=root)
    top.flat([(x*1.159,z*1.145-1.118) for x,z in footprint],.056,.112,CREAM,"Corrugated",CORE,PALE)
    top.flat([(x*1.206,z*1.201-1.118) for x,z in footprint],.143,.083,RED,"Card","b83923",NAVY)
    for i in range(11):
        t=(i-5)*.181
        top.beam((t,.151,-2.156),(t,.151,.026),.026,"ff975e",depth=.012,normal=Y)
    capitals(p,"CAMPUS",(0,2.142,-1.013),.118,CREAM)
    for x in (-.922,.922):
        book.block((x,0,.03),.12,2.106,parent=root)
        book.block((.794*x,0,1.078),.431,.14,parent=root)
    book.block((0,0,-.947),1.822,.16,parent=root)
    book.block((0,0,.473),1.221,.421,1.11,role="Table",parent=root)


def turnstile(book: Book) -> None:
    p=book.part("Apron")
    for k,(h,w,d,c) in enumerate([(.092,7.992,3.73,RIB),(.113,8.028,3.76,CORE),(.337,7.826,3.61,"dc975f"),(.393,7.869,3.654,CREAM),(.43,7.838,3.612,PALE)]):
        p.flat([(-w*.5+.24,-.754-d*.5),(w*.5-.24,-.754-d*.5),(w*.5,-.53-d*.5),(w*.5,-.72+d*.5),(-w*.5,-.72+d*.5),(-w*.5,-.53-d*.5)],h,(.125,.031,.228,.059,.04)[k],c,"Card",c)
    book.block((0,0,-.742),7.854,3.646,.43,role="Threshold")
    for i in range(3):
        z=1.161+i*.193
        y=.321-i*.107
        p.slab((0,y*.5,z),(7.744,y,.190),PALE,"Card","cb8757")
        p.slab((0,y+.005,z+.075),(7.66,.008,.019),GOLD,"Gold")
        book.block((0,0,z),7.72,.205,y,role="Deck")
    for i in range(12):
        x=(i-5.5)*.635
        for j in range(6):
            z=-2.21+j*.579
            p.slab((x,.434,z),(.622,.009,.568),("ffefd4","ffe3c1","ffedc8")[(i+2*j)%3],"Card",CORE)
    for sign in (-1,1):
        for k in range(4):
            p.slab((sign*(1.96+k*.218),.445,-2.372),(.158,.019,.109),GOLD,"Gold")
        p.beam((sign*1.87,.45,-2.063),(sign*2.734,.45,-2.063),.017,RED)
        for j in range(4):
            p.beam((sign*(1.91+.243*j),.456,-2.141),(sign*(2.06+.243*j),.455,-2.377),.021,RED)
        for i in range(23):
            dx=.184*i+.04
            p.slab((sign*dx,.226,-2.614),(.093,.029,.02),"ffe995","Stationery")
        for s in (1,-1):
            x=sign*(3.249+s*.268)
            p.slab((x,.916,.028),(.16,.978,.625),TEAL,"Card",NAVY)
            p.slab((x,1.39,.028),(.173,.1,.656),GOLD,"Gold")
            p.slab((x,1.445,-.097),(.145,.029,.2),NAVY)
        book.block((sign*3.249,.425,.028),.718,.685,1.1,role="Rail")
        a=book.part("BarrierEast" if sign==1 else "BarrierWest",(sign*3.119,1.239,-.36))
        a.cut([(0,-.081),(-sign*1.27,-.081),(-sign*1.315,0),(-sign*1.27,.084),(0,.084)],-.061,.09,CREAM,"Card",CORE)
        for k in range(5):
            x=-sign*(.183+.229*k)
            a.cut([(x,-.082),(x-sign*.13,-.082),(x-sign*.074,.082),(x+sign*.056,.082)],-.075,.015,RED,"Origami")
        a.oval((0,0,-.081),.125,.125,.104,NAVY,n=12)
        a.oval((0,0,-.102),.06,.06,.03,GOLD,"Gold",n=12)
        x0=sign*6.282
        for k in range(17):
            xx=x0+sign*k*.282
            h=1.021+.176*cos(k*.38)
            p.rod((xx,.104,1.484),(xx,h,1.484),.034,NAVY,n=6)
            p.rod((xx,h,1.484),(xx,h+.153,1.484),.073,"23505b",n=4,top=0)
            if k<16:
                for j in (0,1):
                    p.beam((xx,.203+j*.57,1.484),(xx+sign*.28,.773-j*.57,1.484),.026,TEAL)
        for y in (.144,.79):
            p.beam((x0,y,1.484),(x0+sign*4.52,y,1.484),.058,NAVY)
        book.block((x0+sign*2.26,0,1.484),4.5,.119,1.12,role="Rail")
    # Parallel slats separated by a clear 44 cm slot. Scored edges can be read from either side.
    shutter=book.part("RightPass",(2.3,0,3.0))
    for s in (-1,1):
        w=1.67 if s==1 else 2.05
        xx=s*(.228+w*.5)
        shutter.slab((xx,.13,0),(w,.264,.374),"834641","Kraft",CORE)
        shutter.slab((xx,1.794,0),(w,.121,.286),RED,"Card","a84036")
        shutter.slab((xx,1.898,0),(w+.076,.107,.375),TEAL,"Card",NAVY)
        count=7 if s==1 else 9
        for i in range(count):
            x=s*(.228+w*(i+.5)/count)
            z=(-1)**i*.018
            shutter.cut([(x-w/count*.47,.24),(x+w/count*.47,.24),(x+w/count*.47,1.729),(x-w/count*.47,1.729)],z-.092,.164,SKIN if i%2 else "ffd5bc","Card",CORE,PALE)
            for side in (-1,1):
                dx=x+s*.017
                shutter.beam((dx-s*.071,.438,side*.123),(dx+s*.016,1.597,side*.123),.018,GOLD,"Gold")
        shutter.slab((.238*s,.972,0),(.036,1.938,.4),GOLD,"Gold")
        for side in (-1,1):
            for k in range(3):
                y=.727+k*.27
                shutter.cut([(.324*s,y),(.586*s,y+.1),(.596*s,y-.091)],side*.163,.021,RED,"Origami")
        book.block((xx,0,0),w,.356,1.88,role="Crease",parent=shutter)
    for j in range(9):
        shutter.slab((0,.04,(j-4)*.27),(.068,.01,.155),GOLD,"Gold")
    for j in range(3):
        p.cut([(-3.22,.62),(-2.15,.62),(-2.15,1.47),(-3.22,1.47)],.19+j*.014,.01,(CORE,TEAL,NAVY)[j],"Card")


def make() -> None:
    book=Book("FlightGate")
    pier(book)
    turnstile(book)
    for s in (-1,1):
        lodge(book,s)
    book.save()

