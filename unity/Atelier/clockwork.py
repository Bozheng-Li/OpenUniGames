"""Twelve independent reverse-fold flower beds wound by the circular scrap."""
from __future__ import annotations

from math import sin,cos,pi,tau
from random import Random
from craft import Part,Book,Vector,X,Y,Z,arc,bezier,turn,tint,CREAM,PALE,CUT,CORE,RED,SUN,GOLD,NAVY,TEAL,MINT,SHADOW,LEAF,KRAFT,INK,ROSE
from garden import CANOPY,BLOOM,tuft,cushion,blossom,flower_bed
from fixtures import bench,handrail,bicycle
from gears import gear,needle
from lettering import capitals

VERMILION="a64035"
DYE=("ee574b","ffc95b","ff8096","ec4235","ffb975","d5425d","fff1c3","e96755","fec843","fff7e5","f68565","df4853")


def square(book: Book) -> None:
    p=book.part("Forecourt")
    p.local(scale=(.823,1,1))
    p.disc((0,.043,0),7.423,.117,"dfa864","Kraft",82,5.666,CORE)
    p.disc((0,.062,0),7.233,.072,"ffddb2","Card",82,5.51,PALE)
    # Narrow stone fan strips interspersed with sawtooth stair bands.
    rng=Random(1030)
    for n in range(13):
        r=2.14+n*.392
        for j in range(44):
            a=360*(j+n*.5)/44
            start,end=a+.094,a+360/44-.094
            # Both edges of each tile follow the same ellipse. A circular
            # inset on the short axis makes adjacent rows overlap.
            inner=r-.376
            p.band(arc((0,.073,0),r,3,start,end,r*.773),
                   arc((0,.073,0),inner,3,start,end,inner*.773),
                   (0,-.014,0),rng.choice(["f2cea8","f6d9b6","f7dbb9","fee5c6","ffe7cb"]),"Kraft",SAND)
    for r in (3.747,4.179,5.413,7.091):
        p.ring((0,.087,0),r,.039,.018,"bc8155","Card",78,ratio=.778)
    for side in (-1,1):
        for step in range(3):
            r=5.3+step*.239
            p.ring((0,.092+step*.064,0),r,.242,.067*(step+1),CUT,"Card",28,
                   258-48*side-22,258-48*side+22,.77,CORE)
        bench(book.part(f"Chat{side}",(side*4.153,.083,-2.339),(0,-side*74,0)))
        book.block((side*4.153,.073,-2.339),1.984,.513,1.102,-74*side,"Seat")
        q=(side*4.217,.074,2.461)
        flower_bed(book.part(f"FlowerSeat{side}"),q,1.187,.694,(ROSE,RED,PALE,"e65757"),211+side*2,32)
        book.block(q,2.222,1.28,.351,role="Planter")
    # A shorter north apron ends at the reading-room landing without covering its last saddle.
    p.vertices=[(x,z if z<=3.271 else 3.271+.402*(z-3.271),y) for x,z,y in p.vertices]
    p=book.part("CampusBand")
    p.slab((0,.081,-4.431),(2.241,.028,.812),TEAL,"Card",CORE)
    p.local((0,.112,-4.431),(90,0,0))
    capitals(p,"POST",(0,0,0),.467,PALE)
    p.local()
    bicycle(book.part("CycleClock",(5.282,.046,-2.738),(0,-74,0)),TEAL)
    book.block((5.282,.026,-2.738),1.837,.394,1,-74,"Rail")


SAND="dcac7e"


def plant(p: Part,rng: Random,i: int) -> None:
    # The hinge is the inner chord of a wedge, the far end clears its neighbours when raised.
    r=.812
    shape=[(-.231,.056),(-.382,.812),(-.372,.906),(-.146,.951),(.151,.951),(.369,.904),(.377,.814),(.231,.056)]
    p.flat(shape,-.019,.071,"498356","Card","356451",CORE)
    p.flat([(x*.933,(z-.51)*.887+.51) for x,z in shape],.007,.04,VERMILION,"Torn",KRAFT)
    for s in (-1,1):
        p.beam((s*.231,.018,.069),(s*.367,.018,.807),.034,CORE)
    for sign in (-1,1):
        p.rod((sign*.037,0,0),(sign*.326,0,0),.052,GOLD,"Gold",9)
        p.rod((sign*.156,0,0),(sign*.21,0,0),.056,PALE,"Card",9)
    for k in range(7):
        t=k*tau/7+.781*i
        root=Vector((sin(t)*.289,.012,.517+cos(t)*.323))
        p.blade((0,.016,.408),root+Y*.079,Vector((cos(t),0,-sin(t)))*.129,Y*.083,CANOPY[2+k%3],"Leaf",True)
        blossom(p,root+Y*.087,.155 if k%2 else .118,rng.choice([DYE[i],DYE[(i+2)%12],PALE]),5+k%3,1,
                Vector((sin(t)*.327,1,cos(t)*.419)),t)
    center=Vector((0,.151,.508))
    count=6+i%5
    blossom(p,center,.317,DYE[i],count,2+(i%3==0),Vector((0,1,-.194)),i)
    p.disc((0,.246,.519),.065,.056,GOLD,"Gold",10)
    for j in range(9):
        a=j*tau/9
        p.disc((.073*cos(a),.271,.517+.071*sin(a)),.016,.041,CORE,"Gold",6)


def dial(book: Book) -> None:
    p=book.part("GardenDial")
    p.disc((0,.161,0),3.381,.139,TEAL,"Card",64,edge=SHADOW)
    p.ring((0,.184,0),3.373,.192,.083,CORE,"Kraft",72,edge="99502f")
    p.ring((0,.202,0),3.281,.199,.132,"77a849","Leaf",72,edge="316c50")
    p.disc((0,.174,0),3.122,.055,VERMILION,"Torn",72,edge=KRAFT)
    p.disc((0,.184,0),2.103,.054,"93b957","Card",72,edge="697447")
    p.ring((0,.201,0),2.089,.045,.033,GOLD,"Gold",72,edge=CORE)
    p.disc((0,.205,0),1.876,.037,"f2ce88","Kraft",64)
    p.disc((0,.217,0),1.722,.037,"ecd19e","Card",64)
    p.ring((0,.247,0),1.639,.021,.038,SHADOW,"Kraft",64)
    p.disc((0,.252,0),1.419,.041,SHUTTER,"Card",72,edge=NAVY)
    for j in range(60):
        a=j*tau/60
        d=Vector((sin(a),0,cos(a)))
        if j%5==0:
            p.beam(d*2.101+Y*.228,d*2.98+Y*.228,.171 if j%15==0 else .111,CUT,normal=Y,depth=.029)
            p.disc(d*3+Y*.231,.081,.056,GOLD,"Gold",9)
        else:
            p.beam(d*1.85+Y*.235,d*1.987+Y*.235,.025,SHADOW,normal=Y,depth=.017)
            tuft(p,d*3.175+Y*.164,.217,CANOPY,j*8,5)
    for j in range(4):
        p.local((0,0,0),(0,90*j,0))
        for k,height in enumerate((.216,.376,.538)):
            z=3.096-k*.414
            w=.798-k*.091
            p.slab((0,(height+.151)*.5,z),(w,height-.151,.419),PALE,"Card",CORE)
            p.slab((0,height+.005,z+.156),(w-.034,.013,.039),GOLD,"Gold",SHADOW)
            p.slab((0,height+.01,z),(w*.274,.011,.044),VERMILION,"Card",CUT)
            book.block(turn(0,90*j,0)@Vector((0,.03,z)),w,.422,height-.03,90*j,"Deck")
    p.local()
    p.ring((0,.708,0),2.083,.091,.514,"397867","Kraft",64,edge=KRAFT)
    p.ring((0,.712,0),2.052,.055,.043,GOLD,"Gold",64,edge=SHADOW)
    p.disc((0,.694,0),2.024,.022,"bce8e1","Tracing",64,edge=PALE)
    p.ring((0,.712,0),1.871,.012,.028,PALE,"Card",64)
    for i in (0,90):
        book.block((0,.03,0),.64,4.154,.67,i,"Deck")
    for s in range(8):
        book.block((0,.03,0),1.507,3.87,.67,s*22.5,"Deck")
    for i in range(20):
        a=i*tau/20
        p.disc((2.035*sin(a),.725,2.035*cos(a)),.023,.026,CUT,n=7)
    rng=Random(5511)
    for j in range(12):
        a=j*30+15
        pivot=turn(0,a,0)@Vector((0,.312,2.091))
        root=book.part(f"Hour{j}",pivot,(0,a,0))
        plant(book.part(f"Bed{j}",parent=root),rng,j)
        book.block(turn(0,a,0)@Vector((0,.18,2.523)),.451,.678,.382,a,"Planter")
    for sign in (-1,1):
        for k in range(2):
            p.rod((.288*sign,.231,-.195+k*.385),(.288*sign,.36,-.195+k*.385),.059,CORE,"Gold",8)
    gear(book.part("HourWheel",(0,.351,0)),.806,24,GOLD)
    gear(book.part("Escapement",(-1.213,.351,0)),.394,12,TEAL,"Card")
    gear(book.part("DateWheel",(1.219,.346,0)),.402,12,"cf734a","Card")
    gear(book.part("SmallSeconds",(.011,.347,-1.046)),.243,8,"ed9261","Card",4)
    needle(book.part("Minute",(0,.512,0)),1.963,.125,RED)
    needle(book.part("HourHand",(0,.583,0)),1.41,.174,GOLD)
    socket=book.part("CrownPin")
    socket.rod((0,.244,0),(0,.656,0),.117,CUT,n=12)
    socket.ring((0,.686,0),.259,.076,.074,TEAL,"Card",20,edge=SHADOW)
    patch=book.part("Scrap",(0,.69,0))
    patch.disc((0,.021,0),.193,.059,PALE,"Stationery",20,edge=CORE)
    patch.ring((0,.039,0),.198,.036,.022,GOLD,"Gold",24)
    patch.disc((0,.063,0),.092,.029,RED,"Card",12)
    p.disc((1.723,.707,0),.232,.019,RED,"Card",18,edge=CORE)
    for j in range(6):
        q=turn(0,j*60,0)@Vector((0,0,.178))
        p.blade(Vector((1.723,.718,0)),Vector((1.723,.722,0))+q,q.cross(Y)*.33,Y*.035,PALE)


SHUTTER="195960"


def make() -> None:
    book=Book("FlowerClock")
    square(book)
    dial(book)
    book.save()

