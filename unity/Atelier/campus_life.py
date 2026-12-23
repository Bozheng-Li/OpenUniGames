"""Paper objects seen from inside the doorway, with frames and feet for each fixture."""
from __future__ import annotations

from math import ceil, cos, sin, tau
from typing import TYPE_CHECKING

from campus_detail import canopy_tag
from campus_seminars import BINDING, chalk
from campus_lobbies import valance
from craft import CREAM, PALE, SHADOW, CORE, RED, CUT, TEAL, GOLD, NAVY, INK, KRAFT, tint
from fixtures import open_book
from joinery import wall
if TYPE_CHECKING:
    from campus_rooms import Room


def service(room: Room) -> None:
    p=room.p
    x,z=room.x,room.z
    w=x*1.53
    room.turn(0,z-.68)
    room.solid(0,0,w+.066,1.082,2.7,"Table")
    p.slab((0,.491,0),(w,.961,.94),TEAL,"Kraft","285554")
    p.slab((0,1.019,0),(w+.073,.095,1.078),CUT,"Kraft","a15d3b")
    # The wood front is set back from a single bright worktop. The small
    # glass screens are held by the same posts as the folding menu cards.
    for k in range(ceil(w/.21)):
        xx=w*((k+.5)/ceil(w/.21)-.5)
        dye=("b86b42","b87547","d8915e","c37746")[k%4]
        wall(p,xx,.517,-.502,w/ceil(w/.21)-.017,.79,.031,dye,edge=SHADOW)
    for j in (0,1):
        wall(p,0,.116+j*.811,-.525,w,.061,.066,TEAL,edge=KRAFT)
    count=3 if w<6 else 5
    step=w/count
    for k in range(count+1):
        dx=k*step-w/2
        p.rod((dx,1.068,-.309),(dx,2.613,-.309),.037,NAVY,n=6)
        p.rod((dx,2.476,.297),(dx,3.537,.297),.023,NAVY,n=5)
        p.beam((dx,2.496,-.309),(dx,2.496,.298),.053,TEAL)
        if k==count:
            continue
        u=dx+step/2
        key="Stall"+room.site.id+str(k)
        room.turn(u,z-.68)
        canopy_tag(room.book,p,key,(u,2.261,z-1.074),step-.074,.518,
                   (RED,"327169","a65331",TEAL,"ad4431")[k])
        p.slab((0,2.557,-.082),(step-.009,.082,.949),GOLD,"Kraft",CORE)
        p.slab((0,2.475,-.083),(step*.727,.076,.33),"fff1b8","Lamplight",PALE)
        p.face([(-step/2+.045,1.41,-.309),(step/2-.045,1.41,-.309),
                (step/2-.045,1.922,-.309),(-step/2+.045,1.922,-.309)],"a6c6d5","Tracing")
        p.slab((0,1.397,-.307),(step-.069,.026,.038),TEAL)
        p.slab((0,1.098,-.048),(step*.789,.059,.661),"976636","Kraft",SHADOW)
        for j in range(3):
            xx=step*.233*(j-1)
            size=min(.138,step*.102)
            p.rod((xx,1.13,-.085),(xx,1.236,-.085),size*.64,PALE,n=9,top=size)
            p.disc((xx,1.239,-.085),size*.897,.007,(RED,GOLD,"6a9847")[j],n=9)
            for i in range(3):
                p.disc((xx+size*.43*cos(i*tau/3),1.249,-.085+size*.41*sin(i*tau/3)),
                       .031,.018,("8eab43",CREAM,"ef9742")[(i+j)%3],n=6)
        room.turn(0,z-.68)
    room.turn(0,0)
    valance(room,w)
    if room.site.id=="SouthDining":
        for v in (-z*.51,0,z*.51):
            # Folded hexagonal pendant lamps on the south dining page.
            for k in range(6):
                a,b=tau*k/6,tau*(k+1)/6
                p.beam((1.15*cos(a),3.12,v+1.15*sin(a)),(1.15*cos(b),3.12,v+1.15*sin(b)),.086,NAVY)
                p.beam((1.15*cos(a),3.069,v+1.15*sin(a)),(1.15*cos(b),3.069,v+1.15*sin(b)),
                       .049,"ffdb80","Lamplight")
                if k%2:
                    p.rod((1.15*cos(a),3.152,v+1.15*sin(a)),(1.15*cos(a),3.54,v+1.15*sin(a)),.013,NAVY,n=5)


def dial(room: Room, x: float, y: float, z: float, minute: int=23) -> None:
    p=room.p
    p.oval((x,y,z-.04),.319,.319,.084,TEAL,"Kraft",n=24,edge=CORE)
    p.oval((x,y,z-.061),.279,.279,.022,PALE,n=24)
    for i in range(12):
        a=i*tau/12
        p.oval((x+.237*cos(a),y+.237*sin(a),z-.073),.016,.016,.011,NAVY,n=5)
    for hand,length,dye in [(minute*tau/60,.183,RED),((8+minute/60)*tau/12,.127,NAVY)]:
        p.beam((x,y,z-.096),(x+length*sin(hand),y+length*cos(hand),z-.096),.024,dye)
    p.oval((x,y,z-.11),.029,.029,.041,GOLD,"Gold",n=7)


def lesson(room: Room) -> None:
    """Pin up a real exercise, bring the paper computer room to the west end."""
    x,z=room.x,room.z
    p=room.p
    court=room.site.form=="quad"
    room.turn(0,0)
    if not court:
        # A spine at the centre of the back wall carries the rotating clock.
        wall(p,0,1.611,z-.164,1.19,3.222,.133,KRAFT,edge=CORE)
        wall(p,0,1.683,z-.187,1.013,2.817,.023,"f5d4a1",edge=KRAFT)
        dial(room,0,2.337,z-.231,sum(map(ord,room.site.id))%60)
        for i in range(3):
            u=(i-1)*.246
            p.cut([(u-.107,.92),(u+.107,.92),(u+.107,1.67),(u-.051,1.67),(u-.107,1.612)],
                  z-.207,.014,("ce482c","3a8d7e","df9841")[i],"Book",CORE)
            p.oval((u,1.513,z-.22),.057,.057,.012,GOLD,n=6)
        canopy_tag(room.book,p,"Seminar"+room.site.id,(0,1.856,z-.222),1.146,.284,BINDING[room.site.id])
        room.solid(0,z-.128,1.19,.258,3.22)
    for side in (-1,1):
        u=side*(x-2.05 if court else max(1.96,x*.53))
        w=min(2.8,x*.59)
        for k in (-1,1):
            wall(p,u+k*w*.488,1.493,z-.173,.061,1.32,.079,"824a26")
            wall(p,u,1.493+.687*k,z-.182,w,.054,.088,"d68f4f")
        wall(p,u,.744,z-.266,w+.039,.069,.169,CORE,edge=KRAFT)
        room.solid(u,z-.1815,w+.039,.169,.069,y=.7095)
        room.solid(u,z-.103,w,.158,1.428,y=.779)
        p.slab((u+.231,.82,z-.193),(.216,.082,.139),SHADOW,"Kraft","487a75")
        for i in range(3):
            p.rod((u-.241+i*.099,.795,z-.216),(u-.17+i*.099,.795,z-.216),.016,CUT,n=7)
        chalk(room,u,w,side)


def score_sheet(room: Room) -> None:
    x,z=room.x,room.z
    p=room.p
    room.turn(0,0)
    size=min(z*.47,2.37)
    for side in (-1,1):
        edge=side*(x-.737)
        foul=side*(x-.737-1.75*size)
        for sign in (-1,1):
            p.slab(((edge+foul)*.5,.055,sign*size*.58),(abs(foul-edge),.009,.046),PALE)
        p.ring((foul,.054,0),size*.58,.045,.008,PALE,n=26)
        p.ring((edge,.055,0),size*1.58,.041,.008,CREAM,n=30,start=90*side,end=90*side+180)
        # Ceiling flags are fixed to the truss closest to the far window.
    w=4.23
    y=min(z-.349, z*.917)
    wall(p,0,3.077,y-.088,w,1.467,.169,NAVY,edge=SHADOW)
    wall(p,0,3.077,y-.107,w-.163,1.284,.021,"222e40")
    for sign in (-1,1):
        p.slab((sign*1.26,4.83,y),(.065,2.334,.079),TEAL)
        wall(p,sign*1.483,3.503,y-.134,.733,.176,.027,RED if sign<0 else TEAL)
        for j in (0,1):
            a=sign*(1.327+.382*j)
            for k in (-1,1):
                wall(p,a+.123*k,2.998,y-.134,.034,.572,.021,GOLD,"Lamplight")
                wall(p,a,2.998+.284*k,y-.131,.221,.037,.02,GOLD,"Lamplight")
    canopy_tag(room.book,p,"Board"+room.site.id,(0,3.096,y-.171),1.874,.48,"243549")
    for j in range(4):
        side=-1 if j<2 else 1
        u=side*(2.719+(j%2)*1.167)
        color=(TEAL,RED,"e39d42",NAVY)[j]
        p.rod((u,4.447,y),(u,5.94,y),.018,NAVY,n=5)
        p.cut([(u-.404,4.489),(u+.404,4.489),(u+.404,3.247),(u,2.915),(u-.404,3.247)],
              y-.02,.043,color,"Book",CORE)
        p.oval((u,3.932,y-.037),.21,.21,.022,CUT,n=7)
        p.oval((u,3.932,y-.049),.136,.136,.018,color,n=7)
        wall(p,u,3.48,y-.042,.487,.039,.029,GOLD)
    room.solid(0,y,w,.172,1.471,y=2.343)


def reading_room(room: Room) -> None:
    p=room.p
    x,z=room.x,room.z
    room.turn(0,0)
    if room.site.form=="portal":
        # The centre of the glass library stays clear right through to the gate.
        for side in (-1,1):
            for j in (-1,0,1):
                a=side*3.371
                b=j*6.488
                p.slab((a,2.34,b),(.369,4.67,.437),"8b694c","Kraft","ad7752")
                room.solid(a,b,.406,.481,4.7)
                p.slab((a,.293,b),(.399,.586,.481),TEAL,"Kraft",NAVY)
                p.slab((a,4.433,b),(.677,.236,.64),CORE)
                for k in (-1,1):
                    p.slab((a+.187*k,2.411,b-.221),(.024,3.631,.024),GOLD)
                if side>0:
                    p.slab((0,4.492,b),(6.073,.129,.319),KRAFT,"Kraft","975c35")
                    for k in range(8):
                        p.slab(((k-3.5)*.738,4.371,b),(.694,.09,.206),"ffefa7","Lamplight")
        canopy_tag(room.book,p,"LibraryWalk",(0,3.367,-6.49),3.552,.651,NAVY)
        for side in (-1,1):
            p.rod((side*1.31,3.648,-6.49),(side*1.31,4.399,-6.49),.021,KRAFT,n=6)
    else:
        # Closed end of the older stacks, catalogue and clock face.
        room.turn(0,z-.332)
        room.solid(0,0,3.584,.488,3.51)
        p.slab((0,1.728,0),(3.584,3.437,.467),KRAFT,"Book","8c5738")
        dial(room,0,2.781,-.274)
        for j in range(6):
            for i in range(7):
                a=(i-3)*.47
                h=.3+.259*j
                wall(p,a,h,-.269,.456,.243,.034,"d19856",edge=CORE)
                wall(p,a,h,-.276,.228,.089,.011,PALE)
                wall(p,a,h,-.292,.083,.024,.021,TEAL)
        canopy_tag(room.book,p,"OldLibrary",(0,2.074,z-.613),2.673,.43,"234449")
    room.turn(0,0)


def exhibition(room: Room) -> None:
    p=room.p
    room.turn(0,0)
    # A cut-paper storey, narrow dark slats and a halo over the two dioramas.
    for n in range(31):
        u=2*(room.x-.103)*(n/30-.5)
        p.slab((u,3.441,0),(.117,.17,room.z*2-.21),NAVY,"Kraft","352a37")
    for j in range(4):
        v=(j-1.5)*1.85
        p.slab((0,3.299,v),(room.x*1.7,.086,.087),NAVY)
        for i in range(5):
            u=(i-2)*room.x*.376
            p.rod((u,3.26,v),(u,3.075,v),.069,INK,n=6,top=.099)
            p.disc((u,3.079,v),.086,.034,"fff5b4","Lamplight",n=9)
    for side in (-1,1):
        angle=side*-13
        x=side*3.49-sin(angle*tau/360)*.667
        z=-.596-cos(angle*tau/360)*.667
        canopy_tag(room.book,p,"Trade" if side<0 else "Sail",(x,.728,z),1.426,.307,"873727",angle)
    canopy_tag(room.book,p,"MuseumYear",(0,2.463,room.z-.671),3.54,.445,NAVY)
    for sign in (-1,1):
        p.slab((sign*1.237,2.463,room.z-.588),(.046,.267,.17),KRAFT)

