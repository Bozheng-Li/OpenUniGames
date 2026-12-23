"""A folded study lantern with a slim navy foot and translucent paper panes."""
from __future__ import annotations

from math import cos, pi, sin, tau
from craft import Book, Part, GOLD, CUT, CREAM, MINT, NAVY, RED, TEAL, KRAFT, INK, SHADOW, Vector, X, Y, Z, tint


def lantern(p: Part, base: float=0) -> None:
    def along(y: float) -> Vector:
        return Vector((0,y+base,0))
    for y,r,rr,h,c in [(0,.192,.188,.067,KRAFT),(.067,.185,.135,.082,NAVY),(.149,.128,.088,.48,NAVY),
                       (.629,.121,.121,.035,GOLD),(.664,.076,.052,1.56,NAVY),(2.224,.129,.19,.114,TEAL),
                       (2.328,.239,.20,.077,NAVY),(2.405,.214,.22,.024,CUT)]:
        p.rod(along(y),along(y+h),r,c,n=8,top=rr)
    for i in range(4):
        a=tau*(i+.5)/4
        start=along(.681)+Vector((cos(a),0,sin(a)))*.067
        end=along(2.21)+Vector((cos(a),0,sin(a)))*.051
        p.beam(start,end,.015,"7299a5")
    p.rod(along(2.41),along(2.86),.132,"ffce68","Lamplight",8,.204)
    def at(i: float,r: float,h: float) -> Vector:
        angle=tau*(i+.5)/6
        return along(h)+Vector((r*cos(angle),0,r*sin(angle)))
    for i in range(6):
        low,high=at(i,.214,2.423),at(i,.296,2.914)
        p.panel([low,high,at(i+1,.296,2.914),at(i+1,.214,2.423)],(0,0.002,0),"ffe098","Frost",CUT)
        p.beam(low,high,.031,NAVY)
        p.beam(at(i,.247,2.581),at(i+1,.247,2.581),.018,TEAL)
        p.beam(at(i,.3,2.895),at(i+1,.3,2.895),.036,NAVY)
        p.beam(at(i,.22,2.423),at(i+1,.22,2.423),.038,NAVY)
        p.panel([at(i,.40,2.91),at(i+1,.40,2.91),at(i+1,.117,3.094),at(i,.117,3.094)],(0,-.037,0),NAVY if i%2 else "31526a","Card",CUT)
        p.beam(at(i,.407,2.913),at(i,.115,3.10),.019,TEAL)
    p.rod(along(3.085),along(3.137),.128,NAVY,n=6,top=.093)
    p.rod(along(3.137),along(3.207),.038,RED,n=8,top=.074)
    p.rod(along(3.207),along(3.303),.074,RED,n=8,top=0)
    p.beam((-.25,2.04,-.067),(.25,2.04,-.067),.032,GOLD)
    p.cut([(-.186,2.022),(.184,2.022),(.184,1.536),(0,1.635),(-.186,1.536)],-.084,.026,RED,"Origami",CUT)
    p.cut([(-.141,1.854),(.143,1.943),(-.041,1.744),(-.044,1.825)],-.092,.008,CREAM,"Origami")
    p.cut([(-.041,1.744),(.143,1.943),(.021,1.837)],-.101,.009,GOLD,"Gold")


def make() -> None:
    model=Book("Lantern")
    lantern(model.part("SouthPost"))
    model.block((0,0,0),.27,.27,3.12,role="Trunk")
    model.save()

