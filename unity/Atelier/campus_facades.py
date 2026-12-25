"""Cut walls, independent glazing, porticos and fold lines for the two visiting campuses."""
from __future__ import annotations

from dataclasses import dataclass
from math import ceil, floor, hypot, radians, sin, cos

from campus_plan import Plot, Plan, GROUND
from craft import (
    Book, Part, NAVY, RED, TEAL, CUT, CORE, PALE, KRAFT, SHADOW, CREAM, GOLD, INK, tint,
)
from north_stock import STOREY, DOOR, OPEN, RAIL
from joinery import wall, SHUTTER, SILL
from lettering import letter_stamp

BASE=.108
LOBBY=3.54
WALL=.173
PASSTHROUGH={"portal","quad"}


@dataclass(frozen=True, slots=True)
class Stock:
    paper: str
    reveal: str
    sash: str
    roof: str
    shade: str


def stock(s: Plot, old: bool) -> Stock:
    key=sum(map(ord,s.id))
    if s.form=="museum":
        return Stock("ddc6a0","fff0c6","b88b69","5c736e","b13623")
    if s.form=="library":
        return Stock("f0d6a2","fdf1d7","476c71","377b77","8b4732")
    if s.form=="portal":
        return Stock("d5af98","fff4dd","315461","835045","834233")
    if old:
        warm=("d5a170","e7bc89","e3a782","efcd98","ebcbb5")
        return Stock(warm[key%len(warm)],"fff1d4",("1c6967","9f553b","2a586d")[key%3],
                     ("4e727a","ae5441","556671")[key%3],"7c5541")
    brick=("c95841","da7150","bc4934","db7048")
    return Stock(brick[key%len(brick)],"f9e5bb","28465a","485569","722f2a")


def windows(p: Part, left: float, right: float, base: float, height: float, ink: Stock,
            seed: int, *, tall: bool, clear: bool, narrow: bool = False) -> None:
    """Every light occupies a through-cut in the wall. No solid backing behind clear panes."""
    width=right-left
    if width<1.12:
        if width>.01:
            wall(p,(left+right)/2,base+height/2,0,width,height,WALL,ink.paper,back=PALE)
        return
    count=max(1,round(width/(1.54 if narrow else 2.26)))
    post=min(.31,width*.16) if not tall else .16
    pane=(width-post)/count-post
    bottom = .46 if tall else .851
    top = .28 if tall else .424
    opening=height-bottom-top
    x=(left+right)/2
    wall(p,x,base+bottom/2,0,width,bottom,WALL,ink.paper,edge=ink.reveal)
    wall(p,x,base+height-top/2,0,width,top,WALL,ink.paper,edge=ink.reveal)
    split=base+bottom+opening*.762
    for j in range(count+1):
        a=left+j*(pane+post)
        wall(p,a+post/2,base+bottom+opening/2,0,post,opening,WALL,ink.paper,edge=ink.reveal)
        if j==count:
            continue
        centre=a+post+pane/2
        y=base+bottom+opening/2
        index=(j*13+seed)%6
        dye=("397187","468fa1","4e9daa","345a71","50899a","397587")[index]
        material="Cellophane" if clear else "Window" if index in (0,2,5) else "Card"
        color="9bd4d8" if clear else dye
        # The cut paper has a warm inner reveal and a narrow cool exterior lip.
        if clear:
            p.face([(centre+dx*pane,y+dy*opening,.087) for dx,dy in
                    [(-.5,-.5),(-.5,.5),(.5,.5),(.5,-.5)]],color,material)
        else:
            wall(p,centre,y,.076,pane,opening,.023,color,material,ink.sash,ink.sash)
        wall(p,centre,y,.024,.043,opening,.047,ink.sash,edge=ink.reveal)
        wall(p,centre,split,.006,pane,.045,.042,ink.sash,edge=ink.sash)
        if index%2==0 and not clear:
            p.face([(centre-.455*pane,split-.043,.067),(centre-.26*pane,split-.043,.067),
                    (centre-.074*pane,split-.241,.067),(centre-.226*pane,split-.241,.067)],
                   tint(dye,.241),material)
        # Recess street-level reveals under the jamb rather than leaving a
        # shelf at the lantern's height. Upstairs the full cornice remains.
        lip=.036 if base==BASE else .121
        p.slab((centre,base+bottom-.045,-lip*.5),(pane+.121,.081,lip),ink.reveal,"Kraft",CORE)
    p.slab((x,base+height-.091,-.048),(width,.128,.094),ink.reveal,"Card",CORE)


def frame(p: Part, ink: Stock, opening: float, length: float, *, fixed: bool=False) -> None:
    for side in (-1,1):
        edge=opening*.5*side
        wall(p,edge-side*.044,BASE+DOOR/2,-.052,.086,DOOR,.234,ink.sash,edge=ink.reveal)
        wall(p,edge-side*.112,BASE+DOOR/2,-.013,.046,DOOR,.16,ink.reveal,edge=CORE)
        if fixed:
            wall(p,edge*.5,BASE+DOOR/2,.061,opening/2-.032,DOOR,.092,ink.sash,edge=KRAFT)
            wall(p,edge*.5,BASE+DOOR*.6,.033,opening*.37,DOOR*.597,.021,"538293","Window",ink.reveal)
            p.rod((side*.091,BASE+.83,-.024),(side*.091,BASE+1.14,-.024),.025,GOLD,"Gold",6)
    wall(p,0,BASE+DOOR+.034,-.073,opening,.067,.236,ink.sash,edge=ink.reveal)
    wall(p,0,BASE+DOOR+(length-DOOR)/2,0,opening,length-DOOR,WALL,ink.paper)


def jambs(book: Book, parent: Part, opening: float, z: float) -> None:
    """Both returns of the folded door post are narrower than the wall cut."""
    inward = 1 if z < 0 else -1
    for side in (-1,1):
        edge=opening*.5
        book.block((side*(edge-.044),BASE,z+.065*inward),.086,.234,DOOR,parent=parent)
        book.block((side*(edge-.112),BASE,z+.067*inward),.046,.16,DOOR,parent=parent)


def plaque(book: Book, site: Plot, parent: Part, at, span: float, color: str, size=.538) -> None:
    label=book.part("Plate_"+site.id,at,parent=parent)
    wall(label,0,0,-.033,span,size,.067,color,"Book",KRAFT,tint(color,-.12))
    for sign in (-1,1):
        wall(label,0,sign*size*.442,-.041,span-.086,.019,.008,GOLD,"Gold",SHADOW)
        label.oval((sign*(span*.5-.092),0,-.053),.031,.031,.019,GOLD,"Gold",6)


def casing(book: Book,s: Plot,root: Part,ink: Stock, *, door=OPEN) -> None:
    x,z = s.w/2, s.d/2
    y = BASE+DOOR+.106
    # Stay inside the bay at shared corners and allow the full clear door width.
    w=min(s.w-.22,door+2.88)
    if s.form=="museum":
        from campus_detail import museum
        museum(book,s,root,ink)
        return
    d=.81 if s.room else .374
    root.slab((0,y+.065,-z-d/2),(w,.125,d),ink.reveal,"Card",ink.shade)
    root.slab((0,y+.165,-z-d/2),(w+.064,.06,d+.083),ink.sash,"Card",GOLD)
    stripes=max(3,round((w-.4)/.57))
    for j in range(stripes):
        x0=(j+.5)*(w-.28)/stripes-w*.5+.14
        root.slab((x0,y-.02,-z-d*.5),(.034,.038,d-.041),CORE)
    if s.room and w>door+1.34:
        for side in (-1,1):
            post=side*(w/2-.22)
            root.slab((post,(y+GROUND)/2,-z-d+.21),(.212,y-GROUND,.212),ink.reveal,"Kraft",KRAFT)
            root.slab((post,.22,-z-d+.21),(.321,.38,.321),ink.sash,"Card",CORE)
            book.block((post,.03,-z-d+.21),.321,.321,.38,parent=root)
            book.block((post,.41,-z-d+.21),.212,.212,y-.41,parent=root)
    for sign in (-1,1):
        root.slab((sign*w*.329,y+.294,-z-d+.036),(.078,.328,.114),ink.sash)
    plaque(book,s,root,(0,y+.389,-z-d-.043),min(w-.06,5.6),NAVY if s.form!="dining" else RED)
    book.block((0,y-.041,-z-d/2),w,d,.24,parent=root)
    book.block((0,y+.12,-z-d-.043),min(w-.06,5.6),.067,.538,parent=root)


def sides(s: Plot):
    x,z=s.w/2,s.d/2
    return [(0,-z,0,s.w),(-x,0,90,s.d-2*WALL),(0,z,180,s.w),(x,0,-90,s.d-2*WALL)]


def shell(book: Book,s: Plot,root: Part,upper: Part,ink: Stock,old: bool, *, canopy: bool=True) -> float:
    """A site floor and each collision band share a common local frame."""
    height = (6 if s.room=="basket" else LOBBY) if s.room else 2.94
    count = 1 if s.room=="basket" else s.floors
    top = BASE+height+(count-1)*STOREY
    main = s.form in ("museum","library","international","admin","management","law","language")
    root.slab((0,(BASE-.041)/2,0),(s.w,BASE+.041,s.d),ink.reveal,"Kraft",ink.shade)
    door=min(OPEN+.22,s.w*.62)
    if s.room:
        book.block((0,0,0),s.w,s.d,BASE,role="Deck",parent=root)
    else:
        book.block((0,GROUND,0),s.w,s.d,top-GROUND,role="Wall",parent=root)
    for i,(x,z,angle,width) in enumerate(sides(s)):
        root.local((x,0,z),(0,angle,0))
        if i==0:
            for sign in (-1,1):
                span=(width-door)/2
                centre=sign*(door/2+span/2)
                windows(root,centre-span*.5,centre+span*.5,BASE,height,ink,19+sign,
                        tall=main,clear=bool(s.room))
                if s.room:
                    book.block((centre,BASE,z+WALL*.5),span,WALL,top-BASE,parent=root)
            frame(root,ink,door,height,fixed=not s.room)
            jambs(book,root,door,z)
            if s.room:
                book.block((0,BASE+DOOR,z+WALL*.5),door,WALL,top-BASE-DOOR,parent=root)
        else:
            windows(root,-width/2,width/2,BASE,height,ink,i*7,tall=main,clear=bool(s.room))
            if s.room:
                book.block((x*(1-WALL/s.w),BASE,z*(1-WALL/s.d)),width,WALL,top-BASE,angle,parent=root)
        upper.local((x,0,z),(0,angle,0))
        for j in range(count-1):
            y=BASE+height+STOREY*j
            windows(upper,-width/2,width/2,y,STOREY,ink,7*j+13*i,tall=main or not old,
                    clear=False,narrow=s.form in ("museum","house"))
        if s.form in ("library","international","double"):
            ribs=max(2,round(width/(1.43 if s.form=="museum" else 3.86)))
            for n in range(ribs+1):
                dx=(width-.29)*(n/ribs-.5)
                if not i and abs(dx)<door/2+.34:
                    continue
                base=BASE+height
                upper.slab((dx,(base+top)/2,-.069),(.136,top-base,.141),ink.reveal,"Kraft",CORE)
    root.local()
    upper.local()
    if canopy:
        casing(book,s,root,ink,door=door)
    if count>1 and s.room:
        upper.slab((0,BASE+height+.045,0),(s.w-.36,.09,s.d-.36),PALE,"Kraft",ink.shade)
    return top



def roof(p: Part, s: Plot, ink: Stock, y: float, old: bool) -> None:
    x,z=s.w/2,s.d/2
    p.slab((0,y+.074,0),(s.w+.33,.148,s.d+.35),ink.reveal,"Card",ink.shade)
    p.slab((0,y+.181,0),(s.w+.28,.062,s.d+.29),ink.roof,"Book",CORE)
    y+=.218
    if s.form in ("gym","centre"):
        # Pleated ribs on a warm red, projecting sports hall.
        for side in (-1,1):
            p.slab((0,y-.038,side*(z+.24)),(s.w+.71,1.39,.19),ink.paper,"Torn",ink.shade)
            p.slab((0,y-.74,side*(z+.24)),(s.w+.81,.06,.21),ink.reveal,"Card",GOLD)
            for j in range(ceil(s.w/.4)):
                dx=(j+.5)*s.w/ceil(s.w/.4)-x
                p.slab((dx,y-.041,side*(z+.361)),(.048,1.211,.04),tint(ink.paper,.3))
        for side in (-1,1):
            p.slab((side*(x+.246),y-.046,0),(.211,1.335,s.d+.5),ink.paper,"Kraft",ink.shade)
        n=ceil(s.w/2.1)
        for j in range(n):
            mid=(j+.5)*s.w/n-x
            for sign in (-1,1):
                edge=mid+.5*sign*s.w/n
                p.panel([(edge,y+.28,-z),(mid,y+.748,-z),(mid,y+.748,z),(edge,y+.28,z)],(0,-.061,0),
                        "a9c9bc" if sign==1 else "6b9ca4","Origami",CORE)
        return
    if s.form in ("residence","house","nursery","shed") or old and s.form in ("hall","wing","double","dining"):
        rise=min(1.27,.201*s.d)
        half=z+.32
        for side in (-1,1):
            p.panel([(-x-.34,y+.082,half*side),(x+.34,y+.082,half*side),
                     (x+.34,y+rise+.082,0),(-x-.34,y+rise+.082,0)],(0,-.09,0),
                    ink.roof if side==1 else tint(ink.roof,.108),"Kraft",ink.shade)
            p.panel([(x*side,y,-z),(x*side,y+rise,0),(x*side,y,z)],(-side*.087,0,0),
                    ink.reveal,"Card",ink.paper)
            n=round(s.w/.725)
            for j in range(n):
                dx=(j+.5)*s.w/n-x
                p.beam((dx,y+.091,half*side),(dx,y+rise+.091,0),.024,tint(ink.roof,.31))
        p.rod((-x-.36,y+rise+.069,0),(x+.36,y+rise+.069,0),.072,ink.shade,n=6)
    else:
        for side in (-1,1):
            p.slab((0,y+.158,side*z),(s.w+.1,.315,.1),ink.reveal,"Kraft",ink.paper)
            p.slab((side*x,y+.158,0),(.1,.315,s.d-.1),ink.reveal,"Kraft",ink.paper)
        if s.w>5 and s.d>4:
            p.slab((-x*.51,y+.46,z*.42),(s.w*.22,.92,s.d*.29),ink.paper,"Card",ink.shade)
            p.slab((-x*.51,y+.971,z*.42),(s.w*.22+.26,.099,s.d*.29+.23),ink.reveal,"Card",CORE)
            if s.form in ("museum","library","international","law","language","management"):
                for j in range(6):
                    p.slab(((j-2.5)*.716+x*.38,y+.136,-z*.3),(.68,.25,s.d*.28),
                           ("5d8d91","83c9c2")[j%2],"Window",ink.reveal)
    if s.form=="house":
        for n in range(1,s.floors):
            base=BASE+LOBBY+STOREY*(n-1) if s.room else BASE+2.94+STOREY*(n-1)
            p.slab((0,base-.032,-z-.39),(s.w-.36,.136,.746),CUT,"Kraft",CORE)
            for sign in (-1,1):
                p.slab((sign*(x-.21),base+.49,-z-.39),(.089,.931,.746),ink.paper)
            p.slab((0,base+.94,-z-.747),(s.w-.31,.062,.069),SHUTTER)
            nrail=ceil(s.w/.41)
            for j in range(nrail):
                p.slab(((j+.5)*(s.w-.37)/nrail-x+.185,base+.472,-z-.747),(.028,.871,.032),ink.reveal)


def gate(book: Book, plan: Plan, s: Plot) -> None:
    p=book.part(s.id,(s.x,GROUND,s.z),(0,s.angle,0))
    from campus_detail import gate_folds, river_gate
    if not plan.old:
        river_gate(book,s,p)
        return
    x,z=s.w/2,s.d/2
    gate_folds(book,s,p)
    top=3.74
    pier=1.166
    for sign in (-1,1):
        a=sign*(x-pier/2)
        p.slab((a,(top+1.28)/2,0),(pier,top+1.28,s.d),"cca982","Kraft",CORE)
        p.slab((a,.32,0),(pier+.158,.64,s.d+.124),NAVY,"Card",TEAL)
        p.slab((a,2,-z-.063),(pier*.46,2.18,.12),CUT,"Card",KRAFT)
        p.slab((a,top+.54,-z-.093),(pier*.43,.69,.18),"aa724c","Card",CORE)
        book.block((a,0,0),pier+.11,s.d+.14,top+1.28,parent=p)
    p.slab((0,top+.536,0),(s.w-pier*2,1.072,s.d-.082),"d8b892","Card",PALE)
    book.block((0,top,0),s.w-pier*2,s.d,1.072,parent=p)
    for j in range(1,9):
        p.slab(((j/9-.5)*(s.w-2*pier),top-.072,0),(.086,.14,s.d-.114),CUT,"Card",CORE)
    for j in range(1,4):
        p.slab((0,top-.151,(j/4-.5)*s.d),(s.w-2*pier,.029,.082),CREAM)
    if s.id=="WestGate":
        for i in range(6):
            p.local(((i-2.5)*.976,top+.536,-z+.032))
            letter_stamp(p,i,.68)
        p.local()
    else:
        plaque(book,s,p,(0,top+.56,-z-.012),min(8,s.w-2*pier-.15),NAVY,.828)
