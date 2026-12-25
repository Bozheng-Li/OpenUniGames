"""Twenty Longdong impressions, in the order of the annotated stops on the map."""
from math import cos, sin, tau

from PIL import Image

from campus_seals import _Die


class LongdongDie(_Die):
    def entrance(self) -> None:
        for side in (-1,1):
            x=64+side*24
            self.bar(x-15,53,x+15,57)
            self.bar(x-13,59,x+13,62)
            self.loop(x-12,62,24,16)
            for j in (-1,0,1):
                self.bar(x+6*j-1,64,x+6*j+1,71)
            self.bar(x-12,72,x+12,80)
            self.line(64+side*4,73,64+side*13,94)
            self.line(64+side*9,46,64+side*14,34,64+side*26,46,w=2)
        self.line(42,86,29,86)
        self.line(86,86,99,86)
        self.spot(64,44,7)

    def mango(self) -> None:
        self.line(35,40,47,40,67,46,85,39,95,31,w=4)
        self.cut(67,46,53,33,39,28,52,27,64,32,71,43)
        self.cut(75,45,92,44,102,57,90,55)
        self.line(44,41,44,54,47,62)
        self.line(74,43,78,53)
        self.line(79,52,69,54,62,61,60,71,55,81,47,87,52,93,64,96,78,92,87,83,
                  90,72,89,60,85,55,79,52,w=4)
        self.line(38,52,31,57,29,67,32,79,40,85,49,81,54,70,53,60,48,53,38,52,w=3)
        self.line(81,63,82,72,79,80,74,84)
        self.line(38,59,36,65,37,70,w=2)

    def sunburst(self) -> None:
        self.arc(64,64,35)
        self.arc(64,64,29,w=2)
        for i in range(12):
            t=i*tau/12
            self.spot(64+22*cos(t),64+22*sin(t),3.43)
        self.arc(64,64,16)
        for offset in (-6,0,6):
            self.line(64+offset,51,64+offset,77,w=2)
            self.line(51,64+offset,77,64+offset,w=2)

    def steps(self) -> None:
        for i in range(8):
            x=16+2.72*i
            self.line(64-x,52+i*5.58,64+x,52+i*5.58,w=3)
        self.arc(64,47,12,180,360)
        for s in (-1,1):
            self.line(64+s*23,44,64+s*39,79,w=4)
            self.line(64+s*17,36,64+s*21,31,w=2)
            self.line(64+s*11,52,64+s*21,90,w=2)

    def teaching(self) -> None:
        self.loop(44,34,40,54)
        self.bar(43,41,85,44)
        self.loop(56,66,16,24)
        for s in (-1,1):
            x=64+s*33
            self.line(x,88,x,51,64+s*19,51)
            for y in (57,67,77):
                self.line(x,y,x-s*14,y)
        for y in (48,57):
            self.windows(y,3)
        self.bar(26,87,102,90)
        self.bar(38,93,90,95)

    def reading(self) -> None:
        for x in (44,52,76,84):
            self.bar(x-2,38,x+2,52)
        self.bar(37,34,91,38)
        self.line(59,38,59,55,64,51,69,55,69,38)
        self.book(90)

    def offices(self) -> None:
        for x in (32,41,87,96):
            self.bar(x-1,49,x+1,85)
        for i in range(4):
            y=41+i*13
            self.line(29,y,43,y+4,55,y+6,73,y+6,85,y+4,99,y,w=4)
            if i<3:
                for x in (49,57,65,73,81):
                    self.line(x,y+6,x,y+13,w=2)
        self.line(28,86,100,86,w=3)
        self.bar(51,91,77,94)

    def galton(self) -> None:
        self.line(46,32,55,40,55,45,31,75,31,91,97,91,97,75,73,45,73,40,82,32)
        for i in range(5):
            for j in range(i+1):
                self.spot(64+(j-i/2)*9,44+i*6.9,2.14)
        self.spot(67,31,3)
        self.spot(59,36,2.5)
        for i,h in enumerate((4,7,11,15,11,7,4)):
            x=64+(i-3)*8
            self.bar(x-2.5,90-h,x+2.5,90)

    def justice(self) -> None:
        self.line(33,49,64,42,95,49,w=4)
        self.line(64,43,64,86,w=5)
        self.spot(64,36,5)
        for x in (40,88):
            self.line(x-14,70,x,48,x+14,70)
            self.cut(x-15,69,x+15,69,x+10,76,x+4,79,x-4,79,x-10,76)
        self.bar(53,83,75,87)
        self.bar(46,89,82,93)

    def industry(self) -> None:
        self.line(30,84,30,58,48,68,48,58,66,68,66,58,83,68,83,36,
                  92,36,95,84,30,84,w=3)
        for x in (40,53,66,79):
            self.bar(x-3,73,x+3,78)
        self.line(88,32,76,32,68,39,56,39,48,34,40,34)
        self.line(71,46,63,49,56,49,43,44,w=2)
        self.line(37,91,89,91,w=3)

    def running(self) -> None:
        self.loop(24,43,80,46,23)
        self.loop(30,49,68,34,17,2)
        self.loop(35,54,58,24,12,2)
        self.line(53,54,53,77,79,77,79,54,w=2)
        self.arc(65,66,8)
        for x in (45,75):
            self.line(x,43,x,54)

    def rain(self) -> None:
        self.arc(64,75,36,180,360,w=4)
        self.arc(64,75,30,180,360,w=2)
        self.line(28,75,28,86,100,86,100,75)
        self.ball(64,67,13)
        for x in (25,34,95,104):
            y=51-abs(x-64)*.36
            self.line(x+1,y,x-2,y+8,w=3)

    def pavilion(self) -> None:
        self.line(25,80,44,74,63,75,86,82,103,79)
        self.line(33,90,47,84,67,85,77,91,89,91,w=2)
        for x in (46,52,76,82):
            self.line(x,53,x,75,w=3)
        self.line(64,30,64,37,w=4)
        self.cut(32,44,42,48,52,44,64,34,76,44,86,48,96,44,88,54,40,54)
        self.line(41,59,87,59)
        self.line(46,70,57,70)

    def mallard(self) -> None:
        self.spot(80,46,13)
        self.spot(84,43,2.47,0)
        self.cut(91,44,104,49,103,52,90,52)
        self.line(30,56,47,62,61,55,73,54,80,56,89,64,88,72,81,79,50,79,37,71,30,56)
        self.line(46,63,55,69,66,69,72,64,w=4)
        self.line(70,52,76,58,85,60,89,56,ink=0,w=3)
        self.ripples(85)

    def planks(self) -> None:
        for i in range(6):
            r=10+2.85*i
            self.line(64-r,51+i*7,64+r,51+i*7,w=3)
        for s in (-1,1):
            self.line(64+10*s,49,64+28*s,92)
            self.line(64+13*s,34,64+36*s,62)
            for j in range(3):
                x=64+s*(14+10*j)
                self.line(x,30+12*j,x,51+14*j,w=4)
        self.spot(64,38,7)

    def waterside(self) -> None:
        self.line(30,45,98,45,91,54,37,54,30,45,w=3)
        self.bar(35,39,93,42)
        for x in (38,49,80,91):
            self.line(x,55,x,76)
        self.loop(57,59,14,17)
        self.bar(30,74,98,78)
        for x in (43,85):
            self.line(x,78,x,84)
        self.ripples(84)

    def laundry(self) -> None:
        self.line(23,43,47,47,72,48,104,42)
        for x in (29,99):
            self.line(x,36,x,85,w=4)
        self.line(44,48,39,57,32,64,41,71,46,65,46,85,70,85,70,65,75,69,
                  81,61,72,53,69,48,w=3)
        self.arc(57,47,8,0,180)
        self.line(53,63,62,63,56,76,w=4)
        self.cut(83,49,93,48,94,66,87,76,79,71,85,63)

    def steamer(self) -> None:
        self.loop(31,57,66,29,6)
        self.line(31,71,97,71,w=4)
        self.line(40,90,88,90,w=3)
        for x in (42,64,86):
            self.arc(x,57,10,180,360)
            self.line(x,31,x-3,36,x+3,41,w=2)
        for x in (40,52,64,76,88):
            self.bar(x-2,62,x+2,66)
            self.bar(x-2,76,x+2,81)

    def pennants(self) -> None:
        self.line(22,46,52,38,78,40,104,52)
        self.line(21,67,54,76,76,74,106,61,w=2)
        for x,y in ((29,44),(48,39),(67,39),(86,44),(32,70),(52,76),(72,74),(90,66)):
            self.cut(x,y-1,x+13,y-1,x+6,y+16)
        self.spot(64,62,3.2)

    def evening(self) -> None:
        self.spot(68,45,16)
        self.spot(74,39,14,0)
        for x,y in ((38,41),(94,55),(63,73)):
            self.cut(x-5,y,x-1,y-2,x,y-6,x+2,y-1,x+6,y,x+2,y+1,x,y+5,x-1,y+2)
        for x,h in ((29,13),(40,18),(82,10),(93,8)):
            self.loop(x,78-h,8,h)
        self.ripples(82)

    def engrave(self, key: str) -> Image.Image:
        dies={
            "LongdongGate":self.entrance, "Mango":self.mango, "Plaza":self.sunburst,
            "Steps":self.steps, "Teaching":self.teaching, "Reading":self.reading,
            "Office":self.offices, "Science":self.galton, "LabC1":self.justice,
            "Management":self.industry, "Track":self.running, "RainHall":self.rain,
            "Hill":self.pavilion, "Dongping":self.mallard, "Planks":self.planks,
            "Waterside":self.waterside, "DormA":self.laundry, "Inside":self.steamer,
            "Student":self.pennants, "Dongting":self.evening,
        }
        dies[key]()
        return self.page
