"""West playing fields. Full-size doors and furniture, compressed running lengths.

The swimmers' hall uses a roof truss attached to two counterfolds. Nothing is printed on a
screen-facing card. The eight racing lanes, short practice pool and adjacent decks are cut
out of the same layered model, above independent water volumes.
"""
from __future__ import annotations

from math import ceil,cos,sin,pi,tau,radians,degrees,atan2
from random import Random
from craft import Book,Part,P,Vector,X,Y,Z,turn,arc,bezier,tint
from craft import CREAM,NAVY,TEAL,INK,CORE,CUT,SHADOW,RED,LEAF,PALE,SUN,GOLD,MINT,KRAFT
from joinery import wall,arc_frame,glass,column,arch,stairs,SAND,PUTTY,SHUTTER,SILL,BLUE_GREY
from fixtures import handrail,bench,bicycle
from lettering import capitals,mail_plane
from stadium import posts,rules,FRESH,RUBBER,STRETCH,BLUE,MOSS
from west_faculty import Folio,entry,faculty_stair,DECK,PITCH,OCEAN,FOAM
from xiasha import MEASURE as M

SKY="52b8d9"
AQUA="75dad6"
TILE="e7d4b7"
REDDISH="c84138"
PALM="558554"
BOAT="dd6c36"
BLUE_TILE="3e79a1"
IVORY="eff5e9"
POOL="267b9d"
GLAZE="397e8e"
COPPER="c98b51"
AGATE="2c776a"
VIOLET="895d88"


def basin(book: Book,name: str,at: P,w: float,d: float,lanes: int) -> None:
    p=book.part(name,at)
    book.block(at,w+.034,d+.045,2.48,role="Water")
    p.slab((0,.057,0),(w,.082,d),AQUA,"Card",OCEAN)
    for i in range(lanes*6-1):
        p.slab((0,.104,(i+1)*d/(lanes*6)-d*.5),(w,.012,.011),"8ee7de")
    for i in range(ceil(w/.381)):
        p.slab(((i+.5)*w/ceil(w/.381)-w*.5,.104,0),(.012,.011,d),"65c4bb")
    for j in range(lanes):
        z=(j+.5)*d/lanes-d*.5
        p.slab((0,.119,z),(w-.843,.019,.058),NAVY)
        for s in (-1,1):
            p.slab((s*(w*.5-.401),.119,z),(.066,.021,.311),NAVY)
    for s in (-1,1):
        p.slab((0,.24,s*d*.5),(w+.129,.17,.146),IVORY,"Card",CORE)
        p.slab((s*w*.5,.24,0),(.139,.165,d+.164),CREAM,"Card",SILL)
    p.slab((0,.156,0),(w-.041,.022,d-.046),"9cefed","Cellophane")
    for row in range(lanes*2):
        z=(row+.5)*d/(2*lanes)-d*.5
        x=-w*.441+((row*3+5)%11)*w*.072
        p.flat([(x,.022+z),(x+.161,z+.096),(x+w*.119,z+.049),(x+w*.142,z-.045)],.176,.012,"d8fff2","Frost")
    for i in range(lanes-1):
        z=(i+1)*d/lanes-d*.5
        p.rod((-w*.5,.194,z),(w*.5,.194,z),.014,CUT,n=6)
        count=ceil(w/.24)
        for k in range(count):
            x=(k+.5)*w/count-w*.5
            dye=RED if k<5 or k>=count-5 else BLUE_TILE if i in (1,4,5) else TEAL
            if k%3==0:dye=CREAM
            p.rod((x-.092,.194,z),(x+.093,.194,z),.04,dye,"Origami",6)
    if lanes<5:return
    p=book.part("BlocksAndFlags",at)
    for j in range(lanes):
        z=(j+.5)*d/lanes-d*.5
        p.slab((-w*.5-.339,.342,z),(.529,.076,.533),OCEAN,"Card",SAND)
        p.slab((-w*.5-.33,.576,z),(.282,.421,.281),CREAM,"Card",SAND)
        p.slab((-w*.5-.233,.79,z),(.571,.09,.528),NAVY,"Card",FOAM)
        p.slab((-w*.5-.229,.842,z),(.561,.023,.51),SKY,"Card",SILL)
        p.local((-w*.5-.075,.574,z),(0,-90,0))
        capitals(p,str(j+1),(0,0,0),.196,NAVY)
        p.local()
    book.block(Vector(at)-X*(w*.5+.327),.572,d,.798,role="Bench")
    for s in (-1,1):
        x=s*(w*.5-1.776)
        for side in (-1,1):
            z=(d*.5+.206)*side
            p.rod((x,.317,z),(x,2.058,z),.031,OCEAN,n=7)
            p.rod((x,.31,z),(x,.389,z),.104,NAVY,n=8)
        p.beam((x,1.994,-d*.5-.211),(x,1.994,d*.5+.211),.017,CREAM)
        for j in range(18):
            z=(j+.5)*(d+.394)/18-d*.5-.197
            p.panel([(x,1.994,z-.149),(x,1.994,z+.149),(x+.093*s,1.703,z)],(.016,0,0),
                    (RED,GOLD,FRESH,BLUE_TILE,VIOLET)[(j+s)%5],"Origami",CORE)
    for side in (-1,1):
        z=side*(d*.5+.096)
        for j in range(2):
            x=w*.5-1.44+.56*j
            p.stroke(bezier((x,.36,z+.217*side),(x,1.086,z+.217*side),(x,1.12,z-.311*side),
                            (x,.125,z-.311*side)),.044,NAVY)
        p.beam((w*.5-1.44,.281,z-.311*side),(w*.5-.88,.281,z-.311*side),.069,OCEAN)



def high_windows(book: Book,hinges: Folio,a: P,b: P,index: int) -> None:
    """Upper glazing and external frames are attached to the two leaves of the roof."""
    width=(Vector(a)-Vector(b)).length
    count=round(width/2.72)
    for level in range(3):
        if level==0 and index in (1,5):continue
        p=book.part(f"Lockers{index}") if level==0 else hinges.cut(f"HighBay{index}_{level}",level==2)
        span,yaw=arc_frame(p,a,b)
        if level==0:book.block((Vector(a)+Vector(b))*.5+DECK*Y,span,.261,PITCH,yaw)
        y=DECK+level*PITCH
        module=span/count
        for i in range(count):
            x=(i+.5)*module-span*.5
            if level==0:
                wall(p,x,y+1.216,.031,module-.017,2.441,.214,FOAM,"Card",SILL)
                wall(p,x,y+.387,-.008,module-.017,.764,.067,BLUE_GREY,"Card",OCEAN)
                glass(p,module-.311,.995,x,y+1.597,-.071,8+i,3,False,TEAL,False)
                for j in range(5):
                    wall(p,x,y+.16+j*.099,-.051,module-.332,.022,.053,IVORY)
                # The reverse has separate vents, plaques and a narrow white locker door.
                wall(p,x,y+.228,.25,module-.13,.384,.045,BLUE_GREY,"Card",SAND,SHUTTER)
                for j in range(5):wall(p,x,y+.102+j*.057,.31,module-.312,.016,.011,CREAM,"Card",CUT,SKY)
                if i%3==0:
                    wall(p,x+.206,y+1.209,.256,.851,1.547,.068,TEAL,"Card",SILL,POOL)
                    wall(p,x+.438,y+1.293,.325,.232,.383,.027,AQUA,"Card",SAND,MINT)
                    wall(p,x-.054,y+1.072,.333,.087,.081,.044,GOLD,"Gold",CORE,GOLD)
            else:
                glass(p,module-.173,1.916,x,y+1.261,.053,i+level*7,4,True,CUT,level==1,.48)
                wall(p,x,y+.148,-.085,module,.304,.295,FOAM)
                wall(p,x,y+2.347,-.114,module,.31,.334,IVORY)
                p.slab((x,y+.339,-.147),(module-.111,.087,.458),CREAM,"Card",SAND)
                p.slab((x,y+1.209,.071),(module-.109,.035,.112),SHUTTER)
            beam=BLUE_GREY if level==0 else PUTTY
            p.slab((x-module*.5,y+1.25,.057),(.226,2.514,.75),beam,"Card",CORE)
            p.slab((x-module*.5,y+1.272,-.335),(.08,2.517,.104),CREAM,"Card",SAND)
        p.slab((0,y+2.457,-.052),(span+.079,.104,.757),POOL if level==0 else OCEAN,"Corrugated",SILL)
        p.local()


def trusses(hinges: Folio) -> None:
    top=DECK+PITCH*3
    p=hinges.cut("Clerestory",True)
    for k in range(10):
        x=(k-4.5)*2.721
        p.slab((x,top,.21),(.123,.256,11.532),IVORY,"Card",SAND)
        p.slab((x,top-.729,.21),(.056,.09,11.492),BLUE_GREY)
        for j in range(14):
            z=-5.49+j*.819
            p.stroke([(x,top-.085,z),(x,top-.717,z+.407),(x,top-.085,z+.821)],.043,IVORY)
        if k<9:
            for z in (-4.82,-1.436,1.617,5.21):
                p.beam((x,top-.708,z),(x+2.721,top-.708,z),.056,CREAM)
                p.beam((x,top-.708,z),(x+2.721,top-.017,z),.039,AGATE)
                p.beam((x+.431,top-.793,z),(x+2.085,top-.793,z),.078,CUT,"Window")
    for i in range(10):
        x=(i-5)*2.571
        def roof(u: float) -> float:
            return top+.381+.527*cos((2*u-1)*pi*.5)
        for j in range(2):
            a,b=x+1.2855*j,x+1.2855*(j+1)
            r,s=roof(i/10)+.374*j,roof((i+1)/10)+.374*(1-j)
            dye=("4b738a","6390a0")[j]
            p.panel([(a,r,-5.938),(b,s,-5.938),(b,s,6.42),(a,r,6.42)],(0,-.137,0),dye,"Corrugated",SILL,IVORY)
            for side in (-5.938,6.303):
                p.cut([(a,top),(b,top),(b,s-.09),(a,r-.09)],side,.119,BLUE_GREY,"Card",CORE)
                p.beam((a,r,side-.028),(b,s,side-.028),.086,CREAM)
            p.beam((a,r+.034,-5.968),(a,r+.034,6.421),.083,CUT if j else OCEAN)
            for k in range(3):
                x1=(a+b)*.5
                z=-4.29+k*3.21
                p.panel([(a+.127,r+(s-r)*.1+.025,z),(b-.127,s-(s-r)*.1+.025,z),
                         (b-.127,s-(s-r)*.1+.025,z+1.655),(a+.127,r+(s-r)*.1+.025,z+1.655)],
                        (0,-.031,0),SKY,"Frost",SILL)
    for side in (-1,1):
        p.slab((side*12.732,top+.185,.2),(.214,.338,12.259),OCEAN,"Card",CORE)
        p.slab((side*12.847,top+.33,.2),(.107,.132,12.392),CUT,"Card",SILL)


def lifeguard(book: Book) -> None:
    at=Vector((1.843,DECK,-3.011))
    p=book.part("Referee",at)
    for sign in (-1,1):
        x=sign*.264
        p.stroke([(x,0,-.366),(x,1.47,.072),(x,1.467,.368),(x,.037,.756)],.048,NAVY)
        p.rod((x,1.423,.299),(x,1.944,.277),.024,TEAL,n=7)
        for j in range(5):
            y=.252*(j+1)
            p.slab((0,y,-.346+.304*y),(.598,.054,.094),IVORY,"Card",CORE)
    p.slab((0,1.486,.201),(.671,.077,.56),RED,"Card",SILL)
    p.slab((0,1.852,.268),(.616,.281,.121),BOAT,"Kraft",SILL)
    book.block(at+Z*.19,.682,1.092,1.974)
    wheel=book.part("Exhibit",at+Y*.992-Z*.451)
    ring=book.part("Float",(0,0,0),(-90,0,0),parent=wheel)
    for i in range(8):
        ring.ring((0,.081,0),.453,.147,.158,REDDISH if i%2 else IVORY,"Card",8,i*45,(i+1)*45,edge=TILE)
    ring.ring((0,.013,0),.537,.021,.03,TEAL,"Kraft",48)
    for i in range(4):
        a=(i*2+.5)*pi/4
        ring.beam((.43*cos(a),0,.43*sin(a)),(.527*cos(a),0,.527*sin(a)),.033,CREAM)


import json as _json
from pathlib import Path as _LabelPath

_labels = _json.loads(_LabelPath(__file__).with_suffix(".zh.json").read_text(encoding="utf-8"))

def swimming() -> None:
    book=Book("Swimming")
    hinges=Folio(book,5.773,-5.36)
    corners=[(-12.25,0,-5.36),(-1.344,0,-5.36),(1.344,0,-5.36),(12.25,0,-5.36),
             (12.25,0,5.773),(1.344,0,5.773),(-1.344,0,5.773),(-12.25,0,5.773)]
    for i,(a,b) in enumerate(zip(corners,corners[1:]+corners[:1])):
        high_windows(book,hinges,a,b,i)
    trusses(hinges)
    entry(book,hinges,-5.36,5.773,-6.886,_labels["label_1"],POOL)
    basin(book,"MainWater",(-3.187,0,1.197),14.55,6.23,8)
    basin(book,"LearningWater",(8.336,0,1.036),5.376,4.081,3)
    surrounds=book.part("BathTiles")
    areas=[(-12.25,-5.36,12.25,-1.918),(-12.25,4.313,12.25,5.773),(-12.25,-1.918,-10.462,4.313),
           (4.086,-1.918,5.648,4.313),(5.648,-1.918,12.25,-1.003),(5.648,3.074,12.25,4.313),
           (11.024,-1.003,12.25,3.074)]
    for k,(left,south,right,north) in enumerate(areas):
        w,d=right-left,north-south
        x,z=(right+left)*.5,(south+north)*.5
        surrounds.slab((x,DECK*.422,z),(w,DECK*1.14,d),TILE,"Card",SILL)
        book.block((x,0,z),w,d,DECK,role="Deck")
        rng=Random(k)
        nx,nz=max(1,round(w/.622)),max(1,round(d/.611))
        for i in range(nx):
            for j in range(nz):
                dye=rng.choice((FOAM,CREAM,"f9efdd",PALE))
                surrounds.slab((left+(i+.5)*w/nx,.31,south+(j+.5)*d/nz),(w/nx-.017,.012,d/nz-.017),dye)
    lifeguard(book)
    faculty_stair(book,(-5.476,DECK,-4.221),-90,1.299,4.611,1)
    for i in range(2):
        p=book.part(f"Visitor{i}",(7.361+i*2.352,DECK,-4.287),(0,180,0))
        bench(p,POOL)
        book.block((7.361+i*2.352,DECK,-4.287),1.893,.514,.969,role="Bench")
    for side in (-1,1):
        p=book.part("PennantA" if side<0 else "PennantB",(side*8.312,.143,-6.313))
        p.rod((0,0,0),(0,4.716,0),.048,POOL,n=8)
        p.disc((0,.031,0),.234,.185,OCEAN,"Kraft",10)
        p.cut([(.037,4.641),(1.198,4.39),(.058,3.913)],0,.021,RED if side<0 else POOL,"Origami",CORE)
        mail_plane(p,(.39,4.349,-.021),.331)
        book.block((side*8.312,0,-6.313),.173,.187,4.756,role="Trunk")
    book.save()


def sports_gate(book: Book,z: float,r: float,y: float,color: str,kind: str) -> None:
    p=book.part("Access",(0,0,z))
    for s in (-1,1):
        x=s*(r+.122)
        p.slab((x,.219,.141),(.488,.431,.617),TILE,"Card",CORE)
        p.slab((x,1.467,.122),(.252,2.137,.32),color,"Corrugated",SAND)
        p.slab((x,1.333,-.058),(.106,2.124,.069),CREAM)
        p.beam((x,1.951,.107),(s*(r-.39),2.42,.071),.091,color)
        p.slab((x,2.919,.082),(.341,.173,.519),TEAL,"Card",SILL)
        book.block((x,.019,z+.14),.361,.447,2.963,role="Trunk")
    p=book.part('AccessFlap',(0,2.93,z+.132))
    p.local((0,-2.93,-.132))
    p.cut([(-r-.28,2.407),(r+.28,2.407),(r+.238,2.729),(r-.182,2.861),
           (.633,2.867),(0,2.971),(-.648,2.867),(-r+.17,2.867),(-r-.25,2.738)],
          -.196,.518,color,"Kraft",CORE,TEAL)
    p.slab((0,2.432,-.2),(r*2+.45,.045,.035),GOLD)
    book.part("Sign",(0,y-2.93,-.35),parent=p)
    p=book.part("ClockFrame",(1.994,.123,z+1.384))
    book.block((1.994,0,z+1.384),.964,.496,1.928,role="Table")
    if kind=="time":
        for s in (-1,1):
            p.stroke([(s*.328,0,-.154),(s*.327,.984,.04),(s*.317,0,.42)],.071,TEAL)
        p.oval((0,1.271,0),.616,.609,.098,NAVY,"Card",32,TILE)
        p.oval((0,1.271,-.03),.542,.533,.106,CREAM)
        for j in range(20):
            a=j*pi/10
            d=Vector((cos(a),sin(a),0))
            q=Vector((0,1.271,-.068))
            p.beam(q+d*(.368 if j%5==0 else .44),q+d*.498,.037 if j%5==0 else .016,RED if j%5==0 else NAVY)
        p.slab((0,1.958,.043),(.263,.17,.187),RED,"Card",GOLD)
        t=book.part("Exhibit",(1.994,1.394,z+1.285))
        t.oval((0,0,-.054),.083,.083,.162,GOLD,"Gold",12)
        t.cut([(-.051,-.116),(.034,-.116),(.033,.331),(0,.405),(-.03,.351)],-.029,.059,RED,"Origami",SAND)
    elif kind=="court":
        for s in (-1,1):
            x=.397*s
            p.slab((x,.647,.086),(.071,1.278,.167),NAVY)
            p.slab((x,.066,.093),(.245,.11,.421),TEAL)
        p.slab((0,.984,.064),(1.19,.726,.121),RED,"Card",SILL)
        capitals(p,"A",(-.337,1.513,.016),.211,NAVY)
        capitals(p,"B",(.337,1.513,.016),.211,NAVY)
        p.slab((0,1.338,.042),(1.129,.386,.064),TILE,"Card",SILL)
        for s in (-1,1):
            p.slab((s*.311,1.024,-.029),(.519,.497,.074),NAVY,"Card",SILL)
        capitals(p,"21",(-.31,1.017,-.09),.247,CREAM)
        capitals(p,"20",(.311,1.019,-.049),.252,CUT)
        t=book.part("Exhibit",(2.305,1.415,z+1.278))
        t.slab((0,-.27,.055),(.482,.489,.067),TEAL,"Card",CORE)
        capitals(t,"19",(0,-.273,-.031),.245,GOLD)
        t.local((0,0,.093),(180,0,0))
        capitals(t,"20",(0,.267,-.018),.261,CREAM)
        t.local()
        p.beam((-.535,1.293,-.089),(.536,1.293,-.089),.042,CUT)
    else:
        p.rod((0,0,0),(0,1.977,0),.044,NAVY,n=8)
        p.slab((0,.041,0),(.516,.076,.566),TEAL,"Card",TILE)
        p.disc((0,.91,0),.321,.047,TEAL,"Kraft",8)
        t=book.part("Exhibit",(1.994,1.988,z+1.384))
        t.beam((-.558,0,0),(.552,0,0),.065,GOLD)
        for s in (-1,1):
            t.cut([(.177,.044),(.196,.264),(.556,.357),(.463,.02)],.038*s,.029,RED,"Origami",CORE)
        t.cut([(-.742,.056),(-.313,.237),(-.346,.05),(-.308,-.121)],-.041,.091,POOL,"Card",CORE)
        t.disc((0,.099,0),.105,.173,GOLD,"Gold",9)


def fence(book: Book,p: Part,a: P|Vector,b: P|Vector,h: float=2.181,color: str=AGATE) -> None:
    a,b=Vector(a),Vector(b)
    w,yaw=arc_frame(p,a,b)
    n=ceil(w/2.48)
    for j in range(n+1):
        x=j*w/n-w*.5
        p.slab((x,h*.5,0),(.077,h,.074),color)
        p.slab((x,.123,0),(.118,.247,.122),SILL,"Card",CORE)
        p.slab((x,h+.013,0),(.092,.049,.094),CREAM)
    for y in (.148,h*.5,h-.039):
        p.beam((-w*.5,y,0),(w*.5,y,0),.038,color)
    if w>2.4:
        for j in range(1,ceil(w/.278)):
            x=j*w/ceil(w/.278)-w*.5
            p.beam((x,.166,0),(x,h-.041,0),.011,color)
        for i in range(ceil(h/.301)):
            y=.191+(h-.233)*i/ceil(h/.301)
            p.beam((-w*.5,y,0),(w*.5,y,0),.011,color)
    p.local()
    book.block((a+b)*.5,w+.021,.092,h,yaw,"Rail")


def tower(book: Book,name: str,at: P,yaw: float,h: float) -> Part:
    p=book.part(name,at,(0,yaw,0))
    p.slab((0,.146,0),(.496,.282,.531),BLUE_GREY,"Card",SAND)
    p.rod((0,.24,0),(0,h,0),.107,IVORY,n=8,top=.058)
    for s in (-1,1):
        p.stroke([(s*.22,.171,0),(s*.081,1.34,0),(0,h-1.199,0),(s*.773,h,.062)],.037,BLUE_GREY)
    p.slab((0,h,.031),(2.185,.132,.156),TEAL,"Card",SAND)
    for k in range(4):
        for j in range(2):
            p.local(((k-1.5)*.501,h+.427*j-.178,-.127),(-32,0,0))
            p.cut([(-.191,-.148),(.191,-.148),(.214,.16),(-.201,.16)],-.163,.22,BLUE_GREY,"Card",OCEAN)
            p.oval((0,0,-.183),.165,.112,.037,CREAM,"Window",12)
            p.local()
    book.block(at,.451,.461,h,role="Trunk")
    return p



def field_two() -> None:
    book=Book("FieldTwo")
    p=book.part("OvalInlay")
    half=8.14
    def oval(radius: float,y: float) -> list[Vector]:
        return arc((0,y,half),radius,56,0,180)+arc((0,y,-half),radius,56,180,360)
    def curve(radius: float,w: float,y: float,dye: str) -> None:
        a,b=oval(radius,y),oval(radius-w,y)
        p.band(a+a[:1],b+b[:1],(0,-.018,0),dye,"Card",dye)
    p.panel(oval(10.578,.079),(0,-.134,0),POOL,"Kraft",SILL)
    p.panel(oval(10.434,.089),(0,-.082,0),SKY,"Card",POOL)
    p.panel(oval(9.441,.103),(0,-.08,0),RUBBER,"Kraft",SILL)
    for i in range(6):
        r=5.122+i*.711
        curve(r+.711,.711,.116,"c74936" if i%2 else "c74538")
    for i in range(7):curve(5.143+i*.711,.029,.131,IVORY)
    for s in (-1,1):
        for j in range(6):
            w=5.44+.711*j
            p.slab((w*s,.137,-7.887),(.711,.021,.109),CREAM)
            p.local((w*s,.162,-8.426),(90,0,0))
            capitals(p,str(j+1),(0,0,0),.378,IVORY)
            p.local()
            for k in range(29):
                p.slab((s*w,.131,-7.19+.473*k),(.045,.018,.128),tint(RUBBER,.152))
        points=[(.177*s,-9.847),(3.761*s,-9.847),(3.754*s,-10.865),
                (2.676*s,-11.924),(1.734*s,-12.629),(.198*s,-10.337)]
        p.flat(points,.142,.031,PUTTY,"Kraft",IVORY,CORE)
        rng=Random(s*11)
        for i in range(74):
            x=rng.uniform(.478,3.486)
            z=-rng.uniform(9.891,9.89+min(2.312,x*1.261,(4.684-x)*.714))
            p.disc((s*x,.149,z),rng.uniform(.022,.074),.021,SAND if i%3 else CREAM,"Kraft",5)
    for i in range(19):
        p.slab((0,.129,(i-9)*.957),(9.925,.082,.958),MOSS if i%2 else "92bc44","Kraft",PALM)
    p.local((0,0,0),(0,-90,0))
    rules(p,.186,18.072,9.623,CREAM)
    p.local()
    for side in (-1,1):
        goal=book.part(f"TallPosts{side}",(0,.171,side*9.023),(0,90-90*side,0))
        posts(goal,2.481)
        book.block((0,.12,side*9.624),3.29,1.04,2.143,role="Rail")
        for j in (-1,1):
            q=book.part(f"Practice{j}_{side}",(side*4.736,.164,j*4.249),(0,side*90,0))
            posts(q,1.151)
            book.block((side*4.832,.167,j*4.249),.465,1.431,1.005,role="Rail")
        for i in range(4):
            for j in (-1,1):
                x=side*(8.996-i*.566)
                z=j*(8.652+i*.319)
                p.slab((x,.148,z),(.061,.017,.361),GOLD)
    book.block((0,0,0),20.86,16.267,.14,role="Deck")
    book.block((0,.012,0),9.885,18.192,.153,role="Deck")
    for side in (-1,1):
        for i in range(10):
            wide=2*(10.396**2-(i+.51)**2)**.5
            book.block((0,0,(8.636+i)*side),wide,1.032,.132,role="Deck")
    # Alternating openings let runners leave to the north, the west gym, or the two streets.
    f=book.part("Bank")
    for s in (-1,1):
        for j in (-1,1):
            pts=arc((0,.022,j*half),10.642,5,0,79.946)
            pts=[Vector((s*v.x,v.y,j*half+(v.z-j*half)*j)) for v in pts]
            for a,b in zip(pts,pts[1:]):
                fence(book,f,a,b,2.07,TEAL)
            fence(book,f,(s*10.645,.022,j*half),(s*10.645,.022,j*1.155),2.071)
        for j in range(2):
            tower(book,f"Flood{s}_{j}",(s*10.639,.022,(j-.5)*14.248),s*90,7.9)
    # Rolled timing cable and reflectors at the gate to the running loop.
    sports_gate(book,-18.711,1.642,2.632,OCEAN,"time")
    for s in (-1,1):
        q=book.part(f"Timer{s}",(s*1.589,.134,-16.014))
        q.rod((0,0,0),(0,1.551,0),.051,BLUE_GREY,n=8)
        q.slab((0,1.355,0),(.225,.461,.206),TEAL,"Card",CORE)
        for j in range(2):q.oval((0,1.267+j*.173,-.147),.065,.067,.081,RED if j==0 else MINT,"Window",10)
        book.block((s*1.589,.13,-16.014),.192,.214,1.556,role="Trunk")
    book.save()



def hoop(book: Book,name: str,x: float,z: float,side: int,y: float,tall: float) -> None:
    at=Vector((x,y,z))
    yaw=90-90*side
    p=book.part(name,at,(0,yaw,0))
    p.slab((0,.141,.35),(.534,.282,.648),AGATE,"Kraft",CORE)
    p.stroke([(0,0,.44),(0,tall-.693,.273),(0,tall+.304,-.075)],.115,TEAL,"Card")
    for k in (-1,1):
        p.stroke([(0,tall-.661,.311),(k*.46,tall+.121,-.051),(k*.442,tall+.698,-.052)],.048,NAVY)
    p.cut([(-.656,tall-.088),(.659,tall-.088),(.659,tall+.716),(-.656,tall+.716)],-.109,.057,IVORY,"Frost",BLUE_GREY)
    for w,h,b,c in [(1.308,.793,-.082,IVORY),(.494,.371,.007,REDDISH)]:
        left=w*.5
        p.stroke([(-left,tall+b,-.126),(left,tall+b,-.126),(left,tall+b+h,-.126),
                  (-left,tall+b+h,-.126),(-left,tall+b,-.126)],.044,c)
    p.ring((0,tall,-.372),.221,.043,.03,RED,"Card",21)
    for j in range(9):
        a=j*tau/9
        p.stroke([(.193*cos(a),tall-.017,-.369+.192*sin(a)),(.102*cos(a+.186),tall-.221,-.365+.102*sin(a+.186)),
                  (.112*cos(a),tall-.314,-.367+.113*sin(a))],.011,CREAM)
    p.ring((0,tall-.237,-.369),.114,.012,.011,PALE,n=15)
    book.block(at+Z*(side*.33),.513,.529,tall+.17,role="Trunk")


def basketball(book: Book,p: Part,tag: str,x: float,z: float,w: float,d: float,color: str,rim: str,full: bool) -> None:
    y=.166
    p.local((x,0,z))
    a,b=w/2,d/2
    p.flat([(-a,-b),(a,-b),(a,b),(-a,b)],y-.027,.041,color,"Kraft",SILL)
    p.stroke([(-a,y,-b),(a,y,-b),(a,y,b),(-a,y,b),(-a,y,-b)],.039,IVORY,depth=.016,normal=Y)
    p.beam((-a,y,.01),(a,y,.01),.041,IVORY,depth=.022,normal=Y)
    p.ring((0,y,0),a*.236,.034,.039,IVORY,n=27)
    for s in (-1,1):
        k=s*(b-b*.322)
        p.slab((0,y-.019,(s*b+k)*.5),(a*.691,.017,b*.322),rim,"Card",SAND)
        p.stroke([(-a*.346,y,s*b),(-a*.346,y,k),(a*.346,y,k),(a*.346,y,s*b)],.031,IVORY,depth=.018,normal=Y)
        p.ring((0,y+.006,k),a*.348,.028,.03,IVORY,n=28)
        start=0 if s<0 else 180
        p.ring((0,y+.006,(b-.497)*s),a*.896,.031,.03,IVORY,"Card",27,start,start+180,ratio=.899)
        for j in (-1,1):
            p.beam((j*.891*a,y,s*b),(j*.891*a,y,s*(b-.536)),.038,IVORY,depth=.017,normal=Y)
        hoop(book,tag+str(s),x,z+s*(b-.081),s,.142,2.747 if full else 2.416)
    p.local()


def courts() -> None:
    book=Book("SouthSports")
    p=book.part("SouthSurface")
    p.flat([(-10.911,-6.93),(-10.086,-7.762),(10.12,-7.762),(10.88,-7.008),(10.887,7.433),
            (10.447,7.788),(-10.403,7.788),(-10.87,7.227)],.116,.169,"58a18b","Kraft",TILE)
    book.block((0,0,0),21.639,15.415,.141,role="Deck")
    for j,x in enumerate((-5.895,5.895)):
        basketball(book,p,f"Hoop{j}",x,0,7.449,12.487,POOL if j!=1 else "397e75",BOAT,True)
    f=book.part("SchoolFence")
    for s in (-1,1):
        x=10.521*s
        fence(book,f,(s*1.464,.108,-7.651),(x,.108,-7.651))
        fence(book,f,(s*1.56,.108,7.622),(x,.108,7.622))
        for j in range(2):
            z=-7.643+15.275*j
            fence(book,f,(x,.108,z),(x,.108,z*.221),2.107)
            tower(book,f"Lights{s}_{j}",(x,.114,z*.879),s*90+(j-.5)*33*s,6.113)
            # Horizontal grille modules rise above an underground car park along the south yard.
            q=book.part(f"Vents{s}_{j}",(s*(4.24+j*3.63),0,-7.639))
            q.slab((0,.528,.051),(1.291,1.027,.756),CREAM,"Corrugated",CORE)
            q.slab((0,1.026,.071),(1.471,.132,.937),FOAM,"Card",SILL)
            wall(q,0,.511,-.332,1.057,.689,.035,NAVY)
            for i in range(6):
                q.slab((0,.249+.106*i,-.356),(1.021,.039,.067),TEAL)
            book.block((s*(4.24+j*3.63),0,-7.639),1.26,.792,1.106)
    for n,s in enumerate((-1,1)):
        q=book.part(f"TimeOut{n}",(s*9.942,.133,2.87*s),(0,-s*90,0))
        bench(q)
        book.block((s*9.942,.13,2.87*s),.558,1.87,.873,role="Bench")
    sports_gate(book,-7.683,1.55,2.633,BOAT,"court")
    book.save()


def volleyball(book: Book,p: Part,x: float,z: float,w: float,d: float,n: int) -> None:
    p.local((x,0,z))
    p.slab((0,.119,0),(w,.047,d),"3493bd" if n%2 else BLUE_TILE)
    p.slab((0,.137,0),(w,.03,d*.332),BOAT if n<0 else RED)
    a,b=w*.499,d*.499
    p.stroke([(-a,.167,-b),(a,.167,-b),(a,.167,b),(-a,.167,b),(-a,.167,-b)],.029,IVORY,depth=.019,normal=Y)
    for s in (-1,1):
        p.beam((-a,.167,b*.331*s),(a,.167,b*.331*s),.031,IVORY,depth=.021,normal=Y)
        p.rod((a*s,.109,0),(a*s,2.133,0),.033,CREAM,n=6)
        book.block((x+a*s,.11,z),.087,.087,2.101,role="Trunk")
    for j in range(6):
        p.beam((-a,1.321+.132*j,0),(a,1.321+.132*j,0),.027 if j==5 else .011,IVORY if j==5 else NAVY)
    for j in range(19):
        v=a*(j/9-1)
        p.beam((v,1.316,0),(v,1.98,0),.012,NAVY)
    book.block((x,1.303,z),w,.039,.697,role="Rail")
    p.local()


def north() -> None:
    book=Book("NorthSports")
    p=book.part("Courts")
    p.slab((0,.027,0),(24.372,.194,10.386),"4ba891","Kraft",CORE)
    book.block((0,0,0),24.3,10.38,.143,role="Deck")
    for i,x in enumerate((-5.721,-1.866,2.843,6.442,9.96)):
        basketball(book,p,f"Blue{i}",x,1.963,3.346,5.381,"1d70a8" if i<2 else "398cbb","dc5958",False)
    for i,x in enumerate((-10.441,-7.293,-4.206,4.284,7.401,10.462)):
        volleyball(book,p,x,-2.817,2.513,3.666,i-3)
    p.local((-9.826,0,1.964),(0,-90,0))
    for i in range(7):
        p.slab(((i-3)*.762,.131,0),(.761,.033,3.557),PALM if i%2 else "58a144")
    rules(p,.171,5.283,3.377,CUT)
    p.local()
    f=book.part("GreenFence")
    for s in (-1,1):
        for x in (-11.994,-7.836):
            fence(book,f,(x,.143,1.948+2.993*s),(x,.143,1.948+.601*s),2.344)
        fence(book,f,(-11.994,.143,1.948+2.993*s),(-7.832,.143,1.948+2.993*s),2.344)
        small=book.part(f"Football{s}",(-9.826,.161,1.948+2.573*s),(0,90-90*s,0))
        posts(small,1.153)
        book.block((-9.826,.147,1.948+2.624*s),1.42,.473,1.115,role="Rail")
        fence(book,f,(1.38*s,.117,-5.117),(12.101*s,.117,-5.117),1.852)
        fence(book,f,(1.28*s,.137,5.111),((11.951 if s>0 else 7.578)*s,.117,5.111),1.843)
        tower(book,f"Lamp{s}",(11.913*s,.041,-4.837),s*122,5.886)
    sports_gate(book,-5.069,1.341,2.639,TEAL,"wind")
    book.save()


def make() -> None:
    swimming()
    field_two()
    courts()
    north()

