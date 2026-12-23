"""Brush-cut lacquers and the small capitals on the front cut.

Each stroke has a pressure and hand drawn centre line. Coordinates are in a
twenty unit writing square, measured down the face of the card.
"""
from __future__ import annotations

from mathutils import Vector
from craft import Part, GOLD, SHADOW, CREAM, NAVY, ZERO, P, tint

# Six stages of a letter turning into a paper plane.
MARKS=(
    ((1.4,(2,4,18,4,18,16,2,16,2,4)),(1.5,(2,4,10,11,18,4))),
    ((1.5,(2,8,10,2,18,8,18,17,2,17,2,8)),(1.3,(2,8,10,13,18,8))),
    ((1.5,(2,10,10,2,18,10,10,18,2,10)),(1.3,(2,10,18,10)),(1.3,(10,2,10,18))),
    ((1.6,(2,14,10,2,18,14,2,14)),(1.5,(10,2,10,18)),(1.3,(6,8,14,8))),
    ((1.6,(1,6,19,3,12,17,9,10,1,6)),(1.4,(9,10,19,3))),
    ((1.7,(1,10,19,2,13,18,9,12,1,10)),(1.4,(9,12,19,2)),(1.4,(8,14,6,18))),
)


def letter_stamp(p: Part,index: int,height: float=.548) -> None:
    """A raised gold glyph and its offset mulberry backing."""
    unit=height/20
    for stroke,(w,coords) in enumerate(MARKS[index]):
        path=[Vector(((coords[j]-10+.078*(10-coords[j+1]))*unit*.945,(10-coords[j+1])*unit)) for j in range(0,len(coords),2)]
        points=[path[0]-(path[1]-path[0]).normalized()*.26*unit]
        for a,b in zip(path,path[1:]):
            points.extend((a+(b-a)*.19,a+(b-a)*.73,b))
        left,right=[],[]
        for i,a in enumerate(points):
            d=(points[min(i+1,len(points)-1)]-points[max(i-1,0)]).normalized()
            perp=Vector((-d.y,d.x))
            weight=.92
            if i==0:
                weight=.3
            elif i==1:
                weight=1.14
            elif i==len(points)-2:
                weight=1.09 if stroke%3==0 else .78
            elif i==len(points)-1:
                weight=.55 if stroke%3==0 else .12
            r=w*unit*.54*weight
            left.append(a+perp*r)
            right.append(a-perp*r)
        outline=left+right[::-1]
        z=-stroke*.00086
        p.cut([(v[0]+.011,v[1]-.016) for v in outline],z-.009,.009,"914622","Kraft","78351a")
        p.cut([tuple(v) for v in outline],z-.027,.019,"e69c24" if index!=1 else "e7a32a","Gold","b5621b")
        for a,b,c,d in zip(left,left[1:],right,right[1:]):
            p.face([(*v,z-.0276) for v in (a,b,b.lerp(d,.21),a.lerp(c,.21))],"fff197","Gold")


CAPS={
    "A":"068023684/2454","B":"0600406162430363654606","C":"610120004061/0105064665",
    "D":"06004062644606","E":"60000666/0353","F":"600006/0353","G":"616040000626666333",
    "H":"0006/0363/6066","I":"1050/3036/1656","J":"1050/5054461605","K":"0006/600366",
    "L":"000666","M":"0600336066","N":"06006660","O":"011050616556160501","P":"06005061625303",
    "Q":"011050616556160501/4466","R":"06005061625303/3366","S":"610110005062433605",
    "T":"0060/3036","U":"000516566560","V":"0014365460","W":"0016335660","X":"0066/6006",
    "Y":"003360/3336","Z":"00600666","1":"123036/1656","9":"065665610110001363","0":"011050616556160501",
    "2":"0110506162040666","3":"0060335364655606","4":"500464/5056","5":"6000035364655606",
    "6":"5010010516566564530311","7":"006026","8":"011050616253031201/0305165665645303",
}
CAPS.update(A="063066/1454",B="06004061624303/435364655606",C="6150100105165665",S="615010010213536465561605",
            G="61501001051656656333")


def capitals(p: Part,text: str,at: P,h: float,color: str=NAVY,stock: str="Card",spacing: float=.9) -> None:
    x,y,z=at
    x-=((len(text)-1)*spacing+.63)*h*.5
    for char in text:
        if char!=" ":
            for segment in CAPS[char].split("/"):
                path=[(x+int(segment[i])*h*.105,y+(.5-int(segment[i+1])/6)*h,z) for i in range(0,len(segment),2)]
                p.stroke(path,.104*h,color,stock,.086*h)
        x+=h*spacing


def mail_plane(p: Part,center: P,h: float,c: str=CREAM) -> None:
    x,y,z=center
    for i,(a,b,d,pigment) in enumerate([((-.88,.22),(.81,.58),(-.25,-.12),c),((-.25,-.12),(.81,.58),(.2,-.48),tint(c,.16,NAVY)),((-.25,-.12),(-.17,-.55),(.81,.58),GOLD)]):
        p.cut([(x+u*h,y+v*h) for u,v in (a,b,d)],z+i*.002,.017,c if i==0 else pigment,"Origami")

