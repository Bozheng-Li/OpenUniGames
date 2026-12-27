"""Kapok avenue, Caiyuan cascade, riverside and the north square."""
from math import sin, cos, tau
from random import Random

from campus_plan import Plan, box_at, merge
from campus_border import hem
from campus_ground import substrate, crossing
from campus_sport import make_sports
from campus_grove import dress
from gdufe_streets import streets
from campus_detail import canopy_tag
from gdufe_paper import CampusBook as Book
from craft import CORE, CREAM, GOLD, NAVY, KRAFT, Vector
from garden import blossom
from gdufe_commons import stand, scholar, folded_portal, reserve as public_space


def waterfall(book, site):
    p = book.part("Stone_Caiyuan", (site.x, 0, site.z))
    rng = Random(1983)
    # Split the dark slate face into irregular ledges. Narrow paper ribbons
    # turn out over the lip, then flare into the shallows at different depths.
    p.slab((0,1.951,.462),(11.98,3.821,3.526),'32485a','Torn','4a6165')
    for row in range(9):
        for i in range(12):
            x=i-5.5
            depth=rng.uniform(.13,.39)
            p.slab((x,.331+.406*row,-1.232-depth/2),(.993,.401,depth),
                   rng.choice(('384c53','50646b','46595d','344851')),'Torn','293a41')
    for j in range(18):
        x=(j-8.5)*.663
        p.slab((x,3.864,.31),(.654,.135,3.976),'637575','Torn',CORE)
        p.slab((x,3.947,-.141),(.652,.045,3.131),'85beb8','Ripple')
    p.slab((0,.148,-2.139),(12.32,.177,1.678),'507b7d','Ripple',CORE)
    for i in range(132):
        x=(i-65.5)*.086
        w=rng.uniform(.019,.071)
        z=rng.uniform(-1.96,-1.713);top=rng.uniform(3.93,3.99)
        fall=rng.uniform(-.057,.057)
        ink=rng.choice(('8badae','92bfcb','b7d5d4','e8fbeb','569094','bcdcd6'))
        if i%8==3:continue
        last=None
        for y,t,k,dx in ((top,-1.61,.81,0),(top-.054,z,.97,0),(3.58,z-.084,.83,0),
                         (1.19,z-.114,.58,fall),(.367,z-.171,1.19,fall),(.253,z-.344,1.94,fall*1.5)):
            pair=((x+dx-k*w/2,y,t),(x+dx+k*w/2,y,t))
            if last:p.face([last[0],last[1],pair[1],pair[0]],ink,'Washi' if i%3 else 'Frost')
            last=pair
        if i%2==0:
            p.disc((x,.266+rng.random()*.028,z-.34),rng.uniform(.087,.223),.029,'d5f4e5','Frost',7)
        if i%7==0:
            p.ring((x,.261,z-.39),.343,.031,.012,'d5f1f4','Washi',n=12,start=201,end=330,ratio=.49)
    for j in range(16):
        x=(j-7.5)*.776
        p.slab((x,.193,-2.916),(.766,.301,.176),'758683','Torn','54676c')
    for sign in (-1,1):
        for j in range(5):
            x=sign*(5.783+.11*(j%3));z=-1.72+.755*j
            p.rod((x,.012,z),(x-.158,.51+.121*(j%3),z+.176),.497,'65787b','Torn',6,.293)
    # Small reflected highlights under the shelving rock.
    for i in range(73):
        x=rng.uniform(-5.65,3.38);y=rng.uniform(.286,.58);z=rng.uniform(-2.827,-2.045)
        p.blade((x,y,z),(x+.047,y+rng.uniform(.042,.181),z+.058),(.023,.017,.019),
                (.066,.089,.019),'ecfff5','Washi')
    book.block((0, 0, -.42), 12.3, 5.06, 3.77, parent=p)
    rock = book.part("Inscription_GcFalls", (4.94, 2.28, -2.92), parent=p)
    rim=[(-1.29,-2.25),(-1.168,-.346),(-.912,1.281),(-.62,1.883),(-.332,2.123),(.012,2.226),
         (.388,2.134),(.837,1.843),(1.09,1.267),(1.272,.381),(1.29,-2.25)]
    rock.cut(rim,0,1.25,'303b42','Torn','687171')
    for side in (-1,1):
        pts=rim[:6] if side<0 else rim[5:]
        for j,(a,b) in enumerate(zip(pts,pts[1:])):
            rock.face([(*a,-.004),(*b,-.004),(b[0]*.78,b[1]*.94,-.014),(a[0]*.78,a[1]*.94,-.014)],
                      ('414b50','536266','3e494d')[j%3],'Torn')
    book.block((0, -2.28, .62), 2.58, 1.25, 4.53, parent=rock)


def kapok(p):
    p.rod((0, 0, 0), (0, 5.6, 0), .255, "744835", "Kraft", 8, .075)
    for i in range(8):
        a = i*tau/4.4
        length = 2.1-.11*i
        x, z = cos(a)*length, sin(a)*length
        y = 3.32+.23*i
        p.rod((0, y-.68, 0), (x, y, z), .115, KRAFT, "Kraft", 7, .052)
        for k in (-1, 0, 1):
            tip = Vector((x+.27*k*sin(a), y+.31+.29*(k==0), z-.27*k*cos(a)))
            p.rod((x, y, z), tip, .054, KRAFT, n=5, top=.028)
            blossom(p, tip, .263, ("ed5335", "ff8053", "d84226")[k], 5, 2, seed=i*3+k)


def avenues(book, plan):
    reserve = [box_at(18, -152, 34, 14, 0), box_at(0, 90, 34, 28, 0),
               box_at(49, 23, 9, 6, 0), box_at(14, 15, 19, 13, 0),
               box_at(0, 131, 31, 22, 0), box_at(-2,-32,32,60,0)]
    for i, z in enumerate((-141, -136, -131, -126)):
        for side in (-1, 1):
            x = 18+side*4.1
            name = f"Crown_Kapok{i}_{side}"
            if i == 0 and side == -1:
                tree = first = book.part(name, (x, 0, z))
                kapok(tree)
            else:
                tree = book.link(first, name, (x, 0, z), (0, 37*i*side, 0))
            book.block((0, 0, 0), .51, .51, 5.6, role="Trunk", parent=tree)
            reserve.append(box_at(x, z, 3.2, 3.2, 0))
    for slug in ("Garden", "Pomegranate", "Grass"):
        s = plan.sites[slug]
        lawn = book.part("Read_"+slug, (s.x, 0, s.z))
        for side in (-1, 1):
            x, w = side*s.w*.302, s.w*.32
            lawn.slab((x, .058, 0), (w, .047, s.d*.68), "8db557", "Leaf", "6c9550")
            if slug == "Grass":
                continue
            for j in range(3):
                for k in range(4):
                    u, v = x+(j-1)*w/3, (k-1.5)*s.d*.145
                    lawn.disc((u, .176, v), .38, .195, "639345", "Leaf", 7)
                    blossom(lawn, Vector((u,.323,v)), .185, "ff8850" if slug=="Pomegranate" else CREAM,
                            6, 2, seed=k+j)
    return merge(reserve+public_space())


def square(book, plan):
    s = plan.sites["NameStone"]
    rock = book.part("Stone_GcNorth", (s.x, 0, s.z), (0,180,0))
    rock.cut([(-4.43,.02), (-3.91,1.38), (-2.84,1.8), (3.66,1.69), (4.48,.02)],
             -.57, 1.14, "e5bb7d", "Kraft", "9d6641")
    canopy_tag(book, rock, "GcNorth", (0,.913,-.64), 6.11, 1.02, "a03821")
    book.block((0,0,0), 8.96, 1.38, 1.8, parent=rock)
    plaza = plan.sites["Square"]
    p = book.part("Read_Zhengxin", (plaza.x,0,plaza.z))
    for i in range(4):
        p.ring((0,.045,0), 4.3+i*.8, .127, .018, "c5834f", n=48)
    folded_portal(book,p)
    stand(book)
    scholar(book)
    dock = plan.sites["Ferry"]
    p = book.part("PaperLanding", (dock.x,0,dock.z+.33))
    for i in range(8):
        p.slab((0,.073,(i-3.5)*.31), (5,.088,.301), "cd8b52", edge=CORE)
    book.block((0,0,0), 5, 2.48, .117, role="Deck", parent=p)


def commons(book, plan):
    flag = plan.sites["Flag"]
    p = book.part("Read_Flag", (flag.x,0,flag.z))
    p.slab((0,.24,0), (3.2,.48,2.1), CREAM, edge=CORE)
    p.rod((0,.48,0), (0,10,0), .083, NAVY, n=8)
    book.block((0,0,0), 3.2,2.1,.48, parent=p)
    book.block((0,0,0), .17,.17,10, parent=p)
    s = plan.sites["Steps"]
    p = book.part("Read_Steps",(s.x,0,s.z))
    # The public stair has open landings along both sides.
    for j in range(12):
        h = .04+.102*min(j+1,12-j)
        z = (j-5.5)*.62
        p.slab((0,h/2,z), (16,h,.62), "e5d7c3", edge=CORE)
        p.slab((0,h+.005,z-.26), (16,.01,.065), "b28b56")
        book.block((0,0,z),16,.62,h,role="Deck",parent=p)
    s = plan.sites["Club"]
    p = book.part("Read_Bay",(s.x,0,s.z))
    for j in range(4):
        r = 14.2+j*.47
        for side in (-1,1):
            x = r*side
            p.slab((x,.052,0),(.46,.036,27),"c86140",edge=CREAM)
            for k in range(24):
                a,b = k*tau/48,(k+1)*tau/48
                pts = [(rad*cos(t),.07,side*(13.5+rad*sin(t)))
                       for t,rad in ((a,r-.23),(a,r+.23),(b,r+.23),(b,r-.23))]
                p.panel(pts,(0,-.036,0),"c86140","Kraft",CREAM)
    skate = plan.sites["Skate"]
    p = book.part("Read_Skate",(skate.x,0,skate.z))
    p.slab((0,.042,0),(17,.042,11),"5badae",edge=CREAM)
    for side in (-1,1):
        for i in range(6):
            x = side*(4+i*.67)
            h = .098+.019*i*i
            p.slab((x,h/2,0),(.67,h,7),"e6a053",edge=CORE)
            book.block((x,0,0),.67,7,h,role="Deck",parent=p)
    canopy_tag(book,p,"GcBay",(0,1.45,5.12),7.6,1.21,NAVY)
    for x in (-3.3,3.3):
        p.slab((x,.75,5.24),(.13,1.5,.14),KRAFT)
    book.block((0,0,5.18),7.6,.23,2.06,parent=p)


def grove(p, index):
    # Shared low-poly crowns keep the long views down the central axis light.
    shades = ("448d71", "65925b", "7bab70", "428874", "8eb257", "649d81")
    h = 3.6+.35*(index%3)
    p.rod((0,0,0),(0,h,0),.21,KRAFT,n=7,top=.08)
    for i in range(5):
        a = tau*i/5
        x,z = 1.04*cos(a),1.04*sin(a)
        y = h+.38*(i%2)
        p.rod((0,1.95,0),(x,y,z),.086,KRAFT,n=5,top=.05)
        p.rod((x,y-.51,z),(x,y+.61,z),1.23,shades[(index+i%2)%6],"Leaf",7,.71)
    p.rod((0,h+.28,0),(0,h+1.67,0),1.72,shades[(index+2)%6],"Leaf",8,.67)


def make():
    plan = Plan("GdufeGz")
    book = Book(plan.name+"Gardens")
    substrate(book, plan)
    # Qiaoxin is a pale concrete pedestrian bridge. Step up onto a tiled
    # span above the gardens, then descend flush to the Lexue approach.
    bridge=plan.sites['Qiaoxin']
    deck=book.part('StreamBridge_0',(bridge.x,0,bridge.z),(0,bridge.angle,0))
    for j in range(48):
        x=(j-23.5)*.5
        h=.043+min(j+1,48-j,13)*.137
        deck.slab((x,h-.119,0),(.5,.238,4.92),'f0e9d8','Kraft',CORE)
        deck.slab((x,h+.002,0),(.013,.004,4.89),'b2ada1')
        book.block((x,h-.238,0),.5,4.92,.238,role='Deck',parent=deck)
        for side in (-1,1):
            line=side*2.372
            deck.slab((x,h-.13,line),(.5,.52,.22),'e2dfce',edge=CORE)
            if j%2==0:deck.rod((x,h,line),(x,h+.974,line),.048,'5b7276',n=6)
            book.block((x,h,line),.5,.141,1.04,role='Rail',parent=deck)
            if j%4==1:
                deck.slab((x,h+.51,line),(.113,1.121,.183),'eee6cf',edge='b2a894')
                deck.slab((x,h+1.091,line),(.183,.074,.234),'c39559','Gold')
                deck.slab((x,h+.226,line-side*.1),(.091,.192,.028),'fff5c8','Lamplight')
            if j<12 or j>35:
                deck.slab((x+(.194 if j>35 else -.194),h+.006,side*1.033),(.074,.009,2.064),'b59253')
            if j in (4,11,18,29,36,43):
                deck.slab((x,(h-.183)/2,side*1.7),(.34,h-.183,.34),'eee8da',edge=CORE)
            if j<47:
                h1=.043+min(j+2,47-j,13)*.137
                for dy in (.317,.51,.7,.964):
                    deck.rod((x,h+dy,line),(x+.5,h1+dy,line),.026 if dy<.9 else .047,'566976',n=5)
            if j in (12,15,18,29,32,35):
                for k in range(7):
                    deck.rod((x+(k-3)*.138,h+.19,line+side*.097),(x+(k-3)*.146,h-.29-.047*(k%4),line+side*.139),.072,('729453','508271')[k%2],'Leaf',5,.021)

    bridge = plan.sites["Qiaoxin"]
    for side in (-1, 1):
        x,z = bridge.world(0,side*(bridge.d/2-.06))
        p = book.part("Read_Bridge"+str(side), (x, 0, z), (0, bridge.angle+(180 if side>0 else 0), 0))
        canopy_tag(book, p, "GcBridge"+str(side), (0,1.717,-.11), 3.36, .61, NAVY)
    waterfall(book, plan.sites["Caiyuan"])
    square(book, plan)
    commons(book, plan)
    make_sports(book, plan)
    hem(book, plan)
    layout=streets(book,plan,avenues(book,plan))
    dress(book,plan,layout,tree=grove,spacing=19,scatter=255,flowers=396)
    paper = book.part("DistantFold")
    paper.slab((0,-1.55,0), (375,.56,396), "a7c8a9", "Torn", CORE)
    book.save()
