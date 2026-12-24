"""Folded brick facades for Yunnan University's Chenggong campus."""
from __future__ import annotations

from dataclasses import replace
from math import cos, pi, sin

from campus_facades import Stock, roof, shell, sides
from campus_plan import GROUND, OPEN, Plan, Plot
from craft import CORE, KRAFT, Book, Part, tint
from north_stock import STOREY
from ynu_arch import BRICK, LIME, SLATE, STONE, TILE, arch, column, dome, fronton, hip
from ynu_gate import bell_tower, gate, longmen
from ynu_rooms import furnish


def palette(s: Plot) -> Stock:
    key=sum(map(ord,s.id))
    paper=("c86a4b","bc543a","d87f51","d17147","c66448")[key%5]
    if s.form=="house":
        paper=("e9a673","ebac77","d8855b")[key%3]
    if s.form=="garden":
        return Stock("f4e4c3",LIME,"8b3f26","364f59","8c4b2d")
    if s.form in ("teaching","palace","theatre","library"):
        paper="ba5539" if s.form=="palace" else "ce6644"
    return Stock(paper,LIME,SLATE,TILE,"7e3b2f")


def facade(p: Part, s: Plot, y: float, ink: Stock) -> float:
    """Individual lights set into the four faces of the upper storeys."""
    h=(s.floors-1)*STOREY
    top=y+h
    p.slab((0,y+.066,0),(s.w,.132,s.d),LIME,"Kraft",STONE,LIME)
    if not h:
        return top+.132
    p.slab((0,y+(h+.132)/2,0),(s.w,h-.132,s.d),ink.paper,"Book",tint(ink.paper,-.065))
    academic=s.form in ("lab","teaching","school")
    residence=s.form=="house"
    for face,(x,z,yaw,width) in enumerate(sides(s)):
        p.local((x,0,z),(0,yaw,0))
        count=max(3,round((width-.83)/(1.69 if residence else 2.14)))
        step=(width-.81)/count
        pane=step*(.76 if academic else .663)
        for j in range(s.floors-1):
            floor=y+STOREY*j
            if residence or j in (0,s.floors-2) or s.form in ("teaching","library"):
                p.slab((0,floor+.096,-.055),(width,.17,.147),LIME,"Kraft",CORE)
            for n in range(count):
                u=(n-(count-1)*.5)*step
                dye=("347287","356579","5294a4","2c536d","518897")[(n*3+j*11+face)%5]
                if s.form in ("palace","theatre","library") and face==0:
                    p.slab((u,floor+1.338,-.041),(pane+.218,1.878,.092),LIME,"Kraft",STONE)
                p.slab((u,floor+1.331,-.081),(pane,1.609,.047),dye,"Window")
                p.slab((u,floor+1.331,-.117),(.056,1.618,.037),LIME if academic else STONE)
                p.slab((u,floor+1.771,-.111),(pane,.068,.054),STONE)
                p.slab((u,floor+.511,-.102),(pane+.193,.114,.241),LIME,"Kraft",CORE)
                if (n+face+j)%4==0:
                    p.cut([(u-.434*pane,floor+1.71),(u-.184*pane,floor+1.71),
                           (u-.422*pane,floor+.934)],-.111,.009,tint(dye,.315),"Window")
                if residence and face==0 and n%3!=2:
                    p.slab((u,floor+.186,-.367),(step,.13,.748),LIME,"Kraft",STONE)
                    p.slab((u,floor+.872,-.706),(step,.089,.093),SLATE)
                    for i in range(4):
                        p.slab((u+(i-1.5)*step/4,floor+.52,-.712),(.051,.618,.06),LIME)
                    if (n*3+j)%4==0:
                        p.slab((u,floor+.68,-.779),(.58,.451,.045),("519da4","f0c36f","c56573")[j%3],
                               "Washi")
            if face==0 and academic and j==s.floors-2:
                p.slab((0,top-.114,-.244),(width,.12,.52),LIME,"Kraft",CORE)
        if academic:
            for k in range(0,count+1,2):
                x=(k-count/2)*step
                p.slab((x,y+h*.5,-.151),(.18,h,.31),LIME,"Kraft",STONE)
        for sign in (-1,1):
            p.slab((sign*(width/2-.151),y+h*.5,-.079),(.279,h,.17),STONE,"Kraft",CORE)
    p.local()
    return top


def portico(book: Book, s: Plot, p: Part, base: float, top: float) -> None:
    """The six-column north front of Mingyuan and the smaller auditorium pediment."""
    large=s.id=="Mingyuan"
    a,z=(7.59 if large else 6.35),-s.d/2
    depth=2.679 if large else 2.41
    y=top+.171
    step=2*(a-.864)/5
    for n in range(6):
        x=(n-2.5)*step
        column(book,p,x,z-depth+.65,.053,y-.401,.42 if large else .354)
        if n==5:
            continue
        # Recess the spandrels behind the shafts so the columns remain round.
        u=x+.5*step
        p.slab((u,(y+base)/2,z-.207),(step-.181,y-base,.153),"326479","Window")
        for j in range(s.floors-1):
            p.slab((u,base+j*STOREY+.133,z-.359),(step,.154,.271),STONE,"Kraft",CORE)
        for k in (-1,0,1):
            p.slab((u+k*.21*step,(y+base)/2,z-.304),(.082,y-base,.071),LIME)
        arch(p,u,z-.656,step-.133,y-2.31,y-.38,.421,LIME,.132)
    fronton(p,y,z-depth,a*2,depth+2.61,a*.306)
    book.block((0,y-.4,z-depth/2),a*2,depth,.55+a*.306,parent=p)
    for side in (-1,1) if large else ():
        x=side*(s.w/2-2.96)
        p.slab((x,base+(top-base)*.5,z-.157),(5.56,top-base,.22),BRICK,"Kraft")
        for j in (-1,0,1):
            u=x+j*1.623
            p.slab((u,base+(top-base)*.5,z-.349),(1.195,top-base-.68,.164),"34758a","Window")
            p.slab((u,base+(top-base)*.5,z-.449),(.073,top-base-.68,.062),STONE)
            for k in range(s.floors-1):
                p.slab((u,base+.308+k*STOREY,z-.494),(1.34,.291,.2),LIME,"Kraft",CORE)
            arch(p,u,z-.591,1.26,top-1.341,top-.06,.18,BRICK,.116)
        hip(p,x,top+.056,z+.93,5.87,3.18,.927)
    hip(p,0,top,0,s.w,s.d,1.556)
    if large:
        # A smaller temple front opens towards the garden behind the hill.
        for side in (-1,1):
            for n in range(4):
                x=side*(a+1.151+n*2.06)
                p.slab((x,(top+base)/2,z-.178),(.233,top-base,.363),LIME,"Kraft",CORE)
        p.local((0,0,-z+1.02),(0,180,0))
        fronton(p,top+.12,0,10.32,3.7,1.65)
        p.local()

def library(book: Book, s: Plot, p: Part, base: float, top: float) -> None:
    """Glazed rotunda, paired book towers and a recessed reading-room screen."""
    z=-s.d/2
    for side in (-1,1):
        u=side*(s.w/2-3.414)
        p.slab((u,(base+top+2.031)*.5,z+2.53),(6.4,top+2.031-base,6.86),BRICK,"Book","b5543b")
        p.slab((u,top+1.935,z+2.53),(6.84,.37,7.33),LIME,"Kraft",CORE)
        hip(p,u,top+2.129,z+2.53,6.42,6.94,1.44)
        p.slab((u,(base+top+1.1)*.5,z-.939),(4.14,top+1.1-base,.15),"34758a","Window")
        arch(p,u,z-1.05,4.23,top-1.175,top+1.68,.25,BRICK,.249)
        for j in range(-2,3):
            h=top-1.31-base+2.09*cos(j*pi/4)
            p.slab((u+j*.963,base+h/2,z-1.072),(.189,h,.213),LIME,"Kraft",STONE)
        for j in range(4):
            p.slab((u,base+j*STOREY+.2,z-1.086),(4.25,.158,.147),STONE)
        for j in (-1,1):
            column(book,p,u+2.56*j,z-.673,.06,base+.02,.31)
            p.slab((u+j*2.746,(base+top+1.68)/2,z-.996),(.375,top+1.68-base,.197),STONE)
        p.slab((u,base+.121,z-.609),(6.787,.309,1.284),LIME,"Kraft",CORE)
        book.block((u,base,z-.6),6.43,1.21,top+2.03-base,parent=p)
    # The curved centre is glazed one folded bay at a time.
    for i in range(-6,7):
        theta=i*.112
        u=12.18*sin(theta)
        a=12.18*(1-cos(theta))
        p.local((u,0,z+a-2.718),(0,-theta*180/pi,0))
        h=top-base+1.154
        p.slab((0,base+h/2,0),(1.384,h,.158),("428197","3d8799","4f9caa")[i%3],"Window")
        p.slab((-.682,base+h/2,-.116),(.105,h,.178),LIME,"Kraft",CORE)
        for j in range(s.floors):
            p.slab((0,base+1.148+STOREY*j,-.102),(1.466,.102,.083),STONE)
        p.slab((0,top+.989,-.105),(1.435,.36,.412),LIME,"Kraft",CORE)
    p.local()
    p.slab((0,base-.018,z-1.26),(14.45,.375,3.09),LIME,"Kraft",CORE)
    for side in (-1,1):
        for x in (2.7,4.73,6.749):
            column(book,p,x*side,z-2.209,.058,base-.179,.239)
    book.block((0,base-.206,z-1.256),14.49,3.096,top+1.37-base,parent=p)
    p.slab((0,top+.177,0),(s.w+.481,.363,s.d+.441),LIME,"Kraft",CORE)
    for side in (-1,1):
        hip(p,side*12,top+.332,2.6,14.58,9.45,1.286)
    p.disc((0,top+1.178,-1.53),8.34,.854,BRICK,"Kraft",40,edge=LIME)
    dome(p,(0,top+1.429,-1.53),7.529,True)


def observatory(book: Book, s: Plot, p: Part, top: float) -> None:
    """Arched windows and an equatorial dome with the observing slit open."""
    z=-s.d/2
    for sign in (-1,1):
        for j in range(3):
            u=sign*(3.17+j*1.746)
            arch(p,u,z-.162,1.4,2.447,3.63,.166,BRICK,.135)
            for side in (-1,1):
                p.slab((u+side*.759,1.598,z-.117),(.119,1.723,.167),LIME,"Kraft",CORE)
        column(book,p,sign*1.922,z-1.24,.034,3.361,.234)
    fronton(p,3.76,z-1.711,5.04,4.26,.982)
    book.block((0,3.36,z-.854),5.04,1.708,1.37,parent=p)
    hip(p,0,top,0,s.w,s.d,1.05)
    p.rod((.495,top+.206,.447),(.495,top+1.864,.447),3.524,BRICK,"Book",24)
    dome(p,(.495,top+2.103,.447),3.608,False)


def wancui(book: Book, s: Plot, p: Part, top: float) -> None:
    z=-s.d/2
    for sign in (-1,1):
        for n in range(3):
            x=sign*(1.84+2.344*n)
            p.rod((x,.031,z-1.139),(x,3.581,z-1.139),.143,"932d22","Book",12)
            p.disc((x,.374,z-1.139),.23,.369,STONE,"Kraft",8)
            for y in (2.903,3.322):
                p.slab((x,y,z-1.139),(.424,.104,.471),KRAFT,"Kraft",CORE)
            for side in (-1,1):
                p.beam((x,2.923,z-1.145),(x+.512*side,3.434,z-1.145),.116,"8a3927")
            book.block((x,.034,z-1.139),.381,.381,3.487,parent=p)
        for n in range(13):
            x=sign*(2.729+n*.326)
            p.slab((x,1.782,z-.083),(.051,2.172,.087),"813c23","Kraft")
        for y in (.88,1.129,2.407,2.679,2.905):
            p.slab((sign*4.727,y,z-.097),(4.218,.049,.102),"813c23")
    p.slab((0,3.451,z-1.139),(s.w+.7,.257,.199),"743929","Book")
    p.slab((0,top-.067,0),(s.w+.095,.141,s.d+.09),LIME,"Kraft")
    # Concave eaves, upturned corners and ridge ornaments.
    def pt(j,side=0):
        t=abs(j/6)
        if side:
            return (j*1.342,top+.234+.642*t**6,side*5.163)
        return (j*.71,top+2.64+.186*t**8,0)

    for sign in (-1,1):
        for i in range(-6,6):
            p.panel([pt(i,sign),pt(i+1,sign),pt(i+1),pt(i)],
                    (0,-.128,0),("3c5c69","425f70")[i%2],"Kraft",CORE)
            p.beam(pt(i,sign),pt(i+1,sign),.151,SLATE)
            p.beam(pt(i,sign),pt(i),.076,"627882")
        p.panel([pt(6*sign),(sign*8.052,top+.876,5.163),(sign*8.052,top+.876,-5.163)],
                (0,-.12,0),"456b79","Kraft",CORE)
        p.beam((sign*3.73,top+2.671,0),(sign*4.673,top+3.183,0),.218,SLATE)
    p.slab((0,top+2.672,0),(8.574,.186,.251),SLATE,"Kraft",CORE)
    book.block((0,3.347,z-.83),s.w+.721,1.66,.307,parent=p)


def make() -> None:
    plan=Plan("YnuChenggong")
    book=Book(plan.name+"Halls")
    longmen(book,plan)
    for site in plan.sites.values():
        if site.form=="gate":
            gate(book,site)
        if site.form in OPEN:
            continue
        ink=palette(site)
        for s in site.blocks:
            root=book.part(s.id,(s.x,plan.floor(s.x,s.z)-GROUND,s.z),(0,s.angle,0))
            if s.id=="Bell":
                bell_tower(book,s,root)
                continue
            upper=book.part("Upper_"+s.id,parent=root)
            base=shell(book,replace(s,floors=1),root,upper,ink,False)
            top=facade(upper,s,base,ink)
            book.block((0,base,0),s.w,s.d,top-base,parent=root)
            if s.id in ("Mingyuan","Auditorium"):
                portico(book,s,upper,base,top)
            elif s.id=="Stacks":
                library(book,s,upper,base,top)
            elif s.id=="Observatory":
                observatory(book,s,upper,top)
            elif s.id=="Wancui":
                wancui(book,s,upper,top)
            elif s.form=="gym":
                roof(upper,s,ink,top,False)
            else:
                hip(upper,0,top,0,s.w,s.d,min(1.552,s.d*.146),ink.roof)
            if s.room:
                furnish(book,s,root)
    book.save()
