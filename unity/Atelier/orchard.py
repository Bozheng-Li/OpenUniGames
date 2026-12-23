"""Placement of the botanical and student-life masters on the walkable sheet.

The Blender masters stay separate. Named insertion axes, walking surfaces, pivots,
seats and clearance boxes are saved on Grounds. Press resolves the axes to shared
native meshes with an editable two-level LODGroup during explicit imports.
"""
from __future__ import annotations

from collections import Counter
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path
import json
from random import Random

from craft import ATLAS, Book, ZERO
from xiasha import ORIGINS

STOCK=json.loads((Path(__file__).parent/"garden_sheet.json").read_text())

# Approximate positions on the correct side of a path. Nearest clear shoulders
# are computed along that path rather than by moving a shed through a building.
AWNINGS={
    "CycleShelter":[(-13,4),(-24,29),(19,14),(42,9),(65,5),(71,33),
                    (60,51),(79,75),(109,77),(126,94),(-60,65),(-90,16),
                    (-26,123),(-157,124),(76,115),(53,113)],
    "Newsstand":[(-6,12),(-10,51),(38,71),(-59,54),(98,53),
                 (-21,106),(-149,116),(60,112)],
    "Noticeboard":[(-34,11),(-11,25),(18,35),(40,27),(69,22),(91,53),
                   (72,83),(34,62),(26,95),(-49,72),(-61,41),(-19,113),
                   (-138,115),(79,122),(21,111)],
    "Parasol":[(-11,21),(-31,52),(-13,64),(9,61),(44,95),(82,53),
               (52,28),(126,62),(94,27),(-95,25),(-126,88),(-96,63),
               (-24,119),(-136,123),(49,121),(79,114)],
    "VineBench":[(-10,34),(-32,19),(15,28),(-30,66),(-17,82),(3,87),
                 (27,63),(36,95),(73,48),(66,84),(-48,56),(-55,87),
                 (-96,34),(-64,24),(-44,32),(100,74),(102,27),
                 (-120,116),(-172,135),(12,120),(48,137),(69,138)]
}

# A path has a consistent foliage rhythm, with an accent at each junction.
SPECIES=(("WeepingCherry","Crabapple","Magnolia"),
         ("Camphor","CamphorB","Plane","Osmanthus"),
         ("Metasequoia","Camphor","Osmanthus"),
         ("CamphorB","Plane","Camphor","Osmanthus"),
         ("MetasequoiaAutumn","Plane","Osmanthus"),
         ("Magnolia","Metasequoia","CamphorB"))

def crosswalk(ax: float, az: float, bx: float, bz: float) -> bool:
    """The path beyond the east portal is reserved for pedestrians."""
    x, z = ORIGINS["EastGate"]
    return min(ax, bx) >= x - .01 and max(abs(az - z), abs(bz - z)) < .01


class Orchard:
    def __init__(self,book: Book,buffer) -> None:
        self.book=book
        self.buffer=buffer
        self.counts=Counter()
        self.seed=Random(191101)
        self.walks=[]
        for road in ATLAS["side"]+ATLAS["road"]:
            for a,b in zip(road["points"],road["points"][1:]):
                if crosswalk(a["x"], a["z"], b["x"], b["z"]):
                    continue
                dx,dz=b["x"]-a["x"],b["z"]-a["z"]
                length=hypot(dx,dz)
                if length>=2.36:
                    self.walks.append((a["x"],a["z"],dx/length,dz/length,length,road["width"]*.5))

    def hinge(self,code: str,name: str,x: float,z: float,yaw: float,size: float=1):
        tag=f"{code}_{name}_{self.counts[name]:03}"
        self.counts[name]+=1
        return self.book.part(tag,(x,.02 if code=="Porch" else 0,z),(0,yaw,0),scale=(size,)*3)

    def plant(self,x: float,z: float,kind: int,s: float,force: bool=False) -> None:
        options=SPECIES[kind]
        tree=self.seed.choice(options)
        size=.999+min(.125,max(-.13,s-1.13))
        # Most adult trees come to four cats. The sheltering gate blossom
        # stays low enough to let the folding wingtips clear its branches.
        if z<10 and abs(x)<11:
            tree="WeepingCherry" if kind==0 else "Crabapple" if kind==3 else "Osmanthus"
            size=.758 if kind!=1 else .862
        dims=STOCK[tree]
        margin=.83 if tree=="Metasequoia" else 1.08
        if not force and not self.buffer.can_place(x,z,margin,size*dims["canopy"]*.718):
            return
        if force:
            self.buffer.around[int(x//8),int(z//8)].append((x,z,size*dims["canopy"]*.87))
        yaw=self.seed.uniform(-179,179)
        self.hinge("Tree",tree,x,z,yaw,size)
        if -132<x<149 and -.5<z<164:
            width=dims["radius"]*size*1.76
            self.book.block((x,0,z),width,width,dims["height"]*.626*size,yaw,role="Trunk")

    def margins(self,x,z,depth,seed):
        options=[]
        for ax,az,u,v,length,width in self.walks:
            dx,dz=x-ax,z-az
            dist=min(length,max(0,dx*u+dz*v))
            mx,mz=ax+u*dist,az+v*dist
            if hypot(x-mx,z-mz)>12:continue
            side=1 if (x-mx)*v>(z-mz)*u else -1
            half=width+depth*.5
            for s in (side,-side):
                for slide in (0,1.7,-1.7,3.8,-3.8):
                    if dist+slide<0 or dist+slide>length:continue
                    for gap in (seed,seed+1.1,seed+2.12):
                        qx=mx+slide*u+s*v*(half+gap)
                        qz=mz+slide*v-s*u*(half+gap)
                        score=hypot(qx-x,qz-z)+gap*.36+(s!=side)*1.64
                        options.append((score,qx,qz,degrees(atan2(s*v,-s*u))))
        return sorted(options)

    @staticmethod
    def inside(x: float,z: float,r: float) -> bool:
        edge=ATLAS["boundary"]
        for x0,z0 in ((x-r,z),(x+r,z),(x,z-r),(x,z+r)):
            crossed=0
            for a,b in zip(edge,edge[1:]+[edge[0]]):
                if (a["z"]>z0)==(b["z"]>z0):
                    continue
                t=(z0-a["z"])/(b["z"]-a["z"])
                if a["x"]+t*(b["x"]-a["x"])>x0:crossed+=1
            if crossed%2==0:return False
        return True

    def furniture(self) -> None:
        for name,stops in AWNINGS.items():
            cut=STOCK[name]
            radius=.5*hypot(cut["width"],cut["depth"])+.19
            for x,z in stops:
                for score,qx,qz,yaw in self.margins(x,z,cut["depth"],.55):
                    if score>11.28:break
                    if not self.inside(qx,qz,radius):continue
                    if not self.buffer.can_place(qx,qz,radius,radius+.53):continue
                    pivot=self.hinge("Porch",name,qx,qz,yaw)
                    for role,(u,y,v,w,h,d,angle) in zip(cut["kinds"],cut["blocks"],strict=True):
                        self.book.block((u,y,v),w,d,h,angle,role,parent=pivot)
                    for n,(a,b) in enumerate(zip(cut["seats"],cut["approaches"],strict=True)):
                        self.book.part(f"Seat{n}_{pivot.name}",a[:3],(0,a[3],0),parent=pivot)
                        self.book.part(f"Step{n}_{pivot.name}",b,parent=pivot)
                    if "animation" in cut:
                        self.book.part("Leaf_"+pivot.name,cut["animation"]["pivot"],parent=pivot)
                    break

    def borders(self) -> None:
        for ax,az,u,v,length,r in self.walks:
            if self.seed.random()>.31 or length<4.41:continue
            first=self.seed.uniform(.23,.58)*length
            sign=self.seed.choice((1,-1))
            x=ax+u*first+sign*v*(r+.637)
            z=az+v*first-sign*u*(r+.637)
            yaw=degrees(atan2(-v,u))
            front=17<x<46 and 33<z<62
            name="GinkgoDrift" if front else self.seed.choice(("Hedge","Azalea","WaysideFlowers"))
            cut=STOCK[name]
            count=1 if name=="WaysideFlowers" else self.seed.randrange(2,6)
            step=cut["width"]*.964
            for k in range(count):
                dx=step*(k-(count-1)*.5)
                if dx+first<=0 or dx+first>=length:continue
                px,pz=x+u*dx,z+v*dx
                if not self.buffer.can_place(px,pz,.431,step*.439):continue
                code="Shrub" if name in ("Hedge","Azalea") else "Border"
                self.hinge(code,name,px,pz,yaw+self.seed.uniform(-4,4),self.seed.uniform(.88,1.02))
        print("ORCHARD",dict(self.counts))
