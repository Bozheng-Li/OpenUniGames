"""Stitched athletics ovals, courts, goals, seats and ribbed grandstand roof."""
from __future__ import annotations

from math import sin,cos,pi,ceil,tau

from craft import Book, Part, NAVY, SHADOW, CORE, RED, CREAM, GOLD, KRAFT, TEAL, CUT, Vector
from campus_plan import Plan, Plot, GROUND


def track(p: Part, width: float, depth: float, lane: float, dye: str, height: float) -> None:
    """Cut a stadium outline with parallel straights and round bends."""
    radius = min(depth,width)/2-lane
    offset = abs(width-depth)/2
    outline = []
    for sign in (-1,1):
        for k in range(33):
            angle = k*pi/32-pi/2
            point = (sign*(offset+radius*cos(angle)), sign*radius*sin(angle))
            outline.append(point if width>=depth else point[::-1])
    p.flat(outline, height, .004, dye, edge=SHADOW)


def goal(p: Part, w: float, h: float) -> None:
    for sign in (-1,1):
        x=sign*w/2
        p.rod((x,0,0),(x,h,0),.041,CUT,n=6)
        p.beam((x,0,.54),(x,h,.11),.037,CREAM)
        p.beam((x,h,.11),(x,h,0),.04,CREAM)
    p.beam((-w/2,h,0),(w/2,h,0),.079,CREAM)
    for j in range(1,13):
        x=w*(j/13-.5)
        p.beam((x,0,.54),(x,h,.11),.011,"fff7de")
    for j in range(8):
        y=h*j/8
        z=.533-.43*j/8
        p.beam((-w/2,y,z),(w/2,y,z),.011,"fff7de")


def field(book: Book, p: Part, s: Plot, *, blue: bool = False) -> None:
    vertical=s.w<s.d
    along,cross = max(s.w,s.d), min(s.w,s.d)
    count = 6 if s.id=="Track" else 4
    strip = min(.49,cross*.118/count)
    lanes = ("2866b5","4087c6") if blue else ("c95840","d96549")
    for j in range(count):
        track(p,s.w,s.d,j*strip,CREAM if blue else "fdd7a3",.039+j*.011)
        track(p,s.w,s.d,j*strip+.025,lanes[j%2],.044+j*.011)
    y=.039+count*.011
    track(p,s.w,s.d,strip*count,"fce2ad",y)
    track(p,s.w,s.d,strip*count+.038,"6ea86e",y+.004)
    if not vertical:
        p.local(rot=(0,90,0))
    a,b=cross*.277,along*.316
    for j in range(10):
        p.slab((0,y+.011,b*((j+.5)*.2-1)),(2*a,.004,b*.2-.005),
               ("79b664","91c36e")[j%2],"Origami")
    y+=.02
    p.ring((0,y+.003,0),a*.32,.045,.004,CREAM,n=28)
    p.disc((0,y+.006,0),.066,.004,CREAM,n=10)
    p.beam((-a,y,0),(a,y,0),.052,CREAM,depth=.01)
    for sign in (-1,1):
        p.beam((a*sign,y,-b),(a*sign,y,b),.055,CREAM,depth=.011)
        p.beam((-a,y,sign*b),(a,y,sign*b),.055,CREAM,depth=.011)
        p.stroke([(-a*.48,y,b*sign),(-a*.48,y,b*.75*sign),(a*.48,y,b*.75*sign),
                  (a*.48,y,b*sign)],.057,CREAM,depth=.012)
    p.local()
    book.block((0,0,0),s.w,s.d,y-.008,role="Deck",parent=p)
    for sign in (-1,1):
        at=(0,y,b*sign) if vertical else (b*sign,y,0)
        yaw=(0 if vertical else 90)+(180 if sign<0 else 0)
        width = min(3.51,a*.62)
        height = min(1.91,width*.61)
        p.local(at,(0,yaw,0))
        goal(p,width,height)
        mid=(at[0],y,at[2]+.27*sign) if vertical else (at[0]+.27*sign,y,at[2])
        book.block(mid,width+.083,.575,height+.03,yaw,"Wall",p)
    p.local()


def basket(p: Part, height: float) -> None:
    p.slab((0,.12,.34),(.46,.24,.51),NAVY,edge="386c77")
    p.rod((0,0,.34),(0,height+.19,.34),.068,NAVY,n=7)
    p.beam((0,height-.45,.34),(0,height+.11,0),.09,NAVY)
    p.slab((0,height+.21,.036),(1.12,.682,.065),"f1f4dc","Card",TEAL)
    p.stroke([(-.21,height,.002),(-.21,height+.25,.002),(.21,height+.25,.002),(.21,height,.002)],
             .034,RED,depth=.023)
    p.ring((0,height,-.233),.236,.032,.025,RED,n=18)
    p.ring((0,height-.252,-.233),.121,.015,.021,CREAM,n=16)
    for j in range(9):
        a=tau*j/9
        p.beam((.22*cos(a),height,-.233+.22*sin(a)),(.115*cos(a+.47),height-.25,-.233+.115*sin(a+.47)),.014,CREAM)


def courts(book: Book, p: Part, s: Plot, *, blue: bool = False) -> None:
    n=2 if s.id=="Ball" else 1
    tennis=s.id in ("Racquets","TeachingCourt")
    w=s.w/n
    a,b=w*.43,s.d*.397
    p.slab((0,.037,0),(s.w,.015,s.d),"285ebb" if blue else "ce704f","Kraft",CUT)
    for j in range(n):
        x=(j-(n-1)*.5)*w
        p.local((x,0,0))
        p.slab((0,.052,0),(a*2,.013,b*2),"7ad7cf" if blue else "68a7ae" if tennis else "508884","Card",CUT)
        y=.064
        for sign in (-1,1):
            p.beam((-a,y,sign*b),(a,y,sign*b),.058,CREAM,depth=.018)
            p.beam((a*sign,y,-b),(a*sign,y,b),.061,CREAM,depth=.016)
            if tennis:
                p.beam((a*.79*sign,y,-b),(a*.79*sign,y,b),.044,CREAM,depth=.017)
                p.beam((-a*.79,y,sign*b*.61),(a*.79,y,sign*b*.61),.044,CREAM,depth=.017)
            else:
                p.slab((0,.062,b*sign*.847),(.72*a,.006,.293*b),"dda756")
                p.ring((0,.074,b*sign*.69),.36*a,.041,.012,CREAM,n=26)
        if tennis:
            p.beam((0,y,-b*.61),(0,y,b*.61),.046,CREAM,depth=.015)
            for i in range(6):
                p.beam((-a,.23+i*.128,0),(a,.23+i*.128,0),.018 if i<5 else .047,CREAM)
            for sign in (-1,1):
                p.rod((a*sign,.05,0),(a*sign,.95,0),.054,NAVY)
            book.block((x,0,0),2*a+.12,.11,.94,role="Rail",parent=p)
        else:
            p.ring((0,.071,0),a*.286,.042,.008,CREAM,n=22)
            p.beam((-a,y,0),(a,y,0),.048,CREAM,depth=.014)
            for sign in (-1,1):
                p.local((x,.045,b*sign),(0,0 if sign==1 else 180,0))
                basket(p,2.38)
                book.block((x,.045,(b+.34)*sign),.46,.52,2.6,role="Wall",parent=p)
    p.local()
    book.block((0,0,0),s.w,s.d,.06,role="Deck",parent=p)


def stands(book: Book, p: Part, s: Plot, *, blue: bool = False) -> None:
    # The risers remain low enough for a full-size walker to climb.
    seats = ("3262ae","4c97d3") if blue else ("ebad74","dd9568")
    for n in range(6):
        rise = (n+1)*.196
        z=(n-2.5)*s.d/6
        p.slab((0,GROUND+rise/2,z),(s.w,rise,s.d/6),seats[n%2],"Kraft",CORE)
        book.block((0,GROUND,z),s.w,s.d/6,rise,role="Deck",parent=p)
    # Only the front edge forms a first step. On the two exposed returns
    # the paper balustrade follows every tread up to the rear canopy post.
    for sign in (-1,1):
        x=sign*(s.w*.5-.082)
        for n in range(6):
            z=(n-2.5)*s.d/6
            tread=GROUND+(n+1)*.196
            post=z-.103
            p.slab((x,tread+.411,post),(.089,.822,.091),TEAL,"Kraft",CORE)
            p.slab((x,tread+.061,z),(.132,.122,s.d/6),"994639","Kraft",CREAM)
            book.block((x,GROUND,z),.132,s.d/6,tread-GROUND+.86,role="Rail",parent=p)
        for h,w,c in ((.468,.045,TEAL),(.887,.092,NAVY),(.946,.026,GOLD)):
            p.beam((x,GROUND+h,-s.d/2),(x,GROUND+h+.196*6,1.499),w,c)
    p.slab((0,1.1,s.d/2+.04),(s.w,2.2,.073),TEAL,"Card",CREAM)
    book.block((0,0,s.d/2+.04),s.w,.073,2.2,role="Rail",parent=p)
    spans = ceil(s.w/3.3)
    for n in range(spans+1):
        x = (n/spans-.5)*s.w
        p.rod((x,.46,1.53),(x,4.53,1.53),.096,NAVY,n=6)
        p.beam((x,4.51,1.53),(x,5.29,-1.88),.13,NAVY)
        p.beam((x,3.32,1.53),(x,5.02,-.82),.084,NAVY)
        book.block((x,1,1.53),.19,.19,3.5,role="Wall",parent=p)
        if n==spans:
            break
        w=s.w/spans
        for sign in (-1,1):
            start,end=x+w*.5,x+w*.5*(1+sign)
            p.panel([(start,5.76,-2.1),(end,5.46,-2.1),(end,4.6,1.8),(start,4.9,1.8)],
                    (0,-.089,0),CREAM if sign==1 else "efd7b4","Origami",KRAFT)


def make_sports(book: Book, plan: Plan, *, blue: bool = False) -> None:
    for s in plan.sites.values():
        if s.form not in ("field","court","stands"):
            continue
        p=book.part(s.id,(s.x,0,s.z),(0,s.angle,0))
        if s.form=="field":
            field(book,p,s,blue=blue)
        elif s.form=="court":
            courts(book,p,s,blue=blue)
        else:
            stands(book,p,s,blue=blue)
