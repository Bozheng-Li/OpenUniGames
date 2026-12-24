"""The university town's open steelwork, sunshades and lake-facing library."""
from __future__ import annotations

from dataclasses import replace
from math import ceil, cos, sin, tau

from campus_plan import GROUND, OPEN, Plan, Plot
from campus_detail import canopy_tag, elevation
from campus_facades import Stock, plaque, roof, shell
from campus_life import lesson, score_sheet
from campus_rooms import Room
from craft import Book, Part, NAVY, TEAL, RED, GOLD, KRAFT, CUT, CORE, tint
from fixtures import handrail
from north_stock import STOREY

# The east wing alternates blue and brick-red engineering halls. Pale green
# sunshades tie the six teaching blocks together across Innovation Avenue.
BLUE = "407db4"
BRICK = "c75543"
JADE = "379578"
STEEL = "486072"
PARCHMENT = "ffedcc"
GRAPHITE = "283644"
WHITE = "f9f1de"


def palette(s: Plot) -> Stock:
    color = {"teaching": "87ba66", "lab": JADE, "engineering": BLUE if s.id in ("Eng1","Eng2") else BRICK,
             "research": "527e9b", "house": BRICK if s.id.startswith("East") else BLUE,
             "dining": "df8042", "auditorium": "4688a0", "admin": "6aa099",
             "cube": GRAPHITE, "gym": "4386ad"}[s.form]
    return Stock(color, WHITE, STEEL, tint(color,.27), tint(color,-.34))


def entrance(book: Book, p: Part, s: Plot) -> None:
    """An open grid over stepped terraces, with the name on the east stone."""
    width,depth,h=s.w,s.d,6.89
    for j in range(33):
        x=width*(j/32-.5)
        p.slab((x,h+.085,0),(.111,.166,depth+.042),WHITE,"Kraft",CORE)
    for j in range(7):
        z=depth*(j/6-.5)
        p.slab((0,h-.167,z),(width+.218,.334,.223),"e9ede3","Kraft","acc5c6")
    for side in (-1,1):
        for lift in (.269,.391,.513):
            p.slab((0,h+lift,side*depth*.5),(width+.107,.039,.058),WHITE)
        for i in range(17):
            p.rod((width*(i/16-.5),h+.158,side*depth*.5),
                  (width*(i/16-.5),h+.52,side*depth*.5),.028,STEEL,n=6)
        for x in (4.86,7.69,10.52,13.35):
            x*=side
            for z in (-2.12,0,2.12):
                p.rod((x,0,z),(x,5.97,z),.269,"d7d2bc","Kraft",12)
                for n in range(1,6):
                    p.disc((x,n*1.09,z),.278,.063,"a09d8e",n=12)
                p.rod((x,5.97,z),(x,6.56,z),.187,STEEL,n=10,top=.126)
                p.disc((x,6.01,z),.299,.096,WHITE,n=12)
                book.block((x,0,z),.515,.515,h,parent=p)
        # The deep verge has two differently dyed layers of clipped hedge.
        x=side*8.95
        p.slab((x,.414,-.46),(9.52,.767,5.85),"c6b397","Kraft",CORE)
        p.slab((x,.869,-.46),(9.48,.154,5.83),"76a54b","Leaf","4d713c")
        p.slab((x,1.075,-2.79),(9.46,.258,.81),"8a474a","Leaf","633944")
        book.block((x,0,-.46),9.52,5.85,.946,parent=p)
        book.block((x,.946,-2.79),9.46,.81,.258,parent=p)
        for i in range(5):
            u=side*(5.48+i*1.44)
            top=4.83+.37*(2-abs(i-2))
            p.rod((u,.9,-1.537),(u,top,-1.537),.034,WHITE,n=6)
            p.disc((u,top+.058,-1.537),.072,.086,GOLD,"Gold",n=8)
            p.cut([(u,top),(u,top-.613),(u+.825,top-.424),(u+.897,top-.106)],
                  -1.544,.019,(RED,"3c9caa","639543",GOLD,"3984b8")[i],"Origami")
    book.block((0,h-.334,0),width,depth,.51,parent=p)

    # Pair each front tread with a return to grade behind the canopy.
    for i in range(5):
        rise=(i+1)*.149
        for z in (-4.31+i*.574,3.362-i*.574):
            p.slab((0,GROUND+rise*.5,z),(8.375,rise,.574),"e0d3ba","Kraft","9e9184")
            book.block((0,GROUND,z),8.375,.574,rise,role="Deck",parent=p)
    p.slab((0,.4015,-.474),(8.375,.745,2.506),"efe6cd","Kraft",CORE)
    book.block((0,GROUND,-.474),8.375,2.506,.745,role="Deck",parent=p)
    for x in (-4.04,4.04):
        handrail(p,(x,.119,-4.5),(x,.774,-1.87),c=WHITE)
        handrail(p,(x,.774,.94),(x,.119,3.57),c=WHITE)
        for z in (-3.19,2.255):
            book.block((x,0,z),.14,2.76,1.59,role="Rail",parent=p)

    # A flat central face receives editable vertical lettering from CampusVisit.
    stone=book.part("Plate_"+s.id,(5.72,2.777,-6.817),parent=p)
    outline=[(-1.2,-2.65),(-1.51,-1.32),(-1.25,.164),(-.721,1.83),(-.09,2.692),
             (.356,2.156),(.957,.74),(1.573,-.294),(1.698,-1.673),(1.187,-1.98),(.77,-2.65)]
    stone.cut(outline,0,1.52,"ead0ae","Torn","bf9973")
    stone.cut([outline[0],outline[1],outline[2],(-.84,-.6)],-.016,.02,"d7b88c","Torn")
    stone.cut([outline[2],outline[3],outline[4],(-.411,1.456)],-.023,.037,"fff0d2","Kraft")
    stone.cut([outline[6],outline[7],outline[8],outline[9],(.898,-.562)],-.012,.018,"c8a789","Kraft")
    stone.cut([outline[0],(.687,-2.275),outline[9],outline[10]],-.013,.024,"c39c7c","Torn")
    stone.disc((0,-2.566,.749),2.063,.162,"c8a57a","Kraft",16,1.32,edge=CORE)
    book.block((0,-2.66,.736),3.09,1.522,5.36,parent=stone)


def gate(book: Book, s: Plot) -> None:
    p=book.part(s.id,(s.x,0,s.z),(0,s.angle,0))
    if s.id=="SouthGate":
        entrance(book,p,s)
        return
    width,depth,height=s.w,s.d,3.82
    for side in (-1,1):
        x=side*width*.411
        for z in (-depth*.35,depth*.35):
            p.slab((x,height*.5,z),(.353,height,.36),WHITE,"Kraft",CORE)
            p.slab((x,.38,z),(.545,.75,.56),STEEL,edge=KRAFT)
            book.block((x,0,z),.545,.56,height,parent=p)
            for k in (-1,1):
                p.beam((x,height-1.16,z),(x+k*.89,height,z),.113,STEEL)
        for y in (height,height+.62):
            p.slab((0,y,side*(depth*.48)),(width,.11,.127),STEEL,"Kraft",CORE)
        count=ceil(width/.79)
        for j in range(count):
            x=width*(j/count-.5)
            p.beam((x,height+.62*(j%2),side*depth*.48),
                   (x+width/count,height+.62*(1-j%2),side*depth*.48),.076,WHITE)
    for i in range(9):
        x=width*(i/8-.5)
        p.slab((x,height+.714,0),(.101,.135,depth+.54),WHITE,"Kraft",CORE)
        if i<8:
            p.slab((x+width/16,height+.72,0),(width/8-.116,.044,depth),"9fdad9","Cellophane")
    book.block((0,height-.06,0),width,depth,.94,parent=p)
    plaque(book,s,p,(0,height+.26,-depth*.5-.14),min(4.6,width*.71),NAVY,.657)


def balconies(p: Part, face: int, span: float, base: float, floors: int) -> None:
    """Pairs of recessed bays alternate with a fine dark screen on each side."""
    zones=((0,4),(2,6),(0,3,6),(1,5))
    dyes=("e9541d","389539","1674c1","ffae34","f5f2db")
    pitch=span/8
    z=-span/2
    p.local(rot=(0,90*face,0))
    for row in range(floors):
        floor=base+row*2.56
        openings=zones[(face+row)%len(zones)]
        for j in range(8):
            x=(j-3.5)*pitch
            if j in openings:
                x+=pitch/2
                color=dyes[(face*2+row*3+j)%5]
                width=2*pitch-.065
                p.slab((x,floor+1.197,z+1.53),(width,2.34,.083),"244054","Window",GRAPHITE)
                for n in (-1,0,1):
                    p.slab((x+n*1.32,floor+1.08,z+1.466),(.051,2.11,.061),STEEL)
                for side in (-1,1):
                    p.slab((x+side*(pitch-.06),floor+1.28,z+.738),(.076,2.54,1.472),GRAPHITE)
                p.slab((x,floor+.105,z+.536),(width,.21,2.06),PARCHMENT,"Kraft",color)
                p.slab((x,floor+2.411,z+.742),(width,.297,1.564),GRAPHITE)
                for lift in (.291,.516,.746,.96):
                    p.slab((x,floor+lift,z-.493),(width,.104,.098),color)
                    for side in (-1,1):
                        p.slab((x+side*(pitch-.077),floor+lift,z-.211),(.092,.094,.489),color)
                for n in range(6):
                    p.slab((x+(n/5-.5)*(width-.178),floor+.563,z-.446),(.053,.788,.065),color)
            elif j-1 not in openings:
                dye=("2c3944","26323d","303d47")[(row+j+face)%3]
                p.slab((x,floor+1.28,z+.43),(pitch-.018,2.548,.859),dye,"Corrugated",GRAPHITE)
                for n in range(1,8):
                    p.slab((x,floor+n*.32,z-.008),(pitch-.031,.033,.035),"465361")
                p.slab((x,floor+1.28,z-.023),(.035,2.53,.032),"394758")
    # Cut a light screen around the perimeter of the open roof.
    y=base+floors*2.56
    for j in range(5):
        p.slab((0,y+.292+j*.172,z+.098),(span-.144,.068,.095),WHITE)
    for j in range(16):
        p.slab(((j/16-.5)*span+.12,y+.571,z+.114),(.066,.97,.071),WHITE)
    for j in range(1,8):
        x=(j-4)*pitch
        p.slab((x,y+.62,z+1.28),(.126,.961,2.21),WHITE,"Card",dyes[(j+face)%4])
    p.local()


def library_steps(book: Book, root: Part, s: Plot) -> None:
    for side in (-1,1):
        x=side*6.07
        z=-s.d/2
        for i in range(6):
            height=.159*(i+1)
            centre=z-3.786+i*.524
            root.slab((x,GROUND+height*.5,centre),(3.966,height,.524),"dacbb3","Kraft","a69683")
            book.block((x,GROUND,centre),3.966,.524,height,role="Deck",parent=root)
        root.slab((x,GROUND+.477,z-.462),(3.966,.954,.891),"e2d4bd","Kraft",CORE)
        book.block((x,GROUND,z-.462),3.966,.891,.954,role="Deck",parent=root)
        for end in (-1,1):
            u=x+1.876*end
            handrail(root,(u,.14,z-3.939),(u,1,z-1.018),c=WHITE)
            book.block((u,GROUND,z-2.463),.116,3.047,1.815,role="Rail",parent=root)


def cube(book: Book, s: Plot, root: Part, upper: Part, ink: Stock) -> None:
    """Raise the perforated cube above the reading room and its white piers."""
    base=shell(book,replace(s,floors=1),root,upper,ink,False)
    span=s.w+1.6
    tiers=s.floors-1
    high=base+tiers*2.56
    upper.slab((0,base+.052,0),(span,.104,span),STEEL,"Kraft",CORE)
    upper.slab((0,(base+high)*.5,0),(span-3.1,high-base,span-3.1),GRAPHITE,"Book")
    for face in range(4):
        angle=face*tau/4
        upper.local(rot=(0,90*face,0))
        for x in (-11.37,-8.59,-3.53,3.53,8.59):
            z=-11.37
            upper.slab((x,base*.5,z),(.503,base,.503),WHITE,"Kraft","d3c7ae")
            book.block((x*cos(angle)+z*sin(angle),0,z*cos(angle)-x*sin(angle)),.503,.503,base,parent=upper)
        balconies(upper,face,span,base,tiers)
    upper.slab((0,high+.085,0),(span+.036,.17,span+.036),"adb7b5","Card",CORE)
    upper.slab((0,high+.192,0),(10.2,.079,10.2),"598497","Window",WHITE)
    for j in range(11):
        for x,z,w,d in ((j-5,0,.083,10),(0,j-5,10,.083)):
            upper.slab((x,high+.267,z),(w,.064,d),WHITE)
    for i,color in enumerate(("268f46","1681bb","f18c24","eb5924")):
        x,z=5.98*(-1 if i%2 else 1),5.98*(-1 if i<2 else 1)
        upper.slab((x,high+.657,z),(3.17,1,3.17),WHITE,"Kraft",color)
        upper.slab((x,high+1.183,z),(3.32,.083,3.32),WHITE)
        upper.slab((x,high+1.24,z),(2.97,.028,2.97),STEEL)
        for j in range(3):
            for side in (-1,1):
                upper.slab((x,high+1.34+j*.156,z+side*1.58),(3.28,.071,.072),WHITE)
                upper.slab((x+side*1.58,high+1.34+j*.156,z),(.072,.071,3.28),WHITE)
    book.block((0,base,0),span,span,high-base+.17,parent=root)
    library_steps(book,root,s)


def solar_shades(p: Part, s: Plot, top: float, ink: Stock) -> None:
    """Long eaves and bright vertical blades on the sun-facing galleries."""
    base=top-(s.floors-1)*STOREY
    for side in (-1,1):
        p.local(rot=(0,180 if side==1 else 0,0))
        for floor in range(s.floors):
            y=base+floor*STOREY
            p.slab((0,y-.09,-s.d*.5-.247),(s.w+.18,.168,.649),WHITE,"Kraft",CORE)
            p.slab((0,y-.146,-s.d*.5-.594),(s.w+.21,.068,.047),ink.paper)
        count=ceil(s.w/3.3)
        for i in range(count+1):
            x=(i/count-.5)*(s.w-.11)
            p.slab((x,(base+top)*.5,-s.d*.5-.344),(.115,top-base,.564),ink.paper,"Origami",WHITE)
    p.local()
    if s.form=="teaching":
        for j in range(2):
            x=(1-2*j)*(s.w/2-.56)
            p.slab((x,(base+top)*.5,-s.d/2-.26),(.84,top-base,.64),ink.paper,"Kraft",CUT)


def gallery_links(book: Book, plan: Plan) -> None:
    # The canopies pass over the footpath. Only the two ends bear on the
    # buildings, so the ground-floor aisle and camera stay clear underneath.
    p=book.part("LabLinks")
    for i in range(1,5):
        west=plan.sites[f"Eng{i}"]
        east=plan.sites[f"Lab{i}"]
        a=west.x+west.d/2
        b=east.x-east.w/2
        z=west.z
        for y in (3.85,6.47):
            p.slab(((a+b)*.5,y,z),(b-a,.18,1.83),PARCHMENT,"Kraft",CORE)
        for side in (-1,1):
            edge=z+side*.896
            p.beam((a,4.86,edge),(b,4.86,edge),.068,TEAL)
            for k in range(8):
                start=a+(b-a)*k/8
                p.beam((start,3.94,edge),(start,6.38,edge),.082,WHITE)
                p.beam((start,3.94,edge),(start+(b-a)/8,6.38,edge),.052,STEEL)
        book.block(((a+b)*.5,3.76,z),b-a,1.83,2.8,parent=p)


def theatre(room: Room) -> None:
    """A clear central aisle leads between the seats to the rehearsal platform."""
    p,z=room.p,room.z
    p.slab((0,.104,z-1.9),(11,.187,3.7),"c38755","Kraft",CORE)
    room.solid(0,z-1.9,11,3.7,.1975,"Deck")
    p.slab((0,1.755,z-.149),(10.78,3.11,.19),STEEL,"Kraft",CORE)
    p.slab((0,3.076,z-.42),(11.2,.51,.432),BRICK,"Kraft",GOLD)
    room.solid(0,z-.14,10.78,.236,3.31)
    canopy_tag(room.book,p,"HallCulture",(0,2.46,z-.34),4.24,.58,NAVY)
    for side in (-1,1):
        for j in range(7):
            x=side*(3.64+j*.29)
            p.cut([(x-.19,.202),(x+.19,.202),(x+.255,2.859),(x-.255,2.859)],
                  z-.57-.05*(j%2),.093,"a7342e" if j%2 else RED,"Origami",GOLD)
        room.solid(4.51*side,z-.445,2.26,.383,2.86)
        for i in range(4):
            for j in range(5):
                room.chair(side*(1.65+i*1.236),1.944-1.78*j,180)
        room.turn(0,0)


def interior(book: Book, s: Plot, root: Part) -> None:
    room=Room(book,s,root)
    room.mat()
    if s.room=="stacks":
        room.library()
        room.shelf(0,room.z-.38,5.8,rows=5)
        canopy_tag(book,room.p,"ReadingBar",(0,2.89,room.z-.89),4.32,.53,NAVY)
    elif s.room in ("studio","class"):
        room.classroom()
        if s.w>20:
            for side in (-1,1):
                for offset in (3.1,room.x-2.23):
                    for z in (-.91,1.45):
                        room.table(side*offset,z,1.864,"screen" if s.room=="studio" else "desk")
                        room.chair(side*offset,z-.865,180)
        lesson(room)
    elif s.id=="Culture":
        theatre(room)
    elif s.room=="lounge":
        room.lounge()
        canopy_tag(book,room.p,"Hall"+s.id,(0,2.41,room.z-.42),3.19,.55,BRICK)
    elif s.room=="basket":
        room.gym()
        score_sheet(room)
    elif s.room=="canteen":
        room.canteen()
    else:
        raise ValueError(f"Unknown GDUT room: {s.room}")


def make() -> None:
    plan=Plan("GdutDxc")
    book=Book(plan.name+"Halls")
    for site in plan.sites.values():
        if site.form=="gate":
            gate(book,site)
        if site.form in OPEN:
            continue
        ink=palette(site)
        for s in site.blocks:
            root=book.part(s.id,(s.x,0,s.z),(0,s.angle,0))
            upper=book.part("Upper_"+s.id,parent=root)
            if s.form=="cube":
                cube(book,s,root,upper,ink)
            else:
                top=shell(book,s,root,upper,ink,False)
                roof(upper,s,ink,top,False)
                if s.form in ("teaching","lab","engineering","research"):
                    solar_shades(upper,s,top,ink)
                else:
                    elevation(book,s,root,upper,ink,False,top)
            if s.room:
                interior(book,s,root)
    gallery_links(book,plan)
    book.save()
