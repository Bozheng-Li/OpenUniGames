"""Longmen steps, the landing fountain and a cut-paper view towards Cuihu."""
from __future__ import annotations

from math import cos, pi, sin, tau
from random import Random

from campus_plan import Plan

# isort: split
from campus_border import hem
from campus_detail import canopy_tag
from campus_ground import substrate
from campus_grove import dress, gazebo
from campus_margins import city_block
from campus_sport import make_sports
from craft import CORE, CREAM, GOLD, KRAFT, NAVY, RED, Book, Vector, Y, tint
from donglu_arch import QUARTZ
from donglu_ginkgo import avenues
from ynu_arch import IVY, LIME, SLATE, STONE


def longmen(book: Book, plan: Plan) -> None:
    """Four flights share the front creases of the terrain with the two side paths."""
    p=book.part("Stone_Longmen")
    flights=(20,20,28,27)
    for k,(t,count) in enumerate(zip(plan.terraces,flights,strict=True)):
        start=t.z-t.d/2
        ground=plan.floor(0,start)
        rise=t.height/count
        tread=t.run/count
        a=(6.25,6.25,6.76,6.76)[k]
        for i in range(count):
            z=start+tread*i
            y=ground+rise*i
            shade=("d9d5bd","e1ddcb","e9e4d2","dcd9c8")[(i*3+k)%4]
            p.slab((0,y+rise/2,z+tread/2),(a*2,rise,tread),shade,"Kraft","988c77")
            p.slab((0,y+rise-.017,z-.008),(a*2,.034,.034),LIME,"Card",CORE)
            for j in range(-3,4):
                p.slab(((j+.42*(i%2))*1.739,y+rise+.001,z+tread/2),(.018,.003,tread-.04),
                       "b5a994","Kraft")
            book.block((0,y,z+tread/2),a*2,tread,rise,role="Deck",parent=p)
        for sign in (-1,1):
            x=sign*a
            for h,width,thick,c in ((-.087,.441,.396,"baa889"),(.296,.493,.084,LIME),
                                    (.821,.264,.111,STONE),(.932,.316,.034,IVY)):
                line=[(x+u*width/2,ground+v*t.height+h,start+v*t.run)
                      for u,v in ((-1,0),(1,0),(1,1),(-1,1))]
                p.panel(line,(0,thick,0),c,"Kraft",CORE)
            for j in range(count+1):
                y=ground+j*rise
                z=start+j*tread
                wide=j%5==0 and j<count-2 or j==count
                if wide:
                    p.slab((x,y+.57,z),(.423,1.118,.423),LIME,"Kraft",CORE)
                    p.slab((x,y+1.111,z),(.513,.134,.513),STONE,"Kraft",CORE)
                    p.rod((x,y+1.177,z),(x,y+1.352,z),.201,LIME,"Kraft",8,.086)
                else:
                    p.rod((x,y+.306,z),(x,y+.882,z),.098,STONE,"Kraft",8,.076)
                if j<count:
                    book.block((x,y,z+tread/2),.457,tread,1.023,role="Rail",parent=p)
            # Mounts for a pair of lanterns, clear of the turn at the pond.
            if k in (0,2):
                z=start+.36
                q=sign*(a+.51)
                p.rod((q,ground,z),(q,ground+2.65,z),.105,SLATE,"Book",8,.064)
                for dz,w in ((0,.22),(.42,.18),(2.38,.16)):
                    p.disc((q,ground+dz+.181,z),w,.166,GOLD,"Gold",8)
                p.rod((q,ground+2.63,z),(q,ground+3.247,z),.238,"ffbf54","Lamplight",8,.314)
                p.rod((q,ground+3.247,z),(q,ground+3.512,z),.376,IVY,"Kraft",8,.051)
                book.block((q,ground,z),.316,.316,3.347,parent=p)


def fountain(book: Book, plan: Plan) -> None:
    """The little pool is cut out of the second landing, four metres above the gate."""
    s=plan.sites["Fountain"]
    p=book.part("Stone_Jets",(s.x,plan.floor(s.x,s.z),s.z))
    p.ring((0,.186,0),3.15,.42,.239,STONE,"Kraft",32,edge=CORE)
    p.ring((0,.333,0),3.031,.277,.151,"b4a792","Kraft",32)
    p.ring((0,.396,0),3.115,.436,.088,LIME,"Kraft",32,edge=CORE)
    for j in range(32):
        a=(j+.5)*tau/32
        x,z=cos(a),sin(a)
        p.beam((x*2.68,.398,z*2.68),(x*3.1,.398,z*3.1),.022,"c4ad89",normal=Y)
        book.block((2.936*x,0,2.936*z),.598,.451,.398,90-360*(j+.5)/32,"Rail",p)
    for i,(r,y,h) in enumerate(((1.16,.77,.69),(.754,1.505,.731),(.373,2.08,.571))):
        p.rod((0,y-h-.19,0),(0,y,0),r*.58,STONE,"Kraft",16,r*.229)
        p.rod((0,y-.257,0),(0,y,0),r*.329,LIME,"Kraft",20,r)
        p.disc((0,y+.106,0),r+.036,.108,STONE,"Kraft",24,edge=CORE)
        p.disc((0,y+.129,0),r-.031,.034,"55c8cf","Ripple",24)
        for j in range(10):
            a=j*tau/10+i*.37
            direction=Vector((cos(a),0,sin(a)))
            points=[]
            for n in range(11):
                t=n/10
                points.append(direction*(r*.92+t*(.197 if i else .627))+Y*(y+.135+.79*t-(.921+h)*t*t))
            p.stroke(points,.034,"ccfaff","Frost")
            p.disc(points[4]+Y*.064,.046,.076,"eaffff","Frost",7)
    p.rod((0,2.204,0),(0,3.12,0),.074,"8ed8e1","Frost",8,.021)
    for j in range(12):
        a=tau*j/12
        v=Vector((cos(a),0,sin(a)))
        arc=[v*(2.476-i*.123)+Y*(.072+1.531*sin(pi*i/11)) for i in range(12)]
        p.stroke(arc,.028,"baeffa","Frost")
    book.block((0,-.192,0),1.316,1.313,2.416,parent=p)


def markers(book: Book, plan: Plan) -> None:
    p=book.part("Stone_Memorial",(0,plan.floor(0,0),0))
    for j in range(3):
        width=4.33-j*.526
        p.slab((0,j*.134+.067,0),(width,.134,width),LIME if j%2 else STONE,"Kraft",CORE)
        book.block((0,j*.134,0),width,width,.134,role="Deck",parent=p)
    for h,w,c,y in ((.827,2.453,"989f98",.402),(.216,2.665,STONE,1.229),
                    (3.545,1.637,"e4ddc4",1.445),(.217,1.862,LIME,4.99)):
        p.slab((0,y+h/2,0),(w,h,w),c,"Kraft",CORE)
    book.block((0,.402,0),2.518,2.518,4.81,parent=p)
    canopy_tag(book,p,"DlMemorial",(0,3.166,-.867),.794,3.228,LIME)
    p.cut([((.184 if j%2 else .45)*sin(j*pi/5),.836+(.184 if j%2 else .45)*cos(j*pi/5))
           for j in range(10)],-1.25,.055,RED,"Book")
    sky=plan.sites["SkyPoint"]
    q=book.part("Stone_Meridian",(sky.x,plan.floor(sky.x,sky.z),sky.z))
    q.disc((0,.043,0),1.848,.056,"c7b397","Kraft",24)
    for r in (1.29,1.688):
        q.ring((0,.057,0),r,.048,.024,NAVY,"Kraft",32)
    for i in range(24):
        a=i*tau/24
        x,z=sin(a),cos(a)
        q.beam((x*1.366,.06,z*1.366),(x*1.69,.06,z*1.69),.051,GOLD,"Gold")
    q.slab((0,.182,0),(1.624,.348,1.292),"a08f78","Kraft",CORE)
    q.cut([(-.617,.342),(.617,.342),(.534,2.294),(0,2.476),(-.534,2.294)],
          -.233,.463,"b9af99","Kraft",STONE)
    canopy_tag(book,q,"DlSurvey",(0,1.379,-.283),.782,1.793,QUARTZ)
    book.block((0,0,0),1.624,1.292,2.428,parent=q)


def horizon(book: Book) -> None:
    """A fringe of old Kunming, two causeways on Cuihu and folded foothills."""
    p=book.part("DistantFold")
    rng=Random(19230420)
    p.slab((-54,-1.744,0),(919,.71,782),"a6be83","Card",CORE)
    p.slab((0,-1.361,-127),(244,.045,9),"7c8994","Kraft",CORE)
    for i in range(-19,20):
        p.slab((6*i,-1.325,-127),(3.341,.048,.118),CREAM)
    p.disc((2,-1.287,-188),113,.089,"669b73","Leaf",40,depth=55)
    p.disc((2,-1.252,-188),106,.078,"55afb9","Card",40,depth=49,edge="38979c")
    for j in range(132):
        x,z=rng.uniform(-92,92),rng.uniform(-224,-142)
        if ((x-2)/96)**2+((z+188)/44)**2<1:
            p.disc((x,-1.222,z),rng.uniform(1.26,6.5),.014,"9dd3c8","Washi",8,depth=.188)
    for yaw,length in ((0,105),(90,213)):
        p.local((3,0,-188),(0,yaw,0))
        p.slab((0,-1.113,0),(5,.274,length),"8caa58","Torn",CORE)
        p.slab((0,-.944,0),(2.16,.086,length),STONE,"Kraft",CORE)
        for i in range(-int(length/10),int(length/10)):
            if abs(i)<3:
                continue
            x=1.81 if i%2 else -1.81
            y=rng.uniform(1.11,2.43)
            p.rod((x,-.973,i*5),(x,y,i*5),.22,KRAFT,n=6)
            p.rod((x,y-.46,i*5),(x,y+1.477,i*5),1.85,"5c9b62","Torn",7,.53)
    p.local()
    p.disc((3,-.83,-188),13.44,.344,"b2bf6c",n=14)
    for k in range(2):
        y=3.81*k
        p.rod((3,y-.83,-188),(3,y+2.99,-188),4.198-k*1.097,"b45637","Book",8)
        p.rod((3,y+2.97,-188),(3,y+5.82,-188),6.631-k*1.37,IVY,"Origami",8,.58)
    p.rod((3,9.45,-188),(3,10.96,-188),.439,GOLD,"Gold",6,.095)
    for j in range(33):
        x=-232+j*11.22
        for side in (-1,1):
            if side<0 and -114<x<102:
                continue
            z=side*(165+rng.uniform(-2,13)) if side>0 else (-88 if x<-128 else -129)
            city_block(p,x,z,side,rng.uniform(7,10),rng.uniform(6,16),
                       rng.choice(("f0d8ac","e5bb8f","cdd7c1","b6c7bc")),j)
    p.local()
    # Alternating folds between a lower green and a taller blue ridge.
    for k in range(2):
        peaks=[]
        for j in range(72):
            a=tau*j/72
            u=Vector((cos(a)*1.29,0,sin(a)))
            r=256+52*k
            y=29+13*k+11*cos(13*a)+rng.uniform(-8,12)
            peaks.append([Vector((-60,h,0))+u*(r+offset) for h,offset in
                          ((-2,-47),(.73*y,-9),(y,9),(-4,59))])
        for j,b in enumerate(peaks):
            a=peaks[j-1]
            for m in range(3):
                c="518e7e" if not k else "6692a6"
                p.panel([a[m],b[m],b[m+1]],(0,-.386,0),tint(c,rng.uniform(0,.16)),"Torn",CORE)
                p.panel([a[m],a[m+1],b[m+1]],(0,-.38,0),tint(c,rng.uniform(-.12,.06)),"Torn",CORE)


def make() -> None:
    plan=Plan("YnuDonglu")
    book=Book(plan.name+"Gardens")
    substrate(book,plan)
    longmen(book,plan)
    fountain(book,plan)
    markers(book,plan)
    make_sports(book,plan)
    s=plan.sites["Fengjie"]
    gazebo(book,plan,"Read_Fengjie",s.x,s.z,6.38,6,1)
    hem(book,plan)
    dress(book,plan,avenues(book,plan))
    horizon(book)
    book.save()
