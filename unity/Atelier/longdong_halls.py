"""Longdong's teaching court, curved offices and stilted library on the east approach."""
from __future__ import annotations

from dataclasses import replace
from math import ceil, cos, pi, sin

from campus_detail import canopy_tag
from campus_facades import Stock, plaque, roof, shell, sides
from campus_plan import GROUND, OPEN, Plan, Plot
from craft import Book, Part, CORE, CUT, GOLD, NAVY, RED, TEAL, tint
from longdong_rooms import furnish
from north_stock import STOREY

MILK = "fff3d7"
SAND = "dfc492"
JADE = "226b72"
INK = "345364"
RUST = "c54e38"


def palette(s: Plot) -> Stock:
    paper = {"teaching":"eee2cb", "admin":"f0c998", "library":"e5ede2", "lab":"e7b285",
             "management":"e6b18b", "house":"f4d7af", "gallery":"cf5943", "dining":"e7894c",
             "gym":"e6e4ce", "clinic":"c6ded7", "shop":"ecb461"}.get(s.form,"deaf7e")
    accent = {"house":"bf6649", "gallery":RUST, "lab":"478b85", "dining":"ad482a",
              "gym":"4d9199", "clinic":TEAL}.get(s.form, INK)
    return Stock(paper, MILK, JADE, accent, "94614a")


def gate(book: Book, s: Plot) -> None:
    """A pair of open guard bays leaves a clear view down the mango avenue."""
    p=book.part(s.id,(s.x,GROUND,s.z),(0,s.angle,0))
    main=s.id=="LongdongGate"
    gap=4.8 if main else 3.9
    w=s.w/2-gap
    for sign in (-1,1):
        x=sign*(gap+w/2)
        p.slab((x,.26,0),(w,.52,2.89),"b1714c","Corrugated",CORE)
        p.slab((x,.56,0),(w+.1,.12,3.02),SAND,"Kraft",MILK)
        p.slab((x,1.6,.32),(w-.34,2.03,1.95),"62a3a7","Window",INK)
        for j in range(ceil(w)+1):
            a=x+(w-.33)*(j/ceil(w)-.5)
            p.slab((a,1.61,-.68),(.077,2.04,.108),MILK)
        for side in (-1,1):
            p.slab((x+side*(w/2-.13),1.61,.1),(.272,2.1,2.41),MILK,"Kraft",SAND)
        p.slab((x,2.69,0),(w+.38,.19,3.17),MILK,"Book",CUT)
        p.slab((x,2.88,0),(w+.54,.19,3.46),JADE,"Kraft",INK)
        for j in range(12):
            p.slab((x+(w+.5)*(j/11-.5),3.04,0),(.047,.14,3.44),SAND)
        book.block((x,0,0),w,2.89,3.1,parent=p)
        if main:
            p.slab((x,1.3,-1.19),(w,1.442,.578),RUST,"Kraft",MILK)
            if sign<0:
                plaque(book,s,p,(x,1.3,-1.501),6.53,NAVY,1.198)
            else:
                canopy_tag(book,p,"LdGate",(x,1.3,-1.502),5.2,1.17,NAVY)
        elif sign==1:
            plaque(book,s,p,(x,1.54,-1.1),3.47,NAVY,.84)
        for k in range(3):
            a=(gap-.62)*sign
            z=(k-1)*1.06
            p.rod((a,0,z),(a,.74,z),.097,NAVY,n=8)
            p.disc((a,.671,z),.103,.117,GOLD,n=8)
            book.block((a,0,z),.2,.2,.74,parent=p)


def window_strip(p: Part, length: float, rows: int, base: float, ink: Stock,
                 *, balcony=False, piers=False) -> None:
    """Recessed green-blue ribbons, with an alternating strip of folded laundry."""
    count=max(2,round((length-.36)/(1.83 if balcony else 2.22)))
    dx=(length-.36)/count
    for j in range(rows):
        y=base+STOREY*j
        p.slab((0,y+.161,-.071),(length,.223,.17),ink.reveal,"Kraft",CORE)
        for i in range(count):
            x=(i+.5-count/2)*dx
            w=dx-(.29 if piers else .13)
            tone=("4e94a1","336477","539e9a","417885","327283")[(i*3+j)%5]
            p.slab((x,y+1.43,-.062),(w,1.586,.12),tone,"Window",ink.sash)
            p.slab((x,y+1.43,-.149),(.052,1.588,.05),MILK)
            p.slab((x,y+1.841,-.153),(w,.061,.041),MILK)
            if (i+j*3)%4==2:
                p.cut([(x-.43*w,y+1.765),(x-.12*w,y+1.765),(x-.43*w,y+.94)],
                      -.13,.012,tint(tone,.34),"Window")
            if balcony:
                p.slab((x,y+.235,-.42),(dx,.132,.851),SAND,"Kraft",MILK)
                p.slab((x,y+.992,-.79),(dx,.139,.092),JADE)
                for k in range(4):
                    p.slab((x+dx*(k/4-.5),y+.603,-.79),(.044,.65,.066),MILK)
                if (i+2*j)%3==0:
                    p.slab((x,y+.801,-.883),(.64,.571,.07),(RUST,"479497",GOLD,"f6a39a")[j%4],"Washi")
            else:
                p.slab((x,y+.609,-.146),(w+.054,.093,.325),ink.reveal,"Kraft",CORE)
    if piers:
        for i in range(count+1):
            x=(i-count/2)*dx
            p.slab((x,base+rows*STOREY/2,-.219),(.239,rows*STOREY,.46),MILK,"Kraft",SAND)


def curved_front(p: Part, s: Plot, base: float) -> None:
    """The office facing the round court has a continuous convex curtain wall."""
    span=s.w*.5
    def lip(i: int, y: float, offset: float=0):
        t=(i-10)/10
        return (span*t,y,-s.d/2-.12-1.82*(1-t*t)-offset)
    for j in range(s.floors-1):
        y=base+STOREY*j
        for i in range(20):
            edge=[lip(k,h) for k,h in ((i,y),(i+1,y),(i+1,y+STOREY),(i,y+STOREY))]
            p.panel(edge,(0,0,2.08),("e5bd93","eec79b")[i%2],"Kraft",SAND)
            panes=[lip(k,h,.042) for k,h in ((i,y+.73),(i+1,y+.73),(i+1,y+2.12),(i,y+2.12))]
            p.panel(panes,(0,0,.065),("357481","529696","70acac")[(i+j)%3],"Window",JADE)
            p.beam(lip(i,y+.74,.078),lip(i,y+2.12,.078),.057,MILK)
            p.beam(lip(i,y+1.7,.074),lip(i+1,y+1.7,.074),.068,MILK)
        for h in (.18,2.4):
            p.band([lip(i,y+h,.23) for i in range(21)], [lip(i,y+h,-.08) for i in range(21)],
                   (0,-.152,0),MILK,"Kraft",SAND)


def vertical(book: Book, parent: Part, key: str, at, height: float) -> None:
    sign=book.part("Inscription_Ld"+key,at,parent=parent)
    sign.slab((0,0,.014),(1.816,height,.067),MILK,"Book","ffedc7")
    for side in (-1,1):
        sign.slab((side*.834,0,-.024),(.034,height-.18,.019),GOLD,"Gold")


def library(book: Book, p: Part, s: Plot, base: float, top: float) -> None:
    z=-s.d/2
    # A lantern wall sits astride the two columns. The returns are open galleries.
    p.slab((-5.96,(top+base)/2,z-.373),(3.76,top-base,.811),"f6e8cf","Kraft",SAND)
    vertical(book,p,"Reading",(-5.96,12.18,z-.82),7.58)
    for x in (-2.92,3.12):
        p.rod((x,0,z-1.46),(x,top-.83,z-1.46),.226,SAND,"Kraft",10)
        p.disc((x,.621,z-1.46),.339,.596,INK,n=10)
        book.block((x,0,z-1.46),.68,.68,top-.83,parent=p)
    for j in range(4):
        y=base+j*STOREY
        p.slab((.1,y,z-.87),(6.35,.24,1.884),MILK,"Book",CORE)
        for k in range(13):
            p.slab(((k-6)*.462,y+.515,z-1.757),(.036,.866,.064),SAND)
        p.slab((.1,y+.942,z-1.757),(6,.072,.084),JADE)
    p.slab((.1,top-4.32,z-1.46),(6.4,8.64,.71),"dfe1cf","Kraft",MILK)
    for i in range(10):
        p.slab((.1,top-.72-i*.77,z-1.82),(5.9,.061,.076),SAND)
    book.block((.1,base-.12,z-.92),6.4,1.88,top-base+.12,parent=p)
    # The projecting stair awnings read as a broken diagonal from the lake.
    for j in range(s.floors-1):
        h=base+j*STOREY
        p.slab((s.w*.5+.286,h+.2,0),(.66,.148,4.58),MILK,"Kraft",SAND)
        p.beam((s.w*.5+.286,h+.2,-2.2),(s.w*.5+.286,h+STOREY+.2,2.2),.157,JADE,depth=.463)


def building(book: Book, s: Plot, p: Part, upper: Part, ink: Stock) -> None:
    base=shell(book,replace(s,floors=1),p,upper,ink,False)
    if s.form=="gym":
        # The corrugated barrel vault runs the length of the court.
        a,b=s.w/2+.28,s.d/2+.22
        cap=[(b*cos(i*pi/18),base+1.98*sin(i*pi/18)) for i in range(19)]
        for x in (-a,a):
            upper.panel([(x,y,z) for z,y in cap],(.098,0,0),MILK,"Kraft",CORE)
        for i,((z,y),(v,h)) in enumerate(zip(cap,cap[1:])):
            upper.panel([(-a,y,z),(a,y,z),(a,h,v),(-a,h,v)],(0,-.093,0),
                        ("4694a3","61aeba")[i%2],"Origami",JADE)
            for j in range(11):
                x=(j/5-1)*a
                upper.beam((x,y+.038,z),(x,h+.038,v),.084,MILK)
        book.block((0,base,0),s.w,s.d,1.99,parent=p)
        furnish(book,s,p)
        return
    rows=s.floors-1
    top=base+rows*STOREY
    upper.slab((0,(top+base)/2,0),(s.w,top-base,s.d),ink.paper,"Kraft",ink.paper,MILK)
    book.block((0,base,0),s.w,s.d,top-base,parent=p)
    for i,(x,z,yaw,w) in enumerate(sides(s)):
        if s.form=="admin" and not i:
            curved_front(upper,s,base)
            book.block((0,base,-s.d/2-.96),s.w,1.95,top-base,parent=p)
            vertical(book,upper,"Office",(8.82,8.77,-s.d/2-1.313),6.63)
            continue
        upper.local((x,0,z),(0,yaw,0))
        window_strip(upper,w,rows,base,ink,balcony=s.form=="house" and i==0,
                     piers=s.form in ("management","teaching","lab") and i in (0,2))
        upper.local()
    # The residence blocks have flat roof terraces and open balconies.
    roof(upper,replace(s,form="flat") if s.form in ("house","centre") else s,ink,top,False)
    if s.form=="library":
        library(book,upper,s,base,top)
    if s.form in ("dining","shop","clinic"):
        for i in range(14):
            x=(i/14-.5)*s.w
            z=-s.d/2
            upper.panel([(x,base+.44,z),(x+s.w/14,base+.44,z),(x+s.w/14,base-.023,z-1.21),
                         (x,base-.023,z-1.21)],(0,-.09,0),MILK if i%2 else RUST,"Origami",CORE)
        if s.form=="clinic":
            for w,h in ((.74,2.1),(2.1,.74)):
                upper.slab((0,top+1.04,0),(w,h,.22),RED)
    if s.form=="management":
        for i in range(-4,5):
            upper.slab((i*1.916,top+.79,0),(.151,1.49,s.d+.23),JADE,"Kraft",CORE)
        for side in (-1,1):
            upper.slab((0,top+1.51,side*(s.d/2+.1)),(s.w+.17,.119,.239),GOLD)
    if s.room:
        furnish(book,s,p)


def teaching(book: Book, plan: Plan, s: Plot) -> None:
    """Walk through the spring arch between the two teaching wings."""
    p=book.part(s.id,(s.x,plan.floor(s.x,s.z)-GROUND,s.z),(0,s.angle,0))
    half,r=8,3.08
    z=s.d/2
    ink=palette(plan.sites["Lecture"])
    for side in (-1,1):
        p.local()
        x=side*(half+r)/2
        p.slab((x,2.097,0),(half-r,4.194,s.d),ink.paper,"Kraft",SAND)
        book.block((x,0,0),half-r,s.d,4.2,parent=p)
        for face in (-1,1):
            p.local((x,0,face*z),(0,0 if face<0 else 180,0))
            window_strip(p,half-r,1,.79,ink,piers=True)
    p.local()
    # The shallow arc is cut right through. Use the underside as the collision limit.
    arc=[(r*cos(i*pi/20),2.94+1.2*sin(i*pi/20)) for i in range(21)]
    for i,(a,b) in enumerate(zip(arc,arc[1:])):
        p.cut([a,b,(b[0],4.2),(a[0],4.2)],-z,s.d,MILK,"Book",SAND)
        for face in (-1,1):
            p.cut([a,b,(b[0],b[1]+.23),(a[0],a[1]+.23)],face*z-.05,.1,
                  SAND if i%2 else MILK,"Book",CORE)
    book.block((0,2.94,0),2*r,s.d,1.26,parent=p)
    upper=book.part("Upper_"+s.id,parent=p)
    y=4.2
    for base,w,d,rows in ((y,2*half,s.d,s.floors-2),(y+STOREY*(s.floors-2),7.43,s.d+.19,2)):
        h=rows*STOREY
        upper.slab((0,base+h/2,0),(w,h,d),ink.paper,"Kraft",SAND,MILK)
        book.block((0,base,0),w,d,h,parent=p)
        for x,front,angle,span in sides(replace(s,w=w,d=d)):
            if base==y and x:
                continue  # The returns share these walls.
            upper.local((x,0,front),(0,angle,0))
            window_strip(upper,span,rows,base,ink,piers=True)
        upper.local()
        upper.slab((0,base+h+.08,0),(w+.43,.16,d+.66),MILK,"Kraft",CORE)
    # A taller central bay, with recessed floor bands and vertical blades.
    for sign in (-1,1):
        for i in (1.77,3.68):
            upper.slab((sign*i,13.24,-z-.53),(.248,17.92,.487),MILK,"Kraft",SAND)
    upper.slab((0,22.125,-z-.54),(7.834,.32,.694),MILK,"Kraft",CORE)
    plaque(book,s,p,(0,4.844,-z-.814),6.39,JADE,.951)
    for key,sign in (("Lecture",-1),("Seminar",1)):
        wing=plan.sites[key]
        # Fold the return walls of the two side wings back to meet the tower.
        x=wing.z-s.z
        end=s.x-wing.x-wing.w/2
        width=wing.d
        join=s.w/2-half
        offset=sign*(half+join/2)
        front=s.x-wing.x+wing.w/2
        back=z-.24
        middle=(front+back)/2
        depth=back-front
        upper.slab((offset,8.46,middle),(join,16.92,depth),ink.paper,"Book",SAND)
        upper.slab((offset,16.99,middle),(join+.31,.14,depth+.47),MILK,"Kraft",CORE)
        book.block((offset,0,middle),join,depth,16.92,parent=p)
        upper.local((offset,0,back),(0,180,0))
        window_strip(upper,join,6,1.19,ink,piers=True)
        upper.local((sign*s.w/2,0,middle),(0,-90*sign,0))
        window_strip(upper,depth,6,1.19,ink,piers=True)
        upper.local()
        # Blank end walls face the court, as on the walk in from the palms.
        upper.slab((x,8.083,end-.189),(width+.104,16.166,.384),MILK,"Kraft",SAND)
        book.block((x,0,end-.189),width,.384,16.16,parent=p)
        for edge in (-1,1):
            for i in range(3):
                upper.slab((x+edge*(width*.5-.219-.152*i),7,end-.45),(.073,12,.198),JADE)
        if sign>0:
            vertical(book,upper,"Lecture",(x,9.19,end-.487),8.16)


def make() -> None:
    plan=Plan("GdutLongdong")
    book=Book(plan.name+"Halls")
    for site in plan.sites.values():
        if site.id=="Teaching":
            teaching(book,plan,site)
        elif site.form=="gate":
            gate(book,site)
        elif site.form not in OPEN:
            for s in site.blocks:
                base=plan.floor(s.x,s.z)-GROUND
                root=book.part(s.id,(s.x,base,s.z),(0,s.angle,0))
                upper=book.part("Upper_"+s.id,parent=root)
                building(book,s,root,upper,palette(s))
    book.save()
