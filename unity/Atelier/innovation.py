"""Three independent parallel-link pop-ups for the laboratory building at Xiasha."""
from __future__ import annotations

from math import atan2,cos,degrees,pi,radians,sin,sqrt,tau
from random import Random
from craft import Book,Part,Vector,X,Y,Z,ZERO,CORE,CUT,CREAM,SHADOW,INK,KRAFT,NAVY,GOLD,PALE,RED,SUN,TEAL,tint,bezier,turn
from garden import FROST,CYPRESS,tuft,flower_bed,cushion,tree
from fixtures import bench,handrail,open_book,table_lamp
from joinery import glass,column,stairs,wall,stool,SHUTTER,SAND,PUTTY,SILL,BLUE_GREY
from lamps import lantern
from lettering import capitals,mail_plane
from gears import gear
from motto import mount
from xiasha import MEASURE
from tower_court import faculty_gallery,lawn

# Three leaves. Left has white book edges, centre a recessed blue spine and right a row of fins.
# Frontage: 13 horizontal sunshades, a recessed glass bay and seven projecting white fins.
SPINES=((-5.606,4.869,13.071,6.086,9), (3.531,5.324,5.096,5.106,8),(8.776,4.736,5.278,6.243,9))
BASE=MEASURE["innovationDeck"]
STOREY=MEASURE["storey"]
SALT="f4f4dd"
BRIGHT="fff8e8"
JADE="40858a"
OCEAN="2a607a"
NIGHT="183f5a"
POND="59adaf"
WHALE="508493"
SAPPHIRE="254e66"
MULBERRY="973342"
PAPER="f5c783"
CEDAR="bc723e"


def clear_story(p: Part,x: float,y: float,width: float,h: float,i: int,colors: tuple[str,...],front: bool) -> None:
    hue=colors[i%len(colors)]
    wall(p,x,y,-.015,width-.018,h,.037,hue,"Card" if i%7!=5 else "Window",NIGHT,JADE)
    if i%5 in (1,3,4):
        x0=x-.479*width
        v=y+h*.463
        pts=[(x0+.023,v),(x0+width*.227,v),(x0+width*.821,v-h*.689),(x0+width*.666,v-h*.689)]
        p.cut(pts,-.019,.005,tint(hue,.137),"Card",WHALE)
    if i%5==1 and front:
        wall(p,x,y-h*.297,-.026,width-.041,.032,.017,POND,"Cellophane",POND,POND)


def transom(p: Part,width: float,index: int,layer: int,is_front: bool) -> None:
    count=(13,6,6)[index]
    step=width/count
    colors=(NIGHT,"2d566d","3b7382","315a72","2f697b") if index!=1 else ("1c4762","235269","2c5b70")
    for j in (0,):
        height=(j+.5)*STOREY
        for i in range(count):
            x=-width/2+step*(i+.5)
            clear_story(p,x,height,step,STOREY-.047,i*5+7*layer+i//2+int(is_front),colors,is_front)
        for k in range(2):
            y=height+(.168 if k else -.245)*STOREY
            wall(p,0,y,-.039,width,.03,.049,WHALE if k==0 else SAPPHIRE,"Card",OCEAN,JADE)
        if index==0 and is_front:
            # The broad bands wrap around the left edge, each with a rolled bottom lip.
            y=j*STOREY+.348
            wall(p,0,y,-.116,width+.01,.664,.193,SALT,"Card",CORE,CREAM)
            wall(p,0,y+.303,-.219,width+.037,.082,.095,BRIGHT,"Card",SALT)
            wall(p,0,y-.337,-.191,width+.029,.089,.118,"b4c4b9","Kraft",PUTTY)
        else:
            wall(p,0,height-STOREY*.432,-.064,width+.012,.163,.098,WHALE if index==1 else BLUE_GREY,"Card",JADE,SHUTTER)
    H=STOREY
    for j in range(count+1):
        x=-width/2+j*step
        highlight=index==2 and is_front
        c=BRIGHT if highlight else POND if index==0 and j%4==1 else NIGHT
        wall(p,x,H*.5,-.133 if highlight else -.049,.379 if highlight else .064,H+.041,
             .239 if highlight else .057,c,"Card",PUTTY if highlight else OCEAN,SALT)
        if highlight:
            wall(p,x-.134,H*.5,-.261,.038,H+.067,.038,CREAM,"Card",SALT)
    wall(p,0,H-.03,-.083,width+.021,.096,.129,BRIGHT if index==0 else JADE,"Card",PUTTY,SHUTTER)
    for side in (-1,1):
        p.rod((side*(width*.5-.073),-.064,.002),(side*(width*.5-.073),H+.082,.002),.033,TEAL,n=6)


def edge_pleat(p: Part,r: float,layer: int,index: int,side: int) -> None:
    # This is a real hinged shutter tucked under each transom at rest.
    w=r-.993
    h=STOREY-.124
    p.local((0,.024,r*.5+.331),(0,-side*90,0))
    for i in range(6):
        x=(i-2.5)*w/6
        clear_story(p,x,h*.5,w/6,h-.042,layer*13+i*3,(NIGHT,OCEAN,BLUE_GREY,JADE),False)
        wall(p,x-w/12,h*.5,-.036,.039,h,.057,SALT if i%3==0 else OCEAN,"Card",CORE)
    wall(p,0,h-.054,-.038,w,.102,.054,CREAM if index==0 else POND,"Card",CORE)
    p.local()


def drawbridge(book: Book,unit: int,frame: tuple,cover: Part) -> None:
    x,z,width,depth,count=frame
    start=Vector((x,0,z))
    root=book.part(f"Rise{unit}",start,parent=cover)
    for i in range(count):
        for rear in (False,True):
            face="R" if rear else "F"
            suffix="" if i==0 else f"_{i}"
            node=book.part(f"Mullion{unit}{face}{suffix}",(0,STOREY*i,depth if rear else 0),parent=root)
            node.local(ZERO,(0,180 if rear else 0,0))
            transom(node,width,unit,i,not rear)
            node.local()
            if rear:
                continue
            for sign in (-1,1):
                jamb=book.part(f"Corner{unit}_{sign}{suffix}",(sign*(width*.5-.037),.025,.077),parent=node)
                jamb.local((0,0,.389),(0,-sign*90,0))
                clear_story(jamb,0,STOREY*.5-.021,.773,STOREY-.061,13*i,(BLUE_GREY,NIGHT,OCEAN),False)
                wall(jamb,0,.157,-.046,.792,.314,.068,CREAM,"Card",CORE)
                wall(jamb,-.204*sign,STOREY*.5,-.047,.049,STOREY,.034,POND,"Card",JADE)
                wall(jamb,.342*sign,STOREY*.5,-.031,.084,STOREY,.052,CREAM,"Card",CORE)
    pal=book.part(f"Guides{unit}",parent=root)
    for z in (0,depth):
        pal.rod((-width*.517,.069,z),(width*.517,.069,z),.062,KRAFT,n=8)
        for x1 in (-width*.438,width*.438):
            pal.rod((x1-.159,.064,z),(x1+.159,.064,z),.079,GOLD,"Gold",8)
    for i in range(1,count+1):
        # Identical-length, horizontal couplers preserve the depth as the book closes.
        q=book.part(f"Storey{unit}_{i}",(0,STOREY*i,0),parent=root)
        q.slab((0,0,depth*.5),(width-.161,.067,depth-.114),PUTTY if i<count else BRIGHT,"Card",CORE,PALE)
        for end in (0,depth):
            q.rod((-width*.486,0,end),(width*.486,0,end),.037,CORE,n=6)
            for k in (-1,1):
                xf=k*(width*.5-.075)
                q.rod((xf-.045,.003,end),(xf+.045,.003,end),.052,KRAFT,"Card",8)
        if i==count:
            q.slab((0,.046,depth*.5),(width+.111,.091,depth+.157),SALT,"Corrugated",PUTTY)
            q.slab((0,.096,depth*.5),(width-.172,.024,depth-.292),WHALE,"Kraft",BLUE_GREY)
            for j in range(4):
                q.slab((0,.115,.573+(depth-1.177)*j/3),(width-.211,.022,.047),BRIGHT,"Card",SALT)
            if unit==0:
                for j in range(8):
                    x1=(j-3.5)*width/8.45
                    q.rod((x1,.097,.108),(x1,.537,.108),.027,NIGHT,n=6)
                for h in (.306,.52):
                    q.rod((-width*.449,h,.108),(width*.449,h,.108),.024,OCEAN,n=6)
                for j in range(3):
                    x1=(j-1)*.961
                    q.slab((x1,.261,depth*.639),(.871,.323,1.362),SALT,"Card",JADE)
                    for k in range(5):
                        q.slab((x1,.427,depth*.639+.18*(k-2)),(.726,.019,.064),WHALE,"Card",CORE)
            if unit==2:
                for j in range(7):
                    x1=(j-3)*width/6
                    wall(q,x1,.252,-.114,.379,.447,.216,BRIGHT,"Card",CORE)
                    q.slab((x1,.447,depth*.5),(.378,.092,depth+.162),SALT,"Card",PUTTY)
                    q.beam((x1,.059,depth-.043),(x1,.467,depth-.043),.117,OCEAN)
            q.rod((-width*.481,.144,depth),(width*.481,.144,depth),.031,KRAFT,n=7)
    for sign in (-1,1):
        for i in range(count):
            shutter=book.part(f"Shutter{unit}_{sign}_{i}",(sign*(width*.5-.064),STOREY*i,0),parent=root)
            edge_pleat(shutter,depth,i,unit,sign)
            suffix="" if i==0 else f"_{i}"
            side=book.part(f"Tie{unit}_{sign}{suffix}",(sign*(width*.5-.196),STOREY*i,depth*.5),parent=root)
            side.rod((0,0,0),(0,STOREY,0),.073,TEAL,n=8)
            side.rod((-.111,0,0),(.111,0,0),.095,CORE,n=8)
            side.beam((-.073,.035,.019),(.073,STOREY-.029,.019),.047,CREAM,"Washi")


THROAT=1.462
FORE=4.724
BACK=10.911
JAMB=(.071,2.853)
LIP=2.388


def wall_bay(p: Part,a: float,b: float,z: float,n: int,seed: int) -> None:
    w=(b-a)/n
    for i in range(n):
        x=a+w*(i+.5)
        glass(p,w-.031,1.926,x,1.254,z,seed+i,2,True,SHUTTER,(i+seed)%3!=0)
        wall(p,x,.218,z-.034,w,.211,.218,JADE,"Kraft",SAND)
        wall(p,x,2.281,z-.054,w,.204,.182,JADE,"Card",PUTTY)
        wall(p,x+w*.47,1.251,z-.067,.071,2.146,.178,PUTTY,"Card",CORE)


def canopy(p: Part,x: float,w: float,z: float) -> None:
    wall(p,x,LIP+.171,z-.291,w+.418,.447,.34,NIGHT,"Card",SAND,PALE)
    p.slab((x,LIP-.074,z-.588),(w+.398,.083,1.409),BRIGHT,"Card",CORE)
    p.slab((x,LIP-.122,z-.577),(w+.26,.052,1.321),OCEAN,"Kraft",JADE)
    for side in (-1,1):
        p.beam((x+(w*.48)*side,LIP+.35,z),(x+(w*.493)*side,LIP-.039,z-1.161),.042,TEAL)
        p.beam((x+(w*.48)*side,LIP+.35,z),(x+(w*.488)*side,LIP-.039,z-.702),.026,TEAL)
        p.disc((x+w*.378*side,LIP-.152,z-.694),.097,.051,GOLD,"Lamplight",10,edge=CORE)
    capitals(p,"LAB" if x<0 else "IDEA",(x,LIP+.171,z-.32),.244,CREAM)


def foot(book: Book) -> None:
    p=book.part("Lab")
    p.flat([(-7.16,4.179),(-5.791,3.516),(3.193,3.548),(7.27,4.081),(7.589,5.326),(7.669,10.865),
            (6.806,11.344),(-6.74,11.319),(-7.837,10.871),(-7.831,5.588)],.127,.163,"e5bd83","Kraft",CORE)
    for sign,(a,b,edge) in zip((-1,1),((-7.416,JAMB[0],-2.385),(JAMB[1],7.06,4.983))):
        zc=(FORE+BACK)*.5
        mid=(a+b)*.5
        w=b-a
        p.slab((mid,.133,zc),(w,.102,BACK-FORE),PALE,"Card",SHADOW)
        for k in range(10):
            p.slab((mid,.199,FORE+.318+.615*k),(w-.041,.041,.601),
                   ("eed098","f8d39e","f9ddad","ffe7bf")[k%4],"Kraft",CORE)
        book.block((mid,.027,zc),w,BACK-FORE,.192,role="Deck")
        book.block((mid,.026,4.099),w,1.26,.1,role="Deck")
        lo=edge-1.112
        hi=edge+1.112
        wall_bay(p,a,lo,FORE,max(1,round(lo-a)),11)
        wall_bay(p,hi,b,FORE,max(1,round(b-hi)),51)
        for x0,x1 in ((a,lo),(hi,b)):
            book.block(((x0+x1)/2,.122,FORE),x1-x0,.153,LIP)
        for s in (-1,1):
            x=edge+s*1.086
            column(p,(x,.201,FORE-.272),2.146,.163,SALT,False)
            p.slab((x,.241,FORE-.491),(.31,.231,.691),TEAL,"Card",SAND)
            book.block((x,.124,FORE-.29),.178,.175,2.189)
            # Recessed side leaves leave a completely clear door.
            rot=-s*76
            p.local((x,0,FORE),(0,rot,0))
            wall(p,-s*.466,1.174,-.058,.899,1.844,.054,"8ed3ce","Cellophane",BLUE_GREY)
            for j in range(2):
                wall(p,-s*.466,.275+j*1.853,-.091,.954,.093,.133,TEAL,"Card",SILL)
                wall(p,-s*(.054+.847*j),1.211,-.081,.062,1.911,.115,TEAL,"Card",BLUE_GREY)
            p.beam((-s*.819,.841,-.154),(-s*.819,1.433,-.154),.037,CORE)
            p.local()
            place=Vector((x,.223,FORE))+turn(0,rot,0)@Vector((-s*.457,0,-.05))
            book.block(place,.914,.067,1.791,rot)
        x=a if sign<0 else b
        p.local((x,0,zc),(0,-90*sign,0))
        depth=(BACK-FORE)/2
        wall_bay(p,-depth,depth,0,6,7)
        for j in range(3):
            column(p,((j-1)*2.65,.127,-.06),2.277,.216,BRIGHT,False)
        p.local()
        book.block((x,.132,zc),.211,BACK-FORE,LIP)
        p.local((0,0,BACK),(0,180,0))
        wall_bay(p,-b,-a,0,7 if sign<0 else 4,33)
        p.local()
        book.block((mid,.121,BACK),w,.216,LIP)
        side=JAMB[0] if sign<0 else JAMB[1]
        p.local((side,0,zc),(0,90*sign,0))
        for j in range(5):
            q=(j-2)*1.228
            glass(p,1.217,1.887,q,1.181,0,j+26,3,True,SHUTTER,j%2==1)
            wall(p,q,2.218,-.041,1.244,.343,.213,SALT,"Card",CORE)
            wall(p,q-.605,1.247,-.079,.109,2.34,.219,PUTTY,"Card",KRAFT)
        p.local()
        book.block((side,.129,zc),.211,BACK-FORE,LIP)
        stairs(book,book.part(f"Workroom{sign}Step"),(edge,.04,3.573),2.271,2,.733,.151,0,SALT,False)
        p.slab((edge,.162,4.511),(2.201,.068,.42),TEAL,"Card",CORE)
        book.block((edge,.079,4.511),2.176,.481,.109,role="Deck")
    stairs(book,book.part("SixWideSteps"),(THROAT,.048,3.342),2.603,9,3.35,1.232,0,SALT)
    stairs(book,book.part("ReverseFlight"),(THROAT,.039,13.573),2.604,9,3.226,1.241,180,SALT)
    p.slab((THROAT,.643,8.52),(2.664,1.276,3.663),CUT,"Corrugated",PUTTY)
    for i in range(7):
        p.slab((THROAT,1.289,6.946+.521*i),(2.596,.03,.509),"f5d4a2" if i%2 else "f4d6aa","Kraft",SAND)
    book.block((THROAT,.062,8.521),2.658,3.679,1.238,role="Deck")
    for j in range(2):
        x=JAMB[j]
        for z in (FORE-.222,BACK+.116):
            column(p,(x,.12,z),3.09,.266,BRIGHT,False)
            book.block((x,.126,z),.279,.32,2.337)
        handrail(p,(x,1.315,6.754),(x,1.315,10.286),.965,.807,TEAL)
        book.block((x,1.313,8.521),.111,3.663,.813,role="Rail")


def ribbon(p: Part,a: float,b: float,columns: int,main: bool) -> None:
    step=(b-a)/columns
    for i in range(columns):
        x=a+step*(i+.5)
        w=step*(.469 if abs(x)<3.2 else .571)
        d=1.626
        glass(p,step-.017,d,x,3.231,.133,i*7,2,True,OCEAN)
        wall(p,x,3.243,-.129,w,1.724,.34,SALT,"Card",CORE)
        if main:
            wall(p,x-.138,3.273,-.137,.022,1.51,.023,BRIGHT,"Card",CREAM)
        p.slab((x,4.132,.047),(step+.031,.061,.42),SALT,"Card",PALE)


def podium(book: Book) -> None:
    q=Vector((0,4.13,BACK))
    cover=book.part("OpenLaboratory",q)
    saddle=book.part("CrownJoint",(0,0,-3.112),parent=cover)
    top=book.part("UpperOffice",(0,BASE-4.13,-BACK+3.112),parent=saddle)
    gallery=book.part("HighBridge",(0,-BASE,0),parent=top)
    p=book.part("StonePaper",-q,parent=cover)
    for side in (-1,1):
        x=side*6.42
        p.beam((x,4.058,4.641),(x,4.058,10.915),.164,SALT)
        p.beam((x,4.065,6.988),(x,4.065,8.729),.217,TEAL)
        p.rod((x-.316,4.131,7.799),(x+.316,4.131,7.799),.129,CORE,"Gold",10)
    faculty_gallery(book,book.part("OutdoorStudy"),gallery,BASE,cover)
    for sign,(a,b,edge,n) in zip((-1,1),((-7.416,JAMB[0],-2.385,11),(JAMB[1],7.06,4.983,5))):
        for z in (FORE,BACK):
            main=z<7
            p.local((0,0,z),(0,0 if main else 180,0))
            if main:
                ribbon(p,a,b,n,True)
                canopy(p,edge,2.318,0)
            else:
                ribbon(p,-b,-a,n,False)
            p.local()
        x=a if sign<0 else b
        p.local((x,0,(FORE+BACK)*.5),(0,-90*sign,0))
        ribbon(p,-3.106,3.106,7,False)
        p.local()
        x=JAMB[0 if sign<0 else 1]
        wall(p,x,3.243,FORE-.267,.277,1.886,.45,BRIGHT,"Card",CORE)
        for j in range(3):
            p.slab(((a+b)*.5,2.357,5.636+2.123*j),(b-a,.113,.162),CORE,"Card",PALE)
    # Narrow top link above the open through-arch.
    for z in (FORE,BACK):
        p.local((THROAT,0,z),(0,0 if z<7 else 180,0))
        glass(p,2.793,.784,0,3.688,.017,16,11,False,PUTTY)
        wall(p,0,3.212,-.109,2.898,.131,.379,BRIGHT,"Card",KRAFT)
        p.local()
    for j in range(5):
        z=5.627+1.133*j
        p.beam((.116,3.589,z),(2.767,3.589,z),.169,SAPPHIRE)
        p.disc((THROAT,3.498,z),.132,.069,GOLD,"Lamplight",12)
    for j,frame in enumerate(SPINES):
        drawbridge(book,j,frame,top)


def workbench(p: Part,w: float,depth: float) -> None:
    for side in (-1,1):
        x=side*(w*.5-.104)
        d=depth*.5-.097
        p.stroke([(x,.84,-d),(x,.034,-d),(x,.034,d),(x,.84,d)],.081,NIGHT)
        p.beam((x,.141,-d),(x,.739,d),.037,TEAL)
    p.slab((0,.743,0),(w-.108,.092,depth-.123),TEAL,"Kraft",NAVY)
    p.slab((0,.849,0),(w,.121,depth),PAPER,"Kraft",KRAFT)
    p.slab((0,.919,0),(w-.273,.019,depth-.248),OCEAN,"Book",CORE)
    for j in range(6):
        p.slab((0,.931,(j-2.5)*(depth-.361)/6),(w-.31,.004,.007),POND,"Card",JADE)
    for j in range(19):
        p.slab(((j-9)*(w-.438)/18,.931,0),(.007,.004,depth-.288),POND,"Card",JADE)


def orrery(book: Book,at: Vector) -> None:
    p=book.part("Orbits",at)
    p.disc((0,.128,0),.536,.106,NAVY,"Card",24,edge=OCEAN)
    p.disc((0,.154,0),.486,.056,JADE,"Card",24,edge=CORE)
    p.rod((0,0,0),(0,.587,0),.071,CEDAR,n=8)
    p.disc((0,.643,0),.123,.246,GOLD,"Gold",9,edge=KRAFT)
    for j in range(9):
        p.local((0,.661,0),(0,j*40,0))
        p.cut([(.051,-.094),(.153,-.13),(.241,.024),(.166,.139),(.071,.148)],
              0,.021,GOLD,"Gold",SAND)
    p.local()
    for j in range(3):
        r=.335+j*.21
        y=.184+j*.05
        c=(MULBERRY,POND,PAPER)[j]
        node=book.part(f"Orbit{j}",(0,y,0),parent=p)
        node.ring((0,.015,0),r,.021,.029,CUT,"Gold",32)
        node.beam((0,0,0),(r,0,0),.034,KRAFT)
        node.rod((r,0,0),(r,.293,0),.017,TEAL,n=6)
        node.disc((r,.367,0),.092,.136,c,"Origami",8,edge=c)
        node.disc((r,.307,0),.114,.064,c,"Origami",8,edge=CORE)
        node.disc((r,.239,0),.071,.036,KRAFT,"Kraft",6)
        if j==2:
            node.local((r,.298,0),(-13,0,25))
            node.ring((0,0,0),.202,.069,.023,GOLD,"Gold",14)
    for i in range(2):
        d=book.part(f"OrbitPinion{i}",(-.576+.301*i,.062,-.378),parent=p)
        gear(d,.178-i*.036,10-i*2,CEDAR if i else GOLD,spokes=4)
    p.rod((-.646,.123,-.382),(-.646,.339,-.382),.037,RED,n=7)


def wind_vane(book: Book,at: Vector) -> None:
    p=book.part("Anemometer",at)
    p.disc((0,.071,0),.439,.092,NIGHT,"Card",16)
    p.disc((0,.093,0),.304,.026,TEAL,"Kraft",16)
    p.rod((0,.094,0),(0,.894,0),.041,KRAFT,n=6)
    for j in range(3):
        p.local(ZERO,(0,120*j,0))
        p.beam((.213,.082,.095),(0,.584,0),.043,SAND)
    p.local()
    blade=book.part("Windmill",(0,.865,-.067),parent=p)
    for j in range(6):
        blade.local(ZERO,(0,0,60*j))
        dye=(RED,"ff9b44",TEAL)[j%3]
        blade.cut([(0,.04),(.213,.264),(.161,.664),(-.133,.593)],0,.023,dye,"Origami",SAND,CREAM)
        curve=bezier((-.133,.593,0),(-.253,.568,-.192),(-.115,.261,-.318),(0,0,-.092),8)
        blade.band(curve,[Vector((.053,.311,-.029)).lerp(q,.021) for q in curve],(.014,0,.026),SALT,"Origami",CORE,dye)
    blade.local()
    blade.rod((0,0,-.192),(0,0,.101),.064,GOLD,"Gold",8)
    blade.oval((0,0,-.201),.067,.067,.044,RED,"Card",10,edge=PALE)


def rooms(book: Book) -> None:
    for i,(x,z,width) in enumerate(((-3.956,8.153,4.481),(4.991,8.581,2.841))):
        q=Vector((x,.212,z))
        desk=book.part(f"Workshop{i}",q)
        workbench(desk,width,1.63)
        book.block(q,width,1.632,1.879,role="Table")
        a=q+Y*.945
        if i==0:
            orrery(book,a)
            for j in (-1,1):
                desk.local((j*1.377,.939,-.091),(0,24*j,0))
                open_book(desk,.439,SUN if j<0 else RED)
                desk.local((j*1.903,.931,.53))
                table_lamp(desk)
                desk.local()
        else:
            wind_vane(book,a)
            for j in (-1,1):
                desk.local((j*.958,.953,-.246),(0,11*j,0))
                open_book(desk,.294,TEAL)
                desk.local()
        for j in (-1,1):
            t=q+Vector((j*(.963 if i==0 else .486),0,1.426))
            seat=book.part(f"HighChair{i}_{j}",t,(0,179+j*12,0))
            stool(seat,.621)
            book.block(t,.657,.556,1.143,role="Seat")
        p=book.part(f"Tools{i}",(x,.214,10.518))
        w=width*.49
        wall(p,0,1.096,-.018,2*w,1.739,.112,"599479","Punched",CORE)
        for shelf in range(2):
            h=.536+.771*shelf
            p.slab((0,h,-.19),(w*2,.113,.332),SAND,"Kraft",KRAFT)
            for j in range(9):
                xx=(j-4)*w*.219
                length=.419+.061*cos(i+j*1.78)
                c=(RED,TEAL,CREAM,GOLD,OCEAN,PALE)[(i+j+shelf*7)%6]
                p.rod((xx,h+.063,-.18),(xx,h+length,-.18),w*.073,c,"Kraft",9)
                p.disc((xx,h+length+.006,-.18),w*.033,.023,KRAFT,"Kraft",9)
                p.disc((xx,h+.216,-.18),w*.077,.068,PALE,"Card",9)
        book.block((x,.212,10.457),width,.414,1.862,role="Table")


def parterre(book: Book) -> None:
    rng=Random(1975)
    p=book.part("Convocation")
    p.flat([(-7.849,-1.983),(5.72,-2.302),(8.101,.676),(7.867,8.137),(-8.129,6.482)],
           .047,.068,"91b958","Kraft",CORE)
    for s in (-1,1):
        outer=bezier((s*6.169,.066,-1.529),(s*6.728,.066,2.377),(s*2.399,.066,2.55),(s*1.356,.066,3.557),23)
        inner=[q-X*(s*1.161) for q in outer]
        p.band(outer,inner,(0,-.041,0),SALT,"Kraft",SAND)
        p.band(outer,[q+X*s*.147 for q in outer],(0,-.076,0),PAPER,"Kraft",CORE)
        for d in (.096,.288,.521):
            a=bezier((s*(4.655+d),.073,-.353),(s*(4.461+d),.073,1.519),
                     (s*(1.194+d),.073,2.129),(s*(.566+d),.073,3.488),25)
            p.band(a,[q+X*s*.059 for q in a],(0,-.036,0),SAND,"Kraft",PUTTY)
    for j in range(-16,17):
        p.slab((j*.429,.049,-.883),(.412,.065,2.244),("e8c190","edc999","ffdda6")[j%3],"Kraft",SAND)
    p.slab((0,.096,-1.776),(13.781,.025,.077),CREAM,"Card",SILL)
    book.block((0,.017,-.848),13.879,2.201,.069,role="Deck")
    for i,(x,z) in enumerate(((-6.496,2.366),(6.746,2.532),(-6.446,12.287),(4.916,12.377))):
        flower_bed(book.part(f"Border{i}"),(x,.071,z),1.086,.583,("fba787","ffe080",CREAM,"b94833"),i*433,31)
        book.block((x,.045,z),1.946,.973,.458,role="Planter")
    for j,(x,z) in enumerate(((-5.278,2.849),(6.289,1.613),(-1.224,12.13),(3.886,12.731))):
        post=book.part(f"Parade{j}",(x,.062,z))
        lantern(post)
        book.block((x,.037,z),.219,.213,3.422,role="Trunk")
    for i,(x,z) in enumerate(((-5.637,11.643),(-5.687,-4.894),(4.923,13.842),(5.58,-4.933))):
        t=book.part(f"Study{i}",(x,.037,z),(0,180 if z<-2 else 0,0))
        bench(t,frame=OCEAN)
        book.block((x,0,z),2.082,.602,.953,role="Bench")
    for i,(x,z) in enumerate(((-11.457,-6.431),(-10.847,-11.826),(11.548,-10.823),(11.144,-4.986),
                               (11.736,3.126),(11.587,12.294),(5.288,15.386),(-7.236,15.554))):
        a=rng.uniform(1.16,1.44)
        wood=book.part(f"Pine{i}",(x,.04,z),(0,i*30,0),scale=(a,a,a))
        tree(wood,i*157,CYPRESS if i%3==0 else FROST,False)
        book.block((x,.057,z),.393,.418,3.77,role="Trunk")
    for i in range(34):
        q=Vector((rng.uniform(-7.846,-5.741),.107,rng.uniform(12.967,15.228)))
        tuft(p,q,rng.uniform(.271,.519),CYPRESS,i,4)


def make() -> None:
    book=Book("Innovation")
    axis=book.part("FacingEast",rot=(0,-90,0))
    lawn(book)
    parterre(book)
    foot(book)
    podium(book)
    rooms(book)
    mount(book)
    for part in book.parts[1:]:
        if part.parent is None:
            part.parent=axis
    book.save()

