"""Small cloth hinge straps with alternating sleeves on a shared brass axle."""
from __future__ import annotations

from craft import Part
from north_margin_stock import CORE, GOLD, HONEY, IVORY, KRAFT, MILK, pin, rect, trace


def web(p: Part, side: int, y: float, half: float, face: float, pivot: float,
        rise: float, ink: str) -> None:
    """Join a paper tab to its barrel with a folded, double-sided gusset."""
    ledge = face-rise
    x = min(side*68, side*28)
    rect(p, x, y-half, 40, 2*half, -face, ink, rise, edge=CORE)
    pin(p, 54*side, y, -ledge, 7.5)
    # The first turn reaches the near side of the web. The foil stays proud.
    joint = (pivot+ledge)*.5
    crease = ((34*side, ledge), (15*side, joint), (6*side, pivot))
    for (xa,za),(xb,zb) in zip(crease,crease[1:]):
        p.panel([(xa,y-half,za),(xa,y+half,za),(xb,y+half,zb),(xb,y-half,zb)],
                (-2.5*side,0,-2.3), IVORY, "Card", CORE, KRAFT)
        p.panel([(xa-2.6*side,y-2.2,za-2.42),(xa-2.6*side,y+2.2,za-2.42),
                 (xb-2.6*side,y+2.2,zb-2.42),(xb-2.6*side,y-2.2,zb-2.42)],
                (-.7*side,0,-.51), GOLD, "Gold", HONEY)
    for da in (-1,1):
        trace(p, [(61*side, y+da*(half-3.5)), (47*side,y+da*(half-3.5))],
              2.2, -ledge, MILK)


def bind(left: Part, right: Part, left_face: float, right_face: float,
         pivot: float, ink: str) -> None:
    """The standing leaf owns the pin. Only the central sleeve travels with the cover."""
    for y in (-418,452):
        left.rod((0,y-63,pivot),(0,y+63,pivot),3.35,KRAFT,n=10)
        for sign in (-1,1):
            centre = y+sign*41
            left.rod((0,centre-17,pivot),(0,centre+17,pivot),8.4,KRAFT,n=12)
            left.rod((0,centre-13,pivot),(0,centre+13,pivot),8.62,HONEY,"Gold",n=12)
            left.rod((0,y+sign*59,pivot),(0,y+sign*65,pivot),9.22,GOLD,"Gold",n=12)
            web(left,-1,centre,14,left_face,pivot,16,ink)
        # The cover barrel has a bored core. Even at the flats the bore clears the axle.
        right.ring((0,y+21,0),8.4,4.82,42,ink,n=14,edge=KRAFT)
        right.ring((0,y+6,0),8.62,.52,12,GOLD,"Gold",n=14,edge=HONEY)
        web(right,1,y,19,right_face,0,8,ink)
