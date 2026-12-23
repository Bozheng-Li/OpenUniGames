"""Economics and Management on the west side of the central loop.

The library keeps each façade, deck, access flight and moving didactic object as a named piece.
A front hinge above the foyer counter-rotates as the lower lintel rises on a second axis.
"""
from __future__ import annotations

from math import ceil,cos,sin,radians,atan2,degrees,tau
from random import Random
from craft import Book,Part,Vector,X,Y,Z,CREAM,INK,NAVY,TEAL,GOLD,PALE,CUT,SHADOW,CORE,KRAFT,SUN,RED,MINT,LEAF,tint,turn,arc
from fixtures import table_lamp,open_book,bicycle,handrail,bench
from joinery import stairs,arch,wall,arc_frame,glass,column,bookshelf,stool,SAND,PUTTY,SHUTTER,SILL,BLUE_GREY,WINDOWS
from garden import tuft,flower_bed,CANOPY,LEMON
from lettering import capitals
from xiasha import MEASURE as M

DECK=2*M["step"]
PITCH=M["storey"]
WALNUT="834834"
TILE="c78964"
SANDSTONE="e7b88a"
CREST="d05339"
BRICK="a95038"
INLAY="4d9d9a"
SAGE="698a82"
FOAM="f6f7dc"
BRONZE="b66e35"
OCEAN="225b72"


class Folio:
    def __init__(self,book: Book,depth: float,front: float):
        self.book=book
        self.base=Vector((0,DECK+PITCH,depth))
        self.hinge=book.part("Reveal",self.base)
        self.top=Vector((0,DECK+2*PITCH,front))
        self.counter=book.part("UpperFold",self.top-self.base,parent=self.hinge)

    def cut(self,name: str,upper: bool=False,at: tuple=(0,0,0)) -> Part:
        return self.book.part(name,Vector(at)-(self.top if upper else self.base),
                              parent=self.counter if upper else self.hinge)


def frame(p: Part,a: Vector,b: Vector,color: str,level: int,kind: str,reed: bool) -> None:
    width,yaw=arc_frame(p,a,b)
    y=DECK+PITCH*level
    seed=int(137*(a.x+2*b.z))+level*3
    count=max(1,round(width/1.72))
    bay=width/count
    for n in range(count):
        x=(n+.5)*bay-width*.5
        if kind=="fin":
            wall(p,x,y+1.219,.024,bay,2.395,.19,PUTTY,"Card",SILL)
            if bay>1.16:
                glass(p,bay*.36,1.941,x,y+1.248,-.035,seed+n,1,False,SHUTTER,level==0)
            p.slab((x-bay*.408,y+1.167,-.056),(.211,2.46,.389),color,"Corrugated",SAND)
            continue
        if kind=="porch":
            glass(p,bay-.049,2.132,x,y+1.221,.234,seed+n,3,True,BLUE_GREY,level==0)
            wall(p,x,y+.114,.146,bay,.254,.221,SAND,"Card",CUT)
            p.slab((x-bay*.438,y+1.229,-.146),(.198,2.493,.684),CREAM,"Card",SAND)
            p.slab((x-bay*.438,y+1.212,-.488),(.094,2.19,.035),SAND,"Kraft",CORE)
            p.beam((x-.57*bay,y+.73,-.324),(x+.55*bay,y+.73,-.324),.041,TEAL)
            continue
        pane=1.41 if kind=="staff" else 1.586
        if level==0:pane=1.71
        glass(p,bay-.246,pane,x,y+1.446,.097,seed+n,3,True,SHUTTER,level==0,.73)
        wall(p,x-bay*.5,y+1.207,-.025,.24,2.387,.27,color,"Card",PUTTY)
        wall(p,x,y+.345,.032,bay-.015,.679,.192,color,"Card",CORE)
        if level>0 and reed:
            p.slab((x,y+.852,-.054),(bay-.174,.068,.25),SILL,"Card",BRONZE)
        if kind=="staff" and level==0:
            p.slab((x,y+.335,-.032),(bay-.179,.192,.131),WALNUT,"Kraft")
    wall(p,0,y+2.349,-.085,width+.053,.272,.384,CREAM,"Card",SILL)
    wall(p,0,y+2.204,-.143,width+.067,.054,.362,color,"Kraft",SHADOW)
    if reed:
        wall(p,0,y+2.511,-.112,width+.116,.089,.212,CUT,"Card",CORE)
    p.local()


def edges(book: Book,p: Part,outline: list[tuple[float,float]],colors: tuple[str,...],level: int,kinds: list[str]) -> None:
    for i,(a,b) in enumerate(zip(outline,outline[1:]+outline[:1])):
        v,w=Vector((a[0],0,a[1])),Vector((b[0],0,b[1]))
        if kinds[i]=="gap":
            continue
        frame(p,v,w,colors[i%len(colors)],level,kinds[i],kinds[0]=="band")
        if level==0:
            width,yaw=arc_frame(p,v,w)
            p.local()
            book.block((v+w)*.5+Y*DECK,width+.03,.255,PITCH-.04,yaw)
        if i%2==0:
            column(p,v+Y*(DECK+PITCH*level),PITCH,.21,CREAM,False)


def entry(book: Book,hinges: Folio,front: float,rear: float,marquee: float,left: str,color: str) -> None:
    for back in (False,True):
        z,yaw=(rear,180) if back else (front,0)
        p=book.part("YardDoor" if back else "OpenDoor",(0,DECK,z),(0,yaw,0))
        for s in (-1,1):
            # Fixed glazed return and leaf folded in on its outer stile.
            x=1.247*s
            column(p,(x,.014,0),PITCH,.167,CUT)
            p.local((s*1.094,0,-.049),(0,-s*72,0))
            glass(p,.978,2.273,s*.489,1.186,-.014,22,1,False,OCEAN,True,.832)
            p.slab((s*.911,1.148,-.065),(.048,.426,.075),GOLD,"Gold")
            p.local()
            book.block((x,DECK,z),.234,.323,PITCH,role="Trunk")
        p.slab((0,2.389,.03),(2.46,.134,.187),NAVY,"Card",SAND)
    shade=hinges.cut("Address")
    shade.flat([(-2.661,front+.38),(-2.161,marquee+.19),(-1.69,marquee+.087),(1.68,marquee+.087),
                (2.166,marquee+.19),(2.64,front+.38)],DECK+2.52,.139,CREAM,"Card",CORE,SAND)
    for j in range(-5,6):
        shade.beam((j*.326,DECK+2.589,front+.32),(j*.331,DECK+2.589,marquee+.109),.056,color)
    w=2.417 if len(left)>7 else 1.794
    shade.cut([(-w,2.719),(w,2.719),(w+.061,2.792),(w+.061,3.163),(w-.062,3.232),
               (-w+.08,3.232),(-w-.061,3.174),(-w-.061,2.79)],marquee+.02,.171,color,"Kraft",GOLD)
    hinges.cut("Sign",False,(0,2.976,marquee))
    for s in (-1,1):
        shade.oval((s*(w-.055),2.946,marquee),.041,.041,.051,GOLD,"Gold",10)
        shade.beam((s*1.613,3.82,front+.139),(s*1.637,3.141,marquee+.084),.043,NAVY)
    for s in (-1,1):
        if s<0:
            r=front-2*M["tread"]
            at=(0,.015,r)
        else:
            at=(0,.015,rear+2*M["tread"])
        stairs(book,book.part("LowerFlight" if s<0 else "CourtyardFlight"),at,2.414,2,2*M["tread"]+.102,.29,0 if s<0 else 180,CUT,False)


def faculty_stair(book: Book,at: tuple[float,float,float],yaw: float,w: float,run: float,view: float) -> None:
    """Upper gallery stays on the first wall, so the player can look into a raised paper canopy."""
    q=Vector(at)
    stairs(book,book.part("InsideStair"),q,w,16,run,PITCH,yaw,PALE,True)
    m=turn(0,yaw,0)
    top=q+m@Vector((0,PITCH,run+.56))
    p=book.part("Balcony",top,(0,yaw,0))
    p.slab((0,-.066,0),(w+.084,.133,1.14),CREAM,"Corrugated",CORE)
    handrail(p,(-w*.51,0,.519),(w*.51,0,.519),.691,.948,BLUE_GREY)
    handrail(p,(view*w*.5,0,.521),(view*w*.5,0,-.511),.512,.946,TEAL)
    book.block(top-Y*.137,w+.091,1.18,.144,yaw,"Deck")
    book.block(top+m@Vector((0,0,.528)),w,.067,.984,yaw,"Rail")
    book.block(top+m@Vector((view*w*.5,0,0)),.091,1.03,.959,yaw,"Rail")


def tiles(p: Part,rows: int,columns: int,origin: tuple) -> None:
    x,y,z=origin
    for i in range(columns):
        for j in range(rows):
            p.slab((x+i*.657,y,z+j*.658),(.651,.012,.652),("f3d2b4","fae0c0","f4d6b4","f7dcbc")[(j+i*2)%4])


def abacus(book: Book) -> None:
    p=book.part("AccountDesk",(-2.857,DECK,.201))
    p.flat([(-1.246,-.54),(1.097,-.54),(1.268,-.311),(1.268,.347),(1.011,.583),(-1.244,.583)],M["desk"],.092,WALNUT,"Kraft",CORE)
    book.block((-2.857,DECK,.201),2.44,1.111,M["desk"],role="Table")
    for s in (-1,1):
        p.panel([(s*.919,0,.424),(s*.919,0,-.381),(s*1.081,.722,-.415),(s*1.081,.722,.403)],(.133,0,0),TILE,"Card",CORE)
    p.slab((0,.324,-.396),(2.01,.49,.098),CREST,"Card",SHADOW)
    capitals(p,"POST",(0,.36,-.455),.224,CUT)
    for n in range(3):
        p.slab((-.73+n*.077,.801+n*.044,.064),(.771,.04,.614),(RED,GOLD,TEAL)[n],"Book",PALE)
    lever=book.part("Exhibit",(-2.744,1.663,-.01))
    lever.slab((0,0,.091),(1.638,1.018,.082),FOAM,"Stationery",PUTTY)
    for s in (-1,1):
        lever.slab((.824*s,0,.027),(.081,1.104,.192),BRICK,"Kraft",SAND)
        lever.slab((0,.515*s,.018),(1.727,.084,.178),BRICK,"Kraft",SAND)
        lever.oval((.736*s,.135,-.127),.039,.039,.078,GOLD,"Gold",10)
    lever.slab((0,.139,-.041),(1.637,.088,.174),BRONZE,"Kraft",SAND)
    for k in range(9):
        x=(k-4)*.164
        lever.rod((x,-.478,-.019),(x,.477,-.019),.017,WALNUT,"Kraft",6)
        rail=book.part(f"Bead{k}",(x,0,-.019),parent=lever)
        for j in range(4):
            y=-.402+.111*j
            rail.rod((0,y-.044,0),(0,y+.004,0),.043,(SAGE,TEAL,RED)[k%3],"Origami",9,.078)
            rail.rod((0,y+.004,0),(0,y+.049,0),.078,(SAGE,TEAL,RED)[k%3],"Origami",9,.042)
        lever.disc((x,.366 if k%3 else .269,-.019),.073,.121,GOLD if k%3==1 else BRONZE,"Gold",10)


def city(book: Book) -> None:
    q=Vector((2.79,DECK,.791))
    p=book.part("CaseTable",q)
    for r,h,color in [(1.112,.112,BRICK),(.314,.709,WALNUT),(1.212,.766,SHUTTER),(1.211,.828,GOLD)]:
        p.disc((0,h-.041,0),r,.092 if r>.5 else .72,color,"Kraft",24,edge=CORE)
    book.block(q,2.127,2.121,.859,role="Table")
    plate=book.part("Exhibit",q+Y*.898)
    plate.disc((0,-.022,0),1.154,.075,"8cad74","Origami",32,edge=PUTTY)
    plate.ring((0,.028,0),1.019,.066,.025,CREAM,n=36)
    plate.disc((0,.02,0),.399,.027,"5ab7ba","Frost",22,.651)
    for n in range(10):
        a=tau*n/10
        x,z=.775*cos(a),.777*sin(a)
        plate.local((x,.019,z),(0,-degrees(a),0))
        h=.226+(n%3)*.092
        plate.slab((0,h*.5,0),(.26,h,.272),CUT,"Card",SAND)
        for s in (-1,1):
            plate.panel([(0,h+.131,-.173),(0,h+.131,.178),(.17*s,h,.178),(.17*s,h,-.173)],(0,-.035,0),RED if n%3 else TEAL,"Kraft",CORE)
            wall(plate,.066*s,h*.48,-.143,.062,h*.35,.026,OCEAN,"Cellophane")
        plate.local()
    p.rod((0,.863,0),(0,1.905,0),.043,BRONZE,n=6)
    p.cut([(0,1.94),(.397,1.84),(0,1.688)],0,.037,RED,"Origami",SILL)
    for i,a in enumerate([.623,1.551,2.54]):
        v=Vector((cos(a)*1.74,0,sin(a)*1.74))
        s=book.part(f"CaseChair{i}",q+v,(0,90-degrees(a),0))
        stool(s)
        book.block(q+v,.53,.53,.72,role="Seat")


def floor(book: Book,p: Part,shape: list[tuple[float,float]]) -> None:
    p.flat(shape,DECK,DECK+.044,CORE,"Corrugated",SAND)
    p.flat([(x*.992,z*.992) for x,z in shape],DECK+.004,.049,FOAM,"Card",TILE)
    # Clip walking surfaces to the footprint in narrow vertical strips.
    left,right=min(x for x,z in shape),max(x for x,z in shape)
    count=ceil((right-left)/.54)
    for j in range(count):
        step=(right-left)/count
        x=left+(j+.5)*step
        ends=sorted(a[1]+(x-a[0])/(b[0]-a[0])*(b[1]-a[1])
                    for a,b in zip(shape,shape[1:]+shape[:1]) if min(a[0],b[0])<=x<max(a[0],b[0]))
        for front,back in zip(ends[::2],ends[1::2],strict=True):
            book.block((x,0,(front+back)*.5),step+.01,back-front,DECK,role="Deck")


def textbooks(book: Book,x: float,z: float,w: float) -> None:
    shelf=book.part("Journals",(x,DECK,z))
    bookshelf(shelf,w,868,4)
    book.block((x,DECK,z),w,.561,2.24)
    for i in range(3):
        wall(shelf,-w*.346+i*w*.355,1.606,-.299,.391,.139,.031,(GOLD,CREST,SAGE)[i],"Kraft",CORE)
        capitals(shelf,str(2011+5*i),(-w*.346+i*w*.355,1.606,-.337),.076,CREAM)


import json as _json
from pathlib import Path as _LabelPath

_labels = _json.loads(_LabelPath(__file__).with_suffix(".zh.json").read_text(encoding="utf-8"))

def economy() -> None:
    book=Book("Economy")
    shape=[(-6.95,-3.46),(-5.68,-3.681),(-1.344,-2.97),(1.344,-2.97),
           (5.48,-1.85),(6.676,-1.19),(6.97,2.471),(5.834,3.35),(1.344,3.35),
           (-1.344,3.35),(-4.493,3.35),(-6.161,2.518)]
    hinges=Folio(book,3.35,-2.97)
    p=book.part("FanTile")
    floor(book,p,shape)
    tiles(p,7,7,(-1.979,DECK+.011,-1.723))
    for s in (-1,1):
        p.stroke([(s*.824,DECK+.023,-2.93),(s*.829,DECK+.023,-1.16),
                  (s*1.11,DECK+.023,-.82),(s*1.11,DECK+.023,1.93),(s*.865,DECK+.023,2.25),
                  (s*.865,DECK+.023,3.34)],.039,BRONZE,"Kraft",.026,Y)
    p.ring((0,DECK+.025,-.19),.787,.045,.019,BRICK,"Kraft",36)
    for i in range(7):
        y=.159+i*.098
        p.slab(((i-3)*.138,DECK+.024,-.161),(.084,.016,y),INLAY if i<4 else RED,"Card")
    for level in range(5):
        p=book.part("FanFoyer") if level==0 else hinges.cut(f"Fan{level+1}",level>1)
        styles=["band","band","staff","band","fin","staff","fin","staff","staff","staff","fin","fin"]
        if level==0:
            styles[2]=styles[8]="gap"
        edges(book,p,shape,(SANDSTONE,"f4d6ac",TILE,"f2d6b7","dfb286"),level,styles)
        if level>0:
            p.flat(shape,DECK+PITCH*level,.123,PUTTY,"Corrugated",CORE,CREAM)
            for edge in (1,3):
                a,b=[Vector((x,0,z)) for x,z in shape[edge:edge+2]]
                span,yaw=arc_frame(p,a,b)
                for j in range(4):
                    k=(j+.5)*span/4-span*.5
                    p.panel([(k-.061,level*PITCH+.959,.044),(k-.06,level*PITCH+2.593,.044),
                             (k+.111,level*PITCH+2.495,-.412),(k+.108,level*PITCH+1.017,-.413)],
                            (.056,0,0),FOAM,"Origami",BRONZE)
                p.slab((0,DECK+PITCH*level+.66,-.271),(span+.044,.075,.504),CREAM,"Card",CORE)
                p.local()
    roof=hinges.cut("NorthLight",True)
    h=DECK+PITCH*5
    roof.flat([(1.04*x,1.048*z) for x,z in shape],h+.129,.199,BLUE_GREY,"Corrugated",PUTTY)
    roof.flat(shape,h+.212,.089,"936853","Kraft",CORE)
    for i,(a,b) in enumerate(zip(shape,shape[1:]+shape[:1])):
        w,yaw=arc_frame(roof,Vector((a[0],h,a[1])),Vector((b[0],h,b[1])))
        roof.slab((0,.26,0),(w+.135,.217,.17),CREAM,"Card",CORE)
        roof.slab((0,.378,-.042),(w+.141,.047,.241),INLAY,"Kraft",SAND)
        roof.local()
    for i in range(8):
        q=Vector((-4.816+1.274*i,h+.222,.014+i*.089))
        roof.local(q,(0,-6,0))
        for s in (-1,1):
            roof.cut([(-.551,0),(.548,0),(.357,.511)],s*1.347,.064,CREAM,"Card",SAND)
        roof.panel([(-.577,.022,-1.348),(.36,.529,-1.348),(.36,.529,1.4),(-.577,.022,1.4)],
                   (0,-.037,0),OCEAN,"Frost",SILL)
        roof.panel([(.364,.532,-1.348),(.55,.022,-1.348),(.55,.022,1.4),(.364,.532,1.4)],
                   (0,-.049,0),SILL,"Kraft",CORE)
        for s in range(5):
            roof.beam((-.577,.047,-1.33+.679*s),(.364,.552,-1.33+.679*s),.048,CREAM)
        roof.local()
    # Pale tiled end and the green corner tablet visible in the faculty's entrance photograph.
    corner=hinges.cut("TiledCorner",True)
    for level in range(1,5):
        for i in range(4):
            for j in range(4):
                wall(corner,-6.581+i*.644,DECK+PITCH*level+.318+j*.625,-4.027,
                     .631,.612,.844,(PUTTY,CUT,SAND,"efd5ad")[(i*3+level+j)%4],"Card",SAND)
    wall(corner,-5.609,11.385,-4.131,2.227,.927,.117,OCEAN,"Card",SILL)
    wall(corner,-5.609,11.084,-4.146,2.227,.296,.118,BRONZE,"Kraft",SILL)
    capitals(corner,"SE",(-5.609,11.092,-4.169),.186,CUT)
    hinges.cut("FacultyName",True,(-5.61,11.521,-4.166))
    entry(book,hinges,-2.97,3.35,-4.186,_labels["label_1"],OCEAN)
    faculty_stair(book,(1.947,DECK,1.992),90,1.415,3.576,1)
    abacus(book)
    textbooks(book,-3.623,2.782,2.822)
    # An engraved graph from the window to an instrument panel folded from two sheets.
    q=book.part("Index",(-5.746,DECK,.316),(0,-83,0))
    wall(q,0,1.411,0,2.781,1.42,.094,TEAL,"Card",BRONZE)
    for j in range(10):
        height=.298+.377*(1+sin(j*.827))*.5+j*.037
        wall(q,-1.074+j*.237,.816+height*.5,-.064,.128,height,.071,(LEMON[3],CUT,INLAY)[j%3])
    q.stroke([(-1.088+j*.231,1.18+.447*(1+sin(j*.826))*.5+j*.041,-.114)
              for j in range(10)],.033,RED)
    book.block((-5.746,DECK,.316),2.781,.18,2.182,-83)
    porch=book.part("CornerReading",(4.48,DECK,-.517),(0,-19,0))
    bench(porch,WALNUT)
    book.block((4.48,DECK,-.517),1.866,.588,.891,-19,"Seat")
    for n,s in enumerate((-1,1)):
        bed=book.part(f"Garden{n}")
        at=(s*3.85,0,-4.43 if s<0 else -3.5)
        flower_bed(bed,at,1.145,.52,(SUN,CUT,RED),135+n,12)
        book.block(at,2.12,1,.48,role="Planter")
    book.save()



def business() -> None:
    book=Book("Business")
    shape=[(-7.167,-3.711),(-3.927,-3.711),(-3.119,-3.05),(-3.119,-1.08),
           (-1.344,-1.08),(1.344,-1.08),(4.893,-1.08),(4.893,-2.144),
           (7.181,-2.144),(7.181,2.915),(6.362,3.65),(1.344,3.65),
           (-1.344,3.65),(-6.687,3.65),(-7.167,2.917)]
    hinges=Folio(book,3.65,-1.08)
    p=book.part("GroundGallery")
    floor(book,p,shape)
    tiles(p,6,7,(-2,DECK+.011,-.537))
    for j in range(8):
        r=1.254-j*.15
        p.ring((0,DECK+.021,.684),r,.027,.014,TEAL if j%2 else TILE,"Card",32,30+j*21,192+j*21)
    for level in range(5):
        p=book.part("MainCorridor") if level==0 else hinges.cut(f"Corridor{level+1}",level>1)
        styles=["porch","fin","staff","staff","porch","staff","fin","fin","staff",
                "fin","staff","staff","staff","fin","staff"]
        if level==0:
            styles[4]=styles[11]="gap"
        colors=(CUT,SANDSTONE,SILL,"e8b887","de885c")
        edges(book,p,shape,colors,level,styles)
        if level>0:
            p.flat(shape,DECK+PITCH*level,.147,PUTTY,"Corrugated",SILL,PALE)
            y=DECK+PITCH*level
            if level in (2,4):
                p.flat([(-3.13,-1.011),(-3.13,-1.866),(-.832,-2.411),(.836,-2.411),
                        (4.899,-2.054),(4.899,-1.015)],y+.063,.161,FOAM,"Card",TILE)
                points=[(-3.131,y+.07,-1.849),(-.831,y+.07,-2.4),(.836,y+.07,-2.4),(4.899,y+.07,-2.039)]
                for a,b in zip(points,points[1:]):
                    handrail(p,a,b,.661,.904,INLAY)
            p.slab((5.66,y+1.27,-2.414),(.291,2.499,.571),BRICK,"Kraft",SILL)
            p.slab((6.774,y+1.268,-2.419),(.292,2.5,.557),BRICK,"Kraft",SILL)
    for side,xs in enumerate(((-5.545,),(-1.901,.0,1.901,3.803))):
        arches=book.part(f"Arcade{side}")
        z=-4.222 if not side else -2.904
        head=hinges.cut(f'ArcadeCrown{side}')
        for i,x in enumerate(xs):
            w=2.348 if not side else 1.73
            arches.local((x,0,z))
            for sidepost in (-1,1):
                wall(arches,sidepost*(w*.5+.091),1.031,0,.182,2.057,.224,FOAM,"Card",SILL)
                wall(arches,sidepost*(w*.5+.065),1.031,-.016,.041,2.057,.052,TEAL)
            head.local((x,0,z))
            arch(head,w,.636,2.014,0,CREAM,TEAL)
            head.slab((0,2.674,.171),(w+.195,.159,.602),CUT,"Corrugated",TILE)
            head.slab((0,2.792,.144),(w+.205,.075,.698),TILE,"Card",CORE)
            head.local()
            arches.local()
            if i==0:book.block((x-w*.5-.082,0,z+.102),.173,.221,2.712)
            book.block((x+w*.5+.089,0,z+.102),.171,.221,2.712)
    crown=hinges.cut("RoofGallery",True)
    h=DECK+5*PITCH
    crown.flat([(1.033*x,1.05*z) for x,z in shape],h+.096,.167,"975545","Kraft",CORE)
    crown.flat(shape,h+.162,.069,"689693","Card",SILL)
    for i,(a,b) in enumerate(zip(shape,shape[1:]+shape[:1])):
        span,yaw=arc_frame(crown,(a[0],h,a[1]),(b[0],h,b[1]))
        crown.slab((0,.321,0),(span+.174,.321,.182),SAND,"Card",BRICK)
        crown.slab((0,.515,0),(span+.189,.096,.245),FOAM,"Card",SILL)
        crown.local()
    # Covered walk, raised lantern and its pitched lapped paper roof.
    p=hinges.cut("LanternCourt",True,(0,h+.166,1.291))
    for j in range(10):
        x=(j-4.5)*1.393
        for s in (-1,1):
            column(p,(x,0,s*1.161),1.31,.135,CREAM,False)
        p.beam((x,1.162,-1.183),(x,1.162,1.183),.122,CREAM)
        p.slab((x,1.34,0),(1.379,.125,2.641),FOAM,"Card",SILL)
        for i in range(3):
            p.beam((x+.48*(i-1),1.44,-1.33),(x+.48*(i-1),1.44,1.33),.063,TEAL)
    for x in (-5.221,4.781):
        p.local((x,.08,-.196))
        p.slab((0,.788,0),(1.62,1.578,3.118),TILE,"Kraft",SILL)
        for yaw in (0,180):
            p.local((x,.08,-.196),(0,yaw,0))
            glass(p,1.451,1.136,0,.924,-1.709,47,3,True)
            p.cut([(-1.234,1.602),(0,2.211),(1.238,1.602)],-1.74,.143,CREAM,"Card",SAND)
        for s in (-1,1):
            p.panel([(0,2.255,-1.956),(1.32*s,1.596,-1.956),(1.32*s,1.596,1.957),(0,2.255,1.957)],
                    (0,-.122,0),BRICK,"Corrugated",SILL)
        p.local()
    entry(book,hinges,-1.08,3.65,-3.297,_labels["label_2"],BRICK)
    faculty_stair(book,(-5.487,DECK,-2.768),0,1.668,4.626,1)
    city(book)
    textbooks(book,-2.968,3.162,2.498)
    p=book.part("Cases",(-2.156,DECK,.691))
    p.slab((0,.751,0),(.883,.085,1.801),WALNUT,"Kraft",TILE)
    for i in (-1,1):
        p.slab((0,.377,i*.649),(.754,.733,.128),SANDSTONE,"Card",BRICK)
    book.block((-2.156,DECK,.691),.894,1.801,.802,role="Table")
    lamp=book.part("BusinessLight",(-2.239,DECK+.797,1.218))
    table_lamp(lamp,RED)
    open_book(book.part("Ledger",(-2.123,DECK+.8,.339),(0,68,0)),.759,TEAL)
    for i,s in enumerate([-1,1]):
        p=book.part(f"BoxSeat{i}",(5.855,DECK,.536+1.123*s),(0,-90,0))
        bench(p,BRICK)
        book.block((5.855,DECK,.536+1.123*s),.551,1.924,.884,role="Seat")
    for i in range(3):
        x=-5.333+i*3.041
        if i<2:
            cycle=book.part(f"Bike{i}",(x,.066,-5.135),(0,-23-5*i,0))
            bicycle(cycle,(TEAL,RED)[i])
            book.block((x,.04,-5.135),M["bicycle"],.332,.962,-23-5*i,"Trunk")
        else:
            p=book.part("PetalRing")
            at=(4.677,.04,-4.31)
            flower_bed(p,at,1.388,.751,(LEMON[4],GOLD,RED),8686,19)
            book.block(at,2.49,1.431,.512,role="Planter")
    book.save()


def make() -> None:
    economy()
    business()
