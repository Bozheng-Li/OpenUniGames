"""East Dongfeng Road. Glazed stacks, brick studios and the paired drums of No. 7."""
from __future__ import annotations

from dataclasses import replace
from math import ceil, cos, sin, tau

from campus_detail import canopy_tag
from campus_facades import Stock, plaque, roof, shell, sides
from campus_plan import GROUND, OPEN, Plan, Plot
from craft import Book, Part, Vector, CREAM, CORE, CUT, KRAFT, NAVY, TEAL, Y, tint
from dongfeng_rooms import furnish
from garden import cushion, tuft, CANOPY
from north_stock import STOREY

PINK="efb29b"
OCHRE="bf603f"
IVORY="fff0cf"
SLATE="34475c"
CINNABAR="963f32"
JADE="1a8279"


def gate(book: Book, s: Plot) -> None:
    p=book.part(s.id,(s.x,GROUND,s.z),(0,s.angle,0))
    main=s.id=="SouthGate"
    high=4.26 if main else 3.51
    span=s.w/2
    a=4.15 if main else 3.61
    tone=CINNABAR if main else TEAL
    for side in (-1,1):
        w=span-a
        x=side*(span-w/2)
        p.slab((x,1.604,0),(w,3.208,2.56),tone,"Book")
        p.slab((x,(3.208+high)/2,0),(w,high-3.208,2.56),IVORY,"Kraft")
        p.slab((x,.229,0),(w+.16,.454,2.69),SLATE,"Kraft",CORE)
        book.block((x,0,0),w+.16,2.69,high,parent=p)
        for k in range(1,ceil(w)):
            u=side*(a+k)
            p.slab((u,1.763,-1.284),(.021,2.618,.014),tint(tone,-.15))
        # Retracted accordion lattice. The centre aisle is always open.
        for k in range(5):
            u=side*(a-.14-.218*k)
            p.slab((u,.634,.171),(.047,1.131,.069),NAVY)
            p.oval((u,.104,.14),.083,.083,.11,SLATE,n=8)
            if k:
                for dy in (.26,1.08):
                    p.beam((u,dy,.098),(u+.218*side,1.34-dy,.098),.038,IVORY)
        book.block((side*(a-.529),0,.16),1.09,.17,1.214,role="Rail",parent=p)
        if not main:
            continue
        p.slab((x,.283,-2.04),(w-.64,.561,1.36),KRAFT,"Kraft",CORE)
        book.block((x,0,-2.04),w-.64,1.36,1.12,role="Planter",parent=p)
        for j in range(7):
            u=x+.795*(j-3)
            tuft(p,(u,.53,-2.003),.482,CANOPY,19+j,10)
        u=side*(span-1.449)
        p.rod((u,.54,-1.955),(u,2.36,-1.955),.128,KRAFT,"Kraft",7,.056)
        for j in range(3):
            tuft(p,(u,.896+.569*j,-1.955),.752-.14*j,CANOPY,59+j,14)
            cushion(p,Vector((u,1.194+.586*j,-1.955)),.821-.161*j,.68,CANOPY[(j+1)%5],Y,j)
        book.block((side*(span-1.449),1.12,-1.956),1,.96,1.46,role="Planter",parent=p)

    p.slab((0,high+.251,0),(s.w+.68,.502,3.04),IVORY,"Kraft")
    p.slab((0,high+.669,0),(s.w+.68,.335,3.04),tone,"Book")
    book.block((0,high,0),s.w+.68,3.04,.841,parent=p)
    for j in (-1,0,1):
        p.disc((j*2.51,high-.013,0),.189,.045,"ffeba5","Lamplight",n=10)
    if main:
        for j in range(7):
            x=(j-3)*1.236
            p.beam((x,high+.82,-.991),(x,high+2.136,-1.311),.068,NAVY)
            p.beam((x,high+.82,.132),(x,high+2.136,-1.311),.068,NAVY)
        plaque(book,s,p,(0,high+1.736,-1.412),9.88,"773930",1.61)
        canopy_tag(book,p,"DfAddress",(5.76,2.449,-1.315),2.62,.49,"14628c")
    else:
        plaque(book,s,p,(0,high+.47,-1.58),4.64,tone,.836)


def lights(p: Part, width: float, y: float, h: float, bays: int,
           sash: str, row: int, gap: float=.18) -> None:
    pitch=width/bays
    for k in range(bays):
        x=(k-(bays-1)/2)*pitch
        glass=("30566a","387889","4a91a3","396a7a","548c99")[(row*13+k*7)%5]
        p.slab((x,y,-.032),(pitch-gap,h,.062),glass,"Window")
        p.slab((x,y,-.078),(.047,h,.042),sash)
        p.slab((x,y+.24*h,-.084),(pitch-gap,.043,.051),sash)
        if (row+k)%4==0:
            p.cut([(x-pitch*.389,y+.18*h),(x-pitch*.201,y+.18*h),
                   (x-pitch*.367,y-.224*h)],-.069,.007,tint(glass,.34),"Window")


def upper_storeys(p: Part, s: Plot, base: float, ink: Stock) -> float:
    """Full-width strip lights on the studios, smaller openings in the dormitories."""
    top=base+(s.floors-1)*STOREY
    height=top-base
    p.slab((0,(base+top)*.5,0),(s.w,height,s.d),ink.paper,"Book",tint(ink.paper,-.07),IVORY)
    for face,(x,z,yaw,width) in enumerate(sides(s)):
        if not face and s.form in ("library","five","exhibit","arch"):
            continue
        p.local((x,0,z),(0,yaw,0))
        n=max(3,round(width/(2.67 if s.form=="house" else 2.29)))
        brick=s.form=="brick"
        for j in range(s.floors-1):
            h=base+j*STOREY
            lights(p,width-.38,h+1.256,1.64,n,ink.sash,j,.42 if brick else .238)
            p.slab((0,h+.198,-.139),(width,.138,.348),ink.reveal,"Kraft")
            if s.form=="house" and face==0:
                p.slab((0,h+.921,-.774),(width-.42,.067,.073),IVORY)
                for k in range(n):
                    u=((k+.5)/n-.5)*(width-.38)
                    p.slab((u-.694,h+.478,-.774),(.058,.91,.065),IVORY)
                    if (k+j*2)%3:
                        continue
                    p.slab((u,h+.584,-.794),(.711,.672,.056),
                           ("fabe4c","dd6556","6ebac2","fff5d9")[(j+k)%4],"Washi")
                    p.slab((u,h+.907,-.81),(.729,.047,.086),IVORY)
        if brick:
            for k in range(0,n+1,2):
                u=(width-.29)*(k/n-.5)
                p.slab((u,base+height*.5,-.22),(.267,height,.452),OCHRE,"Kraft",CINNABAR)
    p.local()
    return top


def library(book: Book, s: Plot, p: Part, base: float, top: float) -> None:
    """Warm concrete frames and rows of tiny air conditioners on the north face."""
    z=-s.d/2
    middle=(base+top)*.5
    h=top-base
    for side in (-1,1):
        for x in (3.67,9.4):
            p.slab((side*x,middle,z-.45),(.58,h,.9),IVORY,"Kraft",CORE)
        p.slab((side*10.728,middle,z-.179),(2.418,h,.378),"e8c8a1","Kraft",CORE)
        if side>0:
            p.slab((10.217,top-1.34,z-.72),(4.37,2.82,.72),IVORY,"Card")
            for i in range(4):
                u=9.131+i*.769
                p.slab((u,top-1.467,z-1.109),(.274,1.884,.072),SLATE,"Window")
    for row in range(s.floors-1):
        y=base+(row+.5)*STOREY
        p.local((0,0,z-.574))
        lights(p,6.74,y,1.488,4,IVORY,row,.083)
        p.slab((0,y-.856,-.061),(6.833,.186,.614),IVORY,"Kraft",CORE)
        for sign in (-1,1):
            p.local((sign*6.521,0,z-.13))
            lights(p,5.26,y,1.712,3,"f7d886",row,.087)
            p.slab((0,y-.856,-.205),(5.26,.11,.646),IVORY,"Card",CORE)
            for k in (-1,0,1):
                if (k+row*sign)%5:
                    x=k*1.608
                    p.slab((x,y-.463,-.315),(1.006,.645,.43),"efe2cc","Kraft")
                    p.oval((x+.081,y-.463,-.543),.237,.237,.036,"738f95",n=12)
                    p.oval((x+.081,y-.463,-.558),.122,.122,.025,IVORY,n=10)
        p.local()
    p.slab((0,top+.593,z-.119),(8.03,1.186,1.72),IVORY,"Kraft",CORE)
    book.block((0,base,z-.451),s.w,.902,top-base,parent=p)


def art_school(book: Book, s: Plot, p: Part, base: float, ink: Stock) -> None:
    """No. 5 has a low west wing and a gridded studio block."""
    z=-s.d/2
    pitch=s.w/10
    step=pitch*3
    p.slab((0,base-.122,z-.734),(12.72,.244,1.552),JADE,"Kraft")
    book.block((0,base-.244,z-.734),12.72,1.552,.244,parent=p)
    for j in range(12):
        p.slab(((j-5.5)*1.044,base-.273,z-.753),(.912,.055,1.238),IVORY,"Card",CORE)
    for x,width,count,bays in ((-s.w/2+step/2,step,s.floors-4,3),
                                (step/2,s.w-step,s.floors,7)):
        wing=replace(s,w=width,floors=count)
        panel=book.part("Studio_"+str(count),(x,0,0),parent=p)
        top=upper_storeys(panel,wing,base,ink)
        roof(panel,wing,ink,top,False)
        book.block((0,base,-.394),width,s.d+.788,top-base,parent=panel)
        for j in range(count-1):
            y=base+STOREY*j
            panel.local((0,0,z))
            lights(panel,width-.312,y+1.266,1.769,bays*2,"f8daa6",j,.21)
            panel.slab((0,y+.177,-.219),(width,.212,.514),CUT,"Card")
        panel.local()
        for k in range(bays+1):
            u=(k-bays/2)*pitch
            panel.slab((u,(base+top)*.5,z-.379),(.239,top-base,.779),IVORY,"Kraft")
        if count==s.floors:
            panel.slab((0,top+1.361,-3.23),(23.02,2.37,5.4),TEAL,"Kraft")
            for j in range(10):
                panel.slab(((j-4.5)*2.127,top+1.367,-5.97),(.544,1.018,.09),IVORY)
            panel.slab((0,top+2.674,-3.23),(23.51,.27,5.76),IVORY,"Card",CORE)
            book.block((0,top,-3.23),23.51,5.76,2.81,parent=panel)


def architecture(book: Book, s: Plot, p: Part, base: float, top: float) -> None:
    z=-s.d/2
    p.local((0,0,z-.09))
    for j in range(s.floors-1):
        y=base+STOREY*j
        lights(p,s.w-.4,y+1.33,1.88,11,NAVY,j)
        p.slab((5,y+.369,-.87),(10.73,.586,1.88),CREAM,"Card",CORE)
    p.local()
    for x,width in ((-7,9.72),(11.22,1.668)):
        p.slab((x,(base+top)/2,z-.293),(width,top-base,.742),IVORY,"Kraft",CORE)
    p.slab((5.85,top+.037,z-.923),(11.93,.574,2.184),IVORY,"Kraft",CORE)
    p.slab((0,base+1.713,z-.736),(21.11,3.435,1.523),SLATE,"Book","446572")
    for j in range(6):
        p.slab((0,base+.191+j*.582,z-1.504),(21.11,.036,.038),"86abaf")
    for side in (-1,1):
        x=side*9.922
        p.slab((x,base*.5,z-.762),(1.21,base,1.447),SLATE,"Book",CORE)
        book.block((x,0,z-.762),1.21,1.45,base,parent=p)
    book.block((0,base,z-.82),s.w,1.64,top-base,parent=p)


def exhibition(book: Book, s: Plot, p: Part, base: float, top: float) -> None:
    z=-s.d*.5
    for i in range(12):
        x=(i-5.5)*1.5
        dye=("194356","345674","517c94","28435f")[(i*13+i//3)%4]
        p.slab((x,(base+top)/2,z-.27),(1.493,top-base,.542),dye,"Book")
        if i in (1,3,4,8,10):
            p.slab((x,(base+top)*.5,z-.558),(.784,top-base-1.21,.054),"74b9c6","Window")
        p.slab((x-.729,(base+top)/2,z-.642),(.079,top-base,.233),NAVY)
    p.slab((0,base+.303,z-1.16),(9.327,.607,2.318),NAVY,"Kraft",SLATE)
    for j in range(4):
        p.slab(((j-1.5)*2.289,base-.021,z-1.196),(2.146,.039,1.968),
               "fff7bf","Lamplight",CREAM)
    book.block((0,base,z-1.16),9.327,2.318,.613,parent=p)


def camera_hall(book: Book, s: Plot, p: Part, base: float, top: float) -> None:
    """Brick piers and hanging red exhibition banners above the glazed porch."""
    z=-s.d/2
    for k in range(-3,4):
        u=k*3.32
        p.slab((u,(base+top)/2,z-.402),(.628,top-base,.887),CINNABAR,"Kraft")
        for j in range(20):
            p.slab((u,base+.218+j*.358,z-.852),(.624,.014,.022),"ca7361")
    for side in (-1,1):
        x=side*5.01
        p.slab((x,base+3.705,z-.881),(1.923,6.26,.042),"c9372e","Book")
        for j in range(4):
            p.oval((x,base+2.172+j*1.005,z-.92),.363,.363,.021,IVORY,n=16)
            p.oval((x+.105*side,base+2.274+j*1.005,z-.924),.224,.224,.018,CINNABAR,n=13)
        for y in (base+.571,base+6.823):
            p.slab((x,y,z-.89),(2.021,.064,.113),NAVY)
    p.slab((0,base+.145,z-1.235),(12.74,.33,2.593),SLATE)
    for k in range(6):
        p.slab(((k-2.5)*2.069,base-.037,z-1.249),(1.936,.036,2.316),"fff8cc","Lamplight")
    book.block((0,base,z-.45),s.w,.91,top-base,parent=p)
    book.block((0,base-.055,z-1.25),12.74,2.58,.369,parent=p)


def crown(p: Part, y: float, z: float) -> None:
    """Three actual round-ended slots in the lintel. See the sky through the cut."""
    for k in (-1,0,1):
        x=4.42*k
        for side in (-1,1):
            # The cut runs from one end of the straight edge to the other
            # around two quarter circles and returns along the outside.
            profile=[(x-2.21,0),(x-1.819,0)]
            for i in range(1,7):
                t=i*tau/24
                profile.append((x-1.136-.683*cos(t),.683*sin(t)))
            for i in range(7):
                t=i*tau/24
                profile.append((x+1.136+.683*sin(t),.683*cos(t)))
            profile.extend(((x+2.21,0),(x+2.21,1.679),(x-2.21,1.679)))
            p.cut([(u,y+v*side) for u,v in profile],z,.493,PINK,"Kraft","bc7761")


def seven(book: Book, s: Plot, p: Part, base: float) -> None:
    """Two projecting stair towers clasp the centre strip above the inner court."""
    z=-s.d/2
    h=STOREY*(s.floors-1)
    top=base+h
    side_height=h-3*STOREY
    for side in (-1,1):
        # The two wings leave a real 12 by 8 metre light well.
        w=s.w*.5-6
        u=side*(6+w*.5)
        p.slab((u,base+side_height/2,0),(w,side_height,s.d),IVORY,"Book","efd2bb")
        p.slab((u,base+side_height+.142,0),(w+.23,.284,s.d+.217),CUT,"Kraft",CORE)
        book.block((u,base,0),w,s.d,side_height,parent=p)
        for x0,z0,yaw,width in ((u,z,0,w-.39),(u,-z,180,w-.39),
                                (side*s.w/2,0,-90*side,s.d-.54)):
            p.local((x0,0,z0),(0,yaw,0))
            for j in range(s.floors-4):
                y=base+STOREY*j
                lights(p,width,y+1.28,1.591,6,IVORY,j,.51)
                p.slab((0,y+.251,-.124),(width,.112,.26),PINK)
        p.local()
        # The taller facade continues above the shoulders of the two wings.
        at=side*(s.d/2-2)
        p.slab((0,base+h/2,at),(12,h,4),PINK,"Kraft","b46953",IVORY)
        book.block((0,base,at),12,4,h,parent=p)
        p.local((0,0,side*s.d/2),(0,180 if side==1 else 0,0))
        for j in range(s.floors-1):
            y=base+STOREY*j
            lights(p,11.88,y+1.331,1.513,9,IVORY,j,.087)
            p.slab((0,y+.266,-.064),(12,.475,.206),PINK,"Kraft","d7927c")
        p.local()
        x=side*7.07
        p.slab((x,base+h/2,z+.29),(2.16,h,.742),"944e43","Kraft",CINNABAR)
        p.rod((x,GROUND,z-.43),(x,top+4.11,z-.43),1.363,PINK,"Kraft",20)
        p.disc((x,top+4.23,z-.43),1.406,.124,IVORY,n=20,edge=CORE)
        p.disc((x,.469,z-.43),1.439,.44,"b46953","Kraft",20)
        p.slab((x,top*.52,z-1.802),(.385,top*.882,.052),SLATE,"Window")
        p.oval((x,top+1.92,z-1.815),.334,.334,.088,SLATE,n=16)
        for j in range(1,11):
            p.slab((x,j*STOREY+.54,z-1.837),(.392,.053,.033),IVORY)
        book.block((x,0,z-.43),2.59,2.59,top+4.23,parent=p)
        # Turn the open galleries inward. The alternating layers remain visible
        # through the glazed grid on the roof and from the atrium below.
        x=side*6
        for j in range(s.floors-1):
            y=base+STOREY*j
            p.slab((x-side*.6,y+.126,0),(1.22,.252,8.02),IVORY,"Card",CORE)
            p.slab((x-side*1.18,y+.587,0),(.116,.759,8.02),PINK,"Kraft")
            p.slab((x-side*1.18,y+1.016,0),(.151,.081,8.02),CUT)
            p.slab((x-side*.19,y+1.21,0),(.414,2.46,8.02),"835547","Book")
            # Each end has a second gallery. The round balconies project
            # over the middle of the atrium at its northern end.
            at=3.38*side
            p.slab((0,y+.125,at),(9.82,.25,1.28),IVORY,"Card",CORE)
            p.slab((0,y+.593,at-.56*side),(9.8,.77,.129),PINK,"Kraft")
            p.slab((0,y+1.012,at-.56*side),(9.8,.084,.159),IVORY)
            if side>0:
                p.disc((0,y+.227,at),1.59,.235,IVORY,"Kraft",24)
                p.ring((0,y+1.002,at),1.592,.113,.79,PINK,n=24)
                p.ring((0,y+1.031,at),1.621,.149,.064,IVORY,n=24)
    crown(p,top+1.615,z-.56)
    book.block((0,top,z-.314),13.26,.493,3.33,parent=p)
    for i in range(13):
        p.slab((i-6,top+.153,0),(.088,.211,8.3),IVORY,"Kraft",CORE)
    for j in range(9):
        p.slab((0,top+.296,j-4),(12.3,.073,.13),TEAL)
    p.slab((0,top+.37,0),(12.25,.057,8.25),"b5e7e1","Cellophane",IVORY)
    book.block((0,top,0),12.25,8.25,.4,parent=p)
    p.slab((0,base-.057,z-1.094),(11.32,.372,2.31),CINNABAR,"Book")
    book.block((0,base-.254,z-1.094),11.32,2.31,.372,parent=p)


def palette(s: Plot) -> Stock:
    paint={"brick":OCHRE,"arch":IVORY,"reindl":"973f34","seven":PINK,"exhibit":SLATE,
           "library":"e6cfaa","five":"aac2a5","office":"7ba1a4","stage":"b84f38",
           "dining":"eb9845","clinic":"83b6a2","house":("d77952" if s.x>0 else "e29a65")}
    main=paint[s.form]
    sash=IVORY if s.form in ("brick","house","five") else SLATE
    tile="994434" if s.form in ("brick","house") else tint(main,.17)
    return Stock(main,IVORY,sash,tile,tint(main,-.26))


def make() -> None:
    plan=Plan("GdutDongfeng")
    book=Book(plan.name+"Halls")
    for s in plan.sites.values():
        if s.form=="gate":
            gate(book,s)
        if s.form in OPEN:
            continue
        ink=palette(s)
        root=book.part(s.id,(s.x,0,s.z),(0,s.angle,0))
        p=book.part("Upper_"+s.id,parent=root)
        # The shared door leaf, posts and threshold all use the same local axes.
        base=shell(book,replace(s,floors=1,form="hall"),root,p,ink,False)
        if s.id=="Seven":
            seven(book,s,p,base)
        elif s.form=="five":
            art_school(book,s,p,base,ink)
        else:
            top=upper_storeys(p,s,base,ink)
            book.block((0,base,0),s.w,s.d,top-base,parent=root)
            roof(p,s,ink,top,s.form=="brick")
            if s.form=="library":
                library(book,s,p,base,top)
            elif s.form=="arch":
                architecture(book,s,p,base,top)
            elif s.form=="reindl":
                camera_hall(book,s,p,base,top)
            elif s.form=="exhibit":
                exhibition(book,s,p,base,top)
            elif s.form=="brick":
                for side in (-1,1):
                    for i in range(4):
                        x=side*(3.96+i*2.532)
                        p.slab((x,base/2,-s.d/2-.466),(.271,base,.476),OCHRE,"Kraft",CINNABAR)
                        book.block((x,0,-s.d/2-.466),.271,.476,base,parent=p)
                p.slab((0,base+.036,-s.d/2-.267),(s.w,.233,.91),CUT,"Kraft",CORE)
        if s.room:
            furnish(book,s,root)
    book.save()
