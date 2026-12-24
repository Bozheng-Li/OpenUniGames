"""Twenty original stamp dies for the walk from the north gate to the bay."""
from math import cos, sin, tau

from PIL import Image

from campus_seals import _Die


class JieyangDie(_Die):
    def gate(self) -> None:
        self.cut(24, 46, 39, 37, 89, 37, 104, 46, 104, 51, 24, 51)
        self.d.ellipse(self.points((42, 40, 86, 46)), 0)
        for x in (32, 42, 86, 96):
            self.bar(x-2, 51, x+2, 79)
        self.bar(28, 80, 100, 83)
        self.cut(46, 81, 49, 65, 79, 65, 82, 81)
        for i in range(6):
            x = 53+4*i
            self.bar(x, 69, x+1.8, 75, 0)
        self.line(43, 88, 85, 88, w=2)

    def luggage(self) -> None:
        for x, y in ((48, 46), (79, 55)):
            self.loop(x-12, y, 24, 35, 4)
            self.loop(x-5, y-10, 10, 12, 2)
            for side in (-1, 1):
                self.line(x+side*5, y+7, x+side*5, y+27, w=2)
                self.spot(x+side*7, y+37, 2.7)
        self.cut(83, 33, 86, 39, 92, 42, 86, 44, 83, 50, 80, 44, 74, 42, 80, 39)

    def brook(self) -> None:
        for j in range(3):
            self.line(64+j*6, 34, 48+j*7, 45, 46+j*7, 51, 51+j*7, 57,
                      74+j*7, 65, 77+j*7, 71, 71+j*7, 78, 43+j*10, 91, w=2+j*.4)
        for x, y, r in ((42, 71, 6), (86, 49, 4)):
            for j in range(5):
                t = j*tau/5
                self.spot(x+r*cos(t), y+r*sin(t), r*.64)

    def frame(self) -> None:
        self.loop(50, 31, 28, 57)
        for x in (56, 72):
            self.line(x, 33, x, 86, w=2)
        for j in range(3):
            y = 47+j*10
            self.line(56, y, 72, y+10, 56, y+10, 72, y, w=2)
        self.spot(64, 40, 4)
        self.bar(55, 77, 73, 87)
        self.bar(32, 86, 96, 89)
        self.line(42, 94, 86, 94, w=2)

    def boat(self) -> None:
        self.line(27, 64, 50, 75, 78, 75, 101, 64, 27, 64)
        self.line(47, 68, 81, 68, w=2)
        for side in (-1, 1):
            self.line(64-11*side, 61, 64+21*side, 38)
            self.cut(64+12*side, 40, 64+21*side, 32, 64+27*side, 39, 64+17*side, 46)
        self.ripples(81)

    def stacks(self) -> None:
        self.d.ellipse(self.points((38, 33, 90, 45)), 255)
        self.d.ellipse(self.points((52, 36, 76, 41)), 0)
        self.line(39, 39, 39, 49, 54, 51, 74, 51, 89, 49, 89, 39)
        for j in range(3):
            x, y = 36-j*3, 54+j*10
            self.bar(x, y, 60, y+6)
            self.bar(68, y, 128-x, y+6)
        self.line(35, 81, 35, 89, 93, 89, 93, 81)
        self.bar(57, 83, 71, 89)

    def bay(self) -> None:
        self.arc(41, 48, 8)
        self.line(69, 33, 69, 75)
        self.cut(64, 37, 64, 68, 36, 68)
        self.cut(74, 45, 74, 68, 93, 68)
        self.cut(30, 72, 98, 72, 87, 79, 41, 79)
        self.ripples(84)

    def robot(self) -> None:
        self.bar(33, 85, 75, 89)
        self.line(40, 84, 40, 76, 69, 76, 69, 84)
        self.line(54, 74, 40, 54, 64, 38, 88, 50, w=7)
        for x, y in ((54, 70), (40, 54), (64, 38), (88, 50)):
            self.spot(x, y, 7)
            self.spot(x, y, 3, 0)
        self.line(81, 69, 78, 65, 83, 58, 93, 58, 98, 65, 95, 69)
        self.line(82, 76, 94, 76, 92, 86, 84, 86, 82, 76, w=2)

    def stone(self) -> None:
        self.line(28, 78, 35, 58, 57, 45, 82, 47, 99, 78, 28, 78, w=4)
        self.cut(28, 78, 36, 58, 57, 45, 43, 64, 50, 78)
        self.cut(80, 46, 77, 53, 96, 78)
        for i in range(4):
            self.bar(54+7*i, 60, 58+7*i, 68)
        self.line(26, 85, 102, 85)
        self.line(46, 92, 82, 92, w=2)
        self.arc(64, 47, 13, 190, 340)

    def tea(self) -> None:
        self.loop(42, 43, 42, 26, 12)
        self.arc(86, 52, 10, 238, 122)
        self.line(43, 50, 28, 43, 36, 59, 44, 63)
        self.bar(47, 39, 80, 42)
        self.spot(63, 36, 4)
        self.line(48, 60, 78, 60, w=2)
        for x, y in ((42, 75), (64, 82), (86, 75)):
            self.line(x-8, y, x+8, y, x+5, y+9, x-5, y+9, x-8, y)

    def lotus(self) -> None:
        for side in (-1, 1):
            self.line(64, 73, 64, 58, 64+side*7, 47, 64, 33, 64-side*7, 47)
            self.line(64, 73, 64+side*18, 63, 64+side*24, 42, 64+side*8, 51, 64, 73)
            self.line(64, 73, 64+side*25, 71, 64+side*37, 55, 64+side*20, 56)
        self.line(64, 74, 64, 83)
        self.ripples(82)

    def rover(self) -> None:
        self.loop(31, 58, 66, 16, 5)
        self.loop(43, 43, 33, 16, 4)
        self.line(73, 44, 83, 34)
        self.spot(85, 32, 3)
        for x in (51, 65):
            self.spot(x, 51, 3)
        for x in (43, 64, 85):
            self.arc(x, 80, 9)
            self.spot(x, 80, 3)
        self.line(37, 91, 91, 91, w=2)

    def noodles(self) -> None:
        self.line(28, 63, 99, 63, 90, 78, 78, 84, 50, 84, 38, 78, 28, 63)
        self.line(37, 71, 91, 71, w=2)
        self.bar(48, 86, 80, 89)
        for j in range(2):
            self.line(47, 50+5*j, 91+j*3, 33+6*j)
        for j in range(3):
            x = 53+j*6
            self.line(x, 48-2*j, x-2, 53, x+1, 58, x, 62, w=2)
        self.line(36, 55, 38, 49, 35, 44, 38, 39, w=2)

    def shirts(self) -> None:
        self.line(26, 41, 46, 45, 64, 46, 82, 45, 102, 41)
        for x in (52, 76):
            self.bar(x-2, 40, x+2, 51)
        self.line(51, 48, 59, 53, 69, 53, 77, 48, 95, 61, 86, 71, 79, 66,
                  79, 88, 49, 88, 49, 66, 42, 71, 33, 61, 51, 48)
        self.line(58, 62, 69, 62, 62, 79, w=4)

    def stage(self) -> None:
        self.bar(31, 39, 97, 43)
        for side in (-1, 1):
            x = 64+side*30
            self.cut(x, 43, x-side*19, 43, x-side*16, 55, x-side*6, 67,
                     x-side*14, 83, x, 83)
            self.line(x-side*2, 70, x-side*8, 68, w=2, ink=0)
        self.cut(64, 49, 67, 57, 76, 58, 69, 64, 71, 73, 64, 68, 57, 73,
                 59, 64, 52, 58, 61, 57)
        self.bar(28, 86, 100, 89)

    def lanes(self) -> None:
        for j in range(3):
            self.loop(26+6*j, 38+6*j, 76-12*j, 52-12*j, 26-6*j, 3)
        self.line(54, 38, 54, 50)
        self.line(78, 78, 78, 90)
        self.line(64, 50, 64, 78, w=2)
        self.arc(64, 64, 7, w=2)

    def omelette(self) -> None:
        self.d.ellipse(self.points((27, 46, 101, 90)), 255)
        self.d.ellipse(self.points((31, 49, 97, 85)), 0)
        self.cut(39, 66, 45, 58, 54, 59, 61, 53, 72, 55, 77, 60, 87, 63, 89, 70,
                 80, 73, 76, 79, 62, 77, 56, 80, 47, 73, 39, 74)
        for x, y in ((48, 67), (59, 63), (57, 71), (68, 70), (79, 66)):
            self.spot(x, y, 2.7, 0)
        for j in range(2):
            self.line(60+j*8, 57, 85+j*10, 30+j*6)
            self.line(60+j*8, 57, 57+j*8, 60, w=2, ink=0)

    def rice(self) -> None:
        self.line(51, 94, 56, 74, 65, 57, 82, 37)
        self.cut(55, 77, 40, 63, 37, 45, 49, 59)
        self.cut(55, 84, 77, 68, 96, 66, 78, 77)
        for j in range(4):
            x, y = 58+j*6, 56-j*7
            self.cut(x, y, x-6, y-5, x-4, y-14, x+2, y-8)
            self.cut(x+7, y+6, x+15, y+7, x+21, y+2, x+12, y+1)

    def engrave(self, key: str) -> Image.Image:
        match key:
            case "JieyangGate":
                self.gate()
            case "Lawn":
                self.luggage()
            case "Brook":
                self.brook()
            case "WhiteTower":
                self.frame()
            case "NorthLanding":
                self.boat()
            case "BookSteps":
                self.book(68)
                for j in range(4):
                    self.line(41-3*j, 76+5*j, 87+3*j, 76+5*j)
            case "RoundLibrary":
                self.stacks()
            case "SeaView":
                self.bay()
            case "JLab1":
                self.robot()
            case "WestStone":
                self.stone()
            case "Exchange":
                self.tea()
            case "Causeway":
                self.lotus()
            case "Workshop":
                self.rover()
            case "WestMeal":
                self.noodles()
            case "WestHall2":
                self.shirts()
            case "JTheatre":
                self.stage()
            case "Track":
                self.lanes()
            case "Aotou":
                self.book(88)
                self.line(64, 60, 64, 48, 74, 40)
                self.spot(77, 38, 5)
            case "EastMeal":
                self.omelette()
            case "Rice":
                self.rice()
            case _:
                raise ValueError("Missing seal for "+key)
        return self.page
