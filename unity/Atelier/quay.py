"""An open waterside reading gallery with a continuous public roof walk."""
from __future__ import annotations

from math import sin,cos,pi
from random import Random
from craft import Part,Book,P,Vector,X,Y,Z,arc,bezier,CUT,CREAM,CORE,SHADOW,NAVY,PALE,KRAFT,RED,GOLD,TEAL,MINT,tint
from joinery import SHUTTER,SAND,PUTTY,arc_frame,wall,glass,column,stairs,arch
from fixtures import handrail,bench,open_book,bicycle
from garden import flower_bed,CANOPY,tree,CYPRESS,BLOOM
from lettering import capitals,mail_plane


def reading_gallery(book: Book) -> None:
    p=book.part("Arcade")
    p.slab((0,.017,0),(14.631,.136,4.322),PALE,"Card",CORE)
    for i in range(19):
        x=(i-9)*.761
        p.slab((x,.084,.032),(.726,.029,4.147),("ffe6c0","ffeecd","ffdeba")[i%3],"Card",SAND)
    book.block((0,0,0),14.62,4.322,.103,role="Deck")
    for k in range(9):
        x=(k-4)*1.767
        for z in (-1.391,1.637):
            column(p,(x,.101,z),2.341,.227,CUT,False)
            book.block((x,0,z),.251,.248,2.42)
    for s in (-1,1):
        for j in (1,2):
            p.local((s*1.77*j,.143,-1.428))
            capitals(p,"POST",(0,1.857,-.146),.091,NAVY)
        p.local()
    p.slab((0,2.457,.11),(14.924,.159,3.936),"ffe1a8","Corrugated",CORE,CUT)
    p.slab((0,2.337,.05),(14.727,.119,3.856),CUT,"Card",SHUTTER)
    p.slab((0,2.56,.079),(14.89,.064,3.924),PALE,"Card",CREAM)
    p.slab((0,2.462,-1.883),(14.86,.031,.045),CREAM)
    book.block((0,2.432,.1),14.245,3.941,.161,role="Deck")
    handrail(p,(-7,2.572,-1.804),(7,2.572,-1.804),1.182,.831)
    book.block((0,2.572,-1.795),14.012,.087,.83,role="Rail")
    for j in range(-3,4):
        bracket=book.part(f"Awning{j}",(j*1.822,2.33,-1.753))
        for s in (-1,1):
            bracket.panel([(0,.019,0),(s*.904,.023,0),(s*.904,-.166,-.832),(0,-.162,-.832)],
                          (0,-.043,0),TEAL if s<0 else "448f8b","Card",CUT)
            bracket.cut([(0,-.164),(s*.904,-.164),(s*.876,-.231),(s*.438,-.242),(0,-.218)],-.833,.022,PALE,"Origami",CORE)
    stairs(book,book.part("EastFlight"),(7.954,.071,-3.27),1.29,13,4.973,2.515,0)
    stairs(book,book.part("WestFlight"),(-7.954,.07,-3.315),1.302,13,4.983,2.496)
    for side in (-1,1):
        p.slab((7.71*side,2.472,1.712),(1.752,.234,1.114),PALE,"Card",SAND)
        book.block((7.71*side,2.36,1.712),1.732,1.12,.234,role="Deck")
        handrail(p,(7.144*side,2.6,2.181),(8.541*side,2.6,2.181),.62,.758)
    for i in range(5):
        x=(i-2)*1.93
        p.slab((x,.093,1.89),(1.72,.023,.241),SAND)
    for s in (-1,1):
        for k in range(2):
            x=s*(1.364+2.25*k)
            bench(book.part(f"Seat{s}_{k}",(x,.104,.917)))
            book.block((x,.1,.917),2.113,.56,1.116,role="Bench")
        flower_bed(book.part(f"Terrace{s}"),(s*3.92,.063,-2.627),1.187,.59,(RED,"ff7a79",PALE),s*77,19)
        book.block((s*3.92,0,-2.627),2.1,.836,.316,role="Planter")
    open_book(book.part("AbandonedNote",(-1.61,.716,.824),(0,-8,0)),.614)
    bicycle(book.part("Bike",(2.114,.102,-1.419),(0,14,0)),TEAL)
    book.block((2.114,0,-1.419),1.69,.372,1.12,14,"Rail")


def stacks(book: Book) -> None:
    rear=book.part("BackRange")
    for j in range(10):
        x=(j-4.5)*1.418
        if j!=4 and j!=5:
            wall(rear,x,1.228,1.829,1.422,2.319,.291,SAND,"Card",CORE)
            glass(rear,1.112,1.183,x,1.401,1.738,j,3,True)
            book.block((x,0,1.964),1.426,.28,2.41)
        wall(rear,x,3.023,2.361,1.43,.76,.3,CUT,"Card",SAND)
        for i in range(3):
            y=3.386+1.047*i
            for side in (-1,1):
                rear.local((x,y,2.369 if side==-1 else 4.572),(0,0 if side==-1 else 180,0))
                glass(rear,1.289,.76,0,.36,0,13*j+i,4,True)
                wall(rear,0,.886,-.161,1.424,.306,.244,CREAM,"Card",SAND)
                wall(rear,-.689,.377,-.15,.129,.767,.33,"e4b890","Card",PUTTY)
            rear.local()
            rear.slab((x,y-.128,3.42),(1.429,.29,2.678),SAND,"Card",CUT)
        book.block((x,2.604,2.427),1.443,.243,4.22)
    rear.slab((0,6.681,3.441),(14.727,.254,2.846),CUT,"Card","e2b17d")
    rear.slab((0,6.811,3.441),(14.747,.085,2.81),TEAL,"Card",NAVY)
    for sign in (-1,1):
        rear.local((7.16*sign,0,3.436),(0,-90*sign,0))
        wall(rear,0,4.56,-.08,2.412,4.353,.22,PALE,"Card",CORE)
        for j in range(4):
            glass(rear,1.916,.621,0,3.014+j*.914,-.156,j,4,True)
        rear.local()
        book.block((7.16*sign,0,3.436),.3,2.41,6.612)
    rear.slab((0,2.551,3.413),(14.629,.214,2.543),CREAM,"Card",CORE)
    for n in range(6):
        x=(n-2.5)*2.371
        column(rear,(x,0,4.437),2.441)
        book.block((x,0,4.437),.262,.262,2.437)
    handrail(rear,(-7.1,6.867,2.258),(7.1,6.867,2.258),1.516,.392)
    for i in range(10):
        x=(i-4.5)*1.286
        rear.panel([(x-.52,6.856,3.006),(x+.52,6.856,3.006),(x+.52,7.246,4.117),(x-.52,7.246,4.117)],(0,-.058,0),TEAL,"Card",CUT)
    # Terracotta drum, open at the ground level and glazed at the four reading levels.
    p=book.part("EndDrum",(-5.313,0,1.386))
    for j in range(16):
        a,b=arc((0,2.471,0),.936,1,j*22.5,(j+1)*22.5)
        w,yaw=arc_frame(p,a,b)
        for k in range(4):
            wall(p,0,.594+1.161*k,-.056,w-.014,1.151,.094,("6d9e9c","538888","57889c")[j%3],"Window" if j%2 else "Card",TEAL)
            wall(p,w*.5,.594+k*1.161,-.068,.036,1.16,.122,CUT,"Card",SAND)
            wall(p,0,1.129+k*1.161,-.092,w+.019,.078,.173,CUT,"Card",KRAFT)
        p.local()
    p.disc((0,7.184,0),1.137,.136,CUT,n=32,edge=SAND)
    p.disc((0,7.261,0),1.017,.073,TEAL,n=32,edge=SHUTTER)
    p.disc((0,2.613,0),1.108,.169,CUT,n=32,edge=TEAL)
    p.ring((0,7.334,0),.717,.078,.088,CUT,n=24,edge=CORE)
    book.block((-5.313,2.413,1.386),1.801,1.911,4.9)
    wall(rear,.604,6.557,1.842,3.341,.762,.227,CREAM,"Card",CORE)
    capitals(rear,"READING ROOM",(.607,6.551,1.821),.253,SHUTTER)
    mail_plane(rear,(2.078,6.57,1.813),.286,RED)


def make() -> None:
    book=Book("Quay")
    reading_gallery(book)
    stacks(book)
    book.save()

