"""The split white plinth of the east-facing research building and its stitched approach."""
from __future__ import annotations

from math import sin
from random import Random

from craft import Book, Part, Vector, X,Y,Z,CORE,CREAM,TEAL,PALE,GOLD,RED,SHADOW,INK,KRAFT,bezier
from joinery import wall,glass,column,SAND,BLUE_GREY,PUTTY
from fixtures import bench,handrail,open_book
from garden import flower_bed,tuft
from lettering import capitals


SALT="f6f5e4"
DEEP="183952"
PLANT=("91b958","749d57","b0ce4a","98bd67")
TRANSOM="79abb2"


def strip(p: Part,width: float,base: float,top: float,count: int,shift: int) -> None:
    """Continuous deep reveals with projecting white faience strips."""
    step=width/count
    middle=(base+top)*.5
    for i in range(count):
        x=-width*.5+step*(i+.5)
        glass(p,step-.019,top-base-.14,x,middle,.153,shift+i,2,True,DEEP,False)
        for height in (base+.116,top-.127):
            wall(p,x,height,.014,step,.18,.154,TRANSOM,"Card",DEEP)
    for i in range(count+1):
        x=-width*.5+i*step
        fin=.297*step if i==0 or i==count else .536*step
        wall(p,x,middle,-.118,fin,top-base,.43,SALT,"Card",PUTTY)
        wall(p,x-fin*.371,middle,-.342,.042,top-base,.043,CREAM,"Card",CORE)
        p.slab((x,top-.03,-.075),(fin+.021,.077,.571),PALE,"Card",CORE)
        p.slab((x,base-.038,-.041),(fin+.035,.092,.489),PUTTY,"Card",SHADOW)


def faculty_gallery(book: Book,ground: Part,carrier: Part,base: float,cover: Part) -> None:
    """Setbacks on the podium make two sheltered outdoor galleries between the lecture bays."""
    for side in (-1,1):
        x=side*11.158
        w=7.021
        # A continuous public arcade, open on all four sides under the upper floor.
        ground.slab((x,.064,7.795),(w+.684,.123,7.414),PUTTY,"Corrugated",CORE)
        book.block((x,.015,7.795),w+.644,7.372,.109,role="Deck")
        for i in range(8):
            for j in range(3):
                ground.slab((x+(j-1)*2.424,.137,4.614+.914*i),(2.411,.031,.892),
                            ("f1c99c","f4d1a3","f3d2b1")[(i+j)%3],"Kraft",CORE)
        for z in (4.782,10.808):
            for i in range(-1,2):
                xx=x+i*3.273
                column(ground,(xx,.132,z),2.817,.349,SALT,False)
                ground.slab((xx,.318,z),(.538,.398,.589),BLUE_GREY,"Kraft",CORE)
                for h in (.531,2.782):
                    ground.slab((xx,h,z),(.451,.129,.483),CREAM,"Card",CORE)
                book.block((xx,0,z),.454,.534,2.943)
        def print_panel(j: int,xx: float,zz: float,turn: float,ww: float) -> None:
            ground.local((xx,0,zz),(0,turn,0))
            strip(ground,ww,2.916,4.172,4,17+j)
            ground.local()
            carrier.local((xx,0,zz),(0,turn,0))
            strip(carrier,ww,4.194,base-.101,4,9+j)
            carrier.local()
        print_panel(0,x,4.608,0,w)
        print_panel(1,x,11.008,180,w)
        print_panel(2,x+side*w*.5,7.808,-side*90,6.4)
        ground.slab((x,2.86,7.802),(w+.517,.173,6.943),SALT,"Corrugated",PUTTY)
        for j in range(4):
            dx=x+(.5-j%2)*3.142
            z0=6+3.653*(j//2)
            ground.disc((dx,2.754,z0),.163,.076,GOLD,"Lamplight",9,edge=CORE)
            ground.slab((dx,2.739,z0),(.593,.015,.017),DEEP,"Card",KRAFT)
        # Reading corners have work at an architect's human scale.
        seat=book.part(f"ArcadeSeat{side}",(x,.155,9.892))
        bench(seat,frame=TEAL)
        book.block((x,.138,9.893),2.115,.724,.874,role="Bench")
        table=book.part(f"PrintTable{side}",(x,.146,8.921))
        table.slab((0,.741,0),(1.822,.082,.649),SAND,"Kraft",CORE)
        for i in (-1,1):
            table.slab((i*.69,.37,0),(.08,.734,.58),DEEP,"Card",KRAFT)
        table.local((-.29,.791,.014),(0,side*16,0))
        open_book(table,.438,TEAL if side<0 else RED)
        table.local()
        for j in range(4):
            table.slab((.497,.821+j*.043,.019),(.525,.044,.421),SALT,"Book",CORE)
        book.block((x,.126,8.921),1.854,.664,.819,role="Table")

    carrier.slab((-.074,4.148,7.813),(29.87,.112,6.593),SAND,"Corrugated",SHADOW)
    carrier.slab((-.071,base-.132,7.81),(30.057,.194,6.923),SALT,"Corrugated",CORE)
    carrier.slab((-.071,base-.021,7.81),(29.597,.039,6.752),TRANSOM,"Kraft",SAND)
    for j,(z,rad) in enumerate(((4.654,0),(11.0,180))):
        carrier.local((-.103,0,z),(0,rad,0))
        strip(carrier,14.93,4.168,base-.104,12,41+j)
        carrier.local()
    # Small cut garden on the two ends of the podium.
    for s in (-1,1):
        x=s*13.449
        for i in range(5):
            z=5.657+i*1.132
            carrier.slab((x,base+.114,z),(1.874,.235,.822),SAND,"Kraft",CORE)
            for j in range(4):
                tuft(carrier,Vector((x+(j-1.5)*.411,base+.21,z)),.48+.091*sin(i*j),PLANT,i*9+j,6)
        handrail(carrier,(s*14.69,base,4.674),(s*14.69,base,10.927),1.124,.786,TEAL)
    # The management and e-business faculty shares this address with the laboratories.
    plaque=book.part("Institute",(5.234,2.817,4.041))
    plaque.parent=cover
    plaque.matrix.translation-=cover.matrix.translation
    wall(plaque,0,0,0,4.16,.574,.143,DEEP,"Card",KRAFT)
    for v in (-.248,.248):
        wall(plaque,0,v,-.051,4.087,.024,.05,GOLD,"Gold",CORE)
    book.part("InstituteSign",(0,0,-.093),parent=plaque)
    name=book.part("EastFacade",(1.462,3.779,4.421))
    name.parent=cover
    name.matrix.translation-=cover.matrix.translation
    wall(name,0,0,0,3.168,.716,.137,TEAL,"Card",KRAFT)
    book.part("InnovationSign",(0,0,-.092),parent=name)


def lawn(book: Book) -> None:
    p=book.part("EastLawn")
    # Each path bellies out from the central ribbon as on the aerial view.
    for s in (-1,1):
        side=s*1.0
        mid=bezier((s*3.943,.045,-1.738),(s*5.384,.048,-7.852),(s*6.55,.048,-14.876),
                   (s*2.313+1.462,.047,-22.856),32)
        p.band(mid,[q+X*side*1.136 for q in mid],(0,-.061,0),SALT,"Kraft",SAND)
        for i in range(3):
            margin=.074*(i+1)
            track=[q+X*side*(1.137+margin) for q in mid]
            p.band(track,[q+X*side*.051 for q in track],(0,-.059,0),TEAL if i==2 else PALE,"Kraft",CORE)
        stripes=bezier((s*2.588,.064,-1.732),(s*2.922,.057,-4.713),(s*4.377,.063,-14.291),
                     (s*1.673+1.462,.048,-20.641),31)
        p.band(stripes,[q+X*side*.083 for q in stripes],(0,-.044,0),SAND,"Stationery",CORE)
    rng=Random(2011)
    for i in range(2):
        s=i*2-1
        # Offset the bedding from the south approach and from both exits.
        for j in range(3):
            b=book.part(f"ArchFlowers{i}_{j}")
            x=s*(7.637-.242*j)+.871
            z=-8.851-j*2.369
            flower_bed(b,(x,.038,z),.517,.993,("ffbaaf","fe9662",CREAM,"ffb13d"),i*17+j*235,23)
            book.block((x,.029,z),.926,1.967,.369,role="Planter")
        for j in range(48):
            x=s*(8.451+rng.random()*1.071)+1.04
            z=-7.394-rng.random()*8.327
            tuft(p,Vector((x,.038,z)),.214+rng.random()*.217,PLANT,j,4)
