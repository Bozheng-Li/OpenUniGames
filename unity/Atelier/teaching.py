"""Teaching B, with a raised classroom, a walk-through undercroft and a gallery hinge."""
from __future__ import annotations

from math import cos,pi,sin,tau
from random import Random

from craft import Book,Part,P,Vector,X,Y,Z,arc,turn,tint,CREAM,PALE,CUT,CORE,RED,NAVY,TEAL,MINT,KRAFT,SHADOW,GOLD,SUN,ROSE,INK
from fixtures import bench,bicycle,handrail,open_book,table_lamp
from garden import CANOPY,LEMON,tuft,cushion,flower_bed
from joinery import glass,column,wall,arch,stairs,stool,SPINES,SAND,PUTTY,SILL,SHUTTER,BLUE_GREY
from lettering import capitals,mail_plane

CLASS=1.862
LANDING=5.06
EAVE=10.172
FLOOR=1.278
SPINE=Vector((0,LANDING,3.996))
LIMESTONE="e8d9bd"
WOOD="bd6436"
CELADON="9dc3b3"
RUSSET="b34429"
BOARD="205650"
SANDSTONE="c8a378"
BUCKRAM="38616c"
GREEN="58945a"


def entrance(book: Book) -> None:
    front=book.part("LiteratureCourt")
    front.flat([(-7.297,-.653),(-7.384,-4.285),(-4.85,-5.665),(-2.143,-6.488),(4.751,-5.339),
                (7.701,-3.459),(7.42,.962),(5.92,2.181),(-4.81,2.181)],.067,.103,SILL,"Kraft",CORE)
    for i in range(14):
        z=-5.962+i*.377
        span=min(6.983,1.196+(z+6.394)*2.69)
        front.slab((0,.068,z),(span*2,.038,.357),("f9dbac","edc796","ffe4c9","eec48e")[i%4],"Card",SAND)
    main=book.part("Pilotis")
    for x in (-4.727,-2.488,2.498,4.724,6.156):
        for z in (-2.783,1.414,3.548):
            column(main,(x,.08,z),CLASS-.161,.271,LIMESTONE,False)
            book.block((x,.04,z),.347,.347,1.696,role="Trunk")
    main.slab((.81,CLASS-.171,.437),(11.722,.271,7.236),PALE,"Corrugated",CORE,CUT)
    main.slab((.81,CLASS-.041,.437),(11.807,.075,7.277),CREAM,"Card",LIMESTONE)
    book.block((.81,CLASS-.251,.437),11.737,7.244,.251,role="Deck")
    for x in (-4.728,-2.488,2.498,4.724,6.156):
        for j in range(3):
            main.slab((x,CLASS-.317+j*.114,.462),(.423-.059*j,.054,7.009),PUTTY,"Card",KRAFT)
    for side in (-1,1):
        for j in range(3):
            q=(side*(3.122+j*.391),.103,-2.227)
            cycle=book.part(f"WheelBay{side}_{j}",q,(0,88-j,0))
            bicycle(cycle,(TEAL,"e6ad46",RED)[(j+side)%3])
        book.block((side*3.517,.104,-2.182),1.214,1.789,.992,role="Rail")
    stairs(book,book.part("WestFlight"),(-7.863,.037,-.4),1.697,11,2.887,CLASS-.037,90,PALE)
    stairs(book,book.part("SouthFlight"),(0,.051,-6.362),2.617,11,3.225,CLASS-.051,0,CUT)
    stairs(book,book.part("StudioStair"),(5.57,CLASS,-1.609),1.644,16,4.061,LANDING-CLASS,0,CREAM)
    balcony=book.part("SecondFloor")
    balcony.slab((.821,LANDING-.104,3.233),(11.693,.193,1.607),CREAM,"Corrugated",CORE,PALE)
    balcony.slab((.821,LANDING-.012,3.233),(11.738,.036,1.623),PALE,"Card",SILL)
    book.block((.821,LANDING-.137,3.233),11.686,1.608,.137,role="Deck")
    rails=[((-4.937,2.478),(4.578,2.478)),((-4.937,3.978),(6.603,3.978)),
           ((-4.98,2.487),(-4.98,3.953)),((6.567,2.455),(6.567,3.974))]
    for (x,z),(xx,zz) in rails:
        handrail(balcony,(x,LANDING,z),(xx,LANDING,zz),1.35,.797,BUCKRAM)
        book.block(((x+xx)*.5,LANDING,(z+zz)*.5),abs(x-xx)+.045,abs(z-zz)+.044,.843,role="Rail")
    for z in (3.829,3.135,2.614):
        balcony.slab((.821,LANDING+.013,z),(11.301,.011,.037),SANDSTONE,"Kraft",SANDSTONE)
    for i,x in enumerate((-5.443,3.999,7.324)):
        q=(x,.106,-4.003+i*.243)
        flower_bed(book.part(f"Hibiscus{i}"),q,1.293 if i!=2 else .716,.448,("ffdf95",RED,PALE,ROSE),11+i*719,19)
        book.block(q,2.316 if i!=2 else 1.204,.773,.285,role="Planter")


def daylight(book: Book) -> None:
    tile=book.part("SeatNumbers")
    for j in range(10):
        for i in range(14):
            color=("ffe4b2","f1c997","ffdfaf","f0c792")[(j*53+i*31)%4]
            tile.slab((-4.548+i*.822,CLASS+.001,-2.745+j*.707),(.815,.016,.7),color,"Kraft",SILL)
    for x in (-3.32,-.882,.882,3.32):
        tile.slab((x,CLASS+.013,-.033),(.035,.011,5.701),CREAM,"Card",CORE)
    for i in (-1,1):
        for j in range(3):
            q=(i*.362,CLASS+.022,-2.363+j*.381)
            tile.disc(q,.044,.017,TEAL,"Card",8)
    # A west lobby looking into the lecture room. The centre opening is truly cut away.
    for side,x in ((-1,-4.976),(1,6.568)):
        facade=book.part("WestLights" if side==-1 else "EastLights",(x,CLASS,.0),(0,-90*side,0))
        if side==-1:
            ranges=((-3.094,-1.287),(.492,2.364),(2.364,4.001))
        else:
            ranges=((-3.094,-1.537),(-1.537,.535),(.535,2.364),(2.364,4.001))
        for k,(z1,z2) in enumerate(ranges):
            mid=(z1+z2)*.5
            q=side*mid
            w=z2-z1
            wall(facade,q,.392,0,w,.767,.17,LIMESTONE,"Card",CORE,SAND)
            wall(facade,q,2.829,0,w,.579,.176,PALE,"Card",CORE)
            glass(facade,w-.142,1.753,q,1.655,.011,k+14,3,timber=BUCKRAM,clear=True)
            wall(facade,q+w*.5-.036,1.55,-.04,.118,3.062,.213,CREAM,"Card",SILL)
            book.block((x,CLASS,mid),.177,w,3.047)
    west=book.part("SideDoor",(-5.03,CLASS,-.4),(0,90,0))
    arch(west,1.656,2.549,.012,-.154,PALE,BUCKRAM)
    wall(west,0,2.901,-.126,2.065,.342,.199,TEAL,"Kraft",CORE)
    capitals(west,"B 101",(0,2.909,-.169),.211,PALE)
    for side in (-1,1):
        a=book.part(f"SideFold{side}",(-5.01,CLASS,-.4+side*.828),(0,90,0))
        wall(a,0,1.536,-.828,.151,2.918,.843,RUSSET,"Card",TEAL)
        a.rod((0,.952,-.589),(0,1.251,-.589),.041,GOLD,"Gold",7)
    hall=book.part("Passage")
    for side,x in ((-1,-3.657),(1,4.163)):
        hall.local((x,CLASS,0),(0,90,0))
        u,v=(-1.227,.419) if side<0 else (-2.893,-1.215)
        for low,high in ((-3.133,u),(v,2.368)):
            if high-low<.203:continue
            w=high-low
            mid=(low+high)/2
            wall(hall,-mid,.474,0,w,.931,.132,CELADON,"Card",CORE,CREAM)
            wall(hall,-mid,2.691,0,w,.893,.132,LIMESTONE,"Card",SILL,CREAM)
            glass(hall,w-.061,1.303,-mid,1.589,0,29,3,clear=True)
            for j in range(2):
                wall(hall,-mid,.161+.059*j,-.013,w,.02,.028,TEAL,"Card",TEAL)
            book.block((x,CLASS,mid),.139,w,3.066)
        wall(hall,-(u+v)*.5,2.796,0,v-u,.66,.155,PALE)
        for k in (u,v):
            wall(hall,-k,1.24,-.02,.119,2.485,.159,WOOD,"Kraft",CORE)
        capitals(hall,"101",(-(u+v)*.5,2.768,-.041),.194,TEAL)
    hall.local()
    rear=book.part("RearGallery")
    rear.local((.821,CLASS,4.017),(0,180,0))
    for j in range(8):
        q=(j-3.5)*1.451
        wall(rear,q,.471,0,1.451,.911,.164,LIMESTONE,"Card",SILL,CELADON)
        glass(rear,1.313,1.687,q,1.731,.059,12*j,3,False,timber=TEAL,clear=True)
        wall(rear,q,2.877,0,1.451,.598,.172,CREAM)
        wall(rear,q-.687,1.555,-.044,.135,3.122,.217,PALE,"Card",SILL)
    book.block((.821,CLASS,4.018),11.75,.155,3.047)
    for a,b in ((-4.99,-.973),(.973,6.545)):
        book.block(((a+b)*.5,CLASS,-3.079),b-a,.159,3.111)
    book.block((.267,CLASS,2.321),7.97,.177,3.094)
    book.block((4.547,CLASS,.439),.139,4.035,3.176,role="Pavilion")


def cassette(book: Book) -> Part:
    roof=book.part("ClassCover",SPINE)
    front=book.part("HibiscusBalcony",Vector((.821,CLASS,-3.108))-SPINE,parent=roof)
    for x,w in ((-4.818,1.892),(-2.805,1.978),(1.188,1.896),(3.041,1.757),(4.872,1.867)):
        wall(front,x,.477,.051,w,.934,.161,LIMESTONE,"Card",CORE,CELADON)
        wall(front,x,2.843,.049,w,.694,.166,CREAM,"Card",CORE,PALE)
        glass(front,w-.133,1.563,x,1.73,.057,round(x*23),3,timber=TEAL,clear=True)
        wall(front,x-.5*w+.003,1.574,-.021,.139,3.114,.246,PALE,"Card",CORE)
    door=book.part("FrontPortico",Vector((0,CLASS,-3.223))-SPINE,parent=roof)
    arch(door,1.986,2.561,.02,-.122,CREAM,WOOD)
    wall(door,0,2.889,-.16,2.478,.378,.239,BUCKRAM,"Kraft",CORE)
    capitals(door,"B 101",(0,2.894,-.206),.238,CREAM)
    door.slab((0,2.754,-.777),(3.334,.11,1.574),CUT,"Corrugated",KRAFT)
    for i in range(12):
        x=(i-5.5)*.259
        door.beam((x,2.806,-.029),(x,2.806,-1.58),.044,CREAM)
    for side in (-1,1):
        door.beam((side*1.239,3.088,-.048),(side*1.239,2.782,-1.51),.051,TEAL)
        door.slab((side*.997,1.217,.387),(.066,2.416,.811),PALE,"Card",RUSSET)
    # The top of the first storey is also the moving inside cover of the pop-up.
    roof.slab((.821,-.083,-4.31),(11.827,.168,5.486),PALE,"Corrugated",CORE,CREAM)
    seam=book.part("RivetBar")
    for k in range(12):
        x=-4.971+k*.97
        seam.rod((x,LANDING,SPINE.z),(x+.948,LANDING,SPINE.z),.074,CORE if k%2 else GOLD,"Gold",8)
    frame=book.part("TeachingWing",parent=roof)
    frame.local(-SPINE)
    for i in range(5):
        h=LANDING+FLOOR*i
        if i:
            frame.slab((.799,h+.01,.458),(12.124,.143,7.211),CUT,"Corrugated",SILL,PALE)
        frame.slab((.794,h+.102,.47),(12.159,.069,7.257),LIMESTONE,"Card",CREAM)
        if i==4:break
        for a in range(9):
            q=(a-4)*1.328+.805
            glass(frame,1.209,.829,q,h+.674,-2.773,17*a+i,3,False,BUCKRAM)
            wall(frame,q,h+.203,-2.99,1.33,.305,.366,LIMESTONE,"Card",SANDSTONE,PALE)
            wall(frame,q,h+1.157,-2.969,1.334,.198,.348,CREAM,"Card",SILL)
            wall(frame,q-.626,h+.658,-3.169,.197,1.22,.582,PALE,"Card",CORE,CREAM)
            wall(frame,q-.647,h+.698,-3.176,.035,1.092,.018,SANDSTONE,"Kraft")
            if (a+i)%7==3:
                frame.slab((q,h+.421,-3.097),(1.017,.102,.266),GREEN,"Leaf",KRAFT)
        for x in (-5.083,6.709):
            wall(frame,x,h+.628,-3.218,.269,1.243,.719,CREAM,"Card",CORE,PALE)
    for side in (-1,1):
        frame.local(Vector((side*5.941+.801,LANDING,.414))-SPINE,(0,-90*side,0))
        for i in range(4):
            for j in range(5):
                h=i*FLOOR
                x=(j-2)*1.415
                wall(frame,x,h+.658,.031,1.417,1.183,.195,LIMESTONE,"Card",CORE)
                wall(frame,x,h+1.042,-.021,1.418,.025,.046,SANDSTONE,"Kraft")
                if j in (0,2,4):
                    for k in range(2):
                        glass(frame,.249,.876,x+(k-.5)*.477,h+.644,-.054,i+j+k,1,timber=BLUE_GREY)
    frame.local(Vector((.799,LANDING,3.905))-SPINE,(0,180,0))
    for i in range(4):
        for j in range(10):
            y=i*FLOOR
            x=(j-4.5)*1.171
            glass(frame,1.061,.761,x,y+.688,.039,j+i*13,3)
            wall(frame,x,y+.228,-.024,1.177,.371,.191,CREAM,"Card",SILL)
            wall(frame,x,y+1.197,-.048,1.177,.179,.231,CREAM,"Card",CORE)
            wall(frame,x-.564,y+.684,-.114,.167,1.307,.257,PALE,"Card",CORE)
    frame.local(-SPINE)
    # West monolith, four vertical relief seams and a punched-out B. The east air bridge is glazed.
    wall(frame,-3.362,7.764,-3.633,1.307,5.963,1.11,LIMESTONE,"Corrugated",SILL,PALE)
    for k in range(4):
        wall(frame,-3.832+.313*k,7.754,-3.645,.013,5.774,.029,SANDSTONE,"Kraft")
    for j in range(10):
        wall(frame,-3.36,5.23+.546*j,-3.659,1.303,.021,.046,SANDSTONE,"Kraft")
    wall(frame,-3.362,9.163,-3.716,1.12,1.578,.118,TEAL,"Card",CORE)
    capitals(frame,"B",(-3.362,9.156,-3.802),1.082,CUT)
    wall(frame,4.848,7.77,-3.314,1.329,5.215,.86,NAVY,"Card",CORE)
    for i in range(5):
        glass(frame,1.167,.896,4.847,5.658+i*1.029,-3.382,21*i,4,True,timber=TEAL)
    frame.slab((4.862,10.441,-2.869),(1.602,.148,1.582),PALE,"Corrugated",CORE)
    frame.slab((.79,EAVE+.232,.464),(12.477,.264,7.578),CREAM,"Corrugated",SILL,PALE)
    frame.slab((.79,EAVE+.392,.464),(12.19,.103,7.257),PUTTY,"Kraft",LIMESTONE)
    for j in range(18):
        frame.slab((-4.793+j*.647,EAVE+.452,.432),(.041,.029,7),CORE,"Kraft",CORE)
    for z in (-2.934,3.879):
        frame.slab((.833,EAVE+.544,z),(11.824,.224,.123),CUT,"Card",SAND)
    for x in (1.97,3.49):
        frame.slab((x,EAVE+.622,1.341),(1.172,.441,1.839),PALE,"Card",LIMESTONE)
        for j in range(8):
            frame.slab((x,EAVE+.865,.75+j*.175),(.978,.057,.121),TEAL,"Kraft",BLUE_GREY)
    return roof


def desk(p: Part,n: int) -> None:
    p.flat([(-.532,-.319),(-.602,-.239),(-.602,.276),(.602,.276),(.602,-.238),(.539,-.319)],.883,.072,WOOD,"Kraft",SHADOW,SAND)
    p.flat([(-.513,-.281),(-.562,-.216),(-.562,.248),(.562,.248),(.562,-.216),(.513,-.281)],.899,.025,"e5a366","Kraft",CORE)
    p.slab((0,.706,.023),(1.071,.069,.413),SILL,"Kraft",KRAFT)
    for side in (-1,1):
        p.slab((side*.51,.763,.051),(.053,.153,.403),SANDSTONE,"Kraft",KRAFT)
        p.stroke([(side*.47,.81,-.149),(side*.477,.055,-.219),(side*.477,.055,.196),
                  (side*.463,.781,.131)],.048,BUCKRAM)
        p.beam((side*.475,.296,-.18),(side*.475,.296,.167),.044,TEAL)
    p.beam((-.475,.232,.166),(.475,.232,.166),.042,TEAL)
    for j in range(n%3):
        p.local((-.156+j*.038,.738+j*.066,-.025),(0,17*j-7,0))
        p.slab((0,0,0),(.47,.043,.36),CREAM,"Book",PALE)
        p.slab((0,.029,.003),(.488,.017,.377),SPINES[(j+n+1)%9],"Book",SHADOW)
    p.local()
    p.rod((-.45,.927,-.18),(-.455,.927,.115),.031,("e05642","edc249",TEAL)[n%3],n=6)
    p.rod((-.455,.927,.109),(-.455,.927,.184),.031,CORE,n=6,top=.002)
    p.local((0,.014,-.634), (0,-3+n*2,0),(.912,.857,.772))
    stool(p,.669)
    p.local()


def catalogue(book: Book) -> None:
    # Names are stable references for the individual page hinges.
    for i,(x,z,yaw) in enumerate([(-2.424,-1.643,3),(-1.174,-1.646,-2),(1.183,-1.668,2),(2.437,-1.698,-4),
                                  (-2.392,.948,-3),(-1.121,.923,0),(1.193,.904,1),(2.456,.924,-2)]):
        base=book.part(f"Bench{i}",(x,CLASS,z),(0,yaw,0))
        desk(base,i%4)
        book.block((x,CLASS,z-.25),1.187,1.122,.951,yaw,"Table")
        if i in (0,3,5,6):
            text=book.part(f"Text{i}",(.084,.909,-.014),(0,i*4-12,0),parent=base)
            open_book(text,.697,SPINES[i],True)
            for k in range(6):
                # Six scores describe a page. Runtime carries the free edge, maintaining the arc length.
                page=book.part(f"Leaf{i}_{k}",(.055*k,.096,0),parent=text)
                page.slab((.0275,.002,0),(.055,.009,.457),CUT,"Book",CORE,PALE)
                if k in (1,2,3,4):
                    for j in range(6):
                        if k==4 and j%2:continue
                        page.slab((.027,.008,.148-.054*j),(.054,.004,.008),TEAL if j<5 else RED,"Book",TEAL)
                if k==5:
                    page.flat([(.012,.206),(.052,.153),(.052,.206)],.012,.006,ROSE,"Origami",CORE)
        else:
            p=book.part(f"Pad{i}",(-.094,.921,.032),(0,-9+i,0),parent=base)
            p.slab((0,.015,0),(.494,.064,.396),PALE,"Book",CORE)
            p.slab((0,.057,0),(.52,.026,.408),SPINES[i],"Book",KRAFT)
            p.slab((-.237,.029,0),(.031,.084,.419),TEAL,"Kraft",SHADOW)
            p.slab((.035,.081,.093),(.291,.011,.081),PALE,"Stationery")
            for j in range(5):
                p.rod((.347,.006,-.175+j*.061),(.347,.03,-.175+j*.061),.017,BUCKRAM,"Card",6)
    lectern=book.part("Lectern",(1.713,CLASS,1.865))
    lectern.slab((0,.092,0),(1.153,.171,.541),SAND,"Card",SHADOW)
    lectern.cut([(-.508,.129),(-.425,.901),(.418,.901),(.498,.133)],-.222,.419,WOOD,"Kraft",SAND,CORE)
    lectern.slab((0,.894,0),(1.202,.114,.582),PALE,"Kraft",WOOD)
    lectern.slab((0,.944,-.261),(1.196,.093,.048),TEAL,"Card",CORE)
    lectern.local((.113,.959,.054),(0,165,0))
    open_book(lectern,.608,TEAL)
    lectern.local()
    mail_plane(lectern,(0,.572,-.243),.374,PALE)
    book.block((1.713,CLASS,1.845),1.192,.541,1,role="Table")
    wall_art=book.part("ReadingList",(-4.367,CLASS,2.016))
    wall(wall_art,0,1.512,-.021,1.268,1.516,.151,TEAL,"Card",SHADOW,CELADON)
    wall(wall_art,0,1.511,-.033,1.176,1.399,.041,"eaba8d","Kraft",KRAFT)
    for i in range(5):
        x=(i%2-.5)*.413
        y=1.889-i//2*.382
        wall_art.local((x,y,-.053-i*.032),(0,0,-17+9*i))
        wall(wall_art,0,0,0,.406,.449,.024,(CUT,"f7c963",CREAM,ROSE,MINT)[i],"Stationery",CORE)
        for j in range(3):
            wall(wall_art,-.028,.062-j*.084,-.004,.244-.042*(j%2),.023,.006,TEAL,"Book")
        wall_art.oval((0,.172,-.014),.036,.034,.026,RED)
    book.block((-4.367,CLASS,2.016),1.225,.159,2.128)


def blackboard(book: Book) -> None:
    p=book.part("Blackboard",(0,CLASS,2.289))
    wall(p,.196,1.551,-.03,7.802,3.142,.172,LIMESTONE,"Card",CORE,PALE)
    wall(p,.202,.444,-.056,7.795,.816,.062,CELADON,"Card",SHADOW)
    for k in range(8):
        wall(p,-3.249+k*.989,.442,-.076,.032,.804,.034,TEAL,"Card",CORE)
    wall(p,-.211,1.734,-.094,6.25,2.267,.104,WOOD,"Kraft",SILL,SHADOW)
    wall(p,-.211,1.734,-.143,6.169,2.172,.049,SHADOW,"Kraft",KRAFT)
    wall(p,-.211,1.733,-.173,6.052,2.088,.036,BOARD,"Stationery",TEAL)
    wall(p,-.215,1.734,-.179,5.892,1.979,.008,"255c53","Stationery",TEAL)
    for x in (-2.481,2.111):
        p.slab((x,2.771,-.246),(.411,.033,.237),CREAM,"Card",TEAL)
    for j in range(3):
        p.beam((-2.693,.937+j*.328,-.19),(2.311,.937+j*.328,-.19),.011,"518478","Stationery",.004)
    p.slab((-.211,.697,-.247),(6.238,.069,.319),WOOD,"Kraft",KRAFT)
    p.slab((-.211,.731,-.393),(6.26,.064,.043),CORE,"Kraft",SHADOW)
    for i in range(8):
        x=-.99+i*.242
        p.rod((x,.764,-.327),(x+.141,.764,-.318),.029,(PALE,SUN,ROSE,MINT)[i%4],"Stationery",6)
    capitals(p,"B101",(-2.759,2.504,-.212),.189,PALE)
    mail_plane(p,(2.315,2.421,-.216),.504,CREAM)
    p.stroke([(-2.409,1.598,-.195),(-1.018,1.576,-.195),(.419,1.603,-.195),(2.158,1.599,-.195)],.014,PALE,"Book")
    p.slab((3.486,1.828,-.091),(1.006,1.461,.065),KRAFT,"Kraft",CORE)
    wall(p,3.486,1.828,-.146,.97,1.41,.055,CUT,"Stationery",CORE)
    for i in range(6):
        wall(p,3.108+.151*i,1.691,-.154,.012,1.011,.008,TEAL,"Stationery")
    for i in range(7):
        wall(p,3.487,1.183+i*.169,-.154,.757,.009,.008,TEAL,"Stationery")
    for i in range(13):
        x=3.184+i%5*.151
        y=1.274+((i*7+i//5)%6)*.169
        wall(p,x,y,-.164,.126,.118,.017,(SUN,ROSE,CELADON)[i%3],"Book",CORE)
    dust=book.part("ChalkDust",parent=p)
    rng=Random(1951)
    for i in range(24):
        piece=book.part(f"Sweep{i}",(-2.496+i*.201,1.993+rng.uniform(-.116,.116),-.243-.01*(i%3)),
                        (0,0,rng.uniform(-27,27)),parent=dust)
        c=rng.choice(("c4d0ac","f3e6c0","c0d0a4","94bbad"))
        for j in range(3):
            x=(j-1)*.074
            h=rng.uniform(.144,.344)
            piece.cut([(x-.057,-h),(x+.022,-h-.016),(x+.071,h-.047),(x+.017,h+.066),(x-.048,h)],-.003*j,.009,c,"Torn",KRAFT)
    eraser=book.part("Eraser",(-2.804,.798,-.268),parent=p)
    eraser.slab((0,0,0),(.421,.133,.176),SHADOW,"Kraft",WOOD)
    eraser.slab((0,.078,0),(.374,.061,.178),CORE,"Kraft",SILL)
    for k in range(5):
        eraser.slab((-.148+.074*k,-.027,-.096),(.013,.051,.016),GOLD,"Gold")
    for k in range(12):
        x=-2.331+.416*k
        p.rod((x,3.004,-.017),(x,2.998,-.263),.026,BUCKRAM,n=6)
    p.slab((0,3.006,-.289),(5.176,.097,.089),CUT,"Lamplight",CORE)


def make() -> None:
    book=Book("TeachingB")
    entrance(book)
    daylight(book)
    cover=cassette(book)
    frieze(book,cover)
    catalogue(book)
    blackboard(book)
    book.save()



def frieze(book: Book,roof: Part) -> None:
    """A student's folded skyline, seen on the ceiling and reopened above the second-storey rail."""
    p=book.part("DayDream",(.82,-.199,-3.053),(-90,0,0),parent=roof)
    wall(p,0,.436,.015,11.339,3.752,.064,CREAM,"Book",SILL)
    wall(p,0,.431,-.013,10.982,3.396,.044,"96dbdc","Book",CORE)
    p.oval((2.543,1.153,-.041),.767,.769,.039,"ffbd54","Gold",36)
    p.oval((2.544,1.153,-.053),.579,.583,.022,SUN,"Card",36)
    for j in range(29):
        a=tau*j/29
        p.beam((2.543+.812*cos(a),1.153+.812*sin(a),-.048),(2.543+.912*cos(a),1.153+.912*sin(a),-.048),.033,PALE)
    for j in range(3):
        points=[]
        for k in range(49):
            x=-5.432+k*.2263
            h=.591-j*.268+.281*sin(x*(1.28+j*.36)+j)+.212*cos(x*3.12+j*1.32)
            points.append((x,h))
        p.cut([(-5.432,-1.21),*points,(5.43,-1.21)],-.062-j*.025,.021,("78bca9","52978c","287b7b")[j],"Torn",PALE)
    for x in (-4.654,-1.921,1.097):
        y=1.647+.139*cos(x)
        for j in range(3):
            p.oval((x-.247+j*.254,y-.104*abs(j-1),-.042-.004*j),.268,.158+(j%2)*.145,.024,CUT,"Book",14)
    # Narrow drum windows of the reading hall.
    for j in range(11):
        x=-3.574+j*.193
        s=.038*abs(j-5)
        wall(p,x,.154,-.146-s,.207,1.292,.047,NAVY,"Card",CORE)
        for k in range(4):
            wall(p,x,-.274+k*.303,-.157-s,.213,.081,.031,CUT)
        wall(p,x,.154,-.163-s,.027,1.302,.036,TEAL)
    for x in (-3.809,-1.431):
        wall(p,x,.07,-.392,.338,1.509,.083,CREAM,"Card",KRAFT)
        for k in range(3):
            wall(p,x,.063+k*.207,-.421,.146,.143,.031,SHADOW,"Stationery",CORE)
    p.cut([(-1.128,-.615),(-.079,.707),(.864,-.615)],-.197,.081,BLUE_GREY,"Card",CORE)
    for side in (-1,1):
        p.beam((-.068,.687,-.248),(side*.915,-.631,-.248),.069,PALE)
    p.beam((-.069,.656,-.248),(-.172,-.625,-.248),.061,CREAM)
    p.beam((-.648,-.163,-.231),(.474,-.163,-.231),.043,"b1e5dd")
    for s in (-1,1):
        p.cut([(2.722,-.467),(2.774,.212),(2.744+s*2.126,1.047),(2.744+s*2.06,.693),
               (2.736+s*.751,-.332),(2.727+s*.683,-.791)],-.269,.091,PALE,"Card",KRAFT)
        p.beam((2.743+s*.101,.182,-.286),(2.744+s*1.931,.927,-.286),.082,TEAL)
    wall(p,2.709,-.135,-.297,.811,.777,.104,RUSSET,"Card",CORE)
    for j in range(18):
        x=-5.131+j*.598
        r=.151+.219*abs(cos(j*2.18))
        y=-.783+.143*abs(cos(j*2.18))
        p.beam((x,-1.21,-.453),(x,y,-.453),.054,SHADOW)
        for i in range(3):
            p.oval((x+.154*(i-1),y-.124*abs(i-1),-.492-.036*i),r*.665,r*.88,.052,(CANOPY if j%3 else LEMON)[i+1],
                   "Origami",9,edge=CORE)
    p.beam((-5.434,-1.19,-.588),(5.411,-1.19,-.588),.089,TEAL)
    for x in (-5.134,5.134):
        for y in (-1.131,1.941):
            p.oval((x,y,-.097),.078,.078,.057,GOLD,"Gold",10)
    for j in range(6):
        x=-4.84+j*1.731
        p.beam((x,2.589,-.094),(x+1.216,2.589,-.094),.038,LIMESTONE)
    mail_plane(p,(.079,1.529,-.128),.758,PALE)

