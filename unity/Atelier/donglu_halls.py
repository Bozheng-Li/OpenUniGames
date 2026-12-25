"""The red-and-white front of Huize, the examination halls and Donglu's teaching quarter."""
from __future__ import annotations

from dataclasses import replace
from itertools import pairwise
from math import cos, sin, tau

from campus_plan import GROUND, OPEN, Plan, Plot

# isort: split
from campus_detail import canopy_tag
from campus_facades import Stock, plaque, roof, shell
from craft import CORE, GOLD, NAVY, Book, Part
from donglu_arch import (
    BLUE,
    CINNABAR,
    JADE,
    LACQUER,
    QUARTZ,
    TILE,
    bracket,
    gateway,
    tiled,
)
from donglu_rooms import furnish
from north_stock import STOREY
from ynu_arch import IVY, LIME, SLATE, STONE, arch, column, hip
from ynu_halls import facade


def colours(s: Plot) -> Stock:
    if s.form=="huize":
        return Stock("af402e",QUARTZ,"573732",TILE,"892d23")
    if s.form in ("hall","cells","residence","courtHouse"):
        wall={"hall":"a63827","cells":"ebdabc","residence":"f0bd59","courtHouse":"bc5a3b"}[s.form]
        return Stock(wall,STONE,LACQUER,TILE,CINNABAR)
    if s.form=="science":
        return Stock("e5b574",LIME,"793f37","64575a","995345")
    seed=sum(map(ord,s.id))
    wall=("f2d4a3","d58156","eab57b","dda86e","deb38e","f5d8ab")[seed%6]
    if s.form in ("library","teaching","collection","reading","auditorium"):
        wall="c65e41" if s.form!="reading" else "e8c879"
    return Stock(wall,LIME,SLATE,("416474","a94b36","36665f")[seed%3],"8b4a33")


def lights(p: Part, x: float, z: float, w: float, low: float, high: float,
           shade: str, dye: str) -> None:
    """A recessed arched light with a fan transom and a white keystone."""
    mid=high-w*.55-.137
    p.slab((x,(low+high)/2,z+.112),(w+.183,high-low,.177),dye,"Window")
    arch(p,x,z,w,mid,high,.147,shade,.124)
    for side in (-1,1):
        p.slab((x+side*(w/2+.06),(low+mid)/2,z),(.135,mid-low,.171),LIME,"Kraft",CORE)
    p.slab((x,(low+mid)/2,z),(.061,mid-low,.088),QUARTZ)
    p.slab((x,mid,z),(w+.076,.074,.089),QUARTZ)
    p.slab((x,low,z),(w+.427,.133,.323),STONE,"Kraft",CORE)
    for j in range(1,4):
        a=j*tau/8
        p.beam((x,mid,z),(x+.496*w*cos(a),mid+.496*w*sin(a),z),.04,QUARTZ)


def huize(book: Book, s: Plot, root: Part, p: Part, base: float, ink: Stock) -> float:
    """Central four-column portico. The two projecting wings return on both elevations."""
    z=-s.d/2
    top=base+2*STOREY
    p.slab((0,(base+top)/2,0),(s.w,top-base,s.d),ink.paper,"Book",ink.shade)
    for side in (-1,1):
        # Bright quoins and alternating strips of ashlar on the end returns.
        for face in (-1,1):
            u=side*15.81
            f=face*(s.d/2+.707)
            root.slab((u,top*.5,f),(6.34,top,1.433),ink.paper,"Book",ink.shade)
            book.block((u,0,f),6.34,1.433,top,parent=root)
            for y,h,c in ((.369,.738,"ab9f90"),(.806,.22,STONE),(base,.242,LIME),
                          (base+STOREY,.208,QUARTZ),(top-.311,.328,LIME)):
                root.slab((u,y,f+face*.021),(6.461,h,1.591),c,"Kraft",CORE)
            for edge in (-1,1):
                for k in range(18):
                    w=.436 if k%2 else .644
                    p.slab((u+edge*(3.191-.5*w),1.097+k*.393,f+face*.722),
                           (w,.367,.196),STONE if k%3==0 else LIME,"Kraft",CORE)
            p.local((u,0,f+.766*face),(0,0 if face<0 else 180,0))
            for k in (-1,0,1):
                for j,(lo,hi) in enumerate(((1.119,base-.228),(base+.339,base+2.294),
                                            (base+2.868,top-.493))):
                    lights(p,k*1.584,-.14,1.119,lo,hi,ink.paper,("325775","307488","37586c")[j])
            p.local()
            p.slab((u,top+.188,f),(6.638,.379,1.97),LIME,"Kraft",CORE)
            p.slab((u,top+.493,f+face*.834),(6.576,.286,.211),QUARTZ,"Book",CORE)
            for j in range(-2,3):
                p.slab((u+j*1.27,top+.799,f+face*.834),(.308,.638,.319),LIME,"Kraft",CORE)
            p.slab((u,top+1.12,f+face*.834),(6.664,.147,.339),LIME,"Kraft",CORE)
        hip(p,u,top+.366,0,6.34,12.55,1.433,SLATE,.131)
        p.local((side*s.w*.5,0,0),(0,-90*side,0))
        for k in range(-2,3):
            for j in range(2):
                lights(p,k*1.87,-.16,1.241,base+.292+STOREY*j,base+2.316+STOREY*j,ink.paper,"3c687e")
        p.local()

    for face in (-1,1):
        p.local((0,0,face*s.d*.5),(0,0 if face<0 else 180,0))
        for j in range(2):
            y=base+STOREY*j
            p.slab((0,y,-.137),(25.41,.176,.339),QUARTZ,"Kraft",CORE)
            for k in range(-6,7):
                lights(p,k*1.934,-.206,1.274,y+.309,y+2.273,ink.paper,
                       ("305771","387685","3d677e")[(k+j)%3])
        for side in (-1,1):
            for i in range(6):
                p.slab((side*(5.667+i*1.286),.36,-.139),(1.262,.656,.234),"c1b09c","Kraft",CORE)
        p.local()
    hip(p,0,top,0,25.29,s.d,1.329,TILE)
    # The quatrefoil capitals sit just below the entablature.
    y=top+.044
    for j in range(4):
        u=(j-1.5)*3.473
        column(book,p,u,z-2.613,.086,y-.361,.444)
        for k in range(12):
            a=tau*k/12
            d=(cos(a),sin(a))
            p.blade((u+d[0]*.374,y-1.177,z-2.613+d[1]*.374),
                    (u+d[0]*.632,y-.619,z-2.613+d[1]*.632),
                    (-d[1]*.137,0,d[0]*.137),(d[0]*.09,0,d[1]*.09),STONE,"Kraft")
        for sign in (-1,1):
            p.oval((u+.439*sign,y-.588,z-3.113),.147,.144,.098,LIME,"Kraft",10)
    for sign in (-1,1):
        for j in range(3):
            x=sign*(6.725+2.15*j)
            p.slab((x,base+STOREY,z-.299),(.221,STOREY*2,.328),QUARTZ,"Kraft",CORE)
        p.slab((sign*3.477,base*.5,z-.264),(1.916,base-.18,.378),ink.paper,"Book")
        lights(p,sign*3.477,z-.582,1.43,.462,base-.121,ink.paper,"35556b")
        book.block((sign*3.477,0,z-.342),1.925,.686,base,parent=p)
    for at,w,h,dye in ((-.342,12.68,.391,STONE),(-.104,12.92,.177,LIME),
                       (.257,12.519,.58,QUARTZ),(.642,13.274,.223,LIME)):
        p.slab((0,y+at,z-1.619),(w,h,3.617),dye,"Kraft",CORE)
    for i in range(-17,18):
        p.slab((i*.356,y+.503,z-3.452),(.145,.141,.162),STONE,"Book")
    # A low triangular crown, cut out separately from the moulding.
    p.cut([(-6.547,y+.719),(0,y+2.731),(6.547,y+.719)],z-3.436,3.942,LIME,"Kraft",STONE)
    p.cut([(-5.15,y+.918),(0,y+2.489),(5.15,y+.918)],z-3.463,.048,"ddc8a6","Kraft")
    for side in (-1,1):
        p.panel([(0,y+2.727,z-3.67),(side*6.789,y+.686,z-3.67),
                 (side*6.789,y+.686,z+.66),(0,y+2.727,z+.66)],(0,-.143,0),SLATE,"Kraft",LIME)
        p.beam((0,y+2.531,z-3.573),(side*6.441,y+.603,z-3.573),.117,QUARTZ,"Kraft")
    canopy_tag(book,p,"DlHuize",(0,y+.018,z-3.596),8.337,.872,LACQUER)
    book.block((0,y-.52,z-1.619),12.74,3.639,1.294,parent=p)
    return top


def tabby(book: Book, root: Part) -> None:
    """A curled ginger cat lies just east of the belfry, clear of the path."""
    p=book.part("Tabby",(5.316,GROUND,-2.134),(0,32,0),parent=root)
    coat,stripe,cream="f59e37","b84a21","fff1c3"
    p.rod((-.39,.192,.056),(.23,.251,.08),.176,coat,"Origami",10,.257)
    p.rod((.23,.251,.08),(.488,.181,.065),.257,coat,"Origami",10,.163)
    for i in range(3):
        x=.075+i*.123
        p.cut([(x-.052,.436),(x,.251),(x+.051,.431),(x+.021,.48)],-.167,.242,stripe,"Book")
    for x in (-.49,-.233):
        p.rod((x,.08,-.195),(x-.009,.072,-.416),.087,cream,"Washi",8,.067)
    tail=[(.441,.154,.072),(.597,.131,-.071),(.614,.111,-.264),
          (.431,.097,-.361),(.174,.096,-.385),(-.059,.093,-.292)]
    for j,(a,b) in enumerate(pairwise(tail)):
        p.rod(a,b,.087,(coat,stripe,coat,stripe,cream)[j],"Origami",8,.079)
    p.local((-.311,.265,-.18))
    p.rod((0,.049,.167),(0,0,-.127),.234,coat,"Origami",10,.248)
    p.rod((0,0,-.127),(0,-.025,-.218),.247,coat,"Origami",10,.159)
    for side in (-1,1):
        x=side*.089
        p.cut([(x*.1,.134),(x*2.522,.322),(x*2.39,.043)],-.102,.179,coat,"Origami",stripe)
        p.cut([(x*.76,.139),(x*2.177,.253),(x*2.04,.107)],-.113,.025,"fd9981")
        p.oval((x*.71,-.076,-.237),.085,.062,.047,cream,"Washi",10)
        p.stroke([(x*.5,.056,-.226),(x,.024,-.229),(x*1.52,.041,-.226)],.019,NAVY)
        for j in range(2):
            p.beam((x,-.053-j*.033,-.244),(x*2.54,-.037-j*.071,-.23),.009,cream)
    p.cut([(-.041,-.037),(.041,-.037),(0,-.079)],-.262,.033,"763528")
    book.block((0,0,-.04),1.299,.834,.531,role="Planter",parent=p)


def tower(book: Book, s: Plot, p: Part) -> None:
    """Square grey water tower with red lights, an open belfry and a steel lantern."""
    p.slab((0,7.372,0),(4.276,14.744,4.276),"69757b","Kraft",SLATE)
    book.block((0,0,0),5.31,5.31,3.82,parent=p)
    book.block((0,3.82,0),4.37,4.37,11.22,parent=p)
    for y,h,w,c in ((.184,.368,5.79,STONE),(1.785,2.917,5.234,"b6a992"),
                    (3.32,.289,5.59,LIME),(3.516,.126,5.783,STONE),(3.667,.176,4.85,LIME),
                    (14.492,.31,4.69,STONE),(14.753,.225,4.965,LIME),(17.917,.312,5.034,STONE)):
        p.slab((0,y,0),(w,h,w),c,"Kraft",CORE)
    for yaw in range(0,360,90):
        p.local(rot=(0,yaw,0))
        p.slab((0,8.96,-2.137),(1.616,11.154,.182),QUARTZ,"Kraft",CORE)
        p.slab((0,1.449,-2.638),(1.69,2.152,.071),LACQUER,"Book")
        for sign in (-1,1):
            p.slab((sign*.372,1.443,-2.688),(.696,1.95,.071),CINNABAR,"Book",CORE)
            p.slab((sign*1.969,8.956,-2.14),(.251,11.043,.147),"929b99","Kraft")
        for j in range(6):
            h=4.641+j*1.752
            p.slab((0,h,-2.239),(1.13,1.336,.085),"4a4c55","Window")
            for k in (-1,0,1):
                p.slab((k*.56,h,-2.319),(.08,1.393,.123),LACQUER,"Kraft")
            for k in (-2,-1,0,1,2):
                p.slab((0,h+k*.322,-2.313),(1.099,.068,.104),CINNABAR,"Kraft")
            p.slab((0,h-.721,-2.301),(1.347,.113,.346),LIME,"Kraft")
        for k in (-1,0,1):
            arch(p,k*1.33,-2.242,1.063,16.844,17.778,.376,STONE,.089)
        for k in (-1.5,-.5,.5,1.5):
            p.slab((k*1.33,16.357,-2.042),(.289,2.982,.391),LIME,"Kraft",CORE)
        for j in range(4):
            a=1.741-j*.365
            b=a-.365
            y=18.629+j*.937
            p.beam((-a,y,-a),(a,y,-a),.078,SLATE,"Book")
            for sign in (-1,1):
                p.beam((a*sign,y,-a),(b*sign,y+.937,-b),.093,SLATE,"Kraft")
                p.beam((a*sign,y,-a),(-b*sign,y+.937,-b),.052,IVY)
    p.local()
    plaque(book,s,p,(0,2.867,-2.685),1.944,NAVY,.503)
    p.rod((0,15.467,0),(0,17.82,0),.531,"aa7336","Gold",12,.244)
    p.disc((0,15.568,0),.677,.158,GOLD,"Gold",16)
    hip(p,0,18.011,0,4.49,4.49,1.201,SLATE)
    p.rod((0,22.378,0),(0,23.91,0),.27,SLATE,"Kraft",8,.01)
    book.block((0,14.87,0),4.49,4.49,4.21,parent=p)
    tabby(book,p)


def verandah(book: Book, s: Plot, p: Part, base: float, top: float) -> None:
    """A five-bay lecture hall or a two-storey gallery, with a clear central passage."""
    z=-s.d/2
    hall=s.form=="hall"
    deep=2.16 if s.id=="Zhigong" else 1.54
    posts=5 if s.w>=15 else 3
    if s.w>21:
        posts=7
    span=(s.w-.779)/posts
    for i in range(posts+1):
        x=(i-posts/2)*span
        y=top+.106
        d=z-deep+.327
        p.rod((x,.071,d),(x,y,d),.198 if hall else .134,CINNABAR,"Book",12)
        p.disc((x,.287,d),.279,.262,"b9aba0","Kraft",8,edge=CORE)
        p.disc((x,.357,d),.241,.083,STONE,"Kraft",12)
        bracket(p,x,top-.535,d,.927 if hall else .761)
        book.block((x,.029,d),.447,.447,y,parent=p)
        if i==posts:
            continue
        u=x+span/2
        # Shoulder transoms, blue-green beams and gilt lozenges under the cornice.
        p.slab((u,top-.174,d),(span,.31,.273),JADE,"Book",IVY)
        for j in (-1,0,1):
            k=u+j*span*.247
            p.cut([(k-.224,top-.177),(k,top-.064),(k+.224,top-.177),(k,top-.283)],
                  d-.159,.053,GOLD,"Gold")
        if not hall:
            for h,thick,width,c in ((base,.222,deep,STONE),(base+.25,.104,.171,LACQUER),
                                    (base+.981,.122,.158,CINNABAR)):
                p.slab((u,h,z-deep+.144 if width<1 else z-deep/2),
                       (span,thick,width),c,"Kraft",CORE)
            for j in range(11):
                v=u+span*(j-5)/11
                p.slab((v,base+.57,z-deep+.136),(.059,.832,.067),LACQUER,"Kraft")
            continue
        if abs(u)<1:
            continue
        for side in (-1,1):
            for j in range(6):
                v=u+span*side*(.035+j*.078)
                p.slab((v,1.802,z-.189),(.051,2.021,.087),LACQUER,"Kraft")
            p.slab((u+side*span*.454,1.847,z-.167),(.146,2.914,.15),CINNABAR,"Book",CORE)
        for h in (.837,1.043,1.324,2.412,2.749):
            p.slab((u,h,z-.229),(span-.328,.051,.091),LACQUER,"Kraft")
    p.slab((0,top+.029,z-deep+.324),(s.w+.364,.177,.34),BLUE,"Kraft",GOLD)
    p.slab((0,top+.14,-deep/2),(s.w+.49,.188,s.d+deep+.41),LACQUER,"Kraft",CORE)
    book.block((0,base-.153,z-deep*.5),s.w,deep,.363,parent=p)
    if hall:
        # Zhigong has a single gabled roof with a low rolled apron at the front.
        tiled(p,0,top+.29,-deep*.48,s.w+1.661,s.d+deep+1.448,2.785 if s.w>16 else 2.16,TILE,.29)
        for j in range(-posts,posts+1):
            if abs(j)<2:
                continue
            bracket(p,j*span*.469,top-.456,-z,.69)
        for j in range(2):
            h=top+.178+j*.41
            p.slab((0,h,z-deep+.06+j*.68),(s.w+.61,.131,.271),JADE,"Kraft",GOLD)
    else:
        tiled(p,0,top+.29,-deep*.47,s.w+1.145,s.d+deep+1.061,1.89,
              "676b64" if s.form=="courtHouse" else TILE,.26)
    if s.id=="Zhigong":
        plaque(book,s,p,(0,top-.424,z-deep-.009),3.153,"332728",.963)
        book.block((0,top-.906,z-deep-.042),3.153,.067,.963,parent=p)


def portico(book: Book, s: Plot, p: Part, h: float, ink: Stock) -> None:
    """Tall six-column front on the three connected science buildings."""
    z=-s.d/2
    for j in range(6):
        x=2.227*(j-2.5)
        column(book,p,x,z-2.197,.037,h-.39,.306)
        for sign in (-1,1):
            p.cut([(x,h-.646),(x+sign*.244,h-.866),(x+sign*.31,h-1.337)],
                  z-2.485,.055,"bd5635","Kraft")
        if j==5:
            continue
        u=x+1.114
        p.slab((u,(h+3.44)/2,z-.223),(1.938,h-3.93,.163),"37667b","Window")
        for k in (-1,0,1):
            p.slab((u+k*.585,(h+3.44)/2,z-.306),(.065,h-3.91,.071),STONE)
        arch(p,u,z-.493,2.01,h-1.684,h-.283,.228,ink.paper,.118)
        p.slab((u,h-2.577,z-.327),(2.181,.17,.097),LIME,"Kraft")
    for j,(width,dye) in enumerate(((12.68,STONE),(12.835,LIME),(12.701,ink.paper),(13.217,LIME))):
        p.slab((0,h-.23+j*.186,z-1.444),(width,.192,3.041),dye,"Kraft",CORE)
    book.block((0,h-.41,z-1.442),13.26,3.067,.927,parent=p)
    hip(p,0,h+.29,0,s.w,s.d,1.442,ink.roof)
    hip(p,0,h+.386,z-.886,12.9,4.58,.812,ink.roof,.09)


def corridors(book: Book, plan: Plan) -> None:
    """Connect the upper floors and leave the passage underneath walkable."""
    hall=plan.sites["Physics"]
    for name in ("Biology","Chemistry"):
        wing=plan.sites[name]
        side=1 if wing.x>hall.x else -1
        a=hall.x+side*hall.w/2
        b=wing.x-side*wing.d/2
        w=abs(a-b)
        p=book.part("Walk_"+name,((a+b)/2,0,hall.z))
        for y in (3.654,6.154):
            p.slab((0,y,0),(w,.253,3.434),QUARTZ,"Kraft",CORE)
        for sign in (-1,1):
            z=sign*1.42
            p.slab((0,4.227,z),(w,.916,.167),"e5b574","Book",CORE)
            p.slab((0,4.718,z),(w,.116,.263),LIME,"Kraft",CORE)
            for j in range(-2,3):
                p.rod((j*w*.192,4.742,z),(j*w*.192,6.137,z),.097,LIME,"Kraft",8)
        book.block((0,3.52,0),w,3.431,2.77,parent=p)


def library(book: Book, s: Plot, p: Part, base: float, top: float, ink: Stock) -> None:
    """A projecting window wall over the entrance and two solid book stacks."""
    z=-s.d/2
    p.slab((0,(base+top)/2,z-.372),(13.782,top-base,.844),"467484","Window")
    for j in range(-6,7):
        p.slab((1.133*j,(base+top)/2,z-.894),(.115,top-base,.37),QUARTZ,"Kraft",CORE)
    for j in range(s.floors):
        y=base+STOREY*j
        p.slab((0,y,z-.469),(14.348,.204,1.583),LIME,"Kraft",CORE)
    for sign in (-1,1):
        for j in range(2):
            column(book,p,sign*(4.187+2.267*j),z-.84,.037,base-.068,.213)
        x=sign*(s.w/2-3.921)
        p.slab((x,top+.664,1.227),(7.817,1.329,s.d-2.48),ink.paper,"Book",ink.shade)
        hip(p,x,top+1.287,1.227,7.853,s.d-2.483,1.581,"546573")
    hip(p,0,top+.083,0,s.w,s.d,1.32,ink.roof)
    book.block((0,base-.145,z-.567),14.33,1.31,top-base+.31,parent=p)


def make() -> None:
    plan=Plan("YnuDonglu")
    book=Book(plan.name+"Halls")
    for site in plan.sites.values():
        if site.form=="gate":
            gateway(book,site)
        if site.form in OPEN:
            continue
        for s in site.blocks:
            root=book.part(s.id,(s.x,plan.floor(s.x,s.z)-GROUND,s.z),(0,s.angle,0))
            if s.form=="tower":
                tower(book,s,root)
                continue
            p=book.part("Upper_"+s.id,parent=root)
            ink=colours(s)
            base=shell(book,replace(s,floors=1),root,p,ink,False,canopy=s.id!="Zhigong")
            if s.form=="huize":
                top=huize(book,s,root,p,base,ink)
            else:
                top=facade(p,s,base,ink)
                if s.form in ("hall","residence","cells","courtHouse"):
                    verandah(book,s,p,base,top)
                elif s.form=="science":
                    portico(book,s,p,top,ink)
                elif s.form=="library":
                    library(book,s,p,base,top,ink)
                elif s.form in ("reading","collection","school","auditorium","guest","teaching"):
                    hip(p,0,top,0,s.w,s.d,min(1.835,s.d*.158),ink.roof)
                else:
                    roof(p,s,ink,top,True)
            book.block((0,base,0),s.w,s.d,top-base,parent=root)
            if s.room:
                furnish(book,s,root)
    corridors(book,plan)
    book.save()
