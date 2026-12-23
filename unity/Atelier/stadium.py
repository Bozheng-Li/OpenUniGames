"""The two Xiasha handball halls, a level eight-lane running track and the concertina roof."""
from __future__ import annotations

from math import degrees,atan2,radians,sin,cos,sqrt,tau,pi
from random import Random
from craft import Book,Part,P,Vector,X,Y,Z,ZERO,ATLAS,turn,tint,arc,bezier,GOLD,KRAFT,SHADOW,NAVY,CREAM,PALE,CORE,CUT,TEAL,MINT,SUN,INK,RED
from garden import CANOPY,tuft,cushion,flower_bed
from fixtures import handrail,bench
from joinery import wall,column,glass,arch,stairs,arc_frame,BLUE_GREY,PUTTY,SHUTTER,SAND,SILL
from lettering import capitals,mail_plane

TRACK=ATLAS["track"]
MID=TRACK["radius"]
END=TRACK["straight"]*.5
LANE=TRACK["lane"]
LANES=8
INNER=MID-LANE*4
OUTER=MID+LANE*4
Z_HALL=TRACK["arena"]
CROWN=5.31
AQUA="64bcbc"
FRESH="397d68"
STRETCH="a12526"
RUBBER="ce462f"
BLUE="31647b"
WHEAT="ebb153"
SUNSET="ef8843"
CHERRY="b54438"
FERN="499366"
MOSS="35794e"
WAX="e4f2e4"
LIME="abbd4b"
CUTLINE="fcfaf0"


def oval(r: float,y: float) -> list[Vector]:
    return arc((END,y,0),r,56,-90,90)+arc((-END,y,0),r,56,90,270)


def stripe(p: Part,r: float,width: float,y: float,c: str,grade: str="Card") -> None:
    a,b=oval(r,y),oval(r-width,y)
    p.band(a+[a[0]],b+[b[0]],(0,-.018,0),c,grade,CORE)


def rules(p: Part,y: float,length: float,width: float,color: str) -> None:
    x,z=length*.5,width*.5
    p.stroke([(-x,y,-z),(x,y,-z),(x,y,z),(-x,y,z),(-x,y,-z)],.032,color,depth=.011,normal=Y)
    p.beam((0,y,-z),(0,y,z),.033,color,depth=.012,normal=Y)
    p.ring((0,y+.006,0),z*.391,.039,.017,color,"Card",40)
    p.disc((0,y+.01,0),.072,.015,color,"Card",12)
    for s in (-1,1):
        for end,part in ((.709,.613),(.883,.317)):
            p.stroke([(s*x,y+.006,-z*part),(s*x*end,y+.006,-z*part),(s*x*end,y+.006,z*part),(s*x,y+.006,z*part)],
                     .029,color,depth=.011,normal=Y)
        p.disc((s*x*.764,y+.012,0),.043,.013,color,"Card",12)
        theta=0 if s<0 else 180
        p.ring((s*x*.734,y+.012,0),.593,.033,.017,color,"Card",22,theta-65,theta+65)


def posts(p: Part,size: float=1,color: str=CUTLINE) -> None:
    width=.661*size
    h=.863*size
    d=.392*size
    top=.194*size
    for side in (-1,1):
        x=width*side
        p.stroke([(x,0,0),(x,h,0),(x,h,top),(x,.026,d),(x,0,0)],.052*size,color,"Card")
        for i in range(1,5):
            a=i*.191
            p.beam((x,h*a,.036),(x,h*a,d+(top-d)*a),.01*size,color)
    p.beam((-width,h,0),(width,h,0),.053*size,color)
    for i in range(10):
        a=i/9
        p.beam((-width,h*a,d+(top-d)*a),(width,h*a,d+(top-d)*a),.012*size,color)
    for j in range(13):
        x=width*(j-6)/6
        p.stroke([(x,h,0),(x,h,top),(x,0,d)],.013*size,color)


def pitch(book: Book) -> None:
    orientation=book.part("LongAxis",(0,0,0),(0,-90,0))
    first=len(book.parts)
    p=book.part("Cinder")
    p.panel(oval(OUTER+.762,.068),(0,-.138,0),"88b791","Kraft",KRAFT)
    p.panel(oval(OUTER+.396,.087),(0,-.089,0),FRESH,"Card",SHADOW)
    p.panel(oval(OUTER+.104,.105),(0,-.088,0),STRETCH,"Card",SHADOW)
    for k in range(LANES):
        r=INNER+LANE*(k+1)
        stripe(p,r,LANE+.003,.119,RUBBER if k%2 else "c23727","Kraft")
    p.panel(oval(INNER-.017,.116),(0,-.073,0),MOSS,"Card",CORE)
    # Inside the kerb a cut-back turf inlay contains the two goals and measuring marks.
    for k in range(22):
        p.slab(((k-10.5)*.876,.12,0),(.878,.017,9.41),"5b9c50" if k%2 else "579552","Kraft",MOSS)
    for k in range(LANES+1):
        r=INNER+k*LANE
        stripe(p,r+.013,.026 if k in (0,LANES) else .017,.137,CREAM)
    rules(p,.143,18.49,9.08,CUTLINE)
    for sign in (-1,1):
        post=book.part(f"Net{sign}",(9.258*sign,.142,0),(0,90*sign,0))
        posts(post,2.33)
        book.block((9.719*sign,.081,0),.94,3.119,2.115,role="Rail")
        for v in (-1,1):
            q=Vector((9.209*sign,.149,4.521*v))
            p.rod(q,q+Y*.221,.012,CREAM,n=6)
            p.cut([(q.x,q.y+.221),(q.x+.139,q.y+.188),(q.x,q.y+.127)],q.z,.009,GOLD,"Origami")
    for k in range(LANES):
        z=-INNER-LANE*(k+.5)
        p.local((-.52,.151,z),(90,0,0))
        capitals(p,str(k+1),(0,0,0),.351,CREAM)
        p.local()
        p.slab((0,.144,z),(.107,.026,LANE),CUTLINE,"Card",CORE)
        p.slab((.087,.145,z),(.029,.018,LANE),NAVY if k%2 else CREAM)
        p.slab((.122,.145,z),(.029,.018,LANE),CREAM if k%2 else NAVY)
        x=1.08+k*.935
        p.slab((x,.152,z),(.053,.01,LANE*.81),CUTLINE,"Card",CORE)
        p.slab((x-.058,.151,z+.069),(.073,.012,.027),GOLD)
        for e in (-1,1):
            a=(k+1)*pi/79
            point=Vector((e*(END+abs(z)*cos(a)),.148,e*abs(z)*sin(a)))
            d=Vector((cos(a),0,sin(a)))
            p.beam(point-d*.226,point+d*.226,.026,CREAM,depth=.012,normal=Y)
    for k in range(114):
        x=-END+2*END*k/113
        z=OUTER+.148
        for sign in (-1,1):
            p.slab((x,.107,sign*z),(.051,.022,.113),PALE if k%5==0 else MOSS,"Card",FRESH)
    for x in (-.72,.72):
        for z in (-OUTER-.258,OUTER+.251):
            p.slab((x,.104,z),(.82,.054,.202),TEAL,"Kraft",CORE)
    for i in range(31):
        # Nested deck strips follow the radiused tartan kerb to within one stride.
        angle=(pi*.5-.017)*i/30
        x=END+OUTER*sin(angle)
        r=OUTER*cos(angle)
        book.block((0,.044,0),2*x,2*r,.097,role="Deck")
    for t in book.parts[first:]:
        if t.parent is None:
            t.parent=orientation


def chair(p: Part,c: str) -> None:
    h=.47
    p.flat([(-.217,.191),(-.213,-.166),(-.165,-.221),(.168,-.221),(.214,-.17),(.216,.191)],h,.052,c,"Card",SHADOW)
    p.panel([(-.213,h-.019,.129),(-.196,h+.367,.221),(-.129,h+.424,.232),
             (.115,h+.424,.232),(.192,h+.367,.221),(.215,h-.017,.129)],(0,0,.051),c,"Origami",CORE,tint(c,.247,SHADOW))
    for s in (-1,1):
        p.stroke([(s*.174,h-.037,-.137),(s*.172,.031,-.128),(s*.162,.028,.119),(s*.174,h-.021,.117)],.038,BLUE_GREY)


def tribune(book: Book) -> None:
    orientation=book.part("Grandstand",(4.276-OUTER,0,0),(0,-90,0))
    first=len(book.parts)
    rows=4
    for side in (-1,1):
        x=side*3.253
        p=book.part(f"Stands{side}")
        for k in range(rows):
            depth=4.891+.546*k
            h=.307*(k+1)
            p.slab((x,h*.5,depth),(3.878,h,.554),PALE,"Corrugated",SAND)
            p.slab((x,h-.001,depth-.021),(3.932,.034,.589),CREAM,"Card",CORE)
            for j in range(7):
                q=x+(j-3)*.524
                c=(AQUA,TEAL,SUNSET,SUN)[k] if j%5!=3 else RUBBER
                p.local((q,h+.027,depth))
                chair(p,c)
                p.local()
            book.block((x,.043,depth),3.895,.513,h+.873,role="Seat")
        stairs(book,book.part(f"Bleachers{side}"),(side*5.797,.064,4.582),1.128,8,2.288,1.163,0,PALE)
        handrail(p,(x-1.896,1.232,6.818),(x+1.89,1.232,6.818),.977,.671,BLUE)
        book.block((x,1.232,6.818),3.811,.06,.727,role="Rail")
        for j in range(3):
            r=side*(1.227+1.983*j)
            h=4.731-.0524*r*r
            p.beam((r,.38,6.943),(r*.956,h,5.797),.164,CREAM)
            p.beam((r,1.744,6.632),(r,h-.101,4.976),.09,TEAL)
            p.beam((r,1.615,6.614),(r,h,6.934),.075,BLUE)
            book.block((r,0,6.81),.206,.219,h,role="Trunk")
    shade=book.part("BowString")
    # Swept paper canopy with a bright underside, full-width uninterrupted truss and fabric ribs.
    left=bezier((-6.263,2.688,4.796),(-2.688,5.064,4.385),(2.701,5.064,4.385),(6.263,2.688,4.796),40)
    right=[q+Z*2.092-Y*.362 for q in left]
    shade.band(left,right,(0,-.118,0),WAX,"Corrugated",CORE,PALE)
    shade.stroke([q-Y*.162 for q in left],.143,BLUE,"Card",.098)
    for j in range(0,41,2):
        a,b=left[j],right[j]
        shade.beam(a+Y*.033,b+Y*.033,.068,CREAM)
        shade.beam(a-Y*.186,b-Y*.186,.074,PALE)
    for j in range(0,40,2):
        a,b=left[j],left[j+2]
        mid=(a+b)*.5-Y*.442
        shade.stroke([a,mid,b],.034,TEAL)
    shade.stroke([q-Y*.438 for q in left],.047,BLUE)
    wall(shade,0,3.747,4.468,2.703,.498,.168,TEAL,"Card",KRAFT)
    capitals(shade,"POST",(0,3.743,4.421),.344,CREAM)
    portal=book.part("NorthGate")
    arch(portal,2.428,2.729,.067,4.751,CREAM,TEAL)
    wall(portal,0,2.906,4.731,2.864,.319,.219,RUBBER,"Kraft",KRAFT)
    for side in (-1,1):
        wall(portal,side*1.314,1.046,4.731,.207,2.006,.236,BLUE,"Card",CORE)
        book.block((side*1.291,.04,4.825),.209,.209,2.88)
    # Low south spectator rail, interrupted twice at stairs, leaves a reverse sightline over the field.
    for t in book.parts[first:]:
        if t.parent is None:
            t.parent=orientation
    opposite=book.part("OppositeArcade",(OUTER-4.276,0,0),(0,-90,0))
    first=len(book.parts)
    p=book.part("Sideline")
    for j in range(4):
        x=(-5.115,-2.484,2.484,5.115)[j]
        p.slab((x,.159,-4.866),(2.458,.244,.879),PALE,"Card",SAND)
        p.slab((x,.351,-5.209),(2.474,.421,.31),CUT,"Card",PUTTY)
        handrail(p,(x-1.203,.552,-5.296),(x+1.203,.552,-5.296),.629,.56,TEAL)
        book.block((x,.029,-5.179),2.465,.523,.986,role="Rail")
    p.slab((0,.078,-5.053),(2.267,.045,1.222),SAND,"Card",SHADOW)
    for t in book.parts[first:]:
        if t.parent is None:
            t.parent=opposite
    vantage=book.part("Floodlights",(0,0,0),(0,-90,0))
    first=len(book.parts)
    p=book.part("Towers")
    for x in (-9.183,9.183):
        for z in (-OUTER-.931,OUTER+.937):
            p.local((x,0,z),(0,180 if z<0 else 0,0))
            p.rod((0,.031,0),(0,4.722,0),.096,BLUE,n=8,top=.049)
            p.disc((0,.223,0),.218,.196,CORE,"Kraft",8)
            p.slab((0,4.811,0),(1.296,.693,.106),TEAL,"Card",BLUE)
            for j in range(5):
                for k in range(2):
                    p.oval((-.462+j*.232,4.68+.29*k,-.089),.094,.106,.054,PALE,"Lamplight",10,edge=SHUTTER)
            book.block((x,.072,z),.273,.268,4.761,role="Trunk")
    p.local()
    for i in range(6):
        x=-10.846+i*.372
        z=-OUTER-1.184+.052*(i-3)**2
        h=.312
        p.disc((x,.169,z),.132,.051,NAVY,"Card",8)
        p.rod((x,.172,z),(x,.169+h,z),.106,SUNSET,"Card",7,.039)
        p.rod((x,.34,z),(x,.395,z),.075,CREAM,"Card",7,.062)


    for t in book.parts[first:]:
        if t.parent is None:
            t.parent=vantage


def section(angle: float,rx: float,rz: float,height: float,scale: float=1) -> Vector:
    a=radians(angle)
    return Vector((rx*cos(a)*scale,height,rz*sin(a)*scale))


def plate(book: Book) -> None:
    origin=Vector((0,0,Z_HALL))
    p=book.part("Parvis",origin)
    p.flat([(-12.516,-3.319),(-5.79,-4.571),(4.418,-4.55),(6.128,-3.153),
            (6.128,2.944),(4.577,4.772),(-4.897,4.839),(-7.916,6.283),(-12.623,4.394)],
           .22,.256,PALE,"Corrugated",KRAFT)
    for j in range(17):
        p.slab((-5.41+j*.633,.243,-3.693),(.606,.031,1.61),SAND if j%3==0 else PUTTY,"Kraft",CORE)
    book.block((-.028,.043,Z_HALL),11.736,8.791,.215,role="Deck")
    book.block((-8.013,.023,Z_HALL+.851),8.731,7.512,.209,role="Deck")
    stairs(book,book.part("HallStair"),(0,.04,Z_HALL-4.988),2.453,3,1.03,.217,0,CREAM,False)
    for x in (-4.479,4.479):
        q=(x,.262,Z_HALL-3.731)
        flower_bed(book.part(f"Fennel{x}"),q,.991,.457,(CREAM,WHEAT,SUNSET),round(x*177),18)
        book.block(q,1.673,.792,.491,role="Planter")


def gallery(book: Book,main: bool) -> None:
    """The scalloped paper skin is a ring of bowed ribs around an independent court."""
    where=Vector((0,0,Z_HALL)) if main else Vector((-9.611,0,Z_HALL+2.166))
    rx,rz=(4.467,3.239) if main else (2.577,2.159)
    count=40 if main else 28
    h=CROWN if main else 3.69
    name="Arena" if main else "Practice"
    hinge=Vector((0,2.479,rz))
    door=book.part(f"{name}Outer",where)
    moving=book.part(f"{name}Hinge",where+hinge)
    sleeve=book.part(f"{name}Petals",-hinge,parent=moving)
    for i in range(count):
        t=i*360/count
        t1=(i+1)*360/count
        theta=(t+t1)*.5
        span=360/count
        front=abs(theta-270)<(14.7 if main else 28.1)
        portal=front or main and abs(theta-180)<11.1 or not main and min(theta,360-theta)<21
        a,b=section(t,rx,rz,.252),section(t1,rx,rz,.252)
        middle=(a+b)*.5
        width,yaw=arc_frame(door,a,b)
        if not portal:
            wall(door,0,.205,.04,width+.013,.439,.214,SAND,"Card",PUTTY,PALE)
            wall(door,0,1.997,.03,width+.014,.449,.224,CREAM,"Card",CORE)
            glass(door,width-.054,1.523,0,1.127,.099,i+9,2,night=True,timber=BLUE,clear=i%3!=0,open_height=.76)
            wall(door,-.469*width,1.121,.004,.106,2.138,.193,CUT,"Card",SAND)
            book.block(where+middle,width+.026,.182,2.215,yaw)
        else:
            arc_frame(sleeve,a,b)
            wall(sleeve,0,2.148,.006,width+.034,.163,.217,AQUA,"Card",PALE)
            sleeve.local()
        door.local()
        # Inclined, creased transoms and thin secondary pinstripes return around both halls.
        for j in range(4):
            y0=2.41+(h-2.41)*j/4
            y1=2.41+(h-2.41)*(j+1)/4
            r0=1+.221*(j/4)**1.71
            r1=1+.221*((j+1)/4)**1.71
            outside=section(theta,1,1,0)
            a,b=section(t,rx,rz,y0,r0),section(t1,rx,rz,y0,r0)
            c,d=section(t1,rx,rz,y1,r1),section(t,rx,rz,y1,r1)
            color=("6aa7b4","4f97aa","458699","5b95a4","487c96")[(i+j//3)%5]
            sleeve.panel([a,b,c,d],-outside*.069,color,"Card",TEAL,BLUE_GREY)
            sleeve.beam(a+outside*.017,b+outside*.017,.042,AQUA,"Card")
            sleeve.beam((a+b)*.5+outside*.019,(c+d)*.5+outside*.019,.026,PALE)
            if (i+j)%5==0:
                sleeve.panel([a.lerp(b,.12)+outside*.008,a.lerp(b,.268)+outside*.008,
                              d.lerp(c,.643)+outside*.011,d.lerp(c,.433)+outside*.011],
                             -outside*.013,"85c6cc","Card",AQUA)
        curve=bezier(section(t,rx,rz,2.324),section(t,rx,rz,3.097,1.05),
                     section(t,rx,rz,h-.619,1.167),section(t,rx,rz,h,1.269),9)
        norm=section(t,1,1,0)
        tangent=Y.cross(norm)
        peak=[q+norm*(.047+.11*j/9) for j,q in enumerate(curve)]
        edge=[q-tangent*.073 for q in curve]
        sleeve.band(edge,peak,tangent*.047,CREAM,"Card",SILL)
        sleeve.band(peak,[q+tangent*.074 for q in curve],-norm*.044,MARL,"Card",CORE)
        sleeve.stroke(peak,.024,CUT)
        if not portal and abs(t-270)>(16 if main else 27):
            bot=section(t,rx,rz,.282,1.045)
            top=curve[0]
            door.beam(bot,top,.123,CREAM)
            door.beam(bot+norm*.068,top+norm*.068,.031,CORE)
            door.disc(bot+Y*.108,.121,.121,TEAL,n=7)
        # Ribbed cornice wraps over the eave and returns under the lip.
        for k,(r,y,w,c) in enumerate(((1.275,h-.071,.183,CREAM),(1.301,h-.012,.117,TEAL),(1.319,h+.038,.054,CREAM))):
            sleeve.ring((0,y,0),r*rx,w,.132 if k==0 else .073,c,"Corrugated" if k==0 else "Card",2,t,t1,rz/rx,CORE)
    door.disc((0,.286,0),rx,.054,"e7bd78","Kraft",64,rz,CORE)
    door.ring((0,.3,0),rx-.054,.124,.028,PALE,"Card",60,ratio=(rz-.054)/(rx-.054),edge=CORE)
    book.block(where+Y*.171,rx*1.57,rz*1.32,.123,role="Deck")
    sleeve.local((0,.339,-rz-.022))
    gate=2.577 if main else 2.267
    arch(sleeve,gate,1.951,0,0,CUT,TEAL)
    wall(sleeve,0,2.117,-.052,gate+.476,.46,.33,BLUE,"Card",CORE)
    capitals(sleeve,"HANDBALL" if main else "CAMPUS",(0,2.127,-.098),.19,PALE)
    for side in (-1,1):
        sleeve.beam((side*gate*.514,2.163,.01),(side*gate*.531,1.916,-.69),.057,TEAL)
    sleeve.slab((0,1.936,-.311),(gate+.469,.079,.898),CREAM,"Card",SILL)
    sleeve.local()
    for side in (-1,1):
        x=side*(gate*.53-.064)
        door.beam((x,.255,-rz-.014),(x,2.452,-rz-.014),.139,CREAM)
        door.beam((x,.494,-rz-.083),(x,2.22,-rz-.083),.043,AQUA)
        door.disc((x,.474,-rz-.014),.155,.239,TEAL,n=7)
        book.block(where+Vector((x,.255,-rz-.014)),.16,.173,2.213,role="Trunk")
    if main:
        concertina(book,moving,hinge)
    else:
        sleeve.disc((0,h+.121,0),rx*1.269,.146,PALE,"Corrugated",40,rz*1.273,edge=CORE)
        sleeve.disc((0,h+.163,0),rx*.921,.082,TEAL,"Card",40,rz*.918)
        sleeve.disc((0,h+.204,0),rx*.91,.042,AQUA,"Frost",40,rz*.902)
        for j in range(40):
            a=j*9
            sleeve.beam(section(a,rx,rz,h+.233,.372),section(a,rx,rz,h+.146,1.284),.026,CUT)
        sleeve.ring((0,h+.251,0),.963,.147,.071,CUT,"Card",40,ratio=.838,edge=SILL)
    sport=book.part(f"{name}Court",where+Y*.297)
    width,depth=(5.629,2.845) if main else (3.528,1.754)
    sport.slab((0,.013,0),(width+.31,.027,depth+.373),AQUA,"Card",BLUE)
    sport.slab((0,.021,0),(width,.027,depth),TEAL,"Card",BLUE)
    for side in (-1,1):
        x=side*width*.5
        sport.ring((x,.054,0),depth*.387,.029,.014,WAX,"Card",26,90 if side>0 else -90,270 if side>0 else 90)
        sport.local((x,.06,0),(0,90*side,0))
        posts(sport,.811 if main else .592)
        sport.local()
        book.block(where+Vector((x+side*.178,.268,0)),.324,1.01,.772,role="Rail")
        for i in range(3):
            p=book.part(f"{name}Seats{side}_{i}",where+Vector((side*(.791+.593*i),.316,depth*.711)))
            chair(p,CHERRY if i%2 else WHEAT)
    sport.stroke([(-width*.5,.061,-depth*.5),(-width*.5,.061,depth*.5),(width*.5,.061,depth*.5),
                  (width*.5,.061,-depth*.5),(-width*.5,.061,-depth*.5)],.028,CUTLINE,depth=.013,normal=Y)
    sport.beam((0,.052,-depth*.5),(0,.052,depth*.5),.034,WAX,normal=Y)
    sport.ring((0,.069,0),depth*.21,.032,.021,WAX,"Card",32)
    sport.slab((0,1.552,rz-.237),(1.361,.612,.098),NAVY,"Card",SHUTTER)
    capitals(sport,"20 26",(0,1.572,rz-.319),.242,GOLD)
    for side in (-1,1):
        sport.rod((side*.528,.073,rz-.235),(side*.527,1.631,rz-.235),.054,TEAL,n=7)
    book.block(where+Vector((0,.264,rz-.231)),1.313,.107,1.972,role="Rail")


MARL="e9d7ba"


def concertina(book: Book,moving: Part,hinge: Vector) -> None:
    origin=Vector((0,CROWN+.081,0))-hinge
    ridge=book.part("Concertina",origin,parent=moving)
    blade=.68
    def depth(n: int) -> float:
        return 4.303*sqrt(1-((n-10)/10.4)**2)
    # Different lengths along the transverse chords. Neighbouring edges have equal lengths.
    for j in range(20):
        x=(j-10)*blade*cos(radians(78))
        y=blade*sin(radians(78)) if j%2 else 0
        p=book.part(f"Pleat{j}",(x,y,0),(0,78 if j%2==0 else -78,0),parent=ridge)
        a,b=depth(j),depth(j+1)
        c=AQUA if j%2 else "76c3cb"
        p.flat([(0,-a),(blade,-b),(blade,b),(0,a)],.018,.039,c,"Card",CORE,"a7d4ce")
        p.flat([(.029,-a+.149),(.652,-b+.149),(.652,b-.149),(.029,a-.149)],.022,.008,
               "7fcdd0" if j%2 else "9addd7","Frost",CREAM)
        for sign in (-1,1):
            p.beam((0,.032,a*sign),(blade,.032,b*sign),.069,CUT)
            p.beam((0,-.058,a*sign),(blade,-.058,b*sign),.057,CORE)
        for k in range(5):
            r=.245*(k-2)
            p.beam((0,.051,r*a),(blade,.051,r*b),.042,PALE)
        p.rod((0,0,-a),(0,0,a),.031,CUT if j%2 else TEAL,n=6)
        for z in (-a,a):
            p.disc((0,.081,z),.054,.096,TEAL,"Card",8,edge=CORE)
        if j>0:
            p.beam((.331,-.037,-a+.18),(.331,-.038,b-.18),.032,CREAM)
    for j in (-1,1):
        bar=book.part(f"Outrigger{j}",origin,parent=moving)
        bar.rod((.014*j,-.023,0),(1.16*j,-.023,0),.043,BLUE,n=7)
        for k in range(16):
            beta=degrees(atan2(sqrt(.409**2-.088**2),.088))
            carriage=book.part(f"Link{j}_{k}",(j*k*.088,-.399*(k%2),0),(0,0,j*(-beta if k%2==0 else beta)),parent=bar)
            carriage.rod((0,0,-.032),(.409*j,.012,-.032),.046,CUT,n=6)
            carriage.rod((0,.041,0),(0,-.067,0),.051,CORE,n=6)
            carriage.rod((0,-.031,.032),(.409*j,-.021,.032),.044,WAX,n=6)


def court_walk(book: Book) -> None:
    p=book.part("TwoCourts")
    # Stitch the north arc to the canopy ushers. Eight brass marks stand for eight lanes.
    p.flat([(-3.813,18.39),(3.813,18.39),(6.037,23.35),(3.82,26.42),(-5.4,26.42),(-8.42,24.25)],
           .045,.112,"edc696","Kraft",CORE)
    for n in range(8):
        z=19.25+n*.738
        for side in (-1,1):
            p.slab((side*2.71,.077,z),(.928,.029,.532),CREAM if n%2 else PALE,"Card",KRAFT)
            p.slab((side*2.151,.091,z),(.074,.011,.378),GOLD,"Gold")
            if n%3==0:
                p.disc((side*2.705,.094,z),.142,.011,RED,"Origami",12)
        p.slab((0,.064,z),(3.879,.025,.708),PALE if n%3 else CUT,"Card",CORE)
    for side in (-1,1):
        q=(side*5.014,.045,22.89)
        w=book.part(f"MatchBench{side}",q,(0,side*90,0))
        bench(w,TEAL)
        book.block(q,.61,2.04,1.075,role="Bench")
    book.block((0,.015,22.448),7.762,6.731,.061,role="Deck")


def ticket(book: Book) -> None:
    p=book.part("YellowBaton",(0,1.342,-MID))
    p.cut([(-.327,-.231),(.329,-.228),(.331,.197),(.268,.273),(-.33,.276)],0,.039,GOLD,"Punched",CORE,SUN)
    for j in range(5):
        for s in (-1,1):
            p.oval((s*.325,-.187+.109*j,-.007),.041,.041,.055,PALE,"Stationery",8)
    p.cut([(.218,.154),(.328,.2),(.228,.261)],-.027,.029,PALE,"Origami")
    mail_plane(p,(-.013,.003,-.049),.314,RED)


def make() -> None:
    book=Book("FieldHouse")
    pitch(book)
    tribune(book)
    plate(book)
    court_walk(book)
    gallery(book,True)
    gallery(book,False)
    ticket(book)
    book.save()

