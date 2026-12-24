"""The mountain page, Zehu promenade and the edge facing Dianchi."""
from __future__ import annotations

from itertools import pairwise
from math import atan2, cos, pi, sin, tau
from random import Random

# Load FOLDBOOK_DIECUT before the other dies import Shapely in Blender.
from campus_plan import GROUND, Plan

# isort: split
from campus_border import hem
from campus_ground import crossing, substrate
from campus_grove import dress, gazebo
from campus_margins import city_block
from campus_sport import make_sports
from craft import CORE, GOLD, NAVY, RED, Book, Vector, tint
from ynu_arch import IVY, LIME, SLATE, STONE
from ynu_botany import plantings
from ynu_water import fountain, zehu


def dial(book: Book, plan: Plan) -> None:
    s=plan.sites["SunDial"]
    p=book.part("Stone_Sundial",(s.x,plan.floor(s.x,s.z),s.z))
    p.disc((0,.024,0),3.021,.024,STONE,"Kraft",48)
    for r,dye in ((.96,IVY),(1.32,LIME),(2.57,IVY),(2.84,LIME)):
        p.ring((0,.039,0),r,.072,.018,dye,"Kraft",48)
    for j in range(24):
        a=j*tau/24
        x,z=cos(a),sin(a)
        length=1.88 if j%2 else 1.519
        p.flat([(x*length,.984*z*length),(2.426*x-.082*z,2.426*z+.082*x),
                (2.426*x+.082*z,2.426*z-.082*x)],.054,.029,IVY if j%2 else RED)
        if j%2==0 and z<.65:
            p.rod((x*2.781,0,z*2.781),(x*2.781,.791,z*2.781),.155,STONE,"Kraft",8,.129)
            p.disc((x*2.781,.834,z*2.781),.148,.063,GOLD,"Gold",8)
            book.block((x*2.781,0,z*2.781),.298,.298,.833,parent=p)
    p.rod((0,0,0),(0,.92,0),.639,IVY,"Kraft",16,.329)
    p.disc((0,.949,0),.538,.117,GOLD,"Gold",16)
    book.block((0,0,0),1.03,1.03,2.317,parent=p)
    p.local((0,1.393,0),(38,0,0))
    p.disc((0,0,0),.797,.104,LIME,"Kraft",32,edge=CORE)
    p.ring((0,.016,0),.716,.041,.016,RED,"Book",32)
    p.rod((0,-.486,0),(0,1.114,0),.048,SLATE,"Gold",8,.021)
    for j in range(24):
        a=tau*j/24
        p.beam((cos(a)*.411,.017,sin(a)*.411),(cos(a)*.631,.017,sin(a)*.631),.024,SLATE)


def plaza(book: Book) -> None:
    p=book.part("Stone_Wendian",(-105,GROUND,0))
    for j in range(-7,8):
        p.slab((j*2.2,.006,0),(.058,.008,19.938),STONE)
    for j in range(-4,5):
        p.slab((0,.017,j*2.2),(33.893,.009,.058),STONE)
    p.disc((0,.034,0),5.4,.027,LIME,"Kraft",48)
    for r in (2.781,3.423,5.23):
        p.ring((0,.043,0),r,.113,.011,"b9663c","Book",48)
    for j in range(16):
        a=tau*j/16
        x,z=cos(a),sin(a)
        p.flat([(x*1.11,z*1.11),(x*3.114-z*.53,z*3.114+x*.53),(x*4.99,z*4.99),
                (x*3.114+z*.53,z*3.114-x*.53)],.053,.009,"dd9351" if j%2 else IVY)
    # Set the mast to the side of the axial walk towards the auditorium.
    m=book.part("Post_Wendian",(-115.66,GROUND,5.361))
    for i in range(3):
        w=3.393-i*.489
        m.slab((0,.071+i*.142,0),(w,.141,w),LIME if i%2 else STONE,"Kraft",CORE)
        book.block((0,i*.142,0),w,w,.142,role="Deck",parent=m)
    m.rod((0,.427,0),(0,12.917,0),.091,NAVY,"Kraft",8,.053)
    m.disc((0,13.036,0),.131,.198,GOLD,"Gold",8)
    book.block((0,.426,0),.238,.238,12.51,parent=m)
    folds=[(0,0),(1.21,0),(1.71,.28),(2.25,.188),(2.68,-.098),(2.94,-.212)]
    for (a,lo),(b,hi) in pairwise(folds):
        m.panel([(x,y-.089*x,lo if x==a else hi) for x,y in
                 [(a,10.786),(b,10.786),(b,12.745),(a,12.745)]],
                (0,0,.022),tint(RED,abs(hi)*.22),"Origami")
    for j,(x,y,r) in enumerate(((.414,12.182,.244),(.819,12.473,.086),(.991,12.267,.086),
                                (.991,12.019,.086),(.819,11.816,.086))):
        angle=atan2(.414-x,12.182-y) if j else 0
        for z in (-.009,.022):
            m.cut([(x+r*(.39 if k%2 else 1)*sin(angle+k*pi/5),
                    y+r*(.39 if k%2 else 1)*cos(angle+k*pi/5)) for k in range(10)],
                  z,.009,GOLD,"Gold")


def horizon(book: Book) -> None:
    """Faceted blue mountains beyond a scalloped lake, well outside the walkable cut."""
    p=book.part("DistantFold")
    rng=Random(6505)
    p.slab((0,-1.751,0),(841,.693,771),"9abd83","Card",CORE)
    p.flat([(-371,-213),(-231,-179),(-184,-63),(-194,6),(-177,84),(-156,155),(-241,202),
            (-378,142)],-1.391,.089,"5bb2be","Card",CORE)
    for j in range(92):
        p.disc((rng.uniform(-308,-211),-1.361,rng.uniform(-143,168)),rng.uniform(1.3,10),
               .018,"91d2d2","Washi",8,depth=.217)
    # Two serrated ridges at different distances. Adjacent panels share a crease.
    for layer in range(2):
        n=88
        skyline=[]
        for j in range(n):
            a=tau*j/n
            d=Vector((cos(a),0,sin(a)))
            # Leave the town on level ground between the cut and the first ridge.
            distance=287-74*abs(sin(a))+layer*62+max(-d.x,0)*41
            h=max(7,28+14*sin(6*a+layer)+7*cos(13*a)+rng.uniform(-6,9))+17*layer
            skyline.append([d*(distance+delta)+Vector((0,y,0)) for delta,y in
                            ((-42,-2.5),(-7,h*.697),(12,h),(62,-2.6))])
        for i in range(n):
            a,b=skyline[i-1],skyline[i]
            for j in range(3):
                dye=(("639380","52887b","699c9a"),("7aa6b1","6794a5","81acb7"))[layer][j]
                p.panel([a[j],b[j],a[j+1]],(0,-.472,0),tint(dye,rng.uniform(-.06,.11)),"Torn",CORE)
                p.panel([a[j+1],b[j],b[j+1]],(0,-.472,0),tint(dye,rng.uniform(-.12,.04)),"Torn",CORE)
    for i in range(27):
        x=(i-13)*11
        z=(1 if i%3 else -1)*rng.uniform(136,156)
        city_block(p,x,z,1 if z>0 else -1,rng.uniform(6.49,9.583),rng.uniform(5,19),
                   rng.choice(("b6c9ba","9db9bf","d4c2aa","cfd8c9")),i)


def make() -> None:
    plan=Plan("YnuChenggong")
    book=Book(plan.name+"Gardens")
    substrate(book,plan)
    crossing(book,plan)
    make_sports(book,plan)
    gazebo(book,plan,"Read_Fengjie",-44,99,6,6,2)
    zehu(book,plan)
    fountain(book,plan)
    dial(book,plan)
    plaza(book)
    hem(book,plan)
    dress(book,plan,plantings(book,plan))
    horizon(book)
    book.save()
