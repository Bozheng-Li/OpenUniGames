"""Stone piers, open ironwork, painted brackets and the two examination arches."""
from __future__ import annotations

from itertools import pairwise
from math import cos, pi

from campus_detail import canopy_tag
from campus_facades import plaque
from campus_plan import GROUND, Plot
from craft import CORE, GOLD, NAVY, Book, Part, tint
from ynu_arch import IVY, LIME, SLATE, STONE

CINNABAR = "a22d21"
LACQUER = "792e28"
JADE = "167875"
BLUE = "285472"
TILE = "394c5c"
QUARTZ = "efe4ca"


def tiled(p: Part, x: float, y: float, z: float, width: float, depth: float, rise: float,
          colour: str = TILE, sweep: float = .48) -> None:
    """A concave folded roof. Score the tile rows from ridge to upturned eaves."""
    a, b = width/2, depth/2
    # Three strips per face. The last bays kick up at both ends.
    n = max(6, round(width/.58))
    for side in (-1, 1):
        def rib(i: int, side=side):
            u = 2*i/n-1
            curl = sweep*abs(u)**7
            return [(x+u*(a-b*.48), y+rise+curl*.3, z),
                    (x+u*(a-b*.30), y+rise*.44+curl*.4, z+side*b*.42),
                    (x+u*(a-b*.12), y+rise*.12+curl*.69, z+side*b*.78),
                    (x+u*a, y+curl, z+side*b)]

        for i in range(n):
            left, right = rib(i), rib(i+1)
            p.band(left, right, (0,-.106,0), tint(colour, .033*(i%3)), "Origami", CORE, LACQUER)
            p.beam(left[-1], right[-1], .137, CINNABAR, "Book")
            p.stroke(left, .084, tint(colour,.26), "Kraft")
            p.rod(left[-1], (left[-1][0],left[-1][1],left[-1][2]+.109*side), .074, STONE, n=8)
        p.stroke(rib(n), .106, tint(colour,.28), "Kraft")
        for j in (0,n):
            line = rib(j)
            # Close each triangular gable, including the changes of pitch.
            for u,v in pairwise(line):
                p.panel([u,v,(v[0],y-.098,v[2]),(u[0],y-.098,u[2])],
                        ((.092 if j==0 else -.092),0,0), CINNABAR, "Book", STONE)
    w = a-b*.48
    p.slab((x,y+rise+.06,z),(2*w+.23,.146,.24),tint(colour,.2),"Kraft",CORE)
    for side in (-1,1):
        p.stroke([(x+side*(w-.68),y+rise+.124,z),(x+side*w,y+rise+.215,z),
                  (x+side*(w+.38),y+rise+.54,z)],.195,colour,"Kraft")
        p.disc((x+side*(w+.36),y+rise+.626,z),.115,.147,GOLD,"Gold",8)


def bracket(p: Part, x: float, y: float, z: float, k: float = 1) -> None:
    for j,(w,c) in enumerate(((.58,JADE),(1.01,CINNABAR),(1.34,BLUE))):
        p.slab((x,y+k*.165*j,z), (w*k,.182*k,k*(.48+j*.24)), c,"Kraft",CORE)
    for s in (-1,1):
        p.beam((x,y-.283*k,z),(x+s*.714*k,y+.352*k,z),.116*k,IVY,"Book")
        p.slab((x+s*.413*k,y+.119*k,z-.371*k),(.112*k,.146*k,.114*k),GOLD,"Gold")


def paifang(book: Book, s: Plot, p: Part) -> None:
    """Four posts, three through passages, and separately inscribed reverse faces."""
    for side in (-1,1):
        for offset, high in ((2.03,6.23),(4.48,4.68)):
            x = side*offset
            for w,lo,h,c in ((.94,0,.22,STONE),(.772,.22,.994,QUARTZ),(.86,1.214,.145,STONE),
                             (.45,1.359,high-1.359,QUARTZ)):
                p.slab((x,lo+h/2,0),(w,h,w),c,"Kraft",CORE)
            for front in (-1,1):
                p.slab((x,2.41,front*.23),(.284,1.776,.025),"d8bc8a")
                p.cut([(x-.29,.22),(x-.29,1.12),(x+.29,1.12),(x+.29,.22)],
                      .379 if front>0 else -.446,.067,"dbc39a","Kraft")
            book.block((x,0,0),.85,.85,high,parent=p)
    for bay in (-1,0,1):
        x = bay*3.27
        w, y = (2.418,3.11) if bay else (4.13,4.137)
        for u,h,c in ((0,.215,LACQUER),(.49,.79,JADE),(.954,.18,CINNABAR),(1.146,.199,BLUE)):
            p.slab((x,y+u,0),(w+.223,h,.497),c,"Kraft",GOLD)
        for j in range(-2,3):
            bracket(p,x+j*w*.228,y+1.307,0,.71 if bay else .9)
        for side in (-1,1):
            p.beam((x+side*(w*.5-.199),y-.64,0),(x+side*(w*.5-.912),y-.063,0),
                   .143,CINNABAR,"Kraft")
            for i in range(1 if not bay else 3):
                u=x+side*(w*.41-i*.352)
                for front in (-1,1):
                    v=front*.271
                    p.cut([(u-.162,y+.49),(u,y+.731),(u+.162,y+.49),(u,y+.25)],v-.022,.047,
                          GOLD,"Gold",LACQUER)
        tiled(p,x,y+1.68,0,w+1.17,2.59,.803 if bay else 1.13,SLATE,.316)
        book.block((x,y-.21,0),w,.587,2.08,parent=p)
    plaque(book,s,p,(0,4.622,-.301),2.65,NAVY,.939)
    canopy_tag(book,p,"Dl"+s.id,(0,4.622,.301),3.16,.916,NAVY,180)


def gateway(book: Book, s: Plot) -> None:
    p=book.part(s.id,(s.x,GROUND,s.z),(0,s.angle,0))
    if s.id in ("Tengjiao","Qifeng"):
        paifang(book,s,p)
        return
    main=s.id=="DongluGate"
    gap=5.72 if main else 3.88
    for side in (-1,1):
        for j in range(3 if main else 2):
            x=side*(gap+j*(4.19 if main else 2.77))
            w=(1.82,1.31,1.16)[j] if main else 1.082
            h=(6.574,4.44,3.91)[j] if main else 3.75-.57*j
            for at,t,width,c in ((h/2,h,w,QUARTZ),(.173,.346,w+.441,STONE),(.639,.566,w+.239,LIME),
                                 (1.023,.178,w+.343,STONE),(h-.528,.174,w+.197,LIME),
                                 (h-.246,.314,w+.422,STONE),(h,.195,w+.53,LIME)):
                p.slab((x,at,0),(width,t,width),c,"Kraft",CORE)
            for u in (-1,1):
                p.slab((x+u*w*.39,h*.517,-w/2-.045),(.116,h-1.824,.106),STONE,"Kraft",CORE)
            p.rod((x,h+.076,0),(x,h+.393,0),w*.561,QUARTZ,"Kraft",4,w*.229)
            p.disc((x,h+.513,0),w*.212,.17,STONE,"Kraft",12)
            book.block((x,0,0),w+.29,w+.29,h+.54,parent=p)
        # The red leaves of the main gate stand open along the sides of the path.
        if main:
            u=side*4.96
            for j in range(17):
                z=.424+j*.25
                top=2.777+.673*(1-j/16)**2
                p.rod((u,.157,z),(u,top,z),.042,LACQUER,"Kraft",6)
                p.rod((u,top,z),(u,top+.228,z),.086,GOLD,"Gold",4,.003)
            for h in (.247,.67,2.371,2.674):
                p.slab((u,h,2.445),(.111,.095,4.35),CINNABAR,"Book",GOLD)
            for j in range(8):
                z=.666+j*.5
                p.stroke([(u,1.02,z),(u,1.51,z-.244),(u,2.005,z),(u,1.51,z+.244),
                          (u,1.02,z)],.064,CINNABAR,"Kraft")
            book.block((u,0,2.45),.155,4.256,3.35,parent=p)
            for j in range(2):
                x=side*(gap+2.095+j*4.19)
                p.slab((x,.446,0),(3.009,.886,.625),STONE,"Kraft",CORE)
                for i in range(-6,7):
                    h=3.162-.183*j+.258*cos(i*pi/13)
                    p.rod((x+.244*i,.873,0),(x+.244*i,h,0),.045,LACQUER,n=6)
                    p.rod((x+.244*i,h,0),(x+.244*i,h+.186,0),.086,GOLD,"Gold",5,.01)
                for h in (1.033,2.537,2.809):
                    p.slab((x,h,0),(3.077,.094,.142),CINNABAR,"Book",CORE)
                book.block((x,0,0),3.009,.625,3.044,parent=p)
    if main:
        plaque(book,s,p,(gap,3.405,-.968),1.163,LIME,4.125)
        canopy_tag(book,p,"DlGate",(-gap,3.405,-.968),1.163,4.125,LIME)
    else:
        p.slab((0,3.356,0),(7.45,.738,.601),IVY,"Book",STONE)
        p.slab((0,3.79,0),(7.79,.157,.91),LIME,"Kraft",CORE)
        plaque(book,s,p,(0,3.353,-.343),3.47,NAVY,.767)
        book.block((0,2.971,0),7.45,.673,.93,parent=p)
