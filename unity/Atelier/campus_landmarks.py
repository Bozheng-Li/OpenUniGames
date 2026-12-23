"""The Hangzhou Business College library and the incubator courtyard have open axes."""
from __future__ import annotations

from campus_facades import BASE, LOBBY, WALL, Stock, sides, frame, jambs, windows, plaque
from campus_plan import Plot
from craft import Book, Part, PALE, CORE, TEAL, CREAM, NAVY, CUT, GOLD, RED, KRAFT, tint
from joinery import wall


def through(book: Book, s: Plot, root: Part, upper: Part, ink: Stock) -> None:
    x,z=s.w/2,s.d/2
    glass=s.form=="portal"
    door=5.83 if glass else 3.49
    rise=4.73 if glass else LOBBY
    root.slab((0,.035,0),(s.w,.146,s.d),ink.reveal,"Kraft",ink.shade)
    book.block((0,0,0),s.w,s.d,BASE,role="Deck",parent=root)
    for j,(u,v,angle,width) in enumerate(sides(s)):
        root.local((u,0,v),(0,angle,0))
        if u:
            windows(root,-width/2,width/2,BASE,rise,ink,4,tall=glass,clear=True)
            book.block((u*(1-WALL/s.w),BASE,0),width,WALL,rise,angle,parent=root)
            continue
        for sign in (-1,1):
            start,stop=sorted((sign*door/2,sign*width/2))
            windows(root,start,stop,BASE,rise,ink,11+sign,tall=glass,clear=True)
            book.block(((start+stop)/2,BASE,v*(1-WALL/s.d)),stop-start,WALL,rise,parent=root)
        frame(root,ink,door,rise)
        jambs(book,root,door,v)
        book.block((0,BASE+2.36,v*(1-WALL/s.d)),door,WALL,rise-2.36,parent=root)
        book.block((0,BASE+2.39,v*1.0+(-.524 if j==0 else .524)),door+.86,1.048,.18,parent=root)
        root.slab((0,BASE+2.48,-.524),(door+.86,.18,1.048),ink.sash,"Kraft",CORE)
        if j==0:
            width=5.42 if glass else 4.66
            plaque(book,s,root,(0,BASE+2.916,-z-1.074),width,NAVY if glass else RED,.622)
            book.block((0,BASE+2.605,-z-1.074),width,.071,.622,parent=root)
            for sign in (-1,1):
                root.slab((sign*width*.32,BASE+2.699,-.982),(.078,.293,.145),ink.sash)
    root.local()
    if glass:
        portal(book,s,root,upper,ink,rise+BASE)
    else:
        arcade(book,s,root,upper,ink,rise+BASE)


def portal(book: Book, s: Plot, ground: Part, p: Part, ink: Stock, level: float) -> None:
    x,z=s.w/2,s.d/2
    cap=14.77
    # A deep portico. From the lake, read the stone rectangle and the
    # cantilevered blue study volume as two distinct sheets.
    for sign in (-1,1):
        k=sign*(x-.389)
        ground.slab((k,level/2,-z-.522),(.775,level,1.038),ink.paper,"Card",ink.shade)
        book.block((k,0,-z-.522),.775,1.038,cap,parent=ground)
        p.slab((k,(cap+level)/2,-z-.522),(.775,cap-level,1.038),ink.paper,"Card",ink.shade)
    p.slab((0,cap-.53,-z-.522),(s.w-1.556,1.06,1.038),ink.paper,"Kraft",CORE)
    p.slab((0,level+.088,0),(s.w,.176,s.d),"e6c39a","Kraft",CORE)
    p.slab((0,cap+.083,0),(s.w+.122,.166,s.d+.19),ink.paper,"Card",ink.reveal)
    for side in (-1,1):
        p.local((side*x,0,0),(0,-90*side,0))
        for j in range(3):
            windows(p,-z,z-.24,level+.18+j*3.24,3.24,ink,j,tall=True,clear=False)
        p.local()
        for k in range(10):
            zz=-z+.56+2.12*k
            p.slab((side*(x+.158),(cap+level)/2,zz),(.312,cap-level,.246),
                   ink.paper,"Kraft",ink.reveal)
    # Suspended front room, behind a strip of vertical fins on the west.
    p.local((0,0,-z+.54))
    for j in range(3):
        windows(p,-x+WALL,x-WALL,level+.19+j*3.22,3.22,ink,23+j,tall=True,clear=False)
        p.local((0,0,-z+.54))
    p.local()
    lo,hi=level+.74,cap-2.28
    left,right=-3.21,x-1.46
    p.slab(((left+right)/2,(lo+hi)/2,-z-.4),(right-left,hi-lo,1.766),
           "3391a3","Card",NAVY)
    for j in range(18):
        width=(right-left)/18
        centre=left+(j+.5)*width
        for i in range(4):
            high=(hi-lo)/4
            y=lo+(i+.5)*high
            color=("368195","418396","64a9bb","7abdc5")[i]
            wall(p,centre,y,-z-1.316,width-.052,high-.061,.025,
                 tint(color,.086*((j*19)%3)),"Window",NAVY)
            if j%3!=2:
                p.face([(centre-width*.45,y+high*.46,-z-1.324),(centre+width*.23,y+high*.46,-z-1.324),
                        (centre-width*.41,y+high*.18,-z-1.324)],tint(color,.24))
        p.slab((centre-width/2,(lo+hi)/2,-z-1.357),(.041,hi-lo,.055),NAVY)
    for j in range(5):
        p.slab(((left+right)/2,lo+(hi-lo)*j/4,-z-1.388),(right-left+.06,.056,.051),NAVY)
    for j in range(11):
        dx=-x+1.07+.899*j
        p.slab((dx,(level+cap-1.06)*.5,-z-.34),(.214,cap-level-1.06,1.328),
               ink.paper,"Card",CORE)
    # The street side has an open comb over the entry and a quiet, recessed face.
    p.local((0,0,z-.246),(0,180,0))
    for j in range(3):
        windows(p,-x+.23,x-.23,level+.18+j*3.24,3.24,ink,37+j,tall=True,clear=False)
    p.local()
    for j in range(20):
        xx=(s.w-1.25)*(j/19-.5)
        p.slab((xx,cap-.517,z+.832),(.211,.938,2.033),ink.paper,"Kraft",ink.reveal)
        if xx<-2.4:
            p.slab((xx,(level+cap-1.06)*.5,z+.179),(.22,cap-level-1.06,.851),ink.paper,"Card",CORE)
    for j in (-1,1):
        p.slab((j*(x-.31),level+(cap-level)/2,z+.941),(.661,cap-level,1.8),ink.paper,"Kraft",ink.shade)
    p.slab((0,cap-.394,z+2.04),(s.w,.967,.33),ink.paper,"Card",CORE)
    p.slab((0,cap+.184,0),(s.w-.48,.041,s.d-.61),"677f81","Kraft",CORE)
    for x0,z0,w,d in [(-7,-2,8,4.5),(6,0,5.8,9.46),(-5,5,5.8,2)]:
        p.slab((x0,cap+.416,z0),(w,.41,d),"438697","Window",CUT)
        for j in range(7):
            p.slab((x0+w*(j/6-.5),cap+.659,z0),(.058,.068,d),ink.reveal)


def arcade(book: Book, s: Plot, root: Part, p: Part, ink: Stock, level: float) -> None:
    x,z=s.w/2,s.d/2
    span=4.25
    # A genuine open court ring. The two side rooms and the cross passage
    # are accessible under the first floor.
    for j,(dx,dz,angle,length) in enumerate(sides(s)):
        p.local((dx,0,dz),(0,angle,0))
        half=length/2-(span-WALL if dx else 0)
        for i in range(2):
            y=level+i*2.63
            windows(p,-half,half,y,2.63,ink,i+j,tall=False,clear=False)
        p.slab((0,level+.061,span/2),(half*2,.122,span),ink.reveal,"Kraft",KRAFT)
        p.slab((0,level+5.41,span/2),(half*2,.298,span+.28),ink.roof,"Kraft",CORE)
        p.slab((0,level+5.58,span/2),(half*2,.042,span-.18),tint(ink.roof,.27))
        inset=half if dx else half-span
        for k in range(2):
            wall(p,0,level+1.316+k*2.63,span-.17,2*inset,2.63,.169,PALE,edge=KRAFT)
            wall(p,0,level+1.32+k*2.63,span,2*inset-.58,1.41,.027,TEAL,"Window",ink.sash)
            for i in range(-4,5):
                wall(p,i*(inset-.31)/4,level+1.32+k*2.63,span+.047,.066,1.41,.063,ink.reveal)
    for sign in (-1,1):
        xx=sign*(x-span)
        for zz in (-z+span,0,z-span):
            root.slab((xx,level*.5,zz),(.33,level,.33),ink.reveal,"Kraft",CORE)
            book.block((xx,0,zz),.33,.33,level,parent=root)
    root.disc((0,.143,0),3.91,.034,"dea06b","Kraft",n=16)
    root.ring((0,.154,0),3.34,.098,.01,PALE,n=16)
    p.local()
