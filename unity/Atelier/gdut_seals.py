"""Impressions for the twenty stops on the university town walk."""
from __future__ import annotations

from PIL import Image
from campus_seals import _Die


class GdutDie(_Die):
    def _gate(self) -> None:
        self.loop(28,40,72,11)
        for i in range(9):
            x=32+i*8
            self.line(x,40,x,50,w=2)
        for x in (34,43,52,73,93):
            self.bar(x-1.4,51,x+1.4,82)
        for i in range(3):
            self.line(50-i*5,77+5*i,70+i*5,77+5*i,w=2)
        self.cut(77,90,77,72,82,55,89,74,89,86,86,90)
        self.line(32,91,96,91,w=3)

    def _boat(self) -> None:
        self.line(37,72,62,40,84,68,37,60,60,75,93,62,w=3)
        self.cut(29,59,65,71,98,57,85,77,45,77)
        self.line(64,39,64,69,w=2)
        self.ripples()

    def _cube(self) -> None:
        self.loop(37,37,54,54)
        for row in range(5):
            for col in range(5):
                x,y=41+10*col,41+10*row
                if (row,col) not in ((0,1),(1,3),(2,0),(2,2),(3,4),(4,1)):
                    self.bar(x,y,x+6,y+6)
        self.bar(31,93,97,96)

    def _square(self) -> None:
        for r in (23,30,37,44):
            self.arc(64,51,r,26,154)
        self.arc(64,47,11,w=4)
        for x,y,u,v in ((64,26,64,32),(48,32,53,37),(80,32,75,37),(44,47,50,47),(78,47,84,47)):
            self.line(x,y,u,v,w=2)

    def _code(self) -> None:
        self.loop(30,39,68,44,5,4)
        self.bar(60,82,68,91)
        self.bar(45,91,83,94)
        self.line(53,52,43,61,53,70,w=4)
        self.line(75,52,85,61,75,70,w=4)
        self.line(68,48,60,74,w=3)

    def _caliper(self) -> None:
        self.loop(32,48,66,15)
        self.cut(34,48,34,34,44,43,44,75,36,89,34,89)
        self.bar(51,45,72,66)
        self.cut(53,45,61,35,61,89,59,89,53,75)
        self.bar(57,50,68,57,0)
        for i in range(4):
            x=76+5*i
            self.line(x,51,x,55+i%2*3,w=2)
        self.line(70,79,94,79,w=2)
        self.line(77,73,71,79,77,85,w=2)

    def _experiment(self) -> None:
        for i in range(5):
            x=29+i*14
            self.line(x,70,x+7,58,x+14,70)
        for x in (31,77):
            self.loop(x,73,20,9)
            self.loop(x+1,83,20,9)
        self.loop(53,38,22,18)
        self.line(54,39,63,47,74,39,w=2)
        self.bar(30,69,98,72)

    def _bell(self) -> None:
        self.arc(64,58,18,180,360,w=4)
        for d in (-1,1):
            self.line(64+d*16,55,64+d*18,69,64+d*25,79,64,79,w=4)
            self.arc(64,58,29,202 if d<0 else 312,228 if d<0 else 338,w=2)
        self.arc(64,81,9,0,180,w=4)
        self.spot(64,36,5)

    def _robot(self) -> None:
        self.loop(34,58,60,22,4,4)
        self.loop(47,43,34,17,4)
        self.line(64,43,64,35,72,35,w=2)
        self.spot(74,35,4)
        for x in (46,82):
            self.spot(x,82,10)
            self.spot(x,82,4,0)
        for x in (55,73):
            self.spot(x,51,3)
        self.line(47,67,58,67,61,73,67,63,71,68,81,68,w=2)

    def _stage(self) -> None:
        self.bar(32,40,96,45)
        for d in (-1,1):
            self.cut(64,45,64+9*d,57,64+23*d,66,64+16*d,89,64+31*d,89,64+31*d,45)
            self.line(64+24*d,49,64+29*d,60,w=2,ink=0)
        self.line(35,92,93,92,w=3)
        self.cut(64,57,67,66,76,67,69,73,72,82,64,77,56,82,59,73,52,67,61,66)

    def _arena(self) -> None:
        self.ball(54,50,16)
        self.line(92,38,92,75,w=4)
        self.bar(49,68,94,72)
        self.line(55,72,62,92,79,92,86,72)
        for x in (58,67,76):
            self.line(x,72,x+7,90,w=2)
            self.line(x+7,72,x,90,w=2)

    def _track(self) -> None:
        # A pair of running shoes crossing the line together.
        for x,y in ((45,39),(32,61)):
            self.line(x,y,x+7,y+4,x+14,y,x+27,y+10,x+42,y+13,x+43,y+19,x,y+19,x,y,w=3)
            self.line(x+16,y+6,x+19,y+3,w=2)
            self.line(x+21,y+10,x+24,y+7,w=2)
            self.line(x+4,y+14,x+36,y+14,w=2)
        self.line(36,88,91,88,w=3)
        self.line(85,65,85,81,w=3)
        self.line(91,62,91,81,w=3)

    def _wicket(self) -> None:
        for x in (41,51,61):
            self.bar(x-2,44,x+2,89)
        self.bar(36,37,66,41)
        self.line(32,89,92,89,w=4)
        self.arc(83,68,14,w=4)
        self.arc(98,57,19,103,173,w=2)
        self.line(73,43,89,49,w=2)
        self.line(75,35,94,43,w=2)

    def _rice_rolls(self) -> None:
        for y in (55,66,77):
            self.loop(36,y,53,11,5)
            self.spot(82,y+5,3)
        self.line(29,73,35,90,43,94,86,94,94,90,99,73)
        self.line(44,63,79,31,w=3)
        self.line(46,65,89,36,w=3)

    def _hanger(self) -> None:
        self.arc(64,46,10,170,450)
        self.line(64,55,64,61,31,78,31,83,97,83,97,78,64,61)
        self.line(47,83,47,93,81,93,81,83,w=4)
        self.line(39,42,46,42,w=2)
        self.line(82,42,89,42,w=2)

    def _canal(self) -> None:
        self.bar(28,61,100,66)
        self.line(29,45,99,45)
        for x in range(34,95,12):
            self.bar(x-2,41,x+2,62)
        for x in (38,90):
            self.bar(x-3,65,x+3,80)
        self.ripples()

    def _claypot(self) -> None:
        self.line(31,63,97,63,89,84,83,89,45,89,39,84,31,63,w=4)
        self.arc(64,76,28,212,328,w=4)
        self.loop(57,40,14,9,3)
        self.line(27,68,38,68,w=5)
        self.line(90,68,101,68,w=5)
        self.line(49,94,79,94,w=3)
        self.line(44,72,48,80,55,81,w=2)

    def _bicycle(self) -> None:
        for x in (41,86):
            self.arc(x,76,15)
            self.spot(x,76,3)
        self.line(41,76,55,51,75,51,62,76,41,76,55,51,62,76)
        self.line(86,76,71,41,84,41)
        self.line(55,51,51,43,w=2)
        self.bar(43,41,57,44)

    def _soup(self) -> None:
        self.arc(64,58,32,0,180,w=4)
        self.bar(32,58,96,62)
        self.bar(51,92,77,95)
        for i in (43,53,63):
            self.line(i,52,i+3,46,i,40,i+3,34,w=2)
        self.line(74,60,89,39,w=4)
        self.spot(90,39,5)
        self.line(41,70,87,70,w=2)
        for i in range(4):
            self.spot(52+i*8,77,2)

    def engrave(self, key: str) -> Image.Image:
        motifs={"SouthGate":self._gate, "Tuanjie":self._boat, "Cube":self._cube,
                "Diligence":self._square, "Eng1":self._code, "Eng3":self._caliper,
                "Lab2":self._experiment, "Teach1":self._bell, "Teach6":self.book,
                "Research":self._robot, "Culture":self._stage, "Track":self._track,
                "Arena":self._arena, "Cricket":self._wicket, "WestThree":self._rice_rolls,
                "WestHall":self._hanger, "Canal":self._canal, "EastTwo":self._claypot,
                "EastEight":self._bicycle, "EastOne":self._soup}
        motifs[key]()
        return self.page
