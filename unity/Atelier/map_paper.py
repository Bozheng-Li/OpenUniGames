"""Author the north-up travel sheet from the same walks, lake, arena and trees as Xiasha."""
from __future__ import annotations

import json
import re
from math import cos, pi, sin, tau
from pathlib import Path
from random import Random

from PIL import Image, ImageChops, ImageDraw, ImageOps

GAME = Path(__file__).resolve().parents[1]
ASSETS = GAME / "Assets"
OUTPUT = ASSETS / "Studio" / "Resources" / "Stationery"
ATLAS = json.loads((ASSETS / "Resources" / "CampusAtlas.json").read_text())
PLACES = {place["id"]: place for place in ATLAS["site"] + ATLAS["places"]}
SPEC = json.loads((ASSETS / "Resources" / "TravelBook.json").read_text())
SCALE = 9
Point = tuple[float, float]
Line = list[Point]
SEED = Random(991106)
CREAM = "#fffbed"


def project(node: dict[str, float]) -> Point:
    return node["x"], node["z"]


def at(key: str) -> Point:
    return project(PLACES[key]["origin"])


def translation(ring: Line, x: float, y: float) -> Line:
    return [(u+x, v+y) for u, v in ring]


def ellipse(x: float, y: float, a: float, b: float, steps: int = 40) -> Line:
    return [(x+cos(i*tau/steps)*a, y+sin(i*tau/steps)*b) for i in range(steps)]


def screen(p: Point) -> tuple[int, int]:
    return round((p[0]-SPEC["west"])*SCALE), round((SPEC["north"]-p[1])*SCALE)


class Leaf:
    def __init__(self) -> None:
        self.paper = Image.new("RGB", (round(SPEC["width"]*SCALE), round(SPEC["height"]*SCALE)), "#f5ecd4")
        self.pen = ImageDraw.Draw(self.paper)
        self.green = Image.new("L", self.paper.size)
        self.island = list(map(project, ATLAS["boundary"]))
        ImageDraw.Draw(self.green).polygon(list(map(screen, self.island)), 255)

    def cloth(self, shape: Line, color: str) -> None:
        self.pen.polygon([screen(p) for p in shape], fill=color)

    def line(self, points: Line, width: float, color: str) -> None:
        self.pen.line(list(map(screen, points)), fill=color, width=max(1, round(width*SCALE)), joint="curve")

    def dot(self, x: float, y: float, r: float, color: str) -> None:
        self.pen.ellipse([screen((x-r, y+r)), screen((x+r, y-r))], color)

    def clipped(self, spare: Image.Image) -> None:
        self.paper.paste(spare, mask=ImageOps.invert(self.green))

    def base(self) -> None:
        for x in range(-263, 181, 5):
            self.line([(x, -32), (x, 219)], .11, "#e8ddc6")
        for y in range(-36, 219, 5):
            self.line([(-264, y), (176, y)], .11, "#e8ddc6")
        for dx, dy, ink in ((1.74,-2.81,"#cdab7c"),(.74,-1.21,"#e9c594"),(0,0,CREAM)):
            ring = translation(self.island, dx, dy)
            self.line(ring+[ring[0]], 3.28, ink)
            self.cloth(ring, ink)
        self.cloth(self.island, "#dee3b7")
        outside = self.paper.copy()
        for region in [
            ([(-251, 104), (175, 103), (191, 195), (-251,196)],"#cbdfc4"),
            ([(-148,0),(-69,-14),(-66,76),(-84,102),(-141,104)],"#ceddaa"),
            ([(20,67),(46,101),(162,102),(151,39),(70,48)],"#c7ddbd"),
            ([(-64,-4), (36,-20),(17,36),(-4,43),(-38,36)],"#e8dbb8"),
            ([(91,-6),(141,-10),(154,45),(95,39)],"#dddca5"),
        ]:
            self.cloth(*region)
        for _ in range(170):
            x, y = SEED.uniform(-244,154), SEED.uniform(-3,186)
            size = SEED.uniform(1.66, 9.9)
            color = SEED.choice(("#d6e3ac","#cbdba1","#dfe6b8","#e6e6b4","#bcd8aa"))
            self.cloth(ellipse(x,y,size,size*.5,13), color)
        for _ in range(2500):
            x,y = SEED.uniform(-240,152),SEED.uniform(-8,183)
            self.line([(x,y), (x+.201,y+.357), (x+.31,y), (x+.56,y+.48)], .138, "#a9be82")
        self.clipped(outside)

    def boulevard(self) -> None:
        outside = self.paper.copy()
        roads = ATLAS["side"] + ATLAS["road"]
        for edge in [True, False]:
            for r in roads:
                width = r["width"]
                ink = "#bf9969" if edge else "#fff0ce" if width>=3.6 else "#fffae6"
                line = list(map(project, r["points"]))
                size = width*.83 + (.49 if edge else 0)
                self.line(line,size,ink)
                for x,y in line:
                    self.dot(x,y,size*.5,ink)
        for r in roads:
            if r.get("grade") not in {"Boulevard","Avenue"}:
                continue
            points = list(map(project,r["points"]))
            self.line(points,.207,"#dfbd88")
            if r["grade"]=="Boulevard":
                self.line(translation(points,0,-.78),.21,"#dc8f5a")
                self.line(translation(points,0,.78),.21,"#dc8f5a")
        self.clipped(outside)
        for addr in ATLAS["places"]:
            if addr["id"] in {"MoonBay","FieldTwo","NorthSports","SouthSports","EastGate"}:
                continue
            x,y = project(addr["origin"])
            w,h = .51*addr["width"], .51*addr["depth"]
            self.cloth([(x-w,y-h), (x+w,y-h), (x+w,y+h), (x-w,y+h)],"#d5b78b")
            self.cloth([(x-w,y-h+.25),(x+w-.38,y-h+.25),(x+w-.38,y+h),(x-w,y+h)],"#ffe7be")

    def water(self, key: str, ring: Line) -> None:
        x,y = at(key)
        for scale,color in [(1.12,"#faecc1"),(1.038,"#588e87"),(1,"#57b3b3"),(.865,"#81cdca")]:
            self.cloth([(x+u*scale,y+v*scale) for u,v in ring],color)
        for u in (-3,0,2):
            for j in (0,.42):
                self.line([(x+u+t,y+.3*u+j+sin(3*t)*.14) for t in [i*.2 for i in range(11)]], .133, "#d5f8d8")

    def track(self, key: str) -> None:
        data = ATLAS["track"]
        x,y = at(key)
        lane = .711 if key=="FieldTwo" else data["lane"]
        for k in range(12,-1,-1):
            r = 5.122 + lane*k*.5 if key=="FieldTwo" else data["radius"] + lane*(k-6)*.5
            a = 8.14 if key=="FieldTwo" else .5*data["straight"]
            ends = [(s*r*cos(i*pi/40), s*(a+r*sin(i*pi/40))) for s in (1,-1) for i in range(41)]
            color = "#85b06e" if k==0 else "#cf6548" if k%2 else "#e58764"
            self.cloth(translation(ends,x,y), color)
        line = [(-4.33,-9),(4.33,-9),(4.33,9),(-4.33,9),(-4.33,-9)]
        for points in [line,[(-4.33,0),(4.33,0)],ellipse(0,0,1.95,1.95)]:
            self.line(translation(points,x,y),.18,CREAM)

    def vignettes(self) -> None:
        for addr in ("FieldHouse","FieldTwo"):
            self.track(addr)
        def court(x: float,y: float,w: float,d: float,ink: str) -> None:
            ring=translation([(-w,-d), (w,-d),(w,d),(-w,d)],x,y)
            self.cloth(ring,ink)
            self.line(ring+ring[:1],.17,CREAM)
            self.line([(x-w,y),(x+w,y)],.18,CREAM)

        x,y=at("SouthSports")
        for index,offset in enumerate((-5.895,5.895)):
            court(x+offset,y,3.725,6.244,("#428ca1","#438b7b")[index])
            self.line(ellipse(x+offset,y,1,1),.16,CREAM)
        x,y=at("NorthSports")
        for offset in (-5.721,-1.866,2.843,6.442,9.96):
            court(x+offset,y+1.963,1.673,2.69,"#4d93aa")
        for offset in (-10.441,-7.293,-4.206,4.284,7.401,10.462):
            court(x+offset,y-2.817,1.257,1.833,"#d57c50")
        court(x-9.826,y+1.964,1.689,2.642,"#86a862")
        self.water("InkLake",list(map(project,ATLAS["pond"])))
        for zone in ATLAS["waters"]:
            ring = list(map(project, zone["bank"]))
            self.cloth(ring,"#77c8c4")
            self.line(ring+ring[:1],.31,"#548c90")
            if zone["id"] in {"TwinBridges","WillowReach"}:
                n = len(ring)//2
                self.line(translation(ring[:n],0,.72),.21,"#d7efdf")
                self.line(translation(ring[n:],0,-.72),.13,"#d7efdf")
        for folder in ("bank","quartier"):
            design = json.loads(Path(__file__).with_name(folder+".json").read_text())
            for span in design["bridges"]:
                x = span["x"]
                width = span.get("width",span.get("clear"))
                left = span.get("south",span.get("start"))
                right = span.get("north",span.get("end"))
                self.line([(x,left),(x,right)],width,"#ae6a44")
                self.line([(x,left),(x,right)],width*.74,"#f7e8be")
            for site in design["places"]:
                if site.get("kind")=="existing":
                    continue
                for part in site.get("wings",[site]):
                    x,y=part["centre"]
                    if site["id"]=="YueyaLake": continue
                    if site["id"]=="ShurenSquare":
                        self.dot(x,y,3.2,"#ce9960")
                        self.dot(x,y,2.7,"#fff2cb")
                        self.dot(x,y,.83,"#8ac16d")
                        continue
                    w,h=part["width"]*.5,part["depth"]*.5
                    a=-part.get("yaw",0)*pi/180
                    def tile(w: float,h: float,dx: float,dy: float,ink: str) -> None:
                        self.cloth([(x+dx+u*cos(a)-v*sin(a),y+dy+u*sin(a)+v*cos(a))
                                    for u,v in [(-w,-h),(w,-h),(w,h),(-w,h)]],ink)
                    ink={"Y":"#6f9992","J":"#bc7157","Q":"#d38454"}.get(site["id"][0],"#436979")
                    tile(w,h,.42,-.64,"#bba576")
                    tile(w,h,0,0,CREAM)
                    tile(w*.94,h*.86,0,0,ink)
                    tile(w*.91,h*.36,0,.43*h,"#eab887" if ink[1] in "db" else "#95b5a8")
                    tile(w*.9,.058,0,0,CREAM)
        for item in ATLAS["details"]:
            x,y=project(item["centre"])
            if item["id"]=="FirstPitch":
                court(x,y,9.81,6.74,"#68a566")
                self.line([(x,y-6.74),(x,y+6.74)],.2,CREAM)
                self.line(ellipse(x,y,1.9,1.9),.21,CREAM)
                for s in [-1,1]:
                    self.line([(x+9.81*s,y-3),(x+7*s,y-3),(x+7*s,y+3),(x+9.81*s,y+3)],.21,CREAM)
            if item["id"]=="SkyTennis":
                for s in [-1,1]:
                    court(x,y+s*3.59,1.94,3.23,"#459896")
            if item["id"]=="SkateCourt":
                court(x,y,2.14,6.44,"#e3bb85")
                self.line(ellipse(x,y,1.5,5.35),.36,"#b27155")
            if item["id"] in {"GateFour","GarageOne","ExerciseRow"}:
                court(x,y,item["width"]*.48,item["depth"]*.47,"#648283")
        x,y=at("MoonBay")
        self.line([(x,y-2.36),(x,y+3.56)],1.32,"#97603e")
        self.line([(x,y-2.36),(x,y+3.56)],.98,CREAM)
        x,y=at("InkLake")
        self.line([(x,y-3.58),(x,y+3.58)],2.30,"#b37b54")
        self.line([(x,y-3.58),(x,y+3.58)],1.93,CREAM)
        for sign in (-1,1):
            self.line([(x-1.38,y+sign*3.58),(x+1.38,y+sign*3.58)],.55,"#ab704f")
        x,y=at("Assembly")
        for r,ink,size in [(9.6,"#b68459",3.0),(9.74,CREAM,2.31),(9.74,"#dca972",.44)]:
            self.line([(x+r*cos(pi*i/48),y+r*sin(pi*i/48)) for i in range(-9,58)],size,ink)
        for i in range(4):
            a=i*pi/2
            self.cloth([(x,y),(x+2.24*cos(a),y+2.24*sin(a)),
                        (x-2.24*sin(a),y+2.24*cos(a))],("#87b7bb","#507683")[i%2])
        x,y=at("FlowerClock")
        for n in range(12):
            self.dot(x+cos(pi*n/6)*3,y+sin(pi*n/6)*3,.87,("#e27f54","#edb84f","#f88d81")[n%3])
        x,y=at("SunField")
        for i in range(-6,7):
            for j in range(-4,5):
                self.dot(x+.93*i,y+.81*j,.49,"#f4b738" if (i+j)%3 else "#ffdb5a")

    def bough(self, x: float, y: float, kind: str) -> None:
        r = SEED.uniform(.69,1.77)
        dark, bright = SEED.choice([("#659d75","#9cc379"), ("#448773","#77a683"),("#548f74","#abc27d")])
        if kind in {"Crabapple","WeepingCherry","Magnolia"}:
            dark, bright = "#c57855", "#fab398"
        if kind in {"MetasequoiaAutumn","Osmanthus"}:
            dark, bright = "#c08944","#f0b753"
        if kind.startswith("Metasequoia"):
            self.line([(x,y),(x,y+2*r)],.24,"#9b774f")
            self.cloth([(x-r,y+.4*r),(x,y+3.16*r),(x+r,y+.4*r)],dark)
            self.cloth([(x-r,y+.4*r),(x,y+3.16*r),(x,y+.4*r)],bright)
        else:
            self.dot(x+.24,y+.41,r,"#a7995c")
            self.line([(x,y-.61*r),(x,y+1.62*r)],.22,"#876442")
            self.dot(x,y+r,r,dark)
            self.cloth([(x,y+r)]+[(x+r*cos(i*tau/18),y+r+r*sin(i*tau/18)) for i in range(4,12)],bright)
            self.line([(x,y+.418*r),(x,y+1.78*r)],.113,bright)

    def grove(self) -> None:
        hierarchy=(ASSETS / "Studio" / "Prefabs" / "Grounds.prefab").read_text()
        trees=[]
        for part in hierarchy.split("--- !u!1 &"):
            match=re.search(r"m_Name: Tree_(\w+)_\d+\n",part)
            if not match:
                continue
            xyz=re.search(r"m_LocalPosition: .x: (.*?), y: .*?, z: (.*?)\}",part)
            if not xyz:
                raise ValueError(match.group())
            x,y=map(float,xyz.groups())
            trees.append((x,y,match[1]))
        gardens=json.loads(Path(__file__).with_name("court_gardens.json").read_text())
        for group in gardens["trees"].values():
            for x,y in group:trees.append((x,y,"Camphor"))
        if len(trees)<60:
            raise ValueError("Missing tree insertions")
        for tree in sorted(trees,key=lambda p:-p[1]):
            self.bough(*tree)

    def finish(self) -> None:
        tile=Image.open(OUTPUT.parents[1]/"Grains"/"Book.png").convert("L")
        weave=Image.new("L",self.paper.size)
        for x in range(0,weave.width,tile.width):
            for y in range(0,weave.height,tile.height):
                weave.paste(tile,(x,y))
        weave=ImageOps.autocontrast(weave).point(lambda n:round(128+(n-128)*.1))
        paper=ImageChops.add(self.paper,weave.convert("RGB"),offset=-128)
        paper.save(OUTPUT/"Streets.png",compress_level=4)


def main() -> None:
    leaf=Leaf()
    leaf.base()
    leaf.boulevard()
    leaf.vignettes()
    leaf.grove()
    leaf.finish()


if __name__=="__main__":
    main()
