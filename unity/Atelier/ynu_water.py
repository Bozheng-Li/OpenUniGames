"""Black swans on Zehu and a three-part paper fountain at the library."""
from __future__ import annotations

from math import cos, pi, sin, tau
from random import Random

import shapely as sh
from campus_plan import Plan
from campus_river import pleats
from craft import CORE, CREAM, CUT, RED, Book, Vector, Y, Z, tint
from garden import blossom, tuft
from ynu_arch import LIME, STONE

FEATHER = "263045"
WING = "374461"


def black_swan(book: Book, index: int, x: float, z: float, radius: float, scale: float) -> None:
    """The existing waterbird rig turns the head and neck around independent pivots."""
    pivot=book.part(f"PoolOrbit{index}",(x,-.043,z))
    p=book.part(f"Goose{index}",(0,0,radius),parent=pivot,scale=(scale,)*3)
    pleats(p,[(-.702,.279,.018,.053),(-.471,.157,.121,.197),(-.206,.131,.209,.291),
              (.12,.131,.195,.268),(.343,.179,.128,.166),(.416,.177,.025,.063)],
           FEATHER,WING,12)
    for sign in (-1,1):
        # A narrow white flight feather shows below the folded dark primaries.
        start=Vector((.146,.157,.21*sign))
        p.blade(start,(-.658,.312,.166*sign),Y*.14,Z*(.165*sign),CREAM,"Origami")
        for i in range(5):
            a=(.173-.03*i,.127+.042*i,(.212-.011*i)*sign)
            end=(-.567+.063*i,.309+.044*i,(.191-.023*i)*sign)
            p.blade(a,end,Y*.111,Z*(.177*sign),tint(FEATHER,.032*i),"Origami",fold=WING)
    neck=book.part(f"GooseNeck{index}",(.278,.214,0),parent=p)
    # Bent paper sleeve. The upper fold sweeps back before curving towards the bill.
    line=[(0,-.047,.118),(.095,.082,.114),(.144,.209,.082),(.119,.331,.074),
          (.045,.436,.065),(-.016,.558,.059),(-.007,.663,.068),(.055,.717,.084)]
    last=None
    for x0,y0,r in line:
        ring=[(x0+r*cos(i*tau/10),y0,r*sin(i*tau/10)) for i in range(10)]
        if last is None:
            neck.face(ring,FEATHER,"Origami")
        else:
            for i in range(10):
                neck.face([last[i-1],ring[i-1],ring[i],last[i]],tint(FEATHER,.03*(i%3)),"Origami")
        last=ring
    neck.face(reversed(last),FEATHER,"Origami")
    head=book.part(f"GooseHead{index}",(.056,.697,0),parent=neck)
    pleats(head,[(-.085,.002,.036,.052),(-.044,.028,.091,.073),(.049,.025,.116,.105),
                 (.138,.012,.086,.081),(.164,-.008,.046,.062)],FEATHER,WING)
    pleats(head,[(.122,.01,.055,.079),(.19,-.012,.044,.067),(.277,-.05,.026,.055)],
           "bd2a2e","fa4d38",8)
    pleats(head,[(.269,-.046,.028,.056),(.293,-.053,.025,.052)],CREAM,CUT,8)
    pleats(head,[(.29,-.054,.027,.051),(.338,-.073,.014,.034)],RED,"f45239",8)
    for sign in (-1,1):
        head.oval((.088,.059,.091*sign),.025,.026,.018*sign,"cd472c",n=10)
        head.oval((.088,.059,.107*sign),.018,.019,.008*sign,"172132",n=10)
        head.oval((.096,.067,.116*sign),.008,.008,.003*sign,CREAM,n=6)
    wake=book.part(f"GooseWake{index}",(0,.019,0),parent=p)
    for j in range(2):
        for a in (34,207):
            wake.ring((-.161-j*.346,.007*j,0),.633+.326*j,.026,.008,
                      "d7fced" if j==0 else "a4f0eb","Washi",20,a,a+117,.689)


def zehu(book: Book, plan: Plan) -> None:
    lake=plan.pools["Zehu"]
    circles=((-94,73,6.55,1.025),(-57,83,3.716,.952))
    for i,(x,z,r,s) in enumerate(circles):
        if not lake.contains(sh.Point(x,z).buffer(r+1.726,quad_segs=64)):
            raise ValueError("Leave a clear arc for each swan and its wake")
        black_swan(book,i,x,z,r,s)
    # Layers of lotuses are restricted to the shallow margin. Keep the launch clear.
    rng=Random(1923)
    p=book.part("Reeds")
    for name in ("Zehu","UpperPond"):
        bank=plan.pools[name].buffer(-.434,quad_segs=6).exterior
        for i in range(int(bank.length/.78)):
            q=bank.interpolate(.78*i)
            if q.distance(sh.Point(-55,75))<6.66 or abs(q.x+60)<2.91 and q.y>92:
                continue
            if i%13>7 or rng.random()<.269:
                continue
            x,z=q.x,q.y
            if i%11<=5:
                p.disc((x,-.012,z),.328,.019,"6bae6a","Leaf",9,depth=.261,edge="548e60")
                if i%3:
                    h=rng.uniform(.158,.367)
                    p.rod((x,-.073,z),(x,h,z),.017,"468d67","Leaf",5)
                    blossom(p,(x,h,z),.238,rng.choice(("ffc4ca","ea7298",CREAM)),7,2,seed=i)
            else:
                tuft(p,(x,-.063,z),rng.uniform(.411,.736),("4a815b","88b14a","c2ca51"),i,10)


def fountain(book: Book, plan: Plan) -> None:
    s=plan.sites["Fountain"]
    p=book.part("Stone_Fountain",(s.x,0,s.z+.512))
    for i in (-2,-1,0,1,2):
        x=i*5.165
        k=1 if i==0 else .642 if abs(i)==1 else .514
        for level in range(3 if i==0 else 1):
            y=k*(.69+.731*level)
            r=k*(1.241-.339*level)
            p.rod((x,-.105,0),(x,y,0),r*.57,STONE,"Kraft",12,r*.28)
            p.rod((x,y-.347*k,0),(x,y,0),r*.46,LIME,"Kraft",16,r)
            p.disc((x,y+.062,0),r+.067,.086,LIME,"Kraft",20,edge=CORE)
            p.disc((x,y+.069,0),r-.04,.02,"54c7d2","Ripple",20)
            for j in range(10):
                a=j*tau/10+.28*level
                t=Vector((cos(a),0,sin(a)))
                start=Vector((x,y+.071,0))
                arc=[start+t*(r+.558*k*v/9)+Y*(.633*sin(v*pi/9)-v/9*(.717*k+.04)) for v in range(10)]
                p.stroke(arc,.042*k,"b8f1f5","Frost")
        p.rod((x,y+.064,0),(x,y+1.328*k,0),.142*k,"83e0e2","Frost",8,.028)
        for j in range(9):
            a=(j+.5)*tau/9
            t=Vector((cos(a),0,sin(a)))
            base=Vector((x,-.09,0))
            curve=[base+t*k*(1.06+1.029*v/13)+Y*(k*1.737*sin(pi*v/13)) for v in range(14)]
            p.stroke(curve,.043,"d8faf7","Frost")
            p.disc(curve[6]+Y*.116,.056,.105,"cff4fe","Frost",6)
        p.ring((x,-.014,0),k*2.156,.063,.013,"c1feee","Washi",28)
