"""The tiled sunburst of Yuan Guang, mango avenue and wooded slopes above Dongping."""
from __future__ import annotations

from math import cos, radians, sin, tau
from random import Random

from campus_plan import Plan, box_at, merge
from campus_border import hem
from campus_ground import crossing, substrate
from campus_grove import dress, gazebo, grove_tree
from campus_margins import city_block
from campus_river import willow
from campus_sport import make_sports
from craft import Book, Part, Vector, Y, CORE, CREAM, GOLD, NAVY, RED, TEAL, tint
from fixtures import bench
from garden import CANOPY, bough, blossom, cushion, flower_bed
from gdut_gardens import palm, bicycles
from longdong_lake import pier, water_garden

STONE = "e6caa3"
MILK = "fff3d4"
JADE = "347d68"


def court(book: Book, plan: Plan) -> None:
    s=plan.sites["Plaza"]
    p=book.part("RoundCourt",(s.x,0,s.z))
    p.disc((0,.048,0),13.62,.021,STONE,"Kraft",80,edge="cb8155")
    for r,w,y,dye in ((12.66,.28,.056,"a7593c"),(11.36,.27,.057,MILK),
                      (8.96,.19,.061,"9c583f"),(8.63,.08,.061,MILK),
                      (5.3,.132,.068,JADE),(4.88,.23,.068,MILK)):
        p.ring((0,y,0),r,w,.012,dye,n=80)
    for i in range(16):
        a=tau*i/16
        points=[(r*cos(a+delta),r*sin(a+delta))
                for r,delta in ((5.37,0),(6.34,.158),(7.65,.141),(8.41,0),(7.65,-.141),(6.34,-.158))]
        p.flat(points,.06,.014,MILK,"Washi",STONE)
        p.ring((6.984*cos(a),.073,6.984*sin(a)),.841,.188,.015,"eca863",n=20)
        p.disc((6.984*cos(a),.078,6.984*sin(a)),.354,.014,"d58153",n=16)
    p.disc((0,.056,0),4.57,.012,"bd7256","Book",64)
    for i in range(-5,6):
        span=2*(4.56**2-(i*.81)**2)**.5
        for w,d,x,z in ((span,.083,0,i*.81),(.083,span,i*.81,0)):
            p.slab((x,.065,z),(w,.012,d),MILK)
    # Keep the main axis, two diagonal approaches and the four side aisles open.
    for a in (41,135,225,319):
        for i in range(3):
            r=9.05+i*.51
            h=.164+.159*i
            p.ring((0,h,0),r+.484,.489,.136,MILK if i%2==0 else STONE,
                   "Kraft",9,a-19,a+19,edge="b17c52")
            for j in range(-2,3):
                ang=a+j*7.6
                t=radians(ang)
                book.block(((r+.237)*cos(t),0,(r+.237)*sin(t)),.51,r*.132,h,-ang,"Deck",p)
        p.ring((0,.487,0),12.08,1.463,.431,"ad754f","Kraft",12,a-19,a+19)
        p.ring((0,.735,0),12.08,1.463,.244,"65994a","Leaf",12,a-19,a+19)
        for j in range(-2,3):
            ang=a+j*7.6
            t=radians(ang)
            book.block((11.35*cos(t),0,11.35*sin(t)),1.49,1.54,.74,-ang,"Planter",p)
        for j in range(-8,9):
            t=radians(a+j*2)
            blossom(p,(11.33*cos(t),.774,11.33*sin(t)),.204,("ffc255","df614d",CREAM)[j%3],seed=j)
    flag=plan.sites["Flag"]
    x,z=flag.x-s.x,flag.z-s.z
    for i,dye in enumerate((STONE,CREAM,NAVY)):
        p.disc((x,.14+.104*i,z),.84-.18*i,.148,dye,n=16)
    p.rod((x,.3,z),(x,9.85,z),.099,MILK,n=9,top=.052)
    p.disc((x,9.91,z),.107,.14,GOLD,"Gold",9)
    for i in range(8):
        a,b=(x+.282*i,9.81-.047*i+.13*sin(i)),(x+.282*(i+1),9.81-.047*(i+1)+.13*sin(i+1))
        p.cut([a,b,(b[0],b[1]-1.386),(a[0],a[1]-1.386)],z,.029,RED if i%2 else "d93826","Origami")
    book.block((x,0,z),.773,.773,9.91,parent=p)


def stair(book: Book, plan: Plan) -> None:
    """The paper nosings sit on the actual fold, with one footprint per tread."""
    s=plan.sites["Steps"]
    p=book.part("TeachingStairs")
    foot=s.x+s.w/2
    top=s.x-s.w/2
    count=16
    depth=s.w/count
    low=plan.floor(foot,s.z)
    high=plan.floor(top,s.z)
    rise=(high-low)/count
    for j in range(count):
        x=foot-(j+.5)*depth
        y=low+rise*j
        p.slab((x,y+rise/2,s.z),(depth,rise,s.d),MILK if j%3 else STONE,"Kraft",CORE)
        p.slab((x+depth/2,y+rise-.018,s.z),(.033,.039,s.d+.036),"d7a567")
        book.block((x,y,s.z),depth,s.d,rise,role="Deck",parent=p)
    for side in (-1,1):
        z=s.z+side*s.d/2
        p.panel([(x,y+.541,z+v) for x,y,v in
                 ((foot,low,-.246),(top,high,-.246),(top,high,.246),(foot,low,.246))],
                (0,-.62,0),MILK,"Kraft",STONE)
        for j in range(count):
            x=foot-(j+.5)*depth
            y=low+rise*j
            book.block((x,y,z),depth,.49,.62,role="Rail",parent=p)
            if j%2:
                p.slab((x,y+.673,z),(.463,.235,.43),JADE,"Kraft",CORE)
                p.slab((x,y+.822,z),(.418,.062,.38),"ffe9a0","Lamplight")
    # A small compass rose on the upper landing.
    p.disc((33,high+.017,s.z),3.81,.015,STONE,n=48)
    for j in range(16):
        t=tau*j/16
        p.flat([(33,s.z),(33+3.61*cos(t-.188),s.z+3.61*sin(t-.188)),
                (33+3.61*cos(t+.188),s.z+3.61*sin(t+.188))],high+.029,.012,
               MILK if j%2 else "71b3b1")
    p.disc((33,high+.041,s.z),.824,.014,RED,n=24)


def fruit_tree(p: Part, lychee: bool) -> None:
    """Hanging fruit and long, ridged leaves distinguish the two avenues."""
    rng=Random(161 if lychee else 614)
    trunk=[Vector(q) for q in ((0,-.06,0),(.097,1.64,0),(-.106,2.28,.13),(.08,3.31,0))]
    bough(p,trunk,.273,.109)
    for i in range(9):
        a=i*2.4
        d=Vector((cos(a),0,sin(a)))
        end=d*(2.03-.12*i)+Y*(3.42+i*.29)
        bough(p,[trunk[2],trunk[2].lerp(end,.5)+Y*.27,end],.109,.031)
        for j in range(3):
            q=end+Y*(j-.7)*.325+d.cross(Y)*.427*(j-1)
            cushion(p,q,1.054,.843,CANOPY[(i+j)%5],d+Y,i+j)
        for j in range(10):
            angle=j*tau/10
            stem=Vector((cos(angle),0,sin(angle)))
            q=end+stem*.81-Y*.474
            p.blade(q,q+stem*.581-Y*rng.uniform(.23,.56),stem.cross(Y)*.123,Y*.143,"76ad47","Leaf")
        if i>5:
            continue
        for j in (-1,1):
            at=end-Y*.739+d.cross(Y)*(.399*j)+d*.57
            tip=at-Y*rng.uniform(.225,.467)
            p.rod(at,tip,.021,"496237","Leaf",5)
            if lychee:
                for k in range(5):
                    q=tip+Vector((.084*cos(k*1.256),-.052*k,.084*sin(k*1.256)))
                    p.rod(q,q+Y*.148,.082,"e04b39","Leaf",7,.057)
            else:
                joint=tip+d*.041-Y*.249
                p.rod(tip,joint,.064,"94b443","Leaf",8,.137)
                p.rod(joint,joint-Y*.147-d*.045,.137,"ffbe42","Leaf",8,.034)


def kapok(p: Part) -> None:
    """Bare whorled branches carry five red petals and a raised golden centre."""
    trunk=[Vector(q) for q in ((0,-.18,0),(.13,1.61,0),(-.04,2.99,.19),
                               (-.19,4.01,.08),(.02,5.13,-.156),(.096,6.049,0))]
    bough(p,trunk,.326,.076)
    for i in range(13):
        angle=i*2.4
        direction=Vector((cos(angle),0,sin(angle)))
        side=direction.cross(Y)
        tip=direction*(2.27-.103*i)+Y*(3.83+.219*i)
        root=trunk[2+i//5]
        fork=root.lerp(tip,.69)-Y*.216
        bough(p,[root,fork,tip],.112,.047)
        for j in (-1,0,1):
            bud=tip+side*(.577*j)-direction*(.136*j*j)+Y*.361
            bough(p,[fork,bud-Y*.209,bud],.049,.018,5)
            blossom(p,bud,.292,("e34328","ee6a27","c62f23")[j],5,1,
                    (direction+side*j+Y).normalized(),i+j)
            p.rod(bud-Y*.104,bud+direction*.234,.088,"e63925","Leaf",6,.01)


def borders(book: Book, plan: Plan) -> None:
    """Seat the hedges in the stepped banks on either side of the teaching stairs."""
    p=book.part("StairGardens")
    for sign in (-1,1):
        for i in range(9):
            x=40.29+i*.859
            z=-37+sign*8.774
            y=plan.floor(x,z)
            p.slab((x,y-.079,z),(.859,.619,1.28),STONE,"Kraft",CORE)
            p.slab((x,y+.455,z),(.898,.572,1.38),"8eb74b","Leaf","4a8247")
            book.block((x,y-.161,z),.876,1.376,.899,role="Planter",parent=p)
            for j in range(-1,2):
                a=Vector((x+j*.271,y+.78,z+sign*.24*cos(i+j)))
                blossom(p,a,.212,(CREAM,"ffba45","f06351")[(i+j)%3],seed=i)
        for x in (43.48,47.17):
            z=-37+sign*6.894
            y=plan.floor(x,z)
            for j in range(-1,2):
                q=Vector((x+.328*j,y+.215-j*.094,z))
                p.disc(q,.487,.433,"478148","Leaf",9,edge="476f38")
                cushion(p,q+Y*.046,.617,.96,CANOPY[2+j%3],Y,j)
                blossom(p,q+.215*Y,.193,("f47761",CREAM,"ffb653")[j],seed=x)
            book.block((x,y-.18,z),1.5,1.08,.57,role="Planter",parent=p)
        x,z=51.85,-37+sign*4.9
        flower_bed(p,(x,0,z),1.314,.776,("ff8b81","ed503f","ffc04d",MILK),sign,16)
        book.block((x,0,z),2.57,1.57,.421,role="Planter",parent=p)


def housing(book: Book, plan: Plan) -> None:
    yard=plan.sites["Laundry"]
    p=book.part("LaundryRacks",(yard.x,0,yard.z))
    for sign in (-1,1):
        x=sign*1.96
        for z in (-3.66,3.66):
            p.rod((x,0,z),(x,2.26,z),.062,TEAL,n=8)
            p.disc((x,.167,z),.232,.16,STONE,"Kraft",10)
        p.rod((x,2.154,-3.71),(x,2.154,3.71),.039,NAVY,n=6)
        book.block((x,0,0),.421,7.5,2.263,role="Wall",parent=p)
        for j in range(7):
            z=(j-3)*.953
            a=(x,2.153,z-.345)
            b=(x,2.153,z+.345)
            c=x+.13*sign*sin(j*1.44)
            h=.827+.148*((j+sign)%4)
            dye=(RED,"77aca5",CREAM,"f5ba52","42848f")[(j+sign)%5]
            p.panel([a,b,(c,h,z+.379),(c,h+.123,z-.294)],(.017,0,0),dye,"Washi",CORE)
            for d in (-.198,.198):
                p.slab((x,2.168,z+d),(.061,.143,.079),GOLD)
    # Linked bicycles share one roof. The south path stays open alongside it.
    p=book.part("SouthCycleShed",(-74.83,0,-82.41))
    for z in (-4.27,0,4.27):
        p.rod((-.927,0,z),(-.927,2.572,z),.076,NAVY,n=8)
        p.beam((-.98,2.54,z),(1.289,2.186,z),.108,TEAL)
        book.block((-.927,0,z),.171,.174,2.61,parent=p)
    for j in range(16):
        z=(j-8)*.588
        p.panel([(-1.28,2.687,z),(1.33,2.263,z),(1.33,2.263,z+.588),(-1.28,2.687,z+.588)],
                (0,-.086,0),("76b8b3","499097")[j%2],"Kraft",CORE)
    book.block((0,2.18,0),2.61,9.4,.52,parent=p)


def groves(book: Book, plan: Plan):
    reserve=[box_at(73,-37,56,26,0),box_at(106,-37,33,17,0),box_at(31,-37,32,16,0),
             box_at(-55,-22,15,9,0), box_at(-49,-36,9,16,0), box_at(43,-37,11,19,0),
             plan.sites["Laundry"].outline,box_at(-74.83,-82.41,3,10,0),box_at(-9,-32,10,5,0)]
    examples={}

    def plant(style: str, x: float, z: float, scale: float=1) -> None:
        name=f"Crown_{style}{len(reserve):03}"
        at=(x,plan.floor(x,z),z)
        rot=(0,len(reserve)*53,0)
        # The dormitory lane has less room between the road and the balconies.
        spread=.49 if style=="LaneMango" else scale
        size=(spread,scale,spread)
        if style not in examples:
            p=book.part(name,at,rot,scale=size)
            examples[style]=p
            if style=="Palm":
                p.disc((0,.043,0),.604,.314,"b96841","Kraft",12)
                palm(p)
            elif style=="Kapok":
                kapok(p)
            elif style=="Fig":
                grove_tree(p,1)
            elif style=="Willow":
                willow(p)
            else:
                fruit_tree(p,style=="Lychee")
        else:
            p=book.link(examples[style],name,at,rot,scale=size)
        book.block((0,0,0),.88 if style=="Palm" else .51,.57,3.57,role="Trunk",parent=p)
        reserve.append(box_at(x,z,3.31,3.31,0))

    for side in (-1,1):
        for x in (87.8,93.7,104.7):
            plant("Mango",x,-37+side*4.62,1.21)
        for x,z in ((60.6,6.48),(63.67,9.47),(76.52,9.21),(79.41,6.46)):
            plant("Palm",x,-37+side*z,1.57)
        for x in (41.16,45.88,52.49):
            plant("Palm",x,-37+side*7.13,1.27)
        for x,z,k in ((41.97,11.74,1.19),(45.49,13.14,1.29),(42.47,16.16,1.03),
                      (52.68,9.93,1.07),(84.31,9.25,1.18),(88.11,8.14,1.19)):
            plant("Fig",x,-37+side*z,k)
        for i in range(6):
            plant("LaneMango",-72+side*2.65,31+7*i,.91)
    for x,z in ((-17,-51),(-23,-52),(-29,-49),(-28,-39),(-21,-32),(-29,-28),
                (-24,-24),(-21,-18),(-23,-13),(-6,-50),(-3,-45),(6,-42),(9,-47),(1,-51)):
        plant("Fig",x,z,1.17)
    for x,z in ((1.8,-28.61),(-3.13,-24.1),(4.39,-20.42),(-2.51,-18.8),(-16.86,-41.85)):
        plant("Kapok",x,z,1.03)
    for x,z in ((-67,6),(-66,12),(-60.31,5.82),(-61,11),(-55.9,4.18)):
        plant("Lychee",x,z,.97)
    for x,z in ((-42.15,-37),(-47.9,-28),(-64.18,-49),(4.8,-69.5),(-97,-12),(-130,-50.42)):
        plant("Willow",x,z)
    for i,(x,z,yaw) in enumerate(((97,-44.1,0),(74.5,-1.19,0),(-39,32,0),(-74.79,-80.27,90),(-74.79,-84.55,90))):
        name=f"Read_Bicycle{i}"
        if i==0:
            rack=p=book.part(name,(x,0,z))
            bicycles(p)
        else:
            p=book.link(rack,name,(x,0,z),(0,yaw,0))
        book.block((0,0,0),3.48,1.64,1.05,role="Bench",parent=p)
        reserve.append(box_at(x,z,4.2,2.34,yaw))
    for i,(x,z,yaw) in enumerate(((-107.57,-62,90),(-126.91,-52.01,0),(-82,40,0),(-112,12,0),(-18,-33,90))):
        p=book.part(f"Read_View{i}",(x,plan.floor(x,z),z),(0,yaw,0))
        bench(p)
        book.block((0,0,.024),2.09,.668,1.288,role="Bench",parent=p)
        reserve.append(box_at(x,z,2.41,1.02,yaw))
    return merge(reserve)


def ridge(book: Book) -> None:
    """Cut wooded foothills behind the western lakes and a low urban eastern margin."""
    rng=Random(734)
    p=book.part("LongdongHorizon")
    p.slab((0,-1.76,0),(634,.616,521),"8faf85","Torn",CORE)
    for layer in range(2):
        row=[]
        for i in range(86):
            a=tau*i/86
            u=Vector((cos(a),0,sin(a)))
            radius=211+62*layer-33*abs(u.z)+rng.uniform(-6,6)
            y=(23-17*cos(a)+8*cos(9*a)+rng.uniform(0,13))+16*layer
            row.append([u*(radius+dx)+Y*h for dx,h in ((-32,-2),(-11,y*.706),(9,y),(42,-2))])
        for i,b in enumerate(row):
            a=row[i-1]
            for j in range(3):
                dye=(("709764","598965","6d9e79"),("72a688","618c8e","7fafac"))[layer][j]
                p.panel([a[j],b[j],a[j+1]],(0,-.306,0),tint(dye,rng.uniform(-.12,.06)),"Torn",CORE)
                p.panel([b[j],b[j+1],a[j+1]],(0,-.306,0),tint(dye,rng.uniform(-.12,.07)),"Torn",CORE)
    for j in range(23):
        x=-107+j*11
        for side in (-1,1):
            city_block(p,x,side*rng.uniform(122,143),side,rng.uniform(6,9.2),rng.uniform(4,14),
                       rng.choice(("bad0c1","e5cd9e","f7ddb2","93b6b0")),j)


def make() -> None:
    plan=Plan("GdutLongdong")
    book=Book(plan.name+"Gardens")
    substrate(book,plan)
    crossing(book,plan)
    court(book,plan)
    stair(book,plan)
    borders(book,plan)
    housing(book,plan)
    make_sports(book,plan)
    pavilion=plan.sites["HillRest"]
    gazebo(book,plan,"Read_HillRest",pavilion.x,pavilion.z,pavilion.w,8,1)
    pier(book)
    water_garden(book,plan)
    hem(book,plan)
    dress(book,plan,groves(book,plan))
    ridge(book)
    book.save()
