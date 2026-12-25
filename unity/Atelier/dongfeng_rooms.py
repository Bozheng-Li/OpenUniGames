"""Objects within arm's reach on the design walk. Dimensions are local to each room."""
from __future__ import annotations

from math import cos, sin, tau

from campus_detail import canopy_tag
from campus_plan import Plot
from campus_rooms import Room
from craft import Book, Part, X, Y, Z, CUT, CREAM, GOLD, KRAFT, NAVY, PALE, RED, TEAL, CORE
from north_stock import DESK

IVORY="ffe9c2"
CORAL="d4523a"
LEMON="f7b947"
INK="273849"
MINT="68b8ae"
ROSE="dc4478"
PAPER=("de5942","ffb743","6ac2ad","418ca8","e0587b","eda077")


def title(r: Room, key: str, span=4.5, colour=NAVY) -> None:
    r.turn(0,0)
    canopy_tag(r.book,r.p,"Df"+key,(0,2.591,r.z-.297),span,.623,colour)
    for side in (-1,1):
        x=side*span*.351
        r.p.rod((x,2.871,r.z-.33),(x,3.557,r.z-.33),.019,INK,n=5)
    r.solid(0,r.z-.33,span,.101,.631,y=2.271)


def plinth(r: Room, x: float, z: float, width: float, depth: float,
           height: float, dye: str=NAVY) -> None:
    r.turn(x,z)
    p=r.p
    p.slab((0,.418,0),(width-.086,.83,depth-.092),dye,"Book")
    p.slab((0,.869,0),(width,.084,depth),IVORY,"Kraft",CORE)
    p.slab((0,.129,0),(width-.038,.154,depth-.049),INK)
    p.slab((0,.657,-depth/2+.027),(.855,.19,.055),CREAM,"Book",GOLD)
    for j in range(3):
        p.slab((-.085,.697-.042*j,-depth/2-.005),(.47+.11*(j%2),.016,.012),dye)
    r.solid(0,0,width,depth,height,"Table")


def fan(r: Room) -> None:
    """The axle stays fixed while the folded vanes spin on a separate pivot."""
    p=r.p
    plinth(r,0,1.17,2.51,1.47,3.26,TEAL)
    p.disc((0,.993,.208),.481,.081,KRAFT,"Kraft",16)
    p.rod((0,.967,.208),(0,2.101,.208),.122,LEMON,n=9,top=.074)
    p.rod((0,2.101,-.354),(0,2.101,.309),.113,INK,n=12)
    wheel=r.book.part("DesignWheel",(0,2.101,1.03),parent=p)
    for j in range(12):
        t=tau*j/12
        v=X*cos(t)+Y*sin(t)
        w=Y*cos(t)-X*sin(t)
        tip=v*1.082+w*.044
        ridge=v*.767+w*.174-Z*.129
        base=v*.091
        far=v*.786+w*.405+Z*.072
        wheel.panel([base,tip,ridge],Z*.026,PAPER[j%6],"Origami",CUT)
        wheel.panel([base,ridge,far],Z*.021,PAPER[(j+1)%6],"Origami",GOLD)
        wheel.beam(base,ridge,.017,CREAM)
        wheel.oval(tip*.89-Z*.037,.027,.027,.017,CREAM,n=6)
    wheel.oval((0,0,-.169),.183,.183,.086,LEMON,"Gold",16,INK)
    wheel.oval((0,0,-.201),.084,.084,.033,CREAM,n=12)
    r.turn(0,0)


def folded_chair(p: Part, colour: str) -> None:
    """One zigzag sheet forms feet, seat and back."""
    spine=[(-.44,.926),(.38,.926),(-.361,1.493),(.346,1.552),(.469,2.281)]
    for j,((z,y),(u,h)) in enumerate(zip(spine,spine[1:])):
        p.panel([(-.415,y,z),(.415,y,z),(.415,h,u),(-.415,h,u)],
                (0,.038,-.022),colour if j%2 else LEMON,"Origami",IVORY)
        p.beam((-.42,y,z),(.42,y,z),.036,IVORY)
    for j in range(5):
        p.beam(((j-2)*.139,1.624,.335),((j-2)*.139,2.186,.434),.021,IVORY)


def lamp(p: Part, dye: str) -> None:
    p.disc((0,1.004,0),.355,.088,INK,n=14)
    p.rod((0,1.002,0),(0,1.781,0),.071,GOLD,"Gold")
    p.oval((0,1.661,-.161),.19,.198,.222,"fff3b2","Lamplight")
    for j in range(20):
        def vertex(k,top):
            a=tau*k/20
            radius=(.321 if top else .65)-.072*(k%2)
            return (cos(a)*radius,2.271 if top else 1.697,sin(a)*radius)
        p.panel([vertex(j,False),vertex(j,True),vertex(j+1,True),vertex(j+1,False)],
                (0,-.028,0),dye if j%2 else IVORY,"Origami",GOLD)


def show(r: Room) -> None:
    kinetic=r.site.room=="exhibit"
    title(r,"Exhibition" if kinetic else "Art",5.62,TEAL if kinetic else CORAL)
    if kinetic:
        fan(r)
    for side in (-1,1):
        for j in range(2):
            x=side*(3.667 if kinetic else 5.28)
            z=-2.06+4.4*j
            plinth(r,x,z,1.992,1.75,2.299,CORAL if j else NAVY)
            if (j==0)==(side<0):
                folded_chair(r.p,MINT if j else ROSE)
            else:
                lamp(r.p,ROSE if j else LEMON)
            if not kinetic:
                plinth(r,side*12.08,z,2.41,1.76,2.3,TEAL)
                folded_chair(r.p,PAPER[j+1])
        x=side*(r.x-.34)
        for j in range(5):
            z=(j-2)*1.992
            r.turn(x,z,side*90)
            p=r.p
            p.slab((0,1.72,0),(1.75,2.25,.133),INK,"Book")
            p.slab((0,1.72,-.086),(1.62,2.092,.03),PALE)
            for k in range(4):
                p.oval((.345*cos(k+j),1.76+.368*sin(k*2+j),-.129-.025*k),
                       .312,.441,.018,PAPER[(j+k)%6],"Book",12)
            r.solid(0,-.048,1.75,.273,2.847)
        if not kinetic:
            for j in (-1,1):
                r.shelf(side*17,j*2.2,3.18,side*90,5)
    r.turn(0,0)


def bridge_study(r: Room) -> None:
    plinth(r,0,1.19,7.91,2.7,2.56)
    p=r.p
    for side in (-1,1):
        for j in (-1,1):
            p.slab((side*3.25,1.222,j*.73),(.338,.614,.338),TEAL)
    p.slab((0,1.582,0),(7.43,.131,1.726),KRAFT,"Kraft",CORE)
    for side in (-1,1):
        z=side*.789
        for j in range(8):
            x=(j-4)*.902
            p.beam((x,1.64,z),(x+.451,2.413,z),.084,CORAL)
            p.beam((x+.451,2.413,z),(x+.902,1.64,z),.084,CORAL)
            p.beam((x+.451,2.413,z),(x+.451,2.413,0),.069,GOLD)
        p.beam((-3.156,2.419,z),(3.156,2.419,z),.124,RED)
    for side in (-1,1):
        for j in (-1,1):
            r.table(side*8,j*2.379,3.27,"desk")
            r.chair(side*8,j*2.379-.967,180)


def model_studio(r: Room) -> None:
    title(r,"Studio",4.32,TEAL)
    plinth(r,0,.91,5.62,3.72,2.244,TEAL)
    p=r.p
    p.slab((0,.943,0),(5.37,.049,3.53),"afc776","Leaf",CORE)
    p.slab((0,.984,1.25),(5.3,.033,.375),INK)
    p.slab((0,.986,-.663),(.462,.033,2.168),PALE)
    # A model within the model, down to the twin drums and the small bridge.
    for side in (-1,1):
        p.rod((side*.226,.989,-.419),(side*.226,2.036,-.419),.064,"ff9988",n=8)
        for j in range(5):
            u=side*.42
            v=-1.549+.236*j
            p.rod((u,.971,v),(u,1.138,v),.015,KRAFT)
            p.disc((u,1.19,v),.091,.113,"468f4e","Leaf",n=7)
    for j in range(4):
        z=-1.256+j*.605
        p.slab((-1.997,1.165,z),(.696,.387,.32),CORAL,"Card")
        p.slab((-1.997,1.388,z),(.771,.059,.38),IVORY)
    for i in range(3):
        z=-.187+i*.539
        h=(.956,.654,.745)[i]
        p.slab((.15,.97+h*.5,z),(1.43,h,.38),(CORAL,TEAL,LEMON)[i])
        for j in range(6):
            p.slab((.15,1+j*h/6,z),(1.455,.038,.411),IVORY,"Card",CUT)
    p.disc((1.829,.995,-.349),.537,.025,RED,n=24,depth=1.144)
    p.disc((1.829,1.005,-.349),.434,.01,"529461",n=24,depth=1.026)
    p.slab((.594,1.174,1.334),(.095,.064,.743),ROSE)
    for j in (-1,1):
        p.slab((.594,1.056,1.334+j*.314),(.085,.18,.081),CREAM)
        for k in range(3):
            r.table(j*6.11,-3.32+3.187*k,3.82,"desk")
            r.chair(j*6.11,-4.286+3.187*k,180)
        r.shelf(j*(r.x-.39),0,4.2,j*90)


def easel(r: Room, x: float, z: float, angle: float, k: int) -> None:
    r.turn(x,z,angle)
    p=r.p
    for side in (-1,1):
        p.beam((side*.549,.016,-.271),(side*.157,2.378,.088),.062,KRAFT)
    p.beam((0,.016,.55),(0,2.348,.098),.058,KRAFT)
    p.slab((0,.87,-.151),(1.474,.079,.327),KRAFT)
    p.slab((0,1.472,-.133),(1.19,1.136,.076),IVORY,"Kraft")
    p.oval((.336,1.738,-.176),.129,.129,.023,LEMON)
    for j in range(3):
        h=1.167+.181*sin(k+j)
        p.cut([(-.506,1.035),(.506,1.035),(.506,h),(.22,h+.271),(-.317,h+.106),(-.506,h)],
              -.183-.019*j,.018,PAPER[(k+j)%6],"Origami")
    r.solid(0,.12,1.47,1.07,2.38)


def workshop(r: Room) -> None:
    press=r.site.room=="print"
    if press:
        title(r,"Press",3.61,CORAL)
        plinth(r,0,.54,3.07,2.014,2.424,TEAL)
        p=r.p
        p.slab((0,1.148,0),(2.68,.231,1.791),INK)
        p.slab((0,1.272,0),(1.814,.024,1.726),CREAM)
        p.slab((0,1.303,-.438),(1.529,.032,.63),CORAL,"Book")
        for sign in (-1,1):
            p.slab((1.119*sign,1.636,0),(.131,.987,.672),TEAL)
            p.rod((1.119*sign,1.91,0),(1.119*sign,2.253,0),.057,GOLD)
            p.slab((1.119*sign,2.25,0),(.48,.071,.091),CORAL)
        p.rod((-1.081,1.656,.218),(1.081,1.656,.218),.387,CORAL,"Kraft",18)
        p.rod((-1.408,1.656,.218),(1.412,1.656,.218),.116,KRAFT,"Kraft",12)
        p.local((1.371,1.656,.218),(0,0,90))
        p.ring((0,0,0),.531,.069,.073,INK,n=18)
        for j in range(6):
            a=j*tau/6
            p.beam((0,0,0),(.51*cos(a),0,.51*sin(a)),.052,NAVY)
    else:
        plinth(r,0,1.054,2.37,1.752,2.23)
        p=r.p
        p.slab((-.35,1.261,0),(.619,.695,.619),CREAM,"Card",CORE)
        p.rod((.421,.939,.196),(.421,1.983,.196),.329,CREAM,"Card",14)
        p.rod((.375,.937,-.409),(.375,1.756,-.409),.334,PALE,"Kraft",9,.012)
        p.rod((-.355,1.622,0),(-.355,2.161,0),.299,PALE,"Kraft",4,.016)
    for sign in (-1,1):
        for j in range(3):
            easel(r,sign*4.49,-2.47+j*2.625,sign*(-34+22*j),j+(2 if sign==1 else 0))
            r.table(sign*8.637,-2.34+j*2.78,3.42,"desk")
            r.chair(sign*8.637,-3.254+j*2.78,180)


def lecture_hall(r: Room) -> None:
    p=r.p
    r.turn(0,0)
    z=r.z
    p.slab((0,.115,z-1.812),(14,.201,3.409),KRAFT,"Kraft",CORE)
    r.solid(0,z-1.812,14,3.409,.216,"Deck")
    p.slab((0,1.737,z-.188),(13.72,3,.213),NAVY,"Book")
    r.solid(0,z-.188,13.72,.232,3.214)
    p.slab((0,1.329,z-.356),(5.847,1.558,.094),IVORY,"Card")
    for k in range(7):
        x=(k-3)*.582
        h=.51+.447*cos(k*2.139)
        p.slab((x,.57+h*.5,z-.421),(.554,h,.064),PAPER[k%6])
    for side in (-1,1):
        for j in range(11):
            x=side*(3.462+j*.313)
            p.cut([(x-.239,.226),(x+.239,.226),(x+.216,3.171),(x-.209,3.171)],
                  z-.53-.057*(j%2),.104,"9f302c" if j%2 else RED,"Origami",GOLD)
        r.solid(side*5.012,z-.501,3.657,.451,3.16)
        for j in range(5):
            for k in range(4):
                r.chair(side*(1.45+1.176*j),1.601-1.53*k,180)
        r.turn(0,0)
    title(r,"Stage",4.19,CORAL)


def atrium(r: Room) -> None:
    p=r.p
    title(r,"Atrium",4.3,CORAL)
    for j in range(6):
        r.turn(0,0)
        p.ring((0,.027+j*.003,0),2.688-j*.365,.141,.015,PAPER[j],n=32)
    for side in (-1,1):
        for m in range(3):
            x=side*(6.371+m*5.5)
            r.turn(x,0)
            for k in (-1,1):
                p.slab((0,1.75,k*3.734),(.503,3.5,.563),IVORY,"Kraft",CORE)
                r.solid(0,k*3.734,.503,.563,3.5)
            for j in range(3):
                easel(r,x,(j-1)*2.37,side*(13*j-38),j+m)
        for j in range(3):
            r.table(side*(5.58+j*4.912),-6.096,2.798,"lamp")
            r.chair(side*(5.58+j*4.912),-5.131)
    r.turn(0,0)


def teaching(r: Room) -> None:
    r.classroom()
    p=r.p
    for side in (-1,1):
        x=side*r.x*.53
        r.turn(0,0)
        for j in range(4):
            w=.878+.239*sin(j)
            y=1.928-.176*j
            p.slab((x-.21,y,r.z-.141),(w,.024,.039),CREAM)
        if r.site.room=="class":
            # A second pair of desk banks, leaving the centre aisle open.
            for j in range(max(1,int((2*r.z-2.25)/2.54))):
                z=-r.z+1.997+2.54*j
                r.table(side*2.778,z,2.186,"desk")
                r.chair(side*2.778,z-.903,180)
        else:
            for j in (-1,1):
                r.shelf(side*(r.x-.39),j*2.71,3.372,90*side,4)
    r.turn(0,0)


def waiting_room(r: Room) -> None:
    for side in (-1,1):
        r.shelf(6.45*side,r.z-.367,3.826,rows=5)
        r.table(3.423*side,1.04,3.176,"screen")
        r.chair(3.423*side,1.997)
        for i in range(5):
            r.chair((i*1.061+2.236)*side,-2.476,180)
    r.turn(0,0)
    r.p.slab((0,1.777,r.z-.286),(2.87,2.85,.146),TEAL,"Book")
    for w,h in ((.463,1.917),(1.917,.463)):
        r.p.slab((0,1.773,r.z-.379),(w,h,.079),CREAM)
    r.solid(0,r.z-.287,2.87,.296,3.215)


def tripod(p: Part, film: bool) -> None:
    """A pair of reels, or a pleated bellows, above a walnut tripod."""
    for i in range(3):
        t=tau*i/3
        foot=X*(.7*sin(t))+Z*(.7*cos(t))
        p.beam(foot,foot*.24+Y*1.417,.099,KRAFT,"Kraft")
        p.beam(foot*.421+Y*1.082,foot*.2+Y*1.434,.065,LEMON)
        p.disc(foot+Y*.073,.098,.072,INK,n=7)
    p.disc((0,1.452,0),.281,.112,INK,n=10)
    p.slab((0,1.506,0),(.74,.108,.866),KRAFT,"Kraft",CORE)
    if film:
        p.slab((0,1.901,.043),(.784,.698,.892),INK)
        for x in (-.311,.311):
            p.oval((x,2.488,-.207),.339,.339,.53,INK,n=24)
            p.oval((x,2.488,-.24),.294,.294,.058,IVORY,n=24,edge=LEMON)
            for i in range(5):
                t=tau*i/5
                p.oval((x+.189*cos(t),2.488+.189*sin(t),-.259),.066,.066,.023,INK,n=8)
            p.oval((x,2.488,-.281),.069,.069,.057,LEMON,n=8)
        face=-.398
        p.rod((.317,1.83,.348),(.646,1.346,.48),.041,INK,n=8)
    else:
        p.slab((0,1.946,.319),(.944,.822,.322),KRAFT,"Kraft")
        p.slab((0,2.394,.276),(.308,.139,.293),INK)
        for j in range(8):
            side=.838-j*.041
            p.slab((0,1.934,.124-j*.079),(side,side*.884,.083),
                   "552f2d" if j%2 else "94503c","Origami")
        face=-.532
        p.slab((0,1.945,face),(.602,.582,.091),INK)
    for j,(r,dye) in enumerate(((.241,LEMON),(.202,INK),(.16,LEMON),(.127,INK),(.089,"397284"))):
        p.oval((0,1.91,face-.091*(j+1)),r,r,.099,dye,n=16)
    p.oval((-.028,1.949,face-.474),.025,.025,.023,CREAM,n=7)


def cameras(r: Room) -> None:
    title(r,"Cameras",5.27,INK)
    models={}
    for side in (-1,1):
        for j in range(4):
            film=(j+(side>0))%2==0
            x,z=side*3.2,-8.35+j*4.82
            yaw=side*(38+7*j)
            name=f"Tripod_{'E' if side>0 else 'W'}{j}"
            if film not in models:
                obj=models[film]=r.book.part(name,(x,0,z),(0,yaw,0),parent=r.p)
                tripod(obj,film)
            else:
                r.book.link(models[film],name,(x,0,z),(0,yaw,0),parent=r.p)
            r.turn(x,z,yaw)
            r.solid(0,-.13,1.473,1.65,2.842 if film else 2.47,"Table")
            plinth(r,side*8.19,z,2.82,1.79,2.33,CORAL if film else INK)
            if film:
                lamp(r.p,MINT)
            else:
                folded_chair(r.p,ROSE)
    plinth(r,0,9.47,8.87,2.21,1.895,TEAL)
    p=r.p
    for i in range(7):
        x=(i-3)*1.184
        h=.645+.06*(i%3)
        p.slab((x,.91+h*.5,0),(.935,h,.589),INK if i%2 else KRAFT)
        p.slab((x,.958+h,0),(.36,.135,.387),INK)
        for j,radius in enumerate((.277,.198,.156,.098)):
            p.oval((x,.91+h*.46,-.37-j*.086),radius,radius,.089,(LEMON,INK,IVORY,INK)[j],n=16)
    r.turn(0,0)


def lunch(r: Room) -> None:
    """Leave an open aisle between the dim sum and dessert tables."""
    r.canteen()
    p=r.p
    for side in (-1,1):
        r.table(side*2.93,-1.62,2.45,"dining")
        r.turn(side*2.93,-1.62)
        if r.site.id=="CanteenTwo":
            # Mung bean soup and strips of tangerine peel.
            p.rod((0,DESK,0),(0,DESK+.384,0),.251,INK,n=18,top=.386)
            p.disc((0,DESK+.393,0),.348,.011,"92a24a","Card",18)
            for j in range(7):
                t=tau*j/7
                x,z=.188*cos(t),.19*sin(t)
                p.beam((x,DESK+.407,z),(x-.117*sin(t),DESK+.409,z+.105*cos(t)),.039,CORAL)
            p.beam((0,DESK+.37,0),(.429,DESK+.813,.198),.038,IVORY)
        else:
            # A stack of bamboo steamers with three paper dumplings.
            for j in range(3):
                y=DESK+.144*j
                p.disc((0,y+.132,0),.365,.131,KRAFT,"Kraft",18,edge="dd8e43")
                p.ring((0,y+.147,0),.367,.034,.043,LEMON,n=18)
            p.disc((0,DESK+.428,0),.324,.008,CREAM,"Card",18)
            for j in range(3):
                t=tau*j/3
                x,z=.158*cos(t),.158*sin(t)
                p.rod((x,DESK+.429,z),(x,DESK+.543,z),.113,IVORY,"Origami",9,.093)
                for i in range(6):
                    u=tau*i/6
                    p.beam((x+.089*cos(u),DESK+.517,z+.089*sin(u)),
                           (x,DESK+.598,z),.035,CREAM,"Origami")
        for j in (-1,1):
            r.chair(side*2.93,-1.62+j*.969,180 if j<0 else 0)


def furnish(book: Book, s: Plot, root: Part) -> None:
    r=Room(book,s,root)
    r.mat()
    if s.room=="stacks":
        r.library()
        r.shelf(0,r.z-.341,5.97,rows=5)
        title(r,"Stacks",5.37)
    elif s.room=="lounge":
        r.lounge()
        for side in (-1,1):
            for j in range(2):
                r.table(side*3.67,-1.477+j*2.713,2.529,"desk")
                r.chair(side*3.67,-2.392+j*2.713,180)
    elif s.room=="canteen":
        lunch(r)
    else:
        rooms={"sketch":workshop, "print":workshop,
               "design":show, "exhibit":show, "truss":bridge_study, "model":model_studio,
               "atrium":atrium, "class":teaching, "studio":teaching, "theatre":lecture_hall, "cameras":cameras,
               "clinic":waiting_room}
        rooms[s.room](r)
