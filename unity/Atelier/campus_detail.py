"""Street elevations. The old west court and the river campus use different folds."""
from __future__ import annotations

from math import ceil, cos, sin, tau

from campus_facades import BASE, LOBBY, Stock, plaque
from campus_plan import Plot
from craft import Book, Part, NAVY, TEAL, RED, CREAM, SHADOW, CUT, CORE, KRAFT, PALE, GOLD, tint
from joinery import wall, column
from north_stock import DOOR, STOREY


def canopy_tag(book: Book, parent: Part, slug: str, at, span: float, height: float,
               color: str, yaw: float = 0) -> None:
    """Fibre signs are typeset from the same resource as the travel cards."""
    panel = book.part("Inscription_"+slug, at, (0,yaw,0), parent=parent)
    wall(panel,0,0,-.035,span,height,.07,color,"Book",KRAFT)
    for sign in (-1,1):
        wall(panel,0,sign*height*.434,-.043,span-.052,.014,.008,GOLD,"Gold",CUT)


def gate_folds(book: Book, s: Plot, p: Part) -> None:
    """Accordion barriers, coffered portico and cut stone on Jiaogong Road."""
    x,z = s.w/2, s.d/2
    for sign in (-1,1):
        centre = (x-1.68)*sign
        for i in range(6):
            dx=centre+(i-2.5)*.144
            p.stroke([(dx,.09,-.257),(dx,1.193,-.257),(dx,1.272,-.156),
                      (dx,1.272,.156),(dx,1.193,.257),(dx,.09,.257)],
                     .054, "7d9693",depth=.049)
            if i>0:
                for j in (-1,1):
                    p.beam((dx,.23,j*.218),(dx-.145,1.024,j*.218),.035,CREAM)
                    p.beam((dx-.145,.23,j*.17),(dx,1.024,j*.17),.035,TEAL)
            for k in (-1,1):
                p.oval((dx,.087,k*.229-.03),.068,.083,.06,NAVY,n=9)
        dx=centre-sign*.435
        wall(p,dx,.626,-.278,.116,1.252,.556,"bc3f32",edge=NAVY)
        for i in range(4):
            wall(p,dx,.41+i*.19,-.305,.078,.068,.026,CREAM)
        book.block((centre,0,0),1,.62,1.28,parent=p)
        p.slab(((x-.577)*sign,4.78,-z-.03),(.677,.074,.151),CORE)
    if s.id=="WestGate":
        canopy_tag(book,p,"WestAddress",(0,4.21,z+.013),5.77,.597,TEAL,180)
        canopy_tag(book,p,"WestCourt",(0,3.572,-z+.061),4.39,.297,RED)
        book.block((0,3.418,-z+.061),4.39,.068,.298,parent=p)


def river_gate(book: Book,s: Plot,p: Part) -> None:
    """A low stone name wall, a ribbed guardroom and an open view into campus."""
    main=s.id=="MainGate"
    x,z=s.w/2,s.d/2
    w=5.54 if main else 1.92
    a=x-w*.5
    h=1.887 if main else 2.06
    p.slab((a,h*.5,0),(w,h,.774),"f8e4c5","Kraft","f3d8b4")
    p.slab((a,h+.059,0),(w+.11,.117,.86),CREAM,"Card",KRAFT)
    for i in range(1,int(w/.46)):
        wall(p,a-w*.5+.46*i,h*.5,-.401,.009,h-.036,.014,"c5a377")
    p.slab((a,.119,-.527),(w+.058,.238,.371),NAVY,"Kraft",SHADOW)
    for j in range(ceil(w/.2)):
        u=a+(j+.5)*w/ceil(w/.2)-w*.5
        p.rod((u,.225,-.538),(u,.445,-.538),.056,TEAL,n=5,top=.103)
        p.disc((u,.463,-.53),.074,.054,RED if j%3 else GOLD,n=6)
    plaque(book,s,p,(a,h*.586,-.437),w-.191,NAVY if main else TEAL,.65)
    book.block((a,0,0),w,.79,h+.11,parent=p)
    book.block((a,0,-.532),w,.363,.44,role="Planter",parent=p)
    w=3.51 if main else 1.78
    a=w*.5-x
    p.slab((a,.48,0),(w,.96,2*z-.2),NAVY,"Book","6b7a78")
    p.slab((a,1.748,0),(w-.24,1.576,2*z-.42),"3b8792","Window","35647b")
    for side in (-1,1):
        for i in range(5):
            p.slab((a+(i*.25-.5)*(w-.12),1.76,side*(z-.139)),(.116,1.596,.153),TEAL,"Card",CORE)
        for j in range(1,4):
            p.slab((a+side*(w*.5-.067),1.76,(j*.5-1)*(z-.09)),(.131,1.598,.084),NAVY)
    p.slab((a,2.702,0),(w+.57,.338,2*z+.492),NAVY,"Kraft","435363")
    for i in range(8):
        p.slab((a+(i-3.5)*w/8,2.941,0),(.121,.141,2*z+.38),CREAM)
    p.slab((a,3.075,0),(w+.601,.127,2*z+.521),CUT,"Card",KRAFT)
    book.block((a,0,0),w,2*z-.17,2.58,parent=p)
    book.block((a,2.54,0),w+.58,2*z+.49,.598,parent=p)


def museum(book: Book, s: Plot, p: Part, ink: Stock) -> None:
    """Match the pale fins, deep soffit and copper inscription on the memory leaf."""
    z=s.d/2
    height=BASE+LOBBY
    w=s.w*.856
    p.slab((0,height-.245,-z-.615),(w,.212,1.228),ink.shade,"Kraft",KRAFT)
    p.slab((0,height-.086,-z-.676),(w+.181,.106,1.349),CREAM,"Card",GOLD)
    for i in range(26):
        p.slab(((i-12.5)*w/26,height-.394,-z-.598),(.058,.092,1.179),NAVY,"Kraft",CORE)
    for side in (-1,1):
        x=side*(w*.5-.386)
        column(p,(x,0,-z-.742),height-.352,.364,ink.reveal)
        book.block((x,0,-z-.742),.511,.511,height-.355,parent=p)
        p.slab((side*2.341,height-.553,-z-1.213),(.087,.417,.085),TEAL)
        p.slab((side*2.388,height+.409,-z-1.101),(.094,.921,.081),SHADOW)
    plate=height+.652
    wall(p,0,plate,-z-1.315,6.471,1.239,.198,"96573d","Book",GOLD)
    plaque(book,s,p,(0,plate,-z-1.351),6.255,"194958",1.127)
    for sign in (-1,1):
        for k in range(4):
            a=k*tau/4
            center=sign*2.662
            p.beam((center+.194*cos(a),plate+.194*sin(a),-z-1.405),
                   (center-.194*sin(a),plate+.194*cos(a),-z-1.405),.025,GOLD)
        p.oval((sign*2.662,plate,-z-1.43),.043,.043,.047,GOLD,"Gold",n=8)
    canopy_tag(book,p,"WestMuseum",(0,height-.605,-z-1.305),5.43,.379,RED)
    book.block((0,height-.442,-z-.679),w+.179,1.361,.443,parent=p)
    book.block((0,height-.79,-z-1.32),5.43,.102,.381,parent=p)
    book.block((0,plate-.62,-z-1.246),6.47,.292,1.24,parent=p)


def gallery_wing(p: Part, s: Plot, ink: Stock, top: float) -> None:
    x,z=s.w/2,s.d/2
    base=BASE+LOBBY
    for i in range(15):
        u=(s.w-.46)*(i/14-.5)
        p.slab((u,(base+top)/2,-z-.181),(.136,top-base,.349),ink.reveal,"Kraft",ink.reveal)
        p.slab((u+.025,(base+top)/2,-z-.366),(.032,top-base-.06,.026),"bc804b")
    for side in (-1,1):
        for i in range(1,6):
            p.slab((side*(x+.137),(base+top)/2,(i-3)*1.548),(.263,top-base,.146),ink.reveal,"Card",CORE)
    p.slab((0,top+.023,-z-.52),(s.w+.728,.194,.68),NAVY,"Book",TEAL)
    p.slab((0,top+.153,-z-.569),(s.w+.787,.069,.771),ink.reveal,"Card",CORE)


def sport_hall(p: Part, s: Plot, ink: Stock, level: float, old: bool) -> None:
    x,z=s.w/2,s.d/2
    if old:
        for side in (-1,1):
            p.local((x*side,0,0),(0,-90*side,0))
            for j in range(6):
                a=(j-2.5)*(s.d-.27)/6
                wall(p,a,level-.996,-.084,(s.d-.27)/6-.112,1.17,.079,"3b7a83","Window",KRAFT)
                for k in (-1,0,1):
                    wall(p,a+k*.263,level-.996,-.13,.036,1.18,.042,CREAM)
            p.local()
        return
    # Broad terra-cotta fascia above the pale, recessed sports concourse.
    centre=s.form=="centre"
    height=1.983 if centre else 1.38
    top=level-.74
    for side in (-1,1):
        for u,v,yaw,w in [(0,side*(z+.224),-90-90*side,s.w),
                          (side*(x+.224),0,-90*side,s.d)]:
            p.local((u,0,v),(0,yaw,0))
            wall(p,0,top-height*.5,-.187,w+.44,height,.233,"a64532",edge="96382a")
            rows=6 if centre else 4
            bays=ceil(w/(.824 if centre else .617))
            step=(w+.24)/bays
            for i in range(rows):
                for k in range(bays):
                    dx=(k-(bays-1)*.5)*step
                    col=("ce563b","d15f47","de7350","e06a49")[(i*23+k*3)%4]
                    wall(p,dx,top-height*(i+.5)/rows,-.219,step-.019,height/rows-.017,
                         .03,col,"Torn","a43f2a")
            wall(p,0,top-height-.093,-.237,w+.65,.173,.462,"f3ebd0",edge=CREAM)
            if centre:
                for i in range(ceil(w/2.4)):
                    dx=(i-(ceil(w/2.4)-1)*.5)*(w-.55)/ceil(w/2.4)
                    wall(p,dx,top-height-.37,-.039,1.518,.239,.089,NAVY,"Window",CUT)
    p.local()


def residence(book: Book,p: Part,s: Plot,ink: Stock,level: float) -> None:
    x,z=s.w/2,s.d/2
    floor_height=LOBBY if s.room else 2.94
    for side in (-1,1):
        p.local((side*x,0,0),(0,-90*side,0))
        # Solid brick stair towers with a very narrow strip of glazing.
        width=s.d*.629
        wall(p,-.038,(level+BASE)/2,-.179,width,level-BASE,.179,ink.paper,"Torn",ink.shade)
        wall(p,width*.5+.132,(level+BASE)/2,-.206,.319,level-BASE,.206,CUT,edge=CORE)
        # The projecting stairwell, including the pale return, reaches the
        # ground storey. Only the footprint of the two folded panels is solid.
        book.block((side*(x+.0895),BASE,-.038*side),.179,width,level-BASE,parent=p)
        book.block((side*(x+.103),BASE,side*(width*.5+.132)),.206,.319,level-BASE,parent=p)
        for j in range(s.floors):
            y=BASE+floor_height-.755+j*STOREY
            wall(p,-.043,y,-.213,.638,.601,.034,TEAL,"Window",ink.shade)
            wall(p,-.043,y,-.241,.043,.601,.027,CREAM)
            wall(p,-.043,y-.32,-.261,.714,.04,.112,CORE)
        p.local()
        p.slab((side*(x-.111),level-.01,-z-.441),(.182,.27,.87),ink.reveal)
    width=s.w-.411
    count=ceil(s.w/3.106)
    for k in range(1,count):
        a=width*(k/count-.5)
        for j in range(s.floors-1):
            base=BASE+floor_height+j*STOREY
            high=STOREY if j<s.floors-2 else level-base+.017
            p.slab((a,base+high*.5,-z-.393),(.139,high-.116,.656),CREAM,"Kraft","fff5cf")
            # Small paired planters at alternating balcony rails.
            if (k+2*j)%3==1:
                p.slab((a+.396,base+.182,-z-.433),(.493,.277,.313),RED,"Kraft","b9482d")
                for i in range(7):
                    at=(a+.236+i*.047,base+.307,-z-.433)
                    p.rod(at,(at[0]+cos(i)*.146,base+.479+.089*sin(i),-.469-z),.064,
                          ("368966","7fa144","f1a42f")[i%3],n=5,top=.02)
    for j in range(s.floors-1):
        base=BASE+floor_height+j*STOREY
        p.slab((0,base-.058,-z-.794),(width+.062,.188,.093),ink.reveal,"Kraft",CREAM)


def facade(p: Part, s: Plot, ink: Stock, level: float, old: bool) -> None:
    x,z=s.w/2,s.d/2
    if s.floors<2 or s.w<4.2:
        return
    base=BASE+(LOBBY if s.room else 2.94)
    span=level-base
    if old:
        # Shallow window hoods and rainheads wrap the fawn brick court.
        for side in (-1,1):
            for j in range(1,s.floors):
                high=base+j*STOREY-.34
                # The facing rainheads share a 0.9 m lane north of the track.
                reach=.377 if s.id in ("CentralStaff","Readers") else .447
                p.slab((0,high,side*(z+reach/2+.003)),(s.w+.14,.078,reach-.04),ink.reveal,"Kraft",KRAFT)
                p.slab((0,high-.037,side*(z+reach)),(s.w+.16,.107,.033),ink.roof)
            if s.form in ("library","international","auditorium"):
                a=side*(x-.48)
                p.slab((a,base+span*.5,-z-.337),(.404,span,.555),ink.paper,"Card",ink.shade)
                for i in (-1,0,1):
                    wall(p,a+i*.115,base+span*.5,-z-.634,.078,span-.082,.024,ink.reveal)
        if s.form=="library":
            for j in range(17):
                p.slab(((j-8)*.48,level+.31,-z-.258),(.117,.606,.546),ink.roof)
            p.slab((0,level+.681,-z-.431),(8.24,.152,1.06),ink.reveal,"Card",CORE)
        return
    # Blocks on the hillside are tied by a deep red outer frame. The projecting
    # vertical fins and recessed windows cast separate paper-thin shadows.
    if s.form in ("wing","dining","admin","management","law","language","auditorium"):
        rib_color=tint(ink.paper,-.085)
        count=ceil(s.w/2.34)
        for i in range(count+1):
            u=(s.w-.36)*(i/count-.5)
            depth=.62 if s.form in ("dining","management") else .386
            p.slab((u,base+span*.5,-z-depth*.5-.038),(.202,span-.045,depth),ink.paper,"Kraft",rib_color)
            if i%2==1:
                wall(p,u,base+span*.5,-z-depth-.053,.126,span-.137,.019,ink.reveal)
        p.slab((0,base-.081,-z-.29),(s.w+.137,.169,.581),ink.shade,"Card",ink.paper)
        p.slab((0,level-.084,-z-.267),(s.w+.14,.165,.574),rib_color,"Card",ink.paper)
        if s.form=="dining":
            for side in (-1,1):
                a=side*(x-.66)
                p.slab((a,base+span*.47,-z-.52),(1.27,span+.164,.768),ink.paper,"Torn",ink.paper)
            for i in range(12):
                p.slab(((i-5.5)*.453,level+.424,-z-.273),(.119,.64,.711),ink.paper)
            p.slab((0,level+.832,-z-.281),(5.49,.157,.742),ink.shade,"Kraft",ink.paper)


def elevation(book: Book, s: Plot, root: Part, upper: Part, ink: Stock, old: bool, top: float) -> None:
    if s.form=="museum":
        gallery_wing(upper,s,ink,top)
    elif s.room=="basket":
        sport_hall(upper,s,ink,top,old)
    elif s.form=="house":
        residence(book,upper,s,ink,top)
    else:
        facade(upper,s,ink,top,old)

