"""Laminated perimeter walls and the public street west of the courts."""
from math import atan2, degrees, ceil
from craft import ATLAS, Book, Vector, CORE, CREAM, NAVY, TEAL, KRAFT, Y, CUT


def rail(book: Book, name: str, points: list[tuple[float,float]]) -> None:
    """Terminals meet existing gate piers. Sweep the same centreline for walls and blockers."""
    for index, ((ax,az),(bx,bz)) in enumerate(zip(points,points[1:])):
        line = Vector((bx-ax,0,bz-az))
        length = line.length
        yaw = -degrees(atan2(line.z,line.x))
        n = max(1,ceil(length/3.58))
        pitch = length/n
        mid = ((ax+bx)*.5,0,(az+bz)*.5)
        p = book.part(f"{name}Coping{index}",mid,(0,yaw,0))
        # A dark lower arris, warm cut core and perforated upper fence.
        p.slab((0,.13,0),(length,.345,.296),"9b6553","Kraft",CORE)
        p.slab((0,.348,0),(length,.091,.347),CREAM,"Card",KRAFT)
        p.slab((0,.927,0),(length,.058,.091),NAVY,"Card",CORE)
        p.slab((0,.432,0),(length,.043,.08),TEAL)
        for j in range(n):
            x = (j-n*.5)*pitch
            if j or not index:
                p.slab((x,.539,0),(.262,1.16,.361),"d39672","Corrugated",CREAM)
                p.slab((x,1.144,0),(.351,.084,.406),CREAM,"Card",KRAFT)
                p.slab((x,1.205,0),(.266,.043,.316),"bd5743")
                for side in (-1,1):
                    p.slab((x,.716,side*.184),(.134,.628,.023),CUT)
            for i in range(1,10):
                u = x+pitch*i/10
                p.rod((u,.438,0),(u,.966,0),.025,NAVY,n=4)
                p.rod((u,.969,0),(u,1.044,0),.044,TEAL,n=4,top=.007)
        book.block(mid,length+.012,.306,1.17,yaw)


def perimeter(book: Book) -> None:
    rail(book,"WestWalk",[(-10.799,1.484),(-11.78,1.484),(-13.21,0),(-132.88,0)])
    rail(book,"EastWalk",[(10.799,1.484),(11.78,1.484),(13.21,0),(77.699,0)])
    rail(book,"ChulanSouth",[(90.701,0),(134.9,0),(139.25,18.12),(142.84,40.98)])
    rail(book,"LawWaterfront",[(142.84,58.96),(146.78,70.11),(148.42,92.4),(146.57,99.74)])
    rail(book,"StadiumWest",[(-132.88,0),(-132.88,99.87),(-122.9,101.7)])
    rail(book,"ArchiveRow",[(-115.8,101.7),(-70.197,101.7),(-70.197,99.57)])
    rail(book,"NorthField",[(-62.384,99.57),(-62.384,101.7),(-23.1,101.7),(-22.336,98.55)])
    rail(book,"LibraryNorth",[(-8.929,98.586),(-7.35,102.93),(34.46,102.93)])
    rail(book,"EastClassrooms",[(44.98,103.32),(126,103.52),(141.64,102.94),(146.57,99.74)])
    riverside(book)
    p = book.part("TwentyFifthAvenue")
    p.slab((-135.94,-.086,91.4),(4.17,.116,199.8),"978887","Kraft",CORE)
    p.slab((-138.74,-.075,145.82),(1.42,.106,91.16),"e9b087","Kraft",CORE)
    for k in range(135):
        z = -6.4+1.46*k
        if abs(z-110.7)>3.7:
            p.slab((-135.94,-.019,z),(.064,.009,.811),CREAM)
    for x in (-133.94,-137.93):
        p.slab((x,-.021,91.4),(.037,.009,199.6),"ffdc79")
    for n in range(9):
        p.slab((-137.6+n*.41,-.004,113.9),(.219,.011,1.98),CUT)


def riverside(book: Book) -> None:
    """Carry the east threshold to a real pavement. The atlas ends at the curb."""
    side = book.part("RiverWalk")
    points = [p for p in ATLAS["boundary"] if p["x"] > 140 and 21 <= p["z"] < 90]
    curb = [(p["x"], p["z"]) for p in points]
    street = [(138.35,-8.57), (140.97,1.4), (143.44,16.2), *curb, (150.83,96.6), (151.16,106.45)]

    def band(spine, left, right, top, depth, dye, stock="Card"):
        a = [(x+left,top,z) for x,z in spine]
        b = [(x+right,top,z) for x,z in spine]
        side.band(a,b,(0,-depth,0),dye,stock,CORE)

    # The road, cardstock kerb, inset lines and zebra stripes occupy distinct planes.
    band(street, .215, 4.74, -.0311, .108, "928889", "Kraft")
    band(street, .08, .215, .0095, .111, CREAM)
    band(street, 4.74, 4.914, .0046, .112, "d4a775")
    band(street, .43, .507, -.0222, .012, "ffce62")
    band(street, 4.46, 4.53, -.0222, .012, "ffce62")
    # A scored pedestrian path flares at the brick portal. It meets the actual
    # east apron at x=145.05, and tapers before the west edge reaches the wall.
    widths = [.81,1.75,2.8,2.86,1.12,.51]
    assert len(widths) == len(curb)
    side.band([(x-d,-.0049,z) for (x,z),d in zip(curb,widths)],
              [(x+.08,-.0049,z) for x,z in curb], (0,-.109,0),"eed6ad","Card",CORE)
    band(curb,-.185,-.126,.0022,.011,"b57457")
    for (x,z),(u,v) in zip(street,street[1:]):
        n = max(1,round((v-z)/1.83))
        for i in range(n):
            f = (i+.5)/n
            cx,cz = x+2.463+(u-x)*f,z+(v-z)*f
            if abs(cz-49.88) > 1.981:
                side.slab((cx,-.0234,cz),(.075,.018,.856),CUT)
    for k in range(11):
        side.slab((148.136+k*.386,-.0125,49.88),(.218,.022,2.471),CREAM)
    for k in range(33):
        z = 45.95+k*.36
        if abs(z-49.88) > 1.52:
            x = 147.48+(z-45.7)*.24/12.56
            side.slab((x-1.395,.0012,z),(2.268,.014,.014),"c69674")

