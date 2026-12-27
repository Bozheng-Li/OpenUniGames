"""North field, library green and Zhengxin Square. All dimensions are metres."""
from math import cos, sin, pi, tau
from campus_detail import canopy_tag
from campus_plan import box_at
from craft import CORE, CREAM, GOLD, NAVY, tint, Vector
from garden import blossom

IVORY, SILVER, INK = 'f9f4e6', 'bcc6c0', '355066'
OCHRE, BRASS, BRONZE = 'dd9a37', 'f6c755', '875634'


def stand(book):
    # The verge between the track and the west road is just six metres wide.
    # Two short steps per seating row keep all three aisles walkable.
    p=book.part('Read_NorthStand',(-66.81,0,88),(0,-90,0))
    for i in range(12):
        h=.034+.132*(i+1)
        z=-2.32+.402*i
        p.slab((0,h/2,z),(32.34,h,.402),IVORY,edge='b4b7ab')
        book.block((0,0,z),32.34,.402,h,role='Deck',parent=p)
        for x in (-10.67,0,10.67):
            p.slab((x,h+.006,z-.155),(1.21,.012,.048),OCHRE)
    for j in range(6):
        h=.034+.264*(j+1);z=-1.96+.804*j
        for side in (-1,1):
            for u,n in ((5.34,15),(13.61,7)):
                x=side*u
                # A single collision rectangle for each bank of individual seats.
                book.block((x,h,z+.086),n*.589,.416,.64,role='Bench',parent=p)
                p.slab((x,h+.158,z+.092),(n*.588,.31,.218),'9caaac',edge=SILVER)
                for k in range(n):
                    a=x+(k-(n-1)*.5)*.588
                    dye=IVORY if (k+j*2)%13<3 else ('285b89','558dae','437199')[(k//4+j)%3]
                    p.slab((a,h+.349,z+.041),(.524,.089,.41),dye,edge=tint(dye,-.2))
                    p.cut([(a-.256,h+.384),(a+.256,h+.384),(a+.225,h+.63),(a-.225,h+.63)],z+.216,.057,dye,edge=INK)
    def arch(x):return 4.48+3.064*(1-(x/16.4)**2)
    # Open triangular truss, pale membrane underside, golden folded leading edge.
    for j in range(32):
        a,b=(j-16)*1.025,(j-15)*1.025
        mid=(a+b)/2
        def rim(x):return (x,arch(x),-2.89)
        for k in range(3):
            def corner(x,t):return (x,arch(x)-t*.224+.075*(t%2),-2.8+t*1.814)
            pts=[corner(a,k),corner(b,k),corner(b,k+1),corner(a,k+1)]
            p.panel(pts,(0,-.094,0),('f5d487','e1b05c','f7cc77')[(k+j//2)%3],'Origami',OCHRE,IVORY)
        p.beam(rim(a),rim(b),.167,BRASS,'Gold')
        p.beam((a,arch(a)-.69,-2.86),(b,arch(b)-.69,-2.86),.109,BRONZE)
        p.stroke([rim(a),(mid,arch(mid)-.69,-2.86),rim(b)],.069,OCHRE)
        p.beam((a,arch(a)-.22,-2.74),(a,arch(a)-.82,2.63),.115,IVORY)
        if j%4==0:
            p.slab((a+.52,arch(a)-.518,-.15),(.167,.084,2.62),'fff7ce','Lamplight')
    for j in range(9):
        x=(j-4)*3.99;h=arch(x)-.66
        p.slab((x,h/2,2.646),(.207,h,.223),INK)
        p.beam((x,h-1.34,2.646),(x,h-.044,-2.84),.157,IVORY)
        book.block((x,0,2.646),.239,.26,h,parent=p)
    for face in (-1,1):
        x=16.26*face
        for z in (-2.76,2.566):p.slab((x,2.02,z),(.17,4.04,.166),INK)
        book.block((x,0,-.079),.16,5.53,3.97,role='Rail',parent=p)
        p.beam((x,.97,-2.76),(x,2.58,2.55),.085,INK)
        for i in range(12):p.slab((x,.54+.132*i,-2.32+.402*i),(.043,.91,.044),INK)
    for y in (1.896,2.242,2.614):p.slab((0,y,2.613),(32.57,.067,.061),INK)
    book.block((0,0,2.613),32.57,.174,2.63,role='Rail',parent=p)
    for x in (-2.69,2.69):p.slab((x,6.407,-2.851),(.086,1.24,.093),BRONZE)
    canopy_tag(book,p,'GcGrandstand',(0,6.097,-2.991),5.91,.787,INK)


def scholar(book):
    # Faceted white stone, with overlapping robe planes and joined hands.
    p=book.part('Read_Scholar',(-6.27,0,107),(0,180,0))
    for y,w,h,t in ((.142,2.58,.23,SILVER),(.341,2.19,.179,IVORY),(.853,1.68,.872,'d4d9d5'),
                    (1.35,1.91,.148,IVORY),(1.482,1.61,.116,SILVER)):
        p.slab((0,y,0),(w,h,w*.827),t,'Card','bdbbb1')
    book.block((0,0,0),2.56,2.12,1.46,parent=p)
    book.block((0,1.46,0),1.37,1.22,3.34,parent=p)
    canopy_tag(book,p,'GcConfucius',(0,.858,-.709),1.079,.434,'506361')
    # Horizontal rings taper independently in the two directions.
    def body(rows,n):
        def ring(row):
            y,rx,rz,cz=row
            return [(rx*sin(i*tau/n),y,cz-rz*cos(i*tau/n)) for i in range(n)]
        for j in range(len(rows)-1):
            low,high=map(ring,rows[j:j+2])
            for i in range(n):
                p.face([low[i-1],high[i-1],high[i],low[i]],('ebece7','f8f7ed','dee1da','f4f4eb')[i%4])
        p.face(ring(rows[-1]),IVORY)
    body([(1.51,.665,.508,.033),(1.74,.64,.461,.022),(2.81,.447,.344,.054),
          (3.5,.606,.327,0),(3.694,.367,.285,-.046),(3.76,.192,.204,-.049)],12)
    for i in range(-3,4):
        x=.157*i
        p.cut([(x-.092,1.648),(x+.045,1.641),(x*.53,2.86)],-.448+abs(i)*.039,.148,'f7f6ed',edge='ced2cd')
    for side in (-1,1):
        p.rod((side*.456,3.48,0),(side*.664,2.966,-.31),.218,IVORY,'Kraft',8,.339)
        p.rod((side*.655,3.006,-.303),(side*.164,3.111,-.682),.34,'e4e6de','Kraft',8,.278)
        p.rod((side*.232,3.1,-.64),(side*.109,3.162,-.704),.292,IVORY,'Kraft',9,.273)
        p.rod((side*.203,3.691,-.217),(-side*.121,3.228,-.396),.05,SILVER,n=5)
        p.rod((side*.176,3.225,-.761),(-side*.062,3.219+side*.06,-.767),.103,IVORY,n=7)
    body([(3.676,.152,.207,-.159),(3.862,.245,.224,-.166),(4.131,.251,.26,-.145),
          (4.296,.191,.21,-.098),(4.341,.109,.133,-.089)],10)
    p.rod((0,4.065,-.041),(0,4.311,-.071),.267,'c7cfcd',n=10,top=.196)
    p.rod((0,4.297,-.062),(0,4.491,-.071),.096,'d7dcd6',n=8,top=.134)
    p.rod((-.211,4.39,-.065),(.211,4.39,-.065),.023,SILVER,n=6)
    p.rod((0,3.881,-.314),(0,3.463,-.479),.189,'c9d0cb',n=7,top=.052)
    for side in (-1,1):
        p.beam((side*.047,4.059,-.389),(side*.166,4.08,-.334),.029,'a3b1af')
        p.rod((0,3.905,-.412),(side*.158,3.758,-.468),.044,IVORY,n=5,top=.018)
    p.rod((0,4.032,-.391),(0,3.954,-.46),.035,IVORY,n=6,top=.054)


def folded_portal(book,p):
    # One continuous upright folded in two colours. Keep the north-south walk open.
    p.local((9.81,0,-.33),(0,180,0))
    p.slab((0,.157,0),(4.72,.222,2.88),'dccab0',edge='b8aa92')
    p.slab((0,.341,0),(4.24,.171,2.41),'9a8f7a',edge=BRONZE)
    for s,palette in ((1,('475865','283542','657580')),(-1,('ffcf45','d1861c','f5a522'))):
        corners=[(s*1.674,.426),(s*1.674,2.179),(s*.609,3.116),(s*.609,5.341),(s*.014,5.916)]
        for i,(a,b) in enumerate(zip(corners,corners[1:])):
            p.beam((*a,0),(*b,0),.574,palette[1],'Gold',depth=.88)
            for face in (-1,1):
                pts=[(*a,face*.486),(*b,face*.486),(b[0]-s*.453,b[1]+.283,face*.623),
                     (a[0]-s*.453,a[1]+.283,face*.623)]
                p.panel(pts,(0,0,-face*.103),palette[i%3],'Gold',palette[1])
                p.beam((*a,face*.557),(*b,face*.557),.057,palette[2],'Gold')
    p.local()
    book.block((9.81,0,-.33),4.72,2.88,.461,parent=p)
    book.block((9.81,.46,-.33),4.08,1.29,5.86,parent=p)
    canopy_tag(book,p,'GcZhengxin',(9.81,.299,1.156),1.219,.352,'70513a',180)
    for s in (-1,1):
        for i in range(21):
            t=(i-10)*.107
            x=s*(9.81+4.32*sin(t));z=4.841*cos(t)-.7
            p.disc((x,.226,z),.378,.191,'5e884b','Leaf',7)
            for k in range(2):
                blossom(p,Vector((x+.128*(k-.5),.256,z+.161*k)),.128,('b6343f','ffa36f','f66c4e')[i%3],5,1,seed=i+k)
    for j in range(6):
        u=-9.87+(j-2.5)*.67
        p.slab((u,.342,0),(.65,.61,1.18),'729650','Leaf',CORE)
        for k in (-1,1):blossom(p,Vector((u,.69,k*.29)),.193,IVORY,5,2,seed=j)
    book.block((-9.87,0,0),4.03,1.18,.75,role='Planter',parent=p)


def reserve():
    return [box_at(-66.81,88,6.29,34.32,0),box_at(-6.27,107,4.31,4.1,0),box_at(0,108,6.9,18.8,0),box_at(-9.39,113.81,4.81,3.27,0)]
