"""Heliotropes, a long washi pull, and the folded edge of sunrise."""
from __future__ import annotations

from math import cos,sin,radians,tau,pi,sqrt
from random import Random

from craft import Book,Part,Vector,P,turn,tint,arc,bezier,X,Y,Z,ZERO,RED,ROSE,CREAM,NAVY,TEAL,SUN,CUT,PALE,KRAFT,CORE,SHADOW,INK,GOLD
from fixtures import bench,handrail
from joinery import column,wall
from garden import CANOPY,LEMON,tuft,cushion,blossom
from lettering import capitals,mail_plane
from gears import gear

GILT="f69716"
HONEY="ed7212"
CHOCOLATE="6c3622"
BERRY="462424"
UMBER="854620"
DANDELION="ffe23f"
LEAF="66953c"
FRINGE="91b644"
STRAW="d09d4d"
HEMP="9c7738"
FERN="347349"
MOSS="405a36"
NECTAR="ecaa29"
DYE=("ffba23","ffcc2a","ffd62f","f8aa12","ffe343","f89119")
HEIGHTS=(1.569,1.792,2.014)
XMARK=(1.253,2.421,3.669,4.939)


def petal(p: Part,inner: Vector,outer: Vector,w: Vector,c: str,dip: float,thin: bool) -> None:
    center=inner.lerp(outer,.53)+Z*dip
    base=inner.lerp(center,.24)
    for side in (-1,1):
        q=w*side
        band=[inner,base+q*.344,center+q+Z*.023,center.lerp(outer,.547)+q*.713+Z*.021,
              outer+q*.211,outer,center-Z*.036]
        dye=tint(c,.14,UMBER) if side<0 else c
        if thin:
            p.face(band if side>0 else reversed(band),dye,"Leaf")
        else:
            p.panel(band,(0,0,.012),dye,"Origami",tint(c,.16,CHOCOLATE),GILT)


def face(p: Part,breed: int,detail: bool=True) -> None:
    rng=Random(201+breed*31)
    n=15+breed%4
    width=.098
    for layer in range(3 if detail else 2):
        for i in range(n):
            a=tau*(i+layer*.498)/n+breed*1.7
            ray=Vector((cos(a),sin(a),0))
            tangent=Z.cross(ray)
            root=ray*.188-Z*(.026*layer)
            point=ray*(.589-.066*layer+rng.uniform(-.031,.024))-Z*(.089*layer+rng.uniform(-.087,.056))
            petal(p,root,point,tangent*(width-layer*.009),DYE[(i%2+breed+layer)%6],rng.uniform(-.037,-.014),not detail)
    stock="Origami" if detail else "Leaf"
    for r,z,d,c in ((.293,.025,.073,FERN),(.285,-.078,.101,HONEY),(.256,-.093,.045,CHOCOLATE),(.223,-.111,.035,BERRY)):
        p.rod((0,0,z+d),(0,0,z),r,c,stock,24,r*.989)
    total=102 if detail else 22
    for j in range(total):
        t=j*2.399963
        r=.243*sqrt((j+.6)/total)
        u=Vector((cos(t),sin(t),0))
        v=Z.cross(u)
        q=u*r-Z*(.117+.039*cos(5.616*r))
        pigment=(HEMP,"ac6431","7e4724")[j%3] if r<.184 else (SUN if j%2 else "d27620")
        if detail:
            a,b,d,e=q-u*.024,q+v*.017,q+u*.022,q-v*.018
            mid=q-Z*.015
            for k,(s,f) in enumerate(((a,b),(b,d),(d,e),(e,a))):
                p.face([s,f,mid],pigment if k<2 else tint(pigment,.137,BERRY),"Punched")
        else:p.face([q-u*.031,q+v*.034,q+u*.027,q-v*.03],pigment,"Leaf")
    if not detail:return
    for i in range(9):
        a=tau*i/9
        u=Vector((cos(a),sin(a),0))
        p.blade(Z*.068,u*.363+Z*.087,Z.cross(u)*.094,Z*.039,FERN,"Origami")
    p.oval((0,0,-.217),.057,.057,.078,HONEY,"Gold",12,edge=HONEY)
    p.oval((0,0,-.221),.021,.021,.023,CHOCOLATE,"Card",9)


def stem(p: Part,h: float,seed: int,heavy: bool=False) -> None:
    rng=Random(seed)
    base=Vector((rng.uniform(-.102,.11),0,.083))
    end=Vector((0,h,.162 if heavy else .048))
    mid=(base+end)*.533+X*.039
    stock="Origami" if heavy else "Leaf"
    p.rod(base,mid,.038 if heavy else .028,FERN,stock,6,.043 if heavy else .031)
    p.rod(mid,end,.04 if heavy else .031,LEAF,stock,6,.034 if heavy else .026)
    if heavy:
        p.stroke([base-Z*.034,mid-Z*.042,end-Z*.029],.013,FRINGE,stock)
        p.rod(end,end-Z*.144,.069,MOSS,stock,8,.091)
    for k in range(5 if heavy else 3):
        p0=base.lerp(end,.24+k*(.133 if heavy else .208))
        t=k*2.399+seed*11.827
        axis=Vector((cos(t),.211+rng.uniform(-.211,.224),sin(t)))
        shoulder=p0+axis*.18+Y*.061
        point=shoulder+axis*.384-Y*rng.uniform(.083,.16)
        c=LEMON[k%4]
        across=Y.cross(axis)*(.158 if heavy else .139)
        ridge=p0.lerp(point,.646)+Y*.121
        p.beam(p0,shoulder,.025,LEAF,stock)
        for side in (-1,1):
            w=across*side
            up=shoulder.lerp(point,.414)+w+Y*.079
            q=[shoulder,shoulder.lerp(point,.116)+w*.763+Y*.074,up,
               shoulder.lerp(point,.766)+w*.547+Y*.079,point,ridge]
            if heavy:
                p.panel(q,(0,-.013,0),c if side==1 else LEAF,"Leaf",FERN,tint(FERN,.318,FRINGE))
                p.beam(ridge+Y*.012,up+Y*.006,.011,FRINGE,"Leaf")
            else:p.face(q,c if side==1 else LEAF,"Leaf")
        if heavy:p.stroke([shoulder,ridge+Y*.014,point],.016,"cdd258","Leaf")



def rank(book: Book) -> None:
    made={}
    for row,h in enumerate(HEIGHTS):
        z=row*2-2
        planting=book.part(f"Stems{row}",(0,0,z))
        p=book.part(f"Actuator{row}",(0,0,z))
        for side in (-1,1):
            p.rod((side*1.169,h,.188),(side*5.339,h,.188),.047,KRAFT,"Kraft",7)
            for k,distance in enumerate(XMARK):
                x=side*distance
                n=k+(4 if side>0 else 0)
                planting.local((x,.061,-.021))
                stem(planting,h-.061,123+row*29+n,True)
                planting.local()
                pose=book.part(f"Face{row}_{n}",(x,h,0),parent=planting)
                seed=(row+k+side)%4
                name=f"Disc{row}_{n}"
                if seed in made:
                    disk=book.link(made[seed],name,ZERO,parent=pose)
                else:
                    disk=book.part(name,parent=pose)
                    face(disk,seed)
                    made[seed]=disk
                arrow=book.part(f"Fin{row}_{n}",(0,.217,-.162),parent=disk)
                if k<2:
                    arrow.cut([(-.048,-.068),(-.048,.104),(-.107,.083),(0,.251),(.107,.083),(.048,.104),(.048,-.068)],
                              -.018,.031,CREAM,"Stationery",HONEY,BERRY)
                    arrow.rod((-.051,0,0),(.051,0,0),.021,NECTAR,"Gold",6)
                    for a in range(6):
                        arrow.oval(((a%2-.5)*.037,.022+.047*(a//2),.015),.012,.012,.006,UMBER,"Kraft",6)
                else:
                    arrow.cut([(-.059,.026),(0,.222),(.065,.026)],0,.019,SUN,"Gold",UMBER,BERRY)
                p.beam((x-.097,h+.659,.036),(x+.097,h+.659,.036),.031,TEAL)
                p.cut([(x-.096,h+.673),(x,h+.546),(x+.096,h+.673)],-.001,.053,TEAL,"Card",CORE)
                p.rod((x,.116,.211),(x,h+.669,.211),.049,HEMP,n=6)
                p.rod((x,h+.647,.211),(x,h+.647,.018),.036,HEMP,n=6)
                book.block((x,.046,z+.121),.144,.118,h,role="Trunk")
        # The rack drives the front cog anticlockwise. Its two neighbours follow the shaft.
        p.rod((-1.194,.128,.053),(-1.194,1.089,.053),.069,NAVY,n=7)
        p.rod((-1.194,.747,.121),(-1.194,.747,-.232),.063,GOLD,"Gold",8)
        p.rod((-1.194,.647,.184),(-1.194,h,.184),.041,KRAFT,n=7)
        wall(p,-1.193,.258,-.213,.498,.238,.036,TEAL,"Card",CORE)
        capitals(p,str(row+1),(-1.193,.25,-.235),.172,CREAM)
        needle=book.part(f"Compass{row}",(-1.191,.747,z-.287))
        needle.local((-0.,0,0),(-90,0,0))
        gear(needle,.396,20,TEAL,"Card",5)
        needle.local()
        needle.oval((0,0,-.097),.264,.263,.052,NAVY,"Card",28,edge=CORE)
        needle.cut([(-.064,-.125),(-.064,.047),(-.129,.045),(0,.295),(.129,.045),
                    (.064,.047),(.064,-.125)],-.124,.029,GOLD,"Gold",CORE)
        needle.oval((0,-.123,-.149),.062,.04,.046,PALE,"Card",8)
        pin=book.part(f"Follower{row}",(-1.776,.747,z-.277))
        pin.local(ZERO,(-90,0,0))
        gear(pin,.19,10,GOLD,"Gold",5)
        pin.local()
        p.cut([(-1.305,1.367),(-1.193,1.203),(-1.065,1.367)],-.349,.053,RED,"Origami",KRAFT)
        p.rod((-1.187,1.297,-.313),(-1.187,1.297,.203),.031,TEAL,n=6)


def earth(book: Book) -> None:
    p=book.part("Farm")
    rng=Random(793)
    p.flat([(-6.83,-3.538),(-5.252,-5.311),(-1.623,-5.774),(2.938,-5.614),(6.899,-4.827),
            (7.476,-1.337),(6.637,5.938),(3.417,6.096),(.241,5.769),(-6.959,4.517)],
           .021,.173,"97b35c","Kraft",STRAW)
    for side in (-1,1):
        for j in range(6):
            z=-2.927+j*1.06
            line=bezier((side*.93,.053,z),(side*2.468,.103,z+side*.08),(side*4,.168,z-side*.061),
                        (side*6.698,.048,z+.211),10)
            step=.094 if j%2==0 else .114
            p.band([q-Z*.298 for q in line],[q+Z*.298 for q in line],(0,-step-.092,0),
                   "ad843f" if j%2 else "bb9448","Kraft",HEMP)
            p.stroke([q+Y*.015+Z*.269 for q in line],.046,STRAW,"Kraft")
            p.stroke([q+Y*.016-Z*.281 for q in line],.047,HEMP,"Kraft")
            for k in range(13):
                q=Vector((side*rng.uniform(.981,6.508),.101,z+rng.uniform(-.407,.426)))
                tuft(p,q,rng.uniform(.191,.377),LEMON,rng.randrange(1999),6)
    for j in range(16):
        p.slab((rng.uniform(-.119,.134),.095,-3.403+j*.388),
               (rng.uniform(1.032,1.399),.068,.281),SILT,"Kraft",HEMP)
    for s in (-1,1):
        for start,end in ((-6.532,-1.494),(1.436,6.674)):
            z=-4.894 if s<0 else 4.692
            if s>0 and start<0:continue
            a,b=Vector((start,.061,z)),Vector((end,.061,z))
            for j in range(9):
                q=a.lerp(b,j/8)
                p.slab(q+Y*.323,(.077,.651,.102),HEMP,"Kraft",KRAFT)
                p.slab(q+Y*.642,(.117,.036,.149),KRAFT,"Kraft",CORE)
            for y in (.212,.534):
                p.beam(a+Y*y,b+Y*y,.074,CORE,"Kraft",.057)
            book.block((a+b)*.5,end-start,.131,.632,role="Rail")
    for sign in (-1,1):
        for j in range(2):
            z0,z1=(-4.791,-4.201) if j==0 else (-2.756,4.48)
            x=sign*6.681
            for k in range(max(1,round(z1-z0)*2)):
                t=k/max(1,round(z1-z0)*2)
                q=Vector((x,.172,z0+(z1-z0)*t))
                cushion(p,q,.472,.919,LEMON[k%4],Y,k+9)
                cushion(p,q+Y*.239,.344,.911,LEMON[k%3+2],Y,k+3)
    bench(book.part("Wicker",(5.618,.039,-2.555),(0,-63,0)),HEMP)
    book.block((5.617,.03,-2.555),1.943,.543,.929,-63,"Seat")


SILT="f0c387"


def wild(book: Book) -> None:
    """Linked bunches repeat only at opposite corners. The walking aisles stay clear."""
    groups={}
    rng=Random(1381)
    at=0
    for row,z in enumerate((-4.46,-2.824,-1.039,.923,2.928,3.989)):
        for side in (-1,1):
            for k in range(3):
                if row==0 and side>0 and k==2 or row==5 and side<0:continue
                if row==1 and side>0 and k==2:continue
                if 0<row<4 and k==0:continue
                origin=Vector((side*(1.85+k*1.788),.084,z))
                key=(k+row*2+(side>0))%7
                label=f"Strip{at}"
                at+=1
                size=rng.uniform(.91,1.12)
                scale=(size*.931,size*(.832 if row==0 else .944)+.031*row,size)
                rot=(0,rng.uniform(-12,11),0)
                if key in groups:
                    book.link(groups[key],label,origin,rot,scale=scale)
                    continue
                strip=book.part(label,origin,rot,scale=scale)
                groups[key]=strip
                for j in range(6):
                    x=(j%3-1)*.624+rng.uniform(-.101,.1)
                    q=Vector((x,0,.514*(j//3-.5)+rng.uniform(-.122,.124)))
                    r=rng.uniform(.448,.679)
                    h=rng.uniform(1.111,1.827)
                    strip.local(q)
                    stem(strip,h,key*24+j)
                    if(j+key)%4==0:
                        strip.local()
                        bud=q+Y*h
                        strip.rod(bud-Y*.076,bud+Y*.147,.133,LEAF,"Leaf",8,.053)
                        for s in range(6):
                            a=tau*s/6
                            v=Vector((cos(a),0,sin(a)))
                            strip.blade(bud+v*.073,bud+Y*.226+v*.039,Y.cross(v)*.061,Y*.071+v*.044,
                                        DYE[(s+key)%len(DYE)],"Leaf")
                    else:
                        strip.local(q+Y*h,(rng.uniform(-23,38),rng.uniform(-41,41),rng.uniform(-23,21)),(r,r,r))
                        face(strip,key+j,False)
                    strip.local()


def binding(book: Book) -> None:
    p=book.part("Stuck",(.168,1.148,-.431),(0,0,19))
    for j in range(18):
        leaf=book.part(f"Tape{j}",(j*.111,0,0),parent=p)
        leaf.cut([(0,-.168),(.112,-.168),(.112,.169),(0,.169)],-.007,.016,"f36d61","Washi",CORE,ROSE)
        leaf.cut([(0,-.147),(.11,-.147),(.11,-.094),(0,-.094)],-.011,.006,PALE,"Washi",CORE)
        leaf.oval((.053,.048,-.016),.033,.033,.011,PALE,"Washi",8)
        if j==17:
            leaf.cut([(.111,-.171),(.198,-.12),(.191,.122),(.104,.172)],-.009,.016,GOLD,"Origami",CORE)
            leaf.cut([(.139,-.04),(.093,.013),(.139,.055)],-.018,.014,TEAL,"Card",CORE)
    # The spool is left beside the next cut edge rather than vanishing between frames.
    core=book.part("Spool",parent=p)
    core.local((0,.167,0))
    core.ring((0,0,0),.094,.022,.337,KRAFT,"Kraft",18,edge=CORE)
    core.local()
    for side in (-1,1):
        p.rod((side*.012+.918,.118,.592),(side*.012+.918,.118,-.002),.039,KRAFT,n=6)
    nest=book.part("RepairRack",(1.835,.361,.212))
    nest.slab((0,.025,0),(.823,.092,.431),CORE,"Card",KRAFT)
    for side in (-1,1):
        nest.rod((.344*side,-.287,.005),(.344*side,.013,.005),.027,SHADOW,n=7)


def sunrise(book: Book) -> None:
    hinge=book.part("Solstice",(.573,.2,5.251))
    base=book.part("SunStand")
    base.rod((-1.293,.186,5.251),(2.463,.186,5.251),.098,HEMP,"Kraft",8)
    for x in (-1.183,2.375):
        base.rod((x,.185,5.251),(x,.044,5.251),.149,KRAFT,"Kraft",7)
    for x in (-.575,.575):
        hinge.rod((x,0,0),(x,1.344,0),.052,STRAW,"Kraft",8)
    outer=book.part("Daybreak",(0,2.786,.029),parent=hinge)
    n=64
    outer.oval((0,0,0),1.766,1.766,.166,HONEY,"Kraft",n,edge=SHADOW)
    outer.oval((0,0,-.045),1.667,1.667,.057,GILT,"Gold",n,edge=CORE)
    outer.oval((0,0,-.082),1.512,1.512,.047,GOLD,"Origami",n,edge=GILT)
    for i in range(16):
        a,b=i*tau/16,(i+1)*tau/16
        outer.panel([(0,0,-.213),(cos(a)*1.441,sin(a)*1.441,-.093),(cos(b)*1.441,sin(b)*1.441,-.093)],
                    (0,0,.031),DANDELION if i%2 else GOLD,"Origami",CORE)
    outer.oval((0,0,-.241),.364,.364,.071,"ffea84","Gold",28,edge=GOLD)
    for j in range(24):
        a=tau*j/24
        tip=2.731 if j%2 else 2.31
        beam=book.part(f"Beam{j}",(cos(a)*1.627,sin(a)*1.627,.097),(0,0,j*15-90),parent=outer)
        ray=book.part(f"Sunray{j}",parent=beam)
        for s in (-1,1):
            ray.panel([(0,0,-.031),(.198*s,.131,.04),(.111*s,.59,.02),(0,tip-1.627,.037)],
                      (0,0,.041),DYE[(j+s)%6],"Origami",HONEY,GILT)
        ray.beam((0,.074,-.029),(0,tip-1.683,.03),.019,CUT,"Card")


def insects(book: Book) -> None:
    for j in range(7):
        p=book.part(f"Moth{j}",(-2+j*.617,2.384,1.212))
        p.rod((0,0,-.124),(0,.023,.097),.023,BERRY,n=5,top=.028)
        for s in (-1,1):
            p.beam((0,.03,.084),(s*.031,.074,.142),.006,INK)
            w=book.part(f"Moth{j}_{s}",parent=p)
            c=ROSE if j%2 else PALE
            w.flat([(0,-.02),(.093*s,-.119),(.152*s,-.084),(.167*s,.029),(.087*s,.079),(0,.031)],
                   .001,.013,RED if j%2 else SUN,"Origami",SHADOW,c)
            w.blade((0,0,0),(.209*s,.017,.149),Z*.103,Y*.052,c)
            w.disc((s*.112,.043,.071),.023,.011,INK,n=8)


def make() -> None:
    book=Book("SunField")
    earth(book)
    rank(book)
    wild(book)
    binding(book)
    sunrise(book)
    insects(book)
    book.save()

