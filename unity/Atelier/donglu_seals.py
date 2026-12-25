"""Cut twenty Donglu impressions for the pocket album, in the plan's reading order."""
from math import cos, sin, tau

from campus_seals import _Die
from PIL import Image


class DongluDie(_Die):
    def gate(self) -> None:
        self.bar(28,85,100,88)
        for a in (-1,1):
            x=64+22*a
            self.loop(x-6,44,12,42,1,3)
            self.bar(x-8,41,x+8,45)
            self.bar(x-7,36,x+7,39)
            for j in range(4):
                self.spot(x,52+j*7,1.8)
                u=x+a*(8+j*3)
                self.line(u,58,u,84,w=1.6)
            self.line(x+a*5,63,x+a*18,63,w=2)
            self.line(x-a*6,57,x-a*11,62,x-a*11,80,x-a*6,85)
            self.line(64+a*6,78,64+a*10,89,w=2)
        self.cut(64,39,67,45,74,48,67,50,64,57,61,50,54,48,61,45)

    def steps(self) -> None:
        self.line(30,87,50,45,78,45,98,87,w=4)
        for j in range(10):
            x=11+j*1.87
            y=48+j*4.2+(2 if j>4 else 0)
            self.line(64-x,y,64+x,y,w=2)
        for a in (-1,1):
            for j in range(4):
                x=64+a*(20+j*5.33)
                y=45+10.59*j
                self.spot(x,y,2.8)
                self.line(x,y,x,y+13,w=2)
        self.arc(64,43,12,180,360)
        self.line(64,29,64,33,w=2)

    def fountain(self) -> None:
        self.line(27,74,37,85,91,85,101,74,27,74,w=4)
        for y,d in ((45,12),(60,21)):
            self.cut(64-d,y,64+d,y,64+d-8,y+6,72,y+6,69,y+9,59,y+9,56,y+6,72-d,y+6)
            self.line(64,y+5,64,y+15,w=5)
        for a in (-1,1):
            self.arc(64+13*a,46,12,180,355,w=2)
            self.arc(64+29*a,68,11,180,360,w=2)
            self.spot(64+25*a,50,2.2)
            self.spot(64+39*a,71,2)
        self.line(40,91,88,91,w=2)

    def huize(self) -> None:
        self.line(26,52,64,33,102,52,26,52,w=4)
        self.cut(48,48,64,39,80,48)
        for x in (39,55,73,89):
            self.bar(x-4,55,x+4,59)
            self.bar(x-2,59,x+2,83)
            self.bar(x-4,82,x+4,85)
        self.line(35,89,93,89,w=3)
        self.line(39,94,89,94,w=2)

    def eaves(self) -> None:
        self.line(27,48,33,52,44,50,54,37,74,37,84,50,95,52,101,48,w=4)
        self.line(27,51,35,58,93,58,101,51,w=3)
        self.line(48,33,53,37,75,37,80,33,w=3)
        for i in range(5):
            self.line(64+(i-2)*4.25,41,64+(i-2)*8,53,w=2)
        for i in range(6):
            self.bar(32+12*i,60,35+12*i,84)
        self.bar(31,84,97,87)
        self.bar(41,90,87,93)
        self.loop(45,57,38,15,1,3)
        for x in (54,64,74):
            self.spot(x,65,2.42)

    def inkstone(self) -> None:
        self.loop(32,44,44,44,3,3)
        for j in range(4):
            self.line(40+7*j,52,40+7*j,78-j*2,w=2)
        self.line(61,86,83,40,91,44,69,90,62,93,61,86,w=3)
        self.line(82,41,87,33,95,37,90,45,w=3)
        self.bar(79,79,98,87)
        self.spot(91,73,3)

    def scroll(self) -> None:
        self.loop(40,37,48,54,3)
        self.line(37,37,91,37,w=5)
        self.line(37,91,91,91,w=5)
        for y in (45,84):
            self.line(41,y,87,y,w=2)
        for i in range(4):
            x=52+8*i
            self.line(x,52,x,75-4*(i%3),w=2)
        for x in (35,93):
            self.spot(x,37,3.3)
            self.spot(x,91,3.3)

    def lamp(self) -> None:
        self.book(90)
        self.line(64,63,64,49)
        self.cut(48,48,55,32,73,32,80,48)
        for a in (-1,1):
            self.line(64+a*22,42,64+a*29,42)
            self.line(64+a*17,35,64+a*22,31,w=2)

    def tea(self) -> None:
        self.line(32,60,90,60,83,77,74,84,48,84,39,77,32,60,w=4)
        self.arc(91,68,11,263,104)
        self.line(35,90,91,90)
        for j in (-1,0,1):
            x=61+11*j
            self.line(x,54,x-3,48,x+3,42,x,35,w=2.5)
        self.arc(61,71,7,w=2)

    def courtyard(self) -> None:
        self.line(34,84,34,44,94,44,94,84,80,84,80,58,48,58,48,84,34,84,w=4)
        for j in range(7):
            x=40+j*8
            self.line(x,47,x,54,w=1.6)
        for x in (41,87):
            self.line(x,58,x,83,w=2)
        self.arc(64,74,9)
        self.line(64,82,64,95,w=3)
        self.line(62,83,58,77,w=2)

    def tower(self) -> None:
        self.line(46,51,64,30,82,51,46,51,w=3)
        self.line(57,39,72,48,56,48,71,39,w=2)
        self.loop(47,51,34,14,1,3)
        for x in (55,64,73):
            self.line(x,53,x,65,w=3)
        self.loop(51,64,26,26,1,4)
        for y in (72,79):
            self.bar(60,y,68,y+4)
        self.line(44,91,84,91,w=4)
        for a in (-1,1):
            self.line(64+a*23,61,64+a*34,53)
            self.line(64+a*23,71,64+a*36,73,w=2)

    def chart(self) -> None:
        self.line(32,46,53,36,75,46,96,36,96,81,75,91,53,81,32,91,32,46)
        for x,y in ((53,36),(75,46)):
            self.line(x,y,x,y+45,w=2)
        self.line(38,74,44,60,60,55,69,68,82,63,89,50,w=3)
        self.spot(89,50,4)
        self.spot(38,74,3)

    def star(self) -> None:
        self.arc(64,64,30)
        self.arc(64,64,21,14,74,w=2)
        self.arc(64,64,21,194,256,w=2)
        for j in range(8):
            a=j*tau/8
            self.line(64+25*cos(a),64+25*sin(a),64+35*cos(a),64+35*sin(a),w=2)
        self.cut(64,40,69,59,88,64,69,69,64,88,59,69,40,64,59,59)

    def leaf(self) -> None:
        self.cut(64,80,25,55,32,45,43,39,56,37,64,57,72,37,85,39,96,45,103,55)
        for a in (-1,1):
            for j in range(3):
                self.line(64+a*(j+1),76,64+a*(12+j*10),43+j*5,w=2,ink=0)
        self.line(64,77,66,87,73,94,w=4)

    def blossom(self) -> None:
        for j in range(5):
            a=tau*j/5-tau/4
            self.arc(64+21*cos(a),64+21*sin(a),14,w=4)
            self.line(64+9*cos(a),64+9*sin(a),64+23*cos(a),64+23*sin(a),w=2)
        self.spot(64,64,5)

    def library(self) -> None:
        self.book(89)
        for i in range(5):
            x=44+i*8
            y=32+((2*i)%3)*4
            self.bar(x,y,x+5,50+min(i,4-i)*4)
            self.bar(x,y+3,x+5,y+5,0)

    def loom(self) -> None:
        for x in (34,94):
            self.line(x,37,x,91,w=4)
        for y in (43,84):
            self.line(29,y,99,y,w=4)
        for x in range(42,89,6):
            self.line(x,44,x,62,w=2)
        self.line(36,62,92,62)
        for j in (-1,0,1):
            x=64+16*j
            self.cut(x,64,x+7,73,x,82,x-7,73)
            self.spot(x,73,2,0)

    def light(self) -> None:
        self.line(38,85,61,39,84,85,38,85,w=4)
        self.line(23,67,49,62,73,63,w=3)
        for j in range(-3,4):
            self.line(73,63,100,57+j*6,w=2)
        self.arc(36,43,5,w=2)

    def griddle(self) -> None:
        self.arc(63,68,26,w=4)
        self.arc(63,68,32,290,120,w=3)
        self.line(32,48,49,63,77,51,92,65,53,82,29,54,32,48,w=4)
        for i in range(3):
            self.line(56+i*7,61-i*3,63+i*7,68-i*3,w=2)
        self.line(45,46,41,39,45,32,w=2)
        self.line(55,50,51,43,55,36,w=2)

    def noodles(self) -> None:
        self.line(29,64,99,64,92,78,78,88,50,88,36,78,29,64,w=4)
        self.line(46,93,82,93,w=3)
        for x in (49,54,59):
            self.line(x,64,x-1,54,x+2,46,x,39,w=2)
        for j in range(2):
            self.line(42,38+j*5,94,31+j*7,w=3)
        for j in range(4):
            self.cut(41+j*12,70,45+j*12,76,49+j*12,70)

    def engrave(self, key: str) -> Image.Image:
        dies={
            "DongluGate":self.gate, "Longmen":self.steps, "Fountain":self.fountain, "Huize":self.huize,
            "Zhigong":self.eaves, "EastCells":self.inkstone, "Huaizhou":self.scroll, "Residence":self.lamp,
            "Zeqing":self.tea, "Yingqiu":self.courtyard, "Bell":self.tower, "WenjinB":self.chart,
            "SkyPoint":self.star, "Ginkgo":self.leaf, "Crabapple":self.blossom, "DongluLibrary":self.library,
            "Anthro":self.loom, "Physics":self.light, "WestGate":self.griddle, "Dining":self.noodles,
        }
        dies[key]()
        return self.page
