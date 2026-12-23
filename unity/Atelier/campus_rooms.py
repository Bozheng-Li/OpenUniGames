"""Small interior editions. Every table, chair and shelf has a matching footprint."""
from __future__ import annotations

from math import ceil, cos, radians, sin
from random import Random

from campus_plan import Plot
from campus_facades import BASE, WALL
from campus_sport import basket
from campus_life import service, reading_room, lesson, score_sheet, exhibition
from campus_lobbies import hall
from campus_seminars import BINDING
from craft import Book, Part, CREAM, PALE, SHADOW, CORE, RED, CUT, TEAL, GOLD, NAVY, INK, KRAFT, tint
from fixtures import open_book, table_lamp
from garden import blossom, tuft, CANOPY
from joinery import SPINES, wall
from north_stock import CHAIR, DESK


class Room:
    """Author furniture in a local frame and keep the same frame for the solid cut."""

    def __init__(self, book: Book, site: Plot, parent: Part) -> None:
        self.book=book
        self.site=site
        self.p=book.part("Interior_"+site.id,(0,BASE,0),parent=parent)
        self.x=site.w/2-WALL
        self.z=site.d/2-WALL
        self.rng=Random(sum(map(ord,site.id)))
        self.frame=(0,0,0)

    def turn(self, x: float, z: float, yaw: float=0):
        self.frame=x,z,yaw
        self.p.local((x,0,z),(0,yaw,0))

    def solid(self, dx: float, dz: float, w: float, d: float, h: float, role="Wall", y=0.0):
        x,z,yaw=self.frame
        a=radians(yaw)
        return self.book.block((x+cos(a)*dx+sin(a)*dz,y,z-sin(a)*dx+cos(a)*dz),w,d,h,yaw,role,self.p)

    def mat(self) -> None:
        p=self.p
        w,d=2*self.x-.084,2*self.z-.084
        p.slab((0,.004,0),(w,.007,d),"f8e0b6","Kraft",CORE)
        self.book.block((0,0,0),w,d,.008,role="Deck",parent=p)
        for i in range(1,ceil(w/1.15)):
            p.slab((1.15*i-w/2,.009,0),(.011,.002,d),"e1bc87")
        for side in (-1,1):
            p.slab((side*(self.x-.098),.022,0),(.07,.021,d),KRAFT)
        stripe=1.63 if self.site.form=="quad" else 1.28
        if self.site.room!="basket":
            p.slab((0,.015,0),(stripe,.009,d),BINDING.get(self.site.id,"3a8984"),"Book",CORE)
            for side in (-1,1):
                p.slab(((stripe*.5-.072)*side,.021,0),(.022,.002,d),GOLD)
        if self.site.form in ("quad","museum"):
            return
        n=max(1,ceil(d/4))
        height = 4.56 if self.site.form=="portal" else 5.85 if self.site.room=="basket" else 3.39
        for i in range(n):
            for side in (-1,1):
                x=side*w*.254
                z=d*((i+.5)/n-.5)
                p.slab((x,height,z),(1.27,.069,.32),TEAL,"Kraft",CORE)
                p.slab((x,height-.079,z),(1.09,.086,.247),"fff6bd","Lamplight",CUT)
                for sign in (-1,1):
                    p.rod((x+.42*sign,height+.027,z),(x+.42*sign,height+.181,z),.022,NAVY,n=5)

    def shelf(self, x: float, z: float, width: float, yaw: float=0, rows: int=5) -> None:
        p=self.p
        self.turn(x,z,yaw)
        height=.118+.38*rows
        self.solid(0,0,width,.401,height)
        p.slab((0,height*.5,.174),(width,height,.052),SHADOW,"Kraft",CORE)
        for sign in (-1,1):
            p.slab((sign*(width-.059)/2,height*.5,-.026),(.057,height,.348),KRAFT,"Kraft",CORE)
        for i in range(rows+1):
            y=i*.38+.073
            p.slab((0,y,-.026),(width-.126,.054,.348),"b46d47","Kraft",CUT)
            if i==rows:
                break
            edge=-width/2+.083
            while edge+.153<width/2:
                w=self.rng.uniform(.063,.157)
                h=self.rng.uniform(.215,.329)
                dye=self.rng.choice(SPINES)
                p.slab((edge+w/2,y+.027+h/2,-.021),(w-.006,h,.257),dye,"Book",tint(dye,.22))
                p.slab((edge+w/2,y+.073,-.153),(w-.012,.021,.006),CUT)
                edge+=w
                if self.rng.random()<.115:
                    edge+=.087

    def chair(self, x: float, z: float, yaw=0) -> None:
        self.turn(x,z,yaw)
        p=self.p
        self.solid(0,.02,.49,.526,.91,"Seat")
        p.slab((0,CHAIR-.027,0),(.49,.054,.49),BINDING.get(self.site.id,TEAL),"Kraft",CUT)
        for u in (-1,1):
            for v in (-1,1):
                p.rod((u*.207,0,v*.204),(u*.18,CHAIR-.052,v*.181),.031,NAVY,n=5)
            p.beam((u*.184,CHAIR,.195),(u*.184,.92,.252),.045,KRAFT)
        p.slab((0,.838,.251),(.474,.154,.052),BINDING.get(self.site.id,"68b0a0"),"Kraft",CUT)

    def table(self, x: float, z: float, width: float, kind: str) -> None:
        self.turn(x,z)
        p=self.p
        depth=.81 if kind in ("desk","screen") else 1.03
        self.solid(0,0,width,depth,DESK,"Table")
        p.slab((0,DESK-.052,0),(width,.103,depth),"d79451","Kraft",SHADOW)
        for side in (-1,1):
            for end in (-1,1):
                dx,dz=side*(width*.5-.115),end*(depth*.5-.109)
                p.rod((dx,0,dz),(dx,DESK-.103,dz),.049,NAVY,n=6)
        if kind=="dining":
            for k in (-1,1):
                dx=width*k*.217
                p.slab((dx,DESK+.022,0),(.647,.042,.506),TEAL,"Card",CUT)
                p.rod((dx,DESK+.041,0),(dx,DESK+.201,0),.088,CREAM,"Card",9,.179)
                p.disc((dx,DESK+.206,0),.164,.006,"e4a039",n=12)
                for t in (0,1):
                    p.beam((dx-.27+.041*t,DESK+.059,-.208),(dx-.23+.041*t,DESK+.059,.178),.017,SHADOW)
        elif kind=="screen":
            p.slab((0,DESK+.27,.178),(.726,.526,.067),NAVY,"Card",CORE)
            p.slab((0,DESK+.29,.134),(.632,.39,.012),"6bcadb","Window",CUT)
            p.slab((0,DESK+.021,-.14),(.621,.039,.247),INK)
            for i in range(4):
                p.slab((-.138+i*.027,DESK+.221+i*.048,.123),(.256,.023,.008),CUT)
        else:
            before=p.frame
            p.local((x-width*.117,DESK,z),(0,-12,0))
            open_book(p,.55,RED,False)
            if kind=="lamp":
                p.local((x+width*.274,DESK,z+.065))
                table_lamp(p)
            p.frame=before

    def library(self):
        x,z=self.x,self.z
        spacing=3.51
        count=max(1,int(2*(z-.622)/spacing))
        for side in (-1,1):
            for i in range(count):
                a=(2*z-1.22)*((i+.5)/count-.5)
                self.shelf((x-.33)*side,a,min(2.98,(2*z-1.22)/count-.17),90*side)
            if self.site.form=="portal":
                for n in range(3):
                    self.shelf(side*(x-3.28),n*4.8-4.8,3.35,side*90,4)
                for n in (-1,1):
                    self.shelf(side*6.6,n*(z-.3),3.12,180 if n<0 else 0)
            offset=x*.464
            for j in range(max(1,int((2*z-1.9)/4.68))):
                zz=(j-(int((2*z-1.9)/4.68)-1)/2)*4.68
                self.table(offset*side,zz,min(2.88,x*.366),"lamp")
                self.chair(offset*side,zz-.983,180)
                self.chair(offset*side,zz+.983)

    def classroom(self):
        x,z=self.x,self.z
        p=self.p
        wide=self.site.form=="quad"
        self.turn(0,0)
        for side in (-1,1):
            centre=side*(x-2.05 if wide else max(1.96,x*.53))
            width=min(2.8,x*.59)
            wall(p,centre,1.488,z-.093,width,1.366,.069,NAVY,edge=KRAFT)
            count=max(1,int((z*2-2)/2.36))
            for i in range(count):
                depth=2.36*(i-(count-1)/2)+.27
                self.table(centre,depth,min(1.864,width),
                           "screen" if self.site.room=="studio" else "desk")
                self.chair(centre,depth-.865,180)
            self.turn(0,0)

    def lounge(self):
        x,z=self.x,self.z
        self.shelf(-x+2.183,z-.294,3.517,rows=4)
        self.shelf(x-2.183,z-.294,3.517,rows=4)
        for side in (-1,1):
            xx=side*(x*.48)
            self.table(xx,0,2.376,"dining" if self.site.id == "House7" else "lamp")
            self.chair(xx,-.931,180)
            self.chair(xx,.931)
            self.turn(side*(x-.71),-z+.723)
            self.p.rod((0,0,0),(0,.642,0),.247,RED,n=8,top=.328)
            # Keep the rosette over the pot rim. The outdoor shrub used here
            # before overhung the reading aisle at the height of the hood.
            tuft(self.p,(0,.619,0),.336,CANOPY,11,8)
            self.solid(0,0,.573,.573,.956,"Planter")

    def canteen(self):
        x,z=self.x,self.z
        p=self.p
        self.turn(0,0)
        service(self)
        if z>3:
            for sign in (-1,1):
                xx=x*.558*sign
                for i in range(max(1,int((2*z-1.94)/3.23))):
                    zz=-z+1.51+3.23*i
                    self.table(xx,zz,min(2.45,x*.672),"dining")
                    self.chair(xx,zz-.971,180)
                    self.chair(xx,zz+.971)

    def gym(self):
        x,z=self.x,self.z
        p=self.p
        for j in range(ceil(x)):
            a=(j+.5)*2*x/ceil(x)-x
            p.slab((a,.022,0),(2*x/ceil(x)-.014,.024,z*2-.043),
                   ("edb973","e5a761")[j%2],"Kraft",CORE)
        for side in (-1,1):
            p.slab((side*(x-.73),.041,0),(.063,.01,z*2-1.42),CREAM)
            p.slab((0,.041,side*(z-.71)),(x*2-1.46,.01,.063),CREAM)
        p.ring((0,.052,0),min(x,z)*.319,.059,.009,TEAL,n=28)
        p.slab((0,.048,0),(.061,.009,z*2-1.42),TEAL)
        for side in (-1,1):
            self.turn((x-.732)*side,0,90*side)
            basket(p,2.54)
            self.solid(0,.34,.49,.553,2.8)
        self.turn(0,0)
        n=ceil(z*2/2.8)
        for i in range(n):
            zz=z*2*((i+.5)/n-.5)
            p.beam((-x,5.16,zz),(x,5.16,zz),.086,NAVY)
            for side in (-1,1):
                p.beam((side*x,5.16,zz),(0,5.92,zz),.098,TEAL)
        self.book.block((0,0,0),x*2,z*2,.04,role="Deck",parent=p)



def gallery(room: Room) -> None:
    """Reprise the balance, boat and relief wall on the memory pages."""
    p=room.p
    back=room.z-.38
    p.slab((0,1.43,back),(5.38,2.86,.241),NAVY,"Kraft",CORE)
    room.solid(0,back,5.38,.241,2.86)
    room.solid(0,back-.179,5.33,.117,1.98,y=.16)
    for j in range(8):
        x=(j-3.5)*.582
        h=.96+sin(j*5)*.245
        p.cut([(x-.61,.16),(x-.39,h*.84),(x-.13,h*1.29),(x+.22,h+.316),(x+.61,.16)],
              back-.138-.012*j,.012,"78a8a5" if j%2 else TEAL,"Origami",GOLD)
    p.oval((.85,2.138,back-.21),.317,.317,.066,RED,"Book",n=24,edge=GOLD)
    for n in range(9):
        x=2.65*cos(n*.54)*.71
        y=1.349+.68*sin(n*.47)
        p.oval((x,y,back-.238),.047,.047,.018,GOLD,"Gold",n=8)
    for side in (-1,1):
        room.turn(side*3.49,-.596,side*-13)
        room.solid(0,0,2.44,1.187,2.304)
        room.solid(0,-.650,1.426,.12,.307,y=.5745)
        room.solid(0,0,2.512,1.234,.069,y=.9545)
        p.slab((0,.482,0),(2.44,.942,1.187),TEAL if side==1 else "944338","Book",CORE)
        p.slab((0,.989,0),(2.512,.069,1.234),CUT,"Card",KRAFT)
        p.slab((0,.72,-.606),(1.172,.244,.026),PALE,"Book",GOLD)
        for x in (-1.18,1.18):
            for z in (-.56,.56):
                p.rod((x,1.021,z),(x,2.266,z),.021,NAVY,n=6)
        p.slab((0,2.287,0),(2.436,.054,1.189),KRAFT,"Card",CORE)
        for z in (-.557,.557):
            p.face([(-1.18,1.023,z),(-1.18,2.267,z),(1.18,2.267,z),(1.18,1.023,z)],"d6efef","Tracing")
        for x in (-1.18,1.18):
            p.face([(x,1.023,-.557),(x,2.267,-.557),(x,2.267,.557),(x,1.023,.557)],"c8e9e8","Tracing")
        if side<0:
            p.stroke([(-1.01,1.86,0),(0,2.08,0),(1.01,1.86,0)],.061,SHADOW)
            for s in (-1,1):
                x=s*.732
                p.rod((x,1.024,0),(x,1.422,0),.21,KRAFT,"Kraft",9,.312)
                for k in range(4):
                    p.ring((x,1.062+k*.118,0),.233+.031*k,.033,.032,GOLD,"Kraft",n=9)
                for t in (-1,1):
                    p.beam((x,1.91,0),(x,1.418,t*.295),.027,NAVY)
        else:
            p.cut([(-.84,1.307),(-.5,1.032),(.586,1.032),(.906,1.33)],-.224,.451,"b84c29","Kraft",CUT)
            p.rod((0,1.29,0),(0,2.189,0),.026,SHADOW,n=6)
            for sign in (-1,1):
                p.cut([(.023*sign,1.386),(.023*sign,2.082),(.544*sign,1.418)],-.018,.031,
                      "fff0d3" if sign>0 else GOLD,"Origami",SHADOW)
    for side in (-1,1):
        room.turn(side*(room.x-.471),.68,90*side)
        room.solid(0,0,4.54,.212,2.86)
        p.slab((0,1.43,0),(4.54,2.86,.212),PALE,"Kraft",CORE)
        for j in range(3):
            x=(j-1)*1.36
            room.solid(x,-.1365,1.168,.061,1.969,y=.5525)
            p.slab((x,1.537,-.1275),(1.168,1.969,.043),("bb4a38",TEAL,NAVY)[j],"Card",CUT)
            p.oval((x,1.923,-.167),.274,.274,.018,GOLD,"Gold",n=18)
            for n in range(5):
                p.slab((x,1.328-n*.11,-.1575),(.83-.064*(n%3),.037,.017),CREAM)


def furnish(book: Book, site: Plot, root: Part) -> None:
    if not site.room:
        return
    room=Room(book,site,root)
    room.mat()
    if site.room=="stacks":
        room.library()
        reading_room(room)
    elif site.room in ("class","studio"):
        room.classroom()
        lesson(room)
    elif site.room=="exhibit":
        gallery(room)
        exhibition(room)
    elif site.room=="canteen":
        room.canteen()
    elif site.room in ("lounge","study"):
        room.lounge()
        hall(room)
    elif site.room=="basket":
        room.gym()
        score_sheet(room)
    else:
        raise ValueError(f"Unknown open room: {site.id}")
