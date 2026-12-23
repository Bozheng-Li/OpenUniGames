"""Botanical cuts. A small library of articulated folded stems, crowns and paper flowers."""
from __future__ import annotations

from math import sin,cos,pi,tau,radians,sqrt,atan2
from random import Random
from craft import Book,Part,P,Vector,X,Y,Z,LEAF,MINT,ROSE,TEAL,CREAM,GOLD,SUN,RED,SHADOW,KRAFT,CORE,NAVY,PALE,CUT,turn,tint,arc,bezier,ZERO

BARK=("814535","975338","aa6440","ce804a")
BLOOM=("f46978","ff989f","ffb6af","ffd7c9","fff1df")
CANOPY=("327563","408878","66a861","91bf64","c3d974")
CYPRESS=("17585d","2e7870","438f72","6da762","9cc66a")
LEMON=("608538","77a448","95bf46","adcb46","cedc5c")
EMBER=("cc5133","e9733c","fa9d37","ffbf42","ffdc68")
FROST=("428797","60a9ac","74c3bb","a1d7cd","d4eee1")


def bough(p: Part,path: list[Vector],r: float,end: float=.017,edges: int=7) -> None:
    sections=[]
    count=len(path)-1
    for i,q in enumerate(path):
        axis=(path[min(count,i+1)]-path[max(0,i-1)]).normalized()
        v=axis.cross(Z if abs(axis.z)<.95 else X).normalized()
        u=axis.cross(v)
        radius=r+(end-r)*(i/count)**.82
        sections.append([q+(v*cos(a*tau/edges)+u*sin(a*tau/edges))*radius for a in range(edges)])
    for i,(a,b) in enumerate(zip(sections,sections[1:])):
        for c in range(edges):
            p.face([a[c-1],a[c],b[c],b[c-1]],BARK[(c*7+i//3)%4],"Kraft")
    p.face(sections[-1],CUT,"Kraft")


def blossom(p: Part,at: P|Vector,r: float,color: str,petals: int=5,layers: int=1,
            forward: Vector=Y,seed: float=0,inner: str=GOLD,stock: str="Leaf") -> None:
    base=Vector(at)
    normal=forward.normalized()
    u=normal.cross(Z if abs(normal.z)<.9 else Y).normalized()
    v=normal.cross(u)
    for j in range(layers):
        for i in range(petals):
            angle=tau*(i+j*.53)/petals+seed
            f=u*cos(angle)+v*sin(angle)
            w=normal.cross(f)
            length=r*(1-j*.27)*(.956+.052*sin(i*3.41+seed))
            shoulder=f*length*.7
            high=normal*r*(.38+j*.26+.1*cos(i*4.3+seed))
            a=base+f*length+high
            shoulder_width=r*sin(pi/petals)*(.758-j*.184)
            ridge=base+shoulder-high*.26
            mid=base+shoulder+high*.61
            for sign in (-1,1):
                points=[base+f*length*.31+w*shoulder_width*.49*sign+high*.22,mid+w*shoulder_width*sign,
                        a+w*shoulder_width*.61*sign,a+f*length*.035+w*shoulder_width*.29*sign,a-f*length*.042]
                tone=tint(color,.17*j+.024*i,CREAM) if sign==1 else tint(color,.132,SHADOW)
                p.face([base,points[0],points[1],ridge] if sign==1 else [ridge,points[1],points[0],base],tone,stock)
                p.face([ridge,*points[1:]] if sign==1 else [*points[:0:-1],ridge],tone,stock)
    p.rod(base-normal*.015*r,base+normal*.26*r,.239*r,inner,stock,7,.188*r)


def tuft(p: Part,at: P|Vector,height: float,palette: tuple[str,...],seed: int,count: int=6) -> None:
    q=Vector(at)
    for j in range(count):
        a=tau*j/count+.073*seed
        d=X*cos(a)+Z*sin(a)
        end=q+height*(Y*(.69+.27*sin(a*5.23+seed))+d*(.52+.32*cos(a*2.88)))
        w=d.cross(Y)*height*(.17+.06*cos(a*12.11+seed))
        p.blade(q,end,w,d*.14*height,palette[(j*7+seed)%len(palette)],"Leaf")


def wildflowers(p: Part,at: P|Vector,height: float,c: str,seed: int,petals: int=5) -> None:
    a=Vector(at)
    n=Vector((cos(seed)*.17,.79,-.62)).normalized()
    end=a+Y*height+X*(.13*height*sin(seed*2.79))
    p.rod(a,end,.017,LEAF,"Leaf",4,.011)
    for i in (-1,1):
        base=a.lerp(end,.26+.1*i)
        p.blade(base,base+height*(.442*i*X+.28*Y+Z*.12),height*(.125*Y-.104*i*X),-Z*.06*height,CANOPY[3],"Leaf")
    blossom(p,end,height*.32,c,petals,1,n,seed)


def cushion(p: Part,at: P|Vector,r: float,aspect: float,dye: str,normal: Vector,seed: int,stock: str="Leaf") -> None:
    """A rosette of scalloped paper with a deep crease along each valley."""
    q=Vector(at)
    u=normal.cross(Z if abs(normal.z)<.96 else X).normalized()
    v=normal.cross(u)
    count=10+2*(seed%3)
    peak=q+normal*r*.22
    outline=[]
    for i in range(count):
        a=tau*i/count+.15*(seed%3)
        d=u*cos(a)+v*sin(a)*aspect
        b=r*(.89+.138*(i%2)+.104*sin(seed*.33+5.51*i))
        outline.append(q+d*b+normal*r*(.103*(i%2)+.078*cos(i*3.15+seed)))
    core=normal*.042
    for j in range(count):
        a,b=outline[j-1],outline[j]
        p.face([a,b,peak],tint(dye,.09 if j%2 else .02,SHADOW),stock)
        p.face([b-core,a-core,peak-core],tint(dye,.18,SHADOW),stock)
        p.face([b,a,a-core,b-core],tint(dye,.26),stock)


def canopy(p: Part,rng: Random,q: Vector,size: float,pal: tuple[str,...],i: int,full: bool) -> None:
    normal=Vector((rng.uniform(-.29,.29),rng.uniform(.45,.79),-.63)).normalized()
    cushion(p,q,size,.813,pal[1+i%2],normal,i)
    cushion(p,q+Y*.181+normal*.134,size*.94,.87,pal[2+i%2],(normal*.37+Y*.79).normalized(),i+1)
    for k in range(4 if full else 2):
        a=k*1.618+i*2.234
        outward=Vector((cos(a),.24+.169*sin(i+k),sin(a)))
        cushion(p,q+outward*size*.554,size*(.462+.06*cos(a)),.841,pal[2+k%3],(outward*.73+Y*.64).normalized(),i+k)
    count=22 if full else 8
    for j in range(count):
        a=(j+.33*i)*2.39996
        outward=Vector((cos(a),.13+.32*sin(a*6.67),sin(a)))
        pos=q+outward*size*(.54+.111*sin(i*3.16+j))+.116*Y
        n=(outward+Y*.78).normalized()
        col=pal[rng.choice([1,2,3,3,4])]
        if pal==BLOOM and j%2==0:
            blossom(p,pos+normal*.104,size*.367,col,forward=n,seed=i*j)
        else:
            end=pos+outward*size*.36+.039*Y
            p.blade(pos,end,outward.cross(Y)*.198*size,n*size*.169,col,"Leaf",vein=False)


def tree(p: Part,seed: int,pal: tuple[str,...]=CANOPY,full: bool=True) -> None:
    rng=Random(seed)
    base=Vector((0,-.084,0))
    trunk=[base,Vector((-.063,.766,.067)),Vector((.064,1.577,.04)),Vector((-.13,2.246,-.01)),Vector((.06,3.14,.14)),Vector((.36,3.845,.25))]
    bough(p,trunk,.227,.039,8)
    for i in range(4):
        a=tau*(i+.28)/4
        p.rod((cos(a)*.36,-.06,sin(a)*.36),trunk[1]-(Y*.341),.068,BARK[i],"Kraft",5,.041)
    for j in range(9 if full else 7):
        a=2.39996*j+rng.random()*.358
        d=X*cos(a)+Z*sin(a)
        start=trunk[2+j//4]
        tip=d*rng.uniform(1,1.587)*(1-j*.049)+Y*(2.64+j*.161+rng.uniform(-.167,.118))
        bend=start.lerp(tip,.57)-Y*.205
        bough(p,[start,bend,tip],.105-j*.005,.021,5)
        if full:
            p.rod(bend,tip-Y*.032-d.cross(Y)*.338,.041,KRAFT,"Kraft",5,.01)
            p.rod(start.lerp(bend,.58),bend+Y*.477+d*.071,.057,SHADOW,"Kraft",5,.012)
        canopy(p,rng,tip,rng.uniform(.662,.963),pal,j,full)
    canopy(p,rng,trunk[-1]-.173*X+.315*Y,.922,pal,7,full)
    if full:
        tuft(p,(.107,-.049,-.03),.394,CANOPY,seed)


def flower_bed(p: Part,at: P,r: float,depth: float,colors: tuple[str,...],seed: int,count: int=22) -> None:
    x,y,z=at
    p.disc((x,y+.126,z),r,.192,"82503f","Kraft",32,depth,"9e5940")
    p.ring((x,y+.202,z),r+.034,.124,.119,CREAM,"Card",32,ratio=depth/r,edge=CORE)
    p.ring((x,y+.089,z),r+.029,.08,.038,TEAL,"Card",32,ratio=depth/r)
    p.disc((x,y+.157,z),r-.091,.051,"679453","Leaf",32,depth-.092)
    rng=Random(seed)
    for i in range(count):
        f=sqrt((i+.55)/count)
        angle=(i+seed)*2.39996
        q=(x+cos(angle)*(r-.137)*f,y+.133,z+sin(angle)*(depth-.159)*f)
        if i%3==1:
            tuft(p,q,rng.uniform(.22,.45),CANOPY,seed+i,5)
        else:
            wildflowers(p,q,rng.uniform(.311,.524),rng.choice(colors),seed+i)

