"""Twenty small impressions from the drawing studios to the North Garden."""
from __future__ import annotations

from math import cos, sin, tau

from PIL import Image
from campus_seals import _Die


class DongfengDie(_Die):
    def _portal(self) -> None:
        self.loop(39,36,50,13)
        for k in range(7):
            x=45+6*k
            self.bar(x,40,x+2,45)
        self.bar(24,51,104,56)
        for x in (31,77):
            self.loop(x,56,20,29)
            self.bar(x,64,x+19,67)
        self.line(52,83,56,73,60,83,64,73,68,83,72,73,76,83,w=2)
        self.line(30,88,98,88,w=4)

    def _banyan(self) -> None:
        for x,y,r in ((39,58,13),(54,47,15),(73,47,17),(88,57,13),(64,60,11)):
            self.spot(x,y,r)
        self.line(43,60,61,74,60,83,51,93,76,93,68,83,67,73,84,59,w=4)
        for x,h in ((34,9),(41,14),(48,8),(82,11),(90,8),(95,13)):
            self.line(x,64,x,64+h,w=2)
        self.line(33,93,95,93)

    def _truss(self) -> None:
        self.line(24,70,43,49,85,49,104,70,w=4)
        for i in range(3):
            x=33+21*i
            self.line(x,70,x+10.5,49,x+21,70,w=3)
        self.bar(25,69,103,74)
        for x in (37,84):
            self.bar(x,73,x+7,85)
            self.bar(x-5,85,x+12,88)

    def _racket(self) -> None:
        self.arc(70,55,23,w=4)
        self.line(48,56,46,78,67,77,w=3)
        self.line(48,76,34,90,w=6)
        for i in range(-2,3):
            a=i*6
            b=(17*17-a*a)**.5
            self.line(70+a,55-b,70+a,55+b,w=1.8)
            self.line(70-b,55+a,70+b,55+a,w=1.8)
        self.arc(84,85,10)
        self.arc(91,92,10,189,261,w=2)

    def _camera(self) -> None:
        for x in (47,71):
            self.arc(x,44,12,w=4)
            self.spot(x,44,3)
        self.loop(36,56,48,24,4,4)
        self.cut(84,65,99,56,99,79,84,71)
        self.line(48,93,58,80,71,93,w=4)
        self.line(45,65,59,65,w=3)

    def _press(self) -> None:
        self.loop(36,48,49,18,6,4)
        self.bar(34,70,98,75)
        for x in (39,76):
            self.line(x,48,x,36,w=3)
            self.bar(x-6,35,x+6,39)
            self.bar(x,65,x+4,84)
        self.arc(92,57,11)
        self.spot(92,57,3)
        self.line(52,76,46,92,72,92,78,76)
        for k in range(2):
            self.line(55,81+5*k,69,81+5*k,w=2)

    def _easel(self) -> None:
        self.loop(37,42,54,36,pen=4)
        self.cut(40,72,53,56,64,64,72,54,88,72)
        self.spot(61,51,4)
        self.line(30,79,98,79,w=4)
        self.line(56,42,59,33,69,33,72,42,w=3)
        for sign in (-1,1):
            self.line(64+sign*15,79,64+sign*20,93,w=4)

    def _model(self) -> None:
        self.line(29,63,64,82,99,63,99,72,64,92,29,72,29,63,w=3)
        self.line(33,61,33,49,45,43,57,49,57,66,45,72,45,54,33,49,45,54,57,49,w=3)
        self.line(61,66,61,38,72,32,85,38,85,66,72,74,72,45,61,38,72,45,85,38)
        for j in range(3):
            self.line(76,48+j*6,82,45+j*6,w=2)
        self.spot(94,50,6)
        self.line(94,53,94,60)

    def _pinup(self) -> None:
        self.line(24,44,104,44,w=4)
        for i in range(3):
            x=30+i*25
            y=50+i%2*5
            self.loop(x,y,19,31)
            self.line(x+8,39,x+8,y+5,w=4)
            self.line(x+4,y+18,x+9,y+11,x+15,y+18,w=2)
            self.line(x+4,y+23,x+14,y+23,w=2)

    def _seven(self) -> None:
        for x in (38,79):
            self.loop(x,31,11,57,5)
            self.bar(x+4,49,x+6,80)
            self.spot(x+5.5,39,1.8)
        self.bar(47,36,81,45)
        for x in (54,64,74):
            self.bar(x-3,39,x+3,42,0)
        for y in range(49,82,7):
            self.bar(49,y,79,y+3)
        for x in (27,91):
            self.loop(x,53,10,34)
            self.bar(x+2,65,x+8,68)
            self.bar(x+2,74,x+8,77)
        self.line(32,90,96,90,w=4)

    def _wheel(self) -> None:
        self.line(64,63,64,92,w=4)
        self.line(49,93,79,93,w=4)
        for k in range(12):
            t=tau*k/12
            x,y=cos(t),sin(t)
            self.cut(64+7*x,59+7*y,64+31*x,59+31*y,64+21*x-9*y,59+21*y+9*x)
        self.spot(64,59,5)

    def _chair(self) -> None:
        self.line(37,88,77,88,53,65,83,65,92,34,57,34,47,62,75,88,w=4)
        self.line(48,65,30,86,38,86,w=3)
        for i in range(4):
            self.line(60+7*i,39,54+7*i,59,w=2)

    def _flower(self) -> None:
        for i in range(5):
            t=tau*i/5
            x,y=sin(t),-cos(t)
            self.line(64+8*x,63+8*y,64+21*x-11*y,63+21*y+11*x,
                      64+32*x-6*y,63+32*y+6*x,64+29*x,63+29*y,
                      64+32*x+6*y,63+32*y-6*x,64+21*x+11*y,63+21*y-11*x,
                      64+8*x,63+8*y,w=3)
            self.line(64+9*x,63+9*y,64+21*x,63+21*y,w=2)
        self.spot(64,63,5)

    def _run(self) -> None:
        for i in range(3):
            self.loop(26+6*i,39+6*i,76-12*i,50-12*i,25-6*i)
        self.bar(58,62,91,66)
        self.line(50,58,50,82,w=3)

    def _crossing(self) -> None:
        for y in (47,57):
            self.line(24,y+19,45,y,83,y,104,y+19,w=4)
        for j in range(5):
            x=47+j*8.5
            self.line(x,47,x,58,w=2)
            self.spot(x,41+(j%2)*2,3)
        for x in (44,80):
            self.bar(x,57,x+4,84)
            self.bar(x-5,84,x+9,87)
        self.line(53,92,60,64,w=2)
        self.line(75,92,68,64,w=2)
        self.line(64,88,64,79,w=2)
        self.line(64,74,64,68,w=2)

    def _window(self) -> None:
        self.loop(36,35,56,53,pen=4)
        self.bar(62,36,66,87)
        self.bar(38,53,90,56)
        self.bar(29,87,99,92)
        self.spot(78,45,5)
        self.spot(81,43,4,0)
        self.line(42,78,56,66,60,73,76,62,87,75,w=3)

    def _curtain(self) -> None:
        self.line(29,85,29,43,64,34,99,43,99,85,w=4)
        self.line(30,47,98,47,w=3)
        for sign in (-1,1):
            x=64+34*sign
            self.cut(x,47,x-22*sign,47,x-17*sign,56,x-7*sign,65,x-14*sign,83,x,83)
            self.line(x,65,x-9*sign,65,w=2,ink=0)
        self.line(29,86,99,86,w=4)
        self.line(37,92,91,92,w=2)
        self.line(64,79,64,66,73,59,w=3)
        self.spot(74,58,4)

    def _steamer(self) -> None:
        self.loop(30,63,68,25,5)
        for j in range(2):
            self.bar(31,70+j*8,97,73+j*8)
        for i in range(3):
            x=44+20*i
            self.line(x-10,62,x-8,53,x-1,48,x+8,54,x+10,62)
            self.line(x-4,55,x-1,49,x+3,56,w=2)
            self.line(x-3,43,x+1,39,x-1,34,w=2)

    def _soup(self) -> None:
        self.arc(64,55,34,0,180,w=4)
        self.line(31,55,97,55,w=4)
        self.line(51,92,77,92,w=4)
        self.line(68,55,86,35,w=5)
        self.spot(87,35,4)
        for j in range(6):
            self.spot(44+j*8,65+j%2*6,2.6)
        self.line(47,48,43,42,49,35,w=2)
        self.line(58,48,54,42,60,35,w=2)

    def engrave(self, key: str) -> Image.Image:
        motifs={"SouthGate":self._portal,"Avenue":self._banyan,"Civil":self._truss,
                "Racquets":self._racket,"Cameras":self._camera,"Six":self._press,
                "Two":self._easel,"Four":self._model,"Crit":self._pinup,
                "Seven":self._seven,"Exhibit":self._wheel,"Library":self.book,
                "Five":self._chair,"Bauhinia":self._flower,"Track":self._run,
                "Crossing":self._crossing,"DormOne":self._window,"YouthHall":self._curtain,
                "CanteenOne":self._steamer,"CanteenTwo":self._soup}
        motifs[key]()
        return self.page
