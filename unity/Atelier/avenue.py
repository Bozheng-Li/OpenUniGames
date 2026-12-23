"""Zigzag paper veins between two diverging paths under the Xiasha ginkgos."""
from __future__ import annotations

from math import atan2, cos, degrees, pi, radians, sin, sqrt, tau
from random import Random

from craft import Book,Part,P,Vector,X,Y,Z,ZERO,ATLAS,point,tint,turn,CUT,CORE,GOLD,CREAM,KRAFT,PALE,NAVY,TEAL,SUN,SHADOW,RED
from fixtures import bench
from garden import bough,tuft,cushion,tree,CANOPY,LEMON,EMBER
from lamps import lantern

AMBER=("f58f26","ffad27","ffbe38","ffd542","ffe665","ffef95")
HONEY=("df671f","f98822","ffab27","f5c822","ffdc65","ffdc6c")
LIGHT=("e39c2a","e7b227","fbd627","ffde55","ffee79","fff5b6")
RED_MAPLE=("9c362a","c5372b","dd482c","f36a3b","ff9976")
OAK="754533"
INLAY="955022"
HEART="c6531d"
SPA="226453"
YELLOW="ffd04d"
RUSSET="84492a"


def fan(p: Part,r: float,shade: str,detail: int,stock: str="Leaf") -> None:
    """A bilobed blade with a deep sinus, a raised crease and bifurcated veins."""
    root=Vector((0.,0.,r*.219))
    left=[(0.,.644),(.076,.918),(.23,.946),(.347,.916),(.398,.945),(.54,.873),(.693,.837),
          (.741,.786),(.843,.717),(.869,.593),(.899,.517),(.772,.444),(.541,.369),(.384,.245),(.233,.13)]
    if detail<=0:
        left=[left[i] for i in (0,1,3,5,7,9,11,13)]
    for sign in (-1,1):
        points=[root+Vector((r*sign*x,r*(.058*z-.173*x+.068*x*x),r*z)) for x,z in left]
        paper=tint(shade,.146,HEART) if sign<0 else shade
        for j in range(len(points)-1):
            f=[root,points[j],points[j+1]]
            if sign<0:
                f.reverse()
            p.face(f,paper if j%3 else tint(paper,.118),stock)
            if detail>0:
                q=Y*(.029*r)
                p.face([v-q for v in reversed(f)],tint(shade,.228,HEART),stock)
                p.face([f[1],f[2],f[2]-q,f[1]-q],CORE,stock)
        if detail>0:
            for j in (1,5,11) if detail==1 else (1,3,5,7,9,11):
                middle=root.lerp(points[j],.486)+Y*(.019*r)
                for a,b in ((root,middle),(middle,points[j]),(middle,points[j+1])):
                    w=Vector((.012*r if a==root else .008*r,0,0))
                    p.face([a-w+Y*.002,a+w+Y*.002,b+Y*.003],INLAY if j%4==1 else CUT,stock)
    if detail>0:
        p.beam((0,0,-.278*r),root,.031*r,INLAY,stock)
    else:
        p.face([(-.032*r,0,0),(.032*r,0,0),root],HEART,stock)
        for a in (-1,1):
            for x,z in ((.097,.91),(.476,.844),(.722,.648)):
                end=root+Vector((r*a*x,r*(.058*z-.173*x+.068*x*x),r*z))
                p.face([root-X*r*.027,root+X*r*.027,end+Y*.005],INLAY if x<.1 else "ffdf73",stock)


def spray(p: Part,q: Vector,a: float,bank: float,size: float,palette: tuple[str,...],rng: Random) -> None:
    """Fanned clusters overlap like little tied bundles on the tips of pleated twigs."""
    for i in range(7):
        angle=a+(i-3)*23
        tilt=bank+(.47-abs(i-3)*.239)*26+rng.uniform(-16,16)
        p.local(q+Y*((3-abs(i-3))*.029*size),(tilt,angle,(-3+i)*11+rng.uniform(-13,13)))
        fan(p,size*(1.04-.078*abs(i-3))*rng.uniform(.819,1.122),rng.choice(palette),0)
    p.local()


def ginkgo(p: Part,seed: int,palette: tuple[str,...]) -> None:
    rng=Random(seed)
    lean=Vector((rng.uniform(-.33,.28),0,rng.uniform(-.32,.33)))
    stem=[]
    for i in range(14):
        base=Y*(.486*i-.074)
        stem.append(base+lean*(i/13)+X*sin(i*1.1+seed)*(.015+.006*i)+Z*cos(i*.78+seed)*.041)
    bough(p,stem,.264,.037,10)
    for j in range(8):
        a=tau*j/8+.357*seed
        outward=X*sin(a)+Z*cos(a)
        bough(p,[stem[2],stem[1]+.131*outward,stem[0]+outward*.394+Y*.177,stem[0]+outward*.592+Y*.085],.083,.043,5)
        # Fine fissures in the front of the folded kraft trunk.
        start=rng.randint(1,3)
        for i in range(start,start+3):
            q=stem[i]+outward*(.257-.021*i)
            b=stem[i+1]+outward*(.257-.021*(i+1))
            p.face([q,q+outward.cross(Y)*.022,b],OAK,"Kraft")
    for j in range(15):
        a=j*2.396+seed
        height=j/15
        root=stem[min(12,4+round(j*.525))]
        axis=X*sin(a)+Z*cos(a)
        side=axis.cross(Y)
        length=rng.uniform(1.176,1.631)*(1-height*.61)
        rise=rng.uniform(1.252,2.149)*(1-height*.398)
        end=root+axis*length+Y*rise+side*rng.uniform(-.154,.191)
        shoulder=root+axis*length*.148+Y*rise*.286
        fork=root+axis*length*.516+Y*rise*.642
        bough(p,[root,shoulder,fork,end],.117-.043*height,.025,6)
        for k in (-1,0,1):
            twig=end
            if k!=0:
                v=(.892*axis+.87*k*side).normalized()
                aim=fork+v*length*.566+Y*(rise*rng.uniform(.102,.443))
                bough(p,[fork,fork.lerp(aim,.431)+Y*.121,aim],.049,.018,5)
                twig=aim
            spray(p,twig,degrees(a)+k*51,rng.uniform(-33,18),rng.uniform(.342,.581),palette,rng)
        if j%2==0:
            q=shoulder+axis*.411-side*.228+Y*.649
            bough(p,[shoulder,q-Y*.199,q],.047,.016,5)
            spray(p,q,degrees(a)-31,2,.373,palette,rng)
    spray(p,stem[-1],0,-61,.589,palette,rng)


def groves(book: Book) -> None:
    rng=Random(1814)
    template={}
    for sign in (-1,1):
        for j,x in enumerate((-7.26,-5.176,-2.207,1.927,5.073,7.473)):
            mark=j+6*(sign>0)
            z=sign*(3.332+.549*cos(x*pi/7.524)+rng.uniform(-.12,.133))
            if sign>0:
                z=(2.82,2.89,3.013,2.989,2.79,2.611)[j]
            key=(j*5+sign)%4
            name=f"Golden{mark}"
            base=(x,.039,z)
            rot=(0,rng.uniform(0,359),0)
            s=rng.uniform(.858,1.069)
            ratio=(s*.989,s,s)
            if key in template:
                book.link(template[key],name,base,rot,scale=ratio)
            else:
                p=book.part(name,base,rot,scale=ratio)
                ginkgo(p,key*53+18,(AMBER,LIGHT,HONEY,AMBER)[key])
                template[key]=p
            book.block(base,.539,.565,4.68,role="Trunk")
    for i,(x,z,s) in enumerate(((-7.457,5.889,1.378),(-5.734,7.252,1.303),(-1.551,6.501,1.075),
                                 (1.831,8.112,1.054),(6.28,6.473,1.296),(-4.411,-6.49,1.295),
                                 (1.755,-7.233,1.209),(5.782,-6.14,1.623),(-7.41,-5.999,1.262))):
        p=book.part(f"Contrast{i}",(x,.007,z),(0,i*71,0),scale=(s,s,s))
        tree(p,i*875+46,(RED_MAPLE,CANOPY,EMBER)[i%3],False)
        book.block((x,0,z),.373*s,.354*s,2.87*s,role="Trunk")


def routes(book: Book) -> None:
    p=book.part("Shuttle")
    p.flat([(-7.138,-.941),(-5.128,-2.341),(-1.642,-3.262),(1.836,-3.262),(5.061,-2.371),
            (7.131,-.893),(7.134,1.042),(4.978,2.534),(1.201,3.314),(-1.823,3.261),
            (-5.003,2.489),(-7.219,.983)],.057,.073,"9eb653","Leaf","bd9842")
    for sign in (-1,1):
        span=7.527
        def axis(x: float) -> float:
            return sign*(.167+2.347*(1-(x/span)**2))
        path=[Vector((x,.095+.016*sign,axis(x))) for x in (-span+span*2*j/68 for j in range(69))]
        tangents=[(path[min(i+1,68)]-path[max(0,i-1)]).normalized().cross(Y) for i in range(69)]
        def line(y: float,l: float) -> list[Vector]:
            return [a+Y*y+b*l for a,b in zip(path,tangents)]
        p.band(line(0,-.73),line(0,.73),(0,-.088,0),"ffcd83" if sign<0 else "ffdaa3","Kraft",CORE,PALE)
        for j in (-1,1):
            p.band(line(.012,.731*j),line(.012,.735*j-.061*j),(0,-.051,0),CREAM,"Card",CORE)
        for i in range(1,69,2):
            q=path[i]
            p.beam(q+Y*.013-tangents[i]*.651,q+Y*.013+tangents[i]*.651,.022,"e4a866",depth=.013,normal=Y)
    for j in range(1,8):
        x=-6.817+j*1.619
        z=axis(x)*.935
        for k in range(9):
            a=(k-4)*.239
            p.local((x+.521*a,.069+(.003 if k%2 else 0),z*a),(0,10,0))
            p.slab((0,0,0),(.564,.029,.232*z),("efc083","ffdd9e","ffe5bf","face8e")[(j*7+k)%4],"Kraft",CORE)
    p.local()
    book.block((0,.021,0),11.934,5.21,.086,role="Deck")
    for i,(x,z,rot) in enumerate(((-3.675,2.905,0),(3.698,2.902,0),(-3.647,-3.683,180),(3.508,-3.677,180))):
        p=book.part(f"NovemberSeat{i}",(x,.082,z),(0,rot,0))
        bench(p,("c66d32","af5d2a")[i%2],TEAL)
        book.block((x,.058,z),2.102,.588,1.212,rot,role="Bench")
    for j,(x,z) in enumerate(((-6.518,1.899),(6.318,2.115),(1.285,-3.429),(-1.239,2.934))):
        p=book.part(f"NovemberLight{j}",(x,.041,z),(0,23*j,0))
        lantern(p)
        book.block((x,0,z),.211,.221,3.21,role="Trunk")


def ground_fans(book: Book) -> None:
    rng=Random(1117)
    for half in (-1,1):
        p=book.part(f"Windrows{half}")
        for j in range(178):
            x=rng.uniform(-7.359,7.216)
            axis=.135+2.366*(1-(x/7.54)**2)
            z=half*(axis+rng.choice((.776,-.683))+rng.uniform(-.291,.273))
            if z>2.99 or abs(z)<1.558 and abs(x)<4.829:
                continue
            h=.147 if abs(z)<3.387 else .089
            p.local((x,h+rng.uniform(.008,.04),z),(rng.uniform(-12,5),rng.uniform(0,360),rng.uniform(-13,14)))
            fan(p,rng.uniform(.104,.229),rng.choice(AMBER+HONEY),1,"Origami")
        p.local()
        for j in range(39):
            x=rng.uniform(-7.771,7.515)
            q=Vector((x,.016,(2.89+rng.uniform(-.15,.088)) if half>0 else -(4.116+rng.uniform(-.184,.86))))
            tuft(p,q,rng.uniform(.129,.491),LEMON+EMBER,j,5)
    for j,(x,z) in enumerate(((-4.823,-1.644),(-3.602,2.089),(-.914,-2.478),(1.685,2.17),(5.423,-1.405),(4.336,1.969))):
        p=book.part(f"Raked{j}",(x,.136,z))
        for i in range(66):
            a=i*2.399
            r=.659*sqrt(i/66)
            pos=Vector((r*sin(a),.078+.191*(1-r/.663),.519*r*cos(a)))
            p.local(pos,(rng.uniform(-21,16),rng.uniform(0,360),rng.uniform(-21,18)))
            fan(p,rng.uniform(.167,.237),rng.choice(HONEY+LIGHT),1 if i%4==0 else 0,"Origami")
    free=[]
    for i in range(58):
        size=rng.uniform(.129,.242)
        if i<34:
            where=(rng.uniform(-5.051,5.98),.187,rng.uniform(-2.42,2.49))
            name=f"Skip{i}"
        else:
            where=(rng.uniform(-6.643,5.156),rng.uniform(2.353,5.192),rng.uniform(-2.852,2.845))
            name=f"Tumble{i-34}"
        rot=(0,i*51,0)
        if len(free)<7:
            part=book.part(name,where,rot)
            free.append(part)
            fan(part,size,rng.choice(AMBER),2,"Origami")
        else:
            book.link(free[i%7],name,where,rot)


def vein(p: Part,side: int,length: float,number: int) -> None:
    """One side of a scored leaf. Both roots lie on the same physical fold."""
    width=.694
    profile=[(.005,.138),(.157,.192),(.508,.274),(.838,.392),(1,.536),(.956,.574),(.98,.619),
             (.829,.686),(.68,.692),(.712,.729),(.603,.748),(.458,.747),(.473,.787),(.216,.838),(.061,.841),(0,.785)]
    edge=[(side*x*width,a*length) for x,a in profile]
    c=("f59125","f6b32e","eb7f20","f9ac2c")[number]
    # The top leaf has a visible margin and a caramel-coloured back.
    p.flat(edge,0,.041,c,"Card",INLAY,RUSSET)
    inner=[(x*.961,(v-.491*length)*.96+.491*length) for x,v in edge]
    p.flat(inner,.008,.012,("ffcc32","ffdb46","ffc145","ffdc37")[number],"Gold",CORE,SHADOW)
    for i in (2,3,5,7,10,12,13):
        x,z=inner[i]
        a=Vector((side*.042,.017,length*(.116+.027*i)))
        b=Vector((x*.721,.018,z-(.248 if i%2==0 else .17)))
        c=Vector((x*.973,.017,z-.031))
        p.stroke([a,b,c],.028,INLAY,"Kraft",.013,Y)
        if i<=10:
            d=Vector((inner[i+1][0]*.89,.017,inner[i+1][1]-.06))
            p.beam(b,d,.017,CREAM,"Card",.016,Y)
    for j in range(3):
        z=length*(.268+.211*j)
        p.flat([(side*.194,z-.124),(side*.193,z-.026),(0,z+.119),(0,z+.026)],.031,.014,
               CREAM if j!=1 else NAVY,"Card",CORE)
    for j in range(3):
        z=length*(.391+j*.167)
        p.flat([(side*.326,z-.049),(side*.388,z-.055),(side*.39,z+.07),(side*.341,z+.04)],
               -.046,.011,CREAM,"Book",CORE)


def leaves(book: Book) -> None:
    pts=[point(q) for q in ATLAS["ginkgo"]]
    for j,where in enumerate(pts):
        if j<4:
            line=pts[j+1]-where
            distance=line.length
            axis=(0,degrees(atan2(line.x,line.z)),0)
        else:
            axis=(0,91,0)
        mark=book.part(f"Button{j}",where,axis)
        mark.disc((0,.029,0),.351,.071,SHADOW,"Kraft",20)
        mark.disc((0,.045,0),.329,.031,"f8ae37","Gold",20,edge=CORE)
        mark.disc((0,.061,0),.275,.028,TEAL if j<4 else RED,"Card",20,edge=CORE)
        if j<4:
            book.block((where+pts[j+1])*.5-Y*.08,.462,distance-.571,.149,axis[1],role="Deck")
            mark.flat([(-.182,.048),(0,.214),(.182,.048),(.086,.048),(.05,-.153),(-.051,-.153),(-.081,.048)],.077,.021,CREAM,"Origami")
            mark.rod((0,.009,.356),(0,.009,distance-.339),.042,INLAY,n=8)
            mark.rod((0,.035,.355),(0,.035,distance-.342),.028,PALE,n=8)
            for i in range(5):
                z=.426+(distance-.848)*i/4
                mark.rod((0,.011,z-.061),(0,.011,z+.061),.052,GOLD,"Gold",7)
            for sign in (-1,1):
                folded=sign==(1 if j%2==0 else -1)
                p=book.part(f"Plait{j}{'B' if folded else 'A'}",rot=(0,0,sign*106 if folded else 0),parent=mark)
                vein(p,sign,distance,j)
        else:
            mark.ring((0,.073,0),.187,.029,.017,CREAM,"Card",16)
            final=book.part("PressedLeaf",(0,.181,0),(-69,0,0),parent=mark)
            fan(final,.492,GOLD,2,"Gold")
        book.block((where.x,.043,where.z),.618,.615,.184,role="Deck")


def make() -> None:
    book=Book("GinkgoWalk")
    routes(book)
    groves(book)
    ground_fans(book)
    leaves(book)
    book.save()

