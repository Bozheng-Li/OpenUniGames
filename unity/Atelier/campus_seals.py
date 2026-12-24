"""35 original stamp dies for the pocket album. White ink takes a tint in Unity."""
from __future__ import annotations

from math import sin, cos, tau
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw

SCALE = 5
CELL = 128


class _Die:
    """Cut a single impression at five samples per design unit."""

    def __init__(self) -> None:
        self.page = Image.new("L", (CELL*SCALE,)*2)
        self.d = ImageDraw.Draw(self.page)
        self._border()

    def points(self, coords):
        return [round(v*SCALE) for v in coords]

    def line(self, *xy, w=3, ink=255):
        self.d.line(self.points(xy),ink,round(w*SCALE),joint="curve")

    def arc(self, x,y,r,a=0,b=360,w=3,ink=255):
        self.d.arc(self.points((x-r,y-r,x+r,y+r)),a,b,ink,round(w*SCALE))

    def spot(self, x,y,r,ink=255):
        self.d.ellipse(self.points((x-r,y-r,x+r,y+r)),ink)

    def bar(self, x,y,u,v,ink=255):
        self.d.rectangle(self.points((x,y,u,v)),ink)

    def loop(self, x,y,w,h,r=1,pen=3):
        self.d.rounded_rectangle(self.points((x,y,x+w,y+h)),radius=round(r*SCALE),outline=255,width=pen*SCALE)

    def cut(self, *xy):
        self.d.polygon(self.points(xy),255)

    def ripples(self, base=83):
        for j in range(2):
            for i in range(3):
                x=34+i*20+j*2
                y=base+j*6
                self.line(x,y,x+5,y+2,x+13,y+2,x+20,y,w=2)

    def book(self, h=82):
        for s in (-1,1):
            self.line(64,h,64+s*13,h-7,64+s*29,h-8,64+s*29,h-33,64+s*13,h-32,64,h-25,64,h)
            self.line(64,h+4,64+s*17,h-2,64+s*34,h-2,64+s*34,h-26,w=2)
            for i in range(2):
                self.line(64+s*6,h-21+i*6,64+s*21,h-25+i*6,w=2)

    def windows(self, y,n=6):
        for i in range(n):
            x=64+(i-(n-1)/2)*9
            self.bar(x-2,y,x+2,y+6)

    def ball(self, x,y,r):
        self.arc(x,y,r)
        self.line(x-r,y,x+r,y,w=2)
        self.arc(x,y-r*1.35,r,40,140,w=2)
        self.arc(x,y+r*1.35,r,220,320,w=2)
        self.line(x,y-r,x,y+r,w=2)

    def flag(self, x,y):
        self.line(x,y,x,y-34)
        self.cut(x,y-35,x+19,y-30,x,y-23)

    def house(self, roof=49):
        self.cut(29,roof+5,64,roof-9,99,roof+5,99,roof+9,29,roof+9)
        for x in (35,90):
            self.bar(x,roof+9,x+3,89)
        self.bar(30,89,98,92)

    def _border(self) -> None:
        self.arc(64,64,59,w=3.1)
        self.arc(64,64,53,61,118,w=1.5)
        self.arc(64,64,53,241,299,w=1.5)
        for side in (-1,1):
            for n in range(13):
                t=tau*(n-6)/44
                x=64+side*51*cos(t)
                y=64+51*sin(t)
                self.spot(x,y,1.07 if n%3 else 1.65)
        self.cut(64,14,66,18,71,20,66,22,64,26,62,22,57,20,62,18)
        self.spot(64,103,2.56)
        for s in (-1,1):
            self.line(64+s*6,103,64+s*18,101,w=1.6)

    def _museum(self) -> None:
        self.line(25,51,64,38,102,51,w=4)
        for x in (40,88):
            self.line(x-13,72,x,46,x+13,72)
            self.cut(x-14,71,x+14,71,x+9,82,x-9,82)
            self.bar(x-13,84,x+13,87)

    def _gateway(self, key: str) -> None:
        top=45 if key=="WestGate" else 50
        if key=="Courtyard":
            top=62
            self.bar(33,36,95,60)
            for j in range(7):
                x=38+j*8
                self.bar(x,41,x+3,54,0)
        elif key=="EastGate":
            self.flag(64,58)
            self.bar(25,61,103,64)
        else:
            for i in range(7):
                x=37+i*8
                self.line(x,46,x,37,w=4)
        self.bar(26,top,102,top+9)
        for x in (31,48,76,93):
            self.bar(x-2,top+10,x+2,85)
        self.line(27,87,101,87,w=4)
        for j in range(2):
            self.line(42+j*7,95,86-j*7,95,w=2)

    def _shelves(self, key: str) -> None:
        if key=="Humanities":
            self.line(59,60,73,35,90,28,84,47,64,63)
            self.line(58,65,80,39,w=2)
        elif key=="ChunjiangHall":
            self.ripples(88)
            self.arc(64,52,16,183,358)
        else:
            self.bar(41,36,49,55)
            self.bar(52,30,58,58)
            self.line(62,33,69,54,w=6)
            self.bar(74,37,81,51)
        self.book(81 if key=="ChunjiangHall" else 88)

    def _chulan(self) -> None:
        for i in range(5):
            a=tau*i/5
            self.arc(52+cos(a)*16,51+sin(a)*16,11)
        self.spot(52,51,6)
        self.line(55,66,59,82,67,95)
        self.cut(59,80,77,66,94,67,80,81,69,85)
        self.line(63,84,97,51,w=2)
        self.cut(83,65,82,48,96,38,96,53)

    def _crossing(self) -> None:
        self.line(24,82,47,56,81,56,104,82,w=5)
        self.line(23,69,45,43,83,43,105,69,w=2)
        for i in range(7):
            x=34+i*10
            y=43+max(0,abs(x-64)-18)
            self.line(x,y,x,y+12,w=2)
        for x in (49,79):
            self.bar(x-2,57,x+2,87)
        for dy in range(4):
            self.bar(63,64+dy*8,65,67+dy*8)

    def _basket(self, key: str) -> None:
        if key=="WestGym":
            self.loop(42,35,53,37,3)
            self.loop(57,49,23,17)
            self.line(53,66,58,83,80,83,85,66,w=3)
            self.bar(47,64,91,68)
            self.ball(36,76,13)
        else:
            self.ball(64,63,30)
            self.arc(64,63,35,6,83,w=2)
            self.arc(64,63,35,186,264,w=2)

    def _field(self, key: str) -> None:
        if key=="Green":
            self.loop(27,39,74,51,5)
            self.arc(64,65,13)
            self.line(64,39,64,90,w=2)
            for x in (27,88):
                self.loop(x,51,13,27)
        elif key=="WestField":
            self.loop(29,48,70,39,3)
            for x in range(35,98,9):
                self.line(x,48,x,86,w=1.6)
            for y in range(53,85,8):
                self.line(30,y,97,y,w=1.6)
            self.spot(69,81,14,0)
            self.arc(69,81,12)
            self.cut(69,74,76,79,73,86,66,86,62,79)
        else:
            for j in range(3):
                x=24+6*j
                self.loop(x,49+j*6,128-2*x,42-12*j,21-6*j,2)
            if key=="Track":
                self.flag(58,63)
            else:
                self.spot(63,34,7)
                self.line(30,41,50,41,54,36,74,45,93,45)

    def _enterprise(self) -> None:
        self.arc(64,54,22,137,402,w=4)
        self.line(49,68,54,81,74,81,79,68)
        self.line(64,82,64,65,57,56,71,56,64,65,w=2)
        self.bar(55,85,73,88)
        self.bar(59,91,69,94)
        for s in (-1,1):
            for j in range(3):
                x=64+32*s
                self.line(x,42+j*11,x+6*s,40+j*13,w=2)

    def _assembly(self) -> None:
        self.loop(30,38,68,46,4,4)
        self.bar(60,82,68,90)
        self.bar(45,90,83,93)
        self.line(42,52,50,60,42,68)
        self.bar(54,66,70,69)

    def _international(self) -> None:
        self.arc(64,63,31)
        for x in (28,56):
            self.arc(x,63,45,-33,33)
            self.arc(128-x,63,45,147,213)
        for y in (49,64,79):
            self.line(37,y,91,y,w=2)

    def _food(self, key: str) -> None:
        self.arc(64,57,32,0,180,w=4)
        self.bar(32,55,96,59)
        self.bar(52,89,76,93)
        self.arc(64,57,26,12,168,w=2)
        if key=="SouthDining":
            for x in (58,66,74):
                self.line(x+17,32,x+3,33,x+2,53,w=2)
            for y in (31,38):
                self.line(51,y+8,97,y-5,w=3)
        elif key=="NorthDining":
            self.arc(64,53,23,180,360)
            for x in (56,66):
                self.line(x,50,x+4,45,w=2)
        else:
            for x in (48,63,78):
                self.line(x,49,x+4,42,x-1,36,x+2,30,w=3)

    def _library(self) -> None:
        self.loop(28,40,72,46,1,5)
        self.windows(49)
        self.bar(36,59,92,62)
        self.bar(36,66,92,69)
        for x in (40,52,75,87):
            self.bar(x,70,x+2,82)
        self.bar(50,80,78,88,0)
        self.bar(27,90,101,93)

    def _plaza(self) -> None:
        self.spot(64,43,13)
        self.ripples(76)
        for s in (-1,1):
            self.line(49,53,64,63,79,53,w=2)
            self.line(64,62,64,74)
            self.line(64+s*29,42,64+s*21,42)
            self.line(64+s*23,33,64+s*17,36)
            self.line(64+s*32,54,64+s*20,50)

    def _law(self) -> None:
        self.house()
        for x in (49,62,75):
            self.bar(x,61,x+4,86)
        self.bar(44,84,83,87)

    def _management(self) -> None:
        for i,h in enumerate((16,25,20,36,47)):
            self.bar(35+i*13,85-h,42+i*13,85)
        self.line(28,56,49,41,61,46,82,30,w=3)
        self.bar(28,89,98,92)

    def _language(self) -> None:
        self.loop(30,36,44,32,7)
        self.line(38,65,38,76,49,67)
        for x in (41,52,63):
            self.spot(x,52,2.6)
        self.line(78,56,97,56,97,82,89,82,89,91,79,82,57,82,57,72)
        self.line(68,72,86,72,w=2)

    def _hillside(self, key: str) -> None:
        self.line(25,65,48,35,60,52,70,41,92,68,w=4)
        self.line(38,51,46,55,51,47,56,49,w=2)
        if key=="Trail":
            self.line(44,94,67,85,52,73,67,67,56,60)
            self.line(33,78,88,54)
            self.spot(84,39,6)
        elif key=="Keming":
            self.ripples(82)
            self.line(40,77,65,61,90,77)
            self.arc(65,83,17,186,354)
            self.spot(89,43,6.5)
        else:
            self.line(27,73,55,63,74,65,87,63,98,76)
            self.ripples(84)
            self.line(79,85,79,57,71,68,86,68,79,57)

    def _wangjiang_hall(self) -> None:
        self.cut(32,70,96,70,84,81,45,81)
        self.line(60,32,60,72)
        self.cut(64,36,89,66,64,66)
        self.cut(55,44,55,66,39,66)
        self.ripples(85)

    def _lounge(self, key: str) -> None:
        self.house(43)
        if key=="House3":
            self.loop(47,56,34,27,1,2)
            self.line(47,56,64,68,80,56,w=2)
            for x in (59,64,69):
                self.spot(x,76,1.74)
        elif key=="House5":
            self.line(49,85,58,67,68,62)
            self.cut(68,57,77,60,79,72,61,67)
            self.bar(43,83,58,87)
            for x in (63,70,77):
                self.line(x,74,x-2,79,w=2)
        else:
            self.arc(58,66,13,0,180)
            self.bar(46,65,71,68)
            self.line(56,65,69,57)
            self.bar(41,79,86,82)
            self.line(73,82,73,88)
            self.line(51,82,51,88)
            self.bar(76,62,81,77)

    def _clouds(self) -> None:
        self.cut(29,57,39,57,64,34,89,57,100,57,92,64,36,64)
        self.spot(64,32,4)
        self.bar(38,65,43,86)
        self.bar(85,65,90,86)
        self.bar(31,86,97,90)
        for x in (46,76):
            self.bar(x,75,x+7,84)
        self.arc(61,75,5,180,360)
        self.arc(69,75,5,180,360)

    def _culture(self) -> None:
        self.line(27,45,41,54,62,58,86,52,100,43,w=5)
        for i in range(6):
            x=33+12*i
            self.line(x,59+min(i,5-i)*3,x,79)
        self.bar(30,82,96,86)
        self.bar(36,90,90,93)
        self.arc(64,49,19,190,350)

    def engrave(self, key: str) -> Image.Image:
        match key:
            case "Museum":
                self._museum()
            case "WestGate" | "EastGate" | "Courtyard":
                self._gateway(key)
            case "WestLibrary" | "Humanities" | "ChunjiangHall":
                self._shelves(key)
            case "Chulan":
                self._chulan()
            case "Crossing":
                self._crossing()
            case "WestGym" | "Gym":
                self._basket(key)
            case "WestField" | "Green" | "EastField" | "Track":
                self._field(key)
            case "Enterprise":
                self._enterprise()
            case "Assembly":
                self._assembly()
            case "International":
                self._international()
            case "EastFood" | "SouthDining" | "NorthDining":
                self._food(key)
            case "Library":
                self._library()
            case "Plaza":
                self._plaza()
            case "Law":
                self._law()
            case "Management":
                self._management()
            case "Language":
                self._language()
            case "Keming" | "TangwanHall" | "Trail":
                self._hillside(key)
            case "WangjiangHall":
                self._wangjiang_hall()
            case "House3" | "House5" | "House7":
                self._lounge(key)
            case "Clouds":
                self._clouds()
            case "Culture":
                self._culture()
            case _:
                raise ValueError("Missing seal for "+key)
        return self.page


def print_seals(keys: list[str], path: Path, die: type[_Die]=_Die) -> None:
    """Five impressions per row. Atlas order always follows the printed plan."""
    alpha=Image.new("L",(CELL*SCALE*5,CELL*SCALE*((len(keys)+4)//5)))
    for i,key in enumerate(keys):
        alpha.paste(die().engrave(key),(i%5*CELL*SCALE,i//5*CELL*SCALE))
    rng=Random(1517)
    pen=ImageDraw.Draw(alpha)
    for _ in range(len(keys)*473):
        x=rng.randrange(alpha.width)
        y=rng.randrange(alpha.height)
        pen.ellipse((x,y,x+rng.randrange(2,6),y+rng.randrange(1,5)),0)
    alpha=alpha.resize((alpha.width//SCALE*2,alpha.height//SCALE*2),Image.Resampling.LANCZOS)
    page=Image.new("RGBA",alpha.size,"white")
    page.putalpha(alpha)
    page.save(path)
