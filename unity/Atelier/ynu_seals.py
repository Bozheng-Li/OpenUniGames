"""Twenty stamp dies. The order and the number of cells come from the plan."""
from math import cos, sin, tau

from campus_seals import _Die
from PIL import Image


class YnuDie(_Die):
    def gate(self) -> None:
        for side in (-1,1):
            for i in range(3):
                x=64+side*(27+i*7)
                self.arc(x,69,4,180,360,w=2)
                self.bar(x-4,69,x-2,82)
                self.bar(x+2,69,x+4,82)
            a=64+side*17
            self.line(a,79,a+side*24,79,w=3)
            self.line(a,61,a+side*26,61)
            self.cut(a-10,46,a,34,a+10,46)
            self.loop(a-7,47,14,36,1)
            self.bar(a-7,56,a+7,59)
            self.bar(a-3,50,a+3,54)
            self.line(64+side*5,73,64+side*17,94)
        self.bar(29,82,99,85)

    def steps(self) -> None:
        self.line(28,62,46,43,82,43,100,62)
        self.loop(47,49,34,17,1)
        for j in range(4):
            self.spot(52+8*j,57,2.4)
            self.line(51-j*1.61,44+j*5,41-j*4,44+j*5,w=2)
            self.line(77+j*1.61,44+j*5,87+j*4,44+j*5,w=2)
        for j in range(6):
            a=17+2.4*j
            self.line(64-a,70+j*4.3,64+a,70+j*4.3,w=2)
        for x in (35,93):
            self.spot(x,38,5.2)
            self.line(x,39,x,49,w=2)

    def temple(self) -> None:
        self.line(34,51,64,34,94,51,34,51,w=3)
        self.cut(47,47,64,39,81,47)
        self.bar(31,54,97,57)
        for j in range(6):
            x=37+10.8*j
            self.bar(x-2,57,x+2,81)
            self.bar(x-3,78,x+3,82)
        for j in range(3):
            self.line(33+2*j,84+j*4,95-2*j,84+j*4,w=2)

    def bell(self) -> None:
        self.line(45,89,45,54,64,31,83,54,83,89,w=3)
        self.line(53,45,75,45,57,54,70,54,53,45,w=2)
        self.bar(40,53,88,57)
        self.arc(64,70,10,180,360)
        self.cut(55,68,73,68,77,77,51,77)
        self.spot(64,80,2.6)
        self.bar(41,85,87,89)
        for s in (-1,1):
            self.arc(64,68,30,90-s*90-13,90-s*90+13,w=2)
            self.line(64+s*25,65,64+s*36,59,w=3)
            self.line(64+s*25,72,64+s*35,76,w=3)

    def lavender(self) -> None:
        for k in (-1,0,1):
            tip=66+k*21
            for i in range(7):
                x=tip-k*1.346*i
                y=32+abs(k)*10+5*i
                self.line(x,y+2,x-k*1.4,y+6,w=2)
                self.cut(x,y+5,x-7,y,x-7,y+5,x,y+9,x+7,y+5,x+7,y)
            self.line(x,y+7,63+k*4,93)
            self.line(64+k*4,93,64+k*24,79,w=3)
        self.line(53,86,74,86,w=4)

    def stars(self) -> None:
        self.line(32,65,34,71,94,43,87,30,32,57,32,65,w=3)
        self.cut(62,43,87,30,93,43,68,55)
        self.line(77,36,83,46,w=2,ink=0)
        self.line(32,63,24,67,27,74,35,69)
        self.spot(63,62,5.5)
        for x in (40,64,84):
            self.line(63,63,x,93)
        for x,y in ((42,41),(94,65),(31,48)):
            self.cut(x-6,y,x-2,y-2,x,y-7,x+2,y-2,x+6,y,x+2,y+2,x,y+7,x-2,y+2)

    def swan(self) -> None:
        self.cut(29,52,50,61,63,60,73,66,81,63,89,67,85,76,72,81,52,81,39,75)
        self.line(83,67,85,59,78,49,78,41,83,37,90,39,w=6)
        self.spot(89,40,5.6)
        self.spot(91,39,1.47,0)
        self.cut(93,39,103,46,92,44)
        self.line(41,62,56,71,68,71,w=2.7,ink=0)
        self.line(44,55,54,50,63,56,w=3)
        self.ripples(85)

    def pavilion(self) -> None:
        for y,a in ((33,24),(46,37)):
            self.line(64-a,y+9,62-a,y+13,64,y,66+a,y+13,64+a,y+9,w=3)
            self.cut(64-a,y+12,64,y+5,64+a,y+12,63+a,y+17,65-a,y+17)
        for x in (39,48,80,89):
            self.bar(x-2,62,x+2,83)
        self.bar(32,83,96,86)
        self.ripples(90)

    def shell(self) -> None:
        path=[]
        for i in range(96):
            a=tau*i/39
            r=2+i*.301
            x,y=63+cos(a)*r,62+sin(a)*r
            path.extend([x,y])
            if i>50 and i%3==0:
                self.line(x,y,63+cos(a+.09)*(r-10),62+sin(a+.09)*(r-10),w=2)
        self.line(*path,w=3)
        self.line(36,47,29,63,41,89,75,95,98,70,85,39,66,33,w=2)

    def square(self) -> None:
        self.flag(59,68)
        self.line(57,36,57,69,w=2)
        for j in range(3):
            self.bar(53-4*j,65+j*4,63+4*j,67+j*4)
        for k in (-1,1):
            self.line(64+k*6,80,64+k*20,94,w=2)
            x=64+k*28
            self.line(x,73,x,53)
            self.spot(x,51,7)
            self.line(x-7,73,x+7,73)
        self.line(29,79,99,79)
        self.line(35,85,93,85,w=2)
        self.line(42,90,86,90,w=2)

    def curtain(self) -> None:
        self.bar(31,40,97,45)
        for side in (-1,1):
            x=64+side*29
            self.cut(x,44,x-19*side,44,x-13*side,57,x-4*side,69,x-13*side,85,x,85)
            self.line(x,51,x-6*side,63,w=2,ink=0)
            self.bar(min(x,x-9*side),67,max(x,x-9*side),70,0)
            self.arc(64+side*11,46,10,0,180)
        self.cut(64,60,67,67,75,67,69,72,70,80,64,75,58,80,59,72,53,67,61,67)
        self.bar(32,86,96,90)

    def volumes(self, dome: bool) -> None:
        if dome:
            self.arc(64,56,23,180,360)
            self.arc(64,56,16,180,360,w=2)
            self.line(64,34,64,53)
            self.bar(36,55,92,58)
            for x in (41,48,55,73,80,87):
                self.bar(x,58,x+2,78)
            self.loop(59,65,10,15,4)
            self.bar(32,79,96,83)
            self.ripples(87)
        else:
            self.book(91)
            self.cut(44,53,70,32,91,38,71,50,68,62,62,61,57,54)
            self.line(45,55,63,46,86,39,w=2,ink=0)
            self.line(40,64,55,51,w=2)

    def spray(self) -> None:
        self.ripples(84)
        for side in (-1,1):
            for j in range(3):
                x=64+(8+7*j)*side
                y=45+10*j
                self.arc(x,y,8+6*j,180,360,w=2.4)
                self.spot(x+(8+6*j)*side,y+5,2.09)
        self.line(64,31,64,76)
        self.line(44,72,57,79,71,79,84,72,44,72,w=3)
        for x in (37,91):
            self.spot(x,43,2.3)

    def courtyard(self) -> None:
        self.house(46)
        self.windows(60)
        self.windows(71)
        self.bar(32,81,96,85)
        self.line(31,34,66,39,99,31,w=2)
        self.cut(43,35,52,36,51,45,42,44)
        self.cut(75,37,88,33,88,43,76,44)

    def bowl(self, steam: bool) -> None:
        self.cut(30,57,98,57,92,71,77,84,51,84,36,71)
        self.line(38,66,90,66,w=2,ink=0)
        for x in (50,64,78):
            self.spot(x,73,2.63,0)
        self.bar(51,85,77,89)
        if steam:
            for x in (45,56,67):
                self.line(x,54,x-3,47,x+3,40,x,34,w=2)
            self.line(75,54,92,32)
            self.line(80,54,98,38)
        else:
            for x in (47,64,81):
                self.arc(x,56,8,180,360)
            for i in range(5):
                t=tau*i/5
                self.spot(64+9*cos(t),39+9*sin(t),5)
            self.spot(64,39,3.69)

    def prism(self) -> None:
        self.line(35,85,64,33,93,85,35,85,w=4)
        self.line(23,70,51,59,72,57,w=3)
        for j in range(5):
            self.line(73,57,98,43+j*8,w=2)

    def forces(self) -> None:
        self.line(30,71,44,49,60,71,76,49,96,71,30,71)
        self.line(44,49,76,49,59,37,44,49)
        for x in (33,59,92):
            self.line(x,71,x,85,w=4)
            self.line(x-5,85,x+5,85)
        self.line(44,49,44,71,76,71,76,49,w=2)
        self.line(37,91,91,91,w=2)

    def track(self) -> None:
        self.loop(26,43,76,46,22,3)
        self.loop(32,49,64,34,16,2)
        self.loop(37,54,54,24,12,2)
        self.ball(65,66,10)
        self.line(57,43,57,54)
        self.line(70,77,70,90)

    def engrave(self, key: str) -> Image.Image:
        dies={
            "YunGate":self.gate, "Longmen":self.steps, "Mingyuan":self.temple,
            "Bell":self.bell, "Lavender":self.lavender, "Observatory":self.stars,
            "Zehu":self.swan, "Wancui":self.pavilion, "Fossils":self.shell,
            "Plaza":self.square, "Auditorium":self.curtain, "Wenhui":lambda:self.volumes(False),
            "Stacks":lambda:self.volumes(True), "Fountain":self.spray, "Ziyuan":self.courtyard,
            "Yuwei":lambda:self.bowl(False), "Gewu":self.prism, "Zhiwei":lambda:self.bowl(True),
            "Lixing":self.forces, "EastField":self.track,
        }
        dies[key]()
        return self.page
