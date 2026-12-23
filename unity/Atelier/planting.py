"""Tree-lined streets, clipped flowering verges and enamel street blades, laid out against the walking atlas."""
from __future__ import annotations

import json
from pathlib import Path
from collections import defaultdict
from math import ceil, cos, floor, hypot, sin, atan2, degrees, tau
from random import Random

from craft import Book,Part,Vector,Y,ATLAS,point,CREAM,NAVY,PALE,TEAL,LEAF,CUT,ROSE,KRAFT,CORE,GOLD,RED
from garden import tree,tuft,wildflowers,flower_bed,CANOPY,BLOOM,CYPRESS,EMBER,LEMON,FROST
from lamps import lantern
from fixtures import bench,bicycle
from xiasha import ORIGINS,BORDER,MEASURE

PROTECTED = {
    "FlightGate":(10.8,5.3,0),"Assembly":(14.5,9,4),"InkLake":(9.18,5.69,0),
    "TeachingB":(8.1,6.45,-.3),"FlowerClock":(5.2,5.3,0),"PigeonCourt":(7.2,6.3,0),
    "FieldHouse":(13.72,18.93,0),"Library":(9.13,5.22,.2),"Innovation":(6.52,8.17,0),
    "SunField":(9.38,7.16,0),"GinkgoWalk":(7,5.58,0),"Quay":(8.07,3.38,0),
    "Swimming":(12.61,7.39,0),"SouthSports":(11.76,8.89,0),"FieldTwo":(11.71,18.88,0),
    "NorthSports":(12.34,5.25,0),"Economy":(7.35,4.92,0),"Business":(7.44,4.92,0),
    "MoonBay":(8.28,4.97,0),"YouthSquare":(8.87,7.27,0),"Chulan":(10.42,7.75,0),"EastGate":(4.24,7.78,0),
}
PALETTES=(BLOOM,CANOPY,CYPRESS,LEMON,EMBER,FROST)


def area(x: float,z: float) -> int:
    if x< -58 or -4<x<13 and z<48:
        return 0
    if x>90 or x>6 and z>78:
        return 5
    if 35<z<57 and 18<x<82:
        return 4
    if 57<z<86 and x<0:
        return 2
    if -60<x< -22 and z<43 or x>38 and z<81:
        return 3
    return 1


class Buffer:
    """Keep trunk, bench, bike and street post feet outside walking and gallery doorways."""
    def __init__(self):
        self.free=[]
        self.around=defaultdict(list)
        self.segments=defaultdict(list)
        garden = json.loads(Path(__file__).with_name("court_gardens.json").read_text())
        for grove in garden["trees"].values():
            self.free.extend((x,z,1.12,1.12) for x,z in grove)
        for yards in garden["squares"].values():
            self.free.extend((x,z,r+.21,r+.21) for x,z,r in yards)
        for reach in ATLAS.get("waters", []):
            if reach["id"] not in {"TwinBridges","WillowReach"}:
                continue
            bank = reach["bank"]
            count = len(bank)//2
            for i in range(count-1):
                a,b = bank[i],bank[i+1]
                x1,x2 = a["x"],b["x"]
                z1,z2 = min(a["z"],b["z"]),max(bank[-1-i]["z"],bank[-2-i]["z"])
                self.free.append(((x1+x2)*.5,(z1+z2)*.5,(x2-x1)*.5+.73,(z2-z1)*.5+.64))
        protected=dict(PROTECTED)
        for s in ATLAS["places"]:
            protected.setdefault(s["id"],(s["width"]/2+.72,s["depth"]/2+1.22,0))
            # The player's default viewing cone projects out from the approach. Keep leaves and lamps off the door.
            q=s["approach"]
            self.free.append((s["origin"]["x"]+q["x"]-1.0,s["origin"]["z"]+q["z"]-5.4,2.96,5.35))
        for k,(u,v,dz) in protected.items():
            x,z=ORIGINS[k]
            self.free.append((x,z+dz,u,v))
        # Keep every rooted prop on dry, unoccupied paper. Include the transient
        # construction envelopes before additional sheets are exported.
        self.free.extend([(-78.5,37.5,10.58,7.6),(-94.15,37.5,2.41,6.73),
                          (-94.15,60.7,2.42,7.43),(-66.3,99.3,4,1.29),
                          (-24.73,88.5,2.25,3.02),(-85.1,96.82,4.14,1.61),
                          (46.2,52.36,20.02,1.27),(7.15,70.65,3.6,3.45),
                          (84.2,.2,6.8,1.62),(0,1.47,12.68,1.6),
                          (-15.64,98.4,6.68,2.16),(-132.96,49,.54,53)])
        for stop in ATLAS.get("details",[]):
            q=stop["centre"]
            self.free.append((q["x"],q["z"],stop["width"]*.5+.28,stop["depth"]*.5+.28))
        # Reserve all of the north fence and the two projecting planters
        # beside the folding tower, including the benches beyond its portico.
        self.free.extend([(-68.43,101.57,55.4,.72),(15.34,102.89,25,.64),
                          (94.56,103.31,52.43,.83),(126.63,40.04,8.24,4.54),
                          (126.63,57.68,8.24,2.59)])
        self.free.append((-111.6,80.7,15.71,9.43))
        self.free.extend([(135.23,49.63,9.24,3.421),(123.53,49.26,8.89,6.45),
                          (109.02,48.418,8.37,15.63),(119.53,48.418,2.84,8.36)])
        for way in ATLAS["road"]+ATLAS["side"]:
            if "centre" in way:
                p=way["centre"]
                self.free.append((p["x"],p["z"],4.67,4.67))
            w=way["width"]*.5
            for a,b in zip(way["points"],way["points"][1:]):
                x,y=a["x"],a["z"]
                u,v=b["x"],b["z"]
                for i in range(floor((min(x,u)-5)/8),floor((max(x,u)+5)/8)+1):
                    for j in range(floor((min(y,v)-5)/8),floor((max(y,v)+5)/8)+1):
                        self.segments[i,j].append((x,y,u-x,v-y,w))

    def can_place(self,x: float,z: float,margin: float,own: float) -> bool:
        if z<2.3 or z>174 or x< -245 or x>147:
            return False
        if z>115 and (not ATLAS.get("details") or z>117 and x< -134 and z<125):
            return False
        if x>min(134.6+z*.18,143.8)-margin or (z>100 and z<105 and x>136):
            return False
        if z>104 and x>98 or x< -134 and z<102 or -134<x< -34 and z>119:
            return False
        if any(abs(x-a)<u+margin and abs(z-b)<v+margin for a,b,u,v in self.free):
            return False
        sector=(floor(x/8),floor(z/8))
        for a,b,u,v,w in self.segments[sector]:
            t=max(0,min(1,((x-a)*u+(z-b)*v)/max(.001,u*u+v*v)))
            if (x-a-t*u)**2+(z-b-t*v)**2<(margin+w)**2:
                return False
        for i in range(sector[0]-1,sector[0]+2):
            for j in range(sector[1]-1,sector[1]+2):
                if any(hypot(x-a,z-b)<r+own for a,b,r in self.around[i,j]):
                    return False
        self.around[sector].append((x,z,own))
        return True


def street_blade(p: Part,long: bool=False) -> None:
    p.rod((0,-.1,0),(0,2.5,0),.083,NAVY,"Card",8,.053)
    for y in (.17,1.43,1.72,2.304):
        p.disc((0,y,0),.094,.057,GOLD,"Gold",8)
    p.rod((0,.01,0),(0,.223,0),.193,TEAL,"Kraft",8,.132)
    r=1.39 if long else 1.048
    for z,color,w in [(-.116,CREAM,r+.048),(-.155,TEAL,r)]:
        margin=.034 if color==TEAL else 0
        p.cut([(-w,1.87),(-w+.096,1.774+margin),(w-.096,1.774+margin),(w,1.87),(w,2.244),
               (w-.096,2.34-margin),(-w+.096,2.34-margin),(-w,2.244)],z,.079,color,"Card",CORE)
    for sign in (-1,1):
        p.oval((sign*(r-.093),2.055,-.168),.029,.029,.029,GOLD,"Gold",8)
    p.rod((0,2.443,0),(0,2.571,0),.111,RED,"Origami",7,.012)


import json as _json
from pathlib import Path as _LabelPath

_labels = _json.loads(_LabelPath(__file__).with_suffix(".zh.json").read_text(encoding="utf-8"))

def engrave(book: Book) -> None:
    rng=Random(1911)
    clearance=Buffer()
    stamps={}
    counts=defaultdict(int)

    def copy(tag: str,kind: int,at: tuple,yaw: float,size: tuple,draw) -> None:
        key=(tag,kind)
        name=tag+str(counts[tag])
        counts[tag]+=1
        if key in stamps:
            book.link(stamps[key],name,at,(0,yaw,0),scale=size)
        else:
            p=book.part(name,at,(0,yaw,0),scale=size)
            draw(p)
            stamps[key]=p

    from orchard import Orchard, crosswalk
    plants=Orchard(book,clearance)
    grow=plants.plant
    plants.furniture()

    def light(x: float,z: float) -> None:
        if not clearance.can_place(x,z,.32,.66):
            return
        h=MEASURE["lamp"]/3.19
        copy("Lamp",0,(x,0,z),0,(1,h,1),lantern)
        book.block((x,0,z),.262,.261,MEASURE["lamp"],role="Trunk")

    def ledge(x: float,z: float,angle: float) -> None:
        if not clearance.can_place(x,z,.913,1.6):
            return
        color=rng.randrange(3)
        copy("Settle",color,(x,.026,z),angle,(1,1,1),lambda p:bench(p,("c04b34","a65b31",TEAL)[color]))
        book.block((x,0,z),2.051,.668,1.033,angle,"Bench")

    def bush(x: float,z: float,angle: float,t: int) -> None:
        if not clearance.can_place(x,z,1.04,1.536):
            return
        def grow_row(p: Part) -> None:
            flower_bed(p,(0,-.035,0),1.465,.67,(CREAM,PALETTES[t][2],GOLD,ROSE,PALETTES[t][0]),t*61+73,17)
        copy("Verge",t,(x,0,z),angle,(1,1,1),grow_row)
        book.block((x,0,z),2.275,.901,.242,angle,"Planter")

    for t,x,z,s in [
        (0,-10.273,-.972,.96),(1,-10.36,3.64,1.06),(0,10.273,-.972,.94),(2,10.44,3.62,.96),
        (3,7.99,4.12,.953),(0,-7.96,4.11,.914),(0,-4.821,8.074,.864),
        (0,-3.285,9.844,1.23),(1,5.227,8.324,.934),(0,4.437,9.474,1.23),
        (0,-5.076,14.126,1.21),(0,3.077,14.221,1.194),(1,-8.94,11.821,1.12),
    ]:
        grow(x,z,t,s,True)
    for i,way in enumerate(ATLAS["road"]+ATLAS["side"]):
        if not way.get("name"):
            continue
        fraction=.795 if way.get("name")==_labels["label_1"] else .34
        points=[Vector((q["x"],0,q["z"])) for q in way["points"]]
        for a,b in zip(points,points[1:]):
            if (b-a).length<4:
                continue
            direction=(b-a).normalized()
            q=a.lerp(b,fraction)
            lateral=Y.cross(direction)
            sign=-1 if i%2 else 1
            q+=sign*(way["width"]*.5+.64)*lateral
            if not clearance.can_place(q.x,q.z,.38,1.08):
                continue
            p=book.part(f"Street{i}",q,(0,degrees(atan2(direction.x,direction.z)),0))
            street_blade(p,len(way["name"])>4)
            book.block(q,.238,.219,2.39,role="Trunk")
            break

    for i,way in enumerate(ATLAS["road"]+ATLAS["side"]):
        r=way["width"]*.5
        if way.get("grade")=="Cycle":
            continue
        pts=[Vector((q["x"],0,q["z"])) for q in way["points"]]
        main=bool(way.get("name")) or i<11
        for a,b in zip(pts,pts[1:]):
            if crosswalk(a.x, a.z, b.x, b.z):
                continue
            distance=(a-b).length
            if distance<2.6:
                continue
            axis=(b-a).normalized()
            across=Y.cross(axis)
            n=max(1,round(distance/(4.75 if main else 6.4)))
            for k in range(n):
                for sign in (-1,1):
                    q=a.lerp(b,(k+rng.uniform(.26,.74))/n)+across*sign*(r+1.454)
                    x,z=q.x,q.z
                    kind=area(x,z)
                    yaw=degrees(atan2(across.x*sign,across.z*sign))
                    if (k+i)%4==0 and sign==1:
                        light(x-across.x*.958,z-across.z*.958)
                    elif not main and rng.random()<.22:
                        ledge(x,z,yaw)
                    elif rng.random()<.173:
                        bush(x,z,yaw+8,kind)
                    elif main or rng.random()<.75:
                        if rng.random()<.23:
                            kind=rng.choice((1,2))
                        grow(x+rng.uniform(-.27,.27),z+rng.uniform(-.27,.27),kind,rng.uniform(.97,1.39))

    # Draw small woods between the academic masses. Keep courts and room sight lines clear.
    for x,z,w,h,n in [
        (-48,12,11,5,13),(-48,41,7,5,9),(-90,30,7,4,9),(-17,41,5,8,8),
        (21,33,4,8,11),(35,13,6,9,13),(69,29,8,7,14),(100,10,11,4,13),
        (48,66,3,6,5),(15,60,8,4,8),(4,83,5,9,11),(-2,90,4,6,9),
        (77,86,6,9,14),(133,77,10,7,13),(133,34,4,7,9),(98,32,7,4,8),
        (-8,106,14,3,8),(-55,102,18,3,17),(-114,100,14,5,10),(17,126,14,6,16),
        (6,140,12,6,14),(34,142,9,7,10),(43,125,4,5,9),(-176,124,4,6,6),
    ]:
        for _ in range(n*2):
            u,v=x+rng.uniform(-w,w),z+rng.uniform(-h,h)
            grow(u,v,rng.choice((1,2,area(u,v))),rng.uniform(.86,1.53))

    for x,z in [(-21.74,14.61),(7.76,20.07),(25.83,41.61),(-64.54,82.54),(17.1,75.53),
                (-10.55,81.87),(63.44,67.06),(44.26,31.82),(-48.37,18.873),(68.66,65)]:
        light(x,z)
    plants.borders()
    print("PRINTED",dict(counts))

