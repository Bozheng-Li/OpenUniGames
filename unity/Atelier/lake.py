"""Ink Lake, lotus gardens and the folded black swans."""
from __future__ import annotations

from math import sin,cos,pi,tau,sqrt,radians,degrees,atan2
from random import Random
from craft import Part,Book,Vector,P,X,Y,Z,ZERO,ATLAS,point,arc,turn,bezier,tint,INK,NAVY,PALE,CREAM,GOLD,RED,CUT,TEAL,SHADOW,CORE,KRAFT,LEAF,ROSE,MINT,SUN
from fixtures import bench,bicycle,handrail
from garden import bough,CYPRESS,BLOOM,CANOPY,cushion,blossom,tuft,wildflowers
from lettering import mail_plane

AQUA="68c9c3"
DEEP="217685"
DARK="282439"
SABLE="393248"
FLANK="594663"
WATER=.142
EDGE=[point(q) for q in ATLAS["pond"]]


def perimeter(extra: float,h: float) -> list[Vector]:
    out=[]
    for j,v in enumerate(EDGE):
        side=Y.cross(EDGE[(j+1)%len(EDGE)]-EDGE[j-1]).normalized()
        q=v+side*extra
        q.y=h
        out.append(q)
    return out+[out[0]]


def paper_pond(book: Book) -> None:
    p=book.part("Shore")
    p.panel(perimeter(.923,.036)[:-1],(0,-.102,0),"d7bc77","Kraft",CORE)
    p.panel(perimeter(.677,.059)[:-1],(0,-.041,0),"86af61","Card","729d62")
    p.panel(perimeter(.184,.089)[:-1],(0,-.044,0),"489c8a","Card",DEEP)
    p.panel(perimeter(.028,.114)[:-1],(0,-.036,0),"238996","Card",CUT)
    p.band(perimeter(.054,.125),perimeter(.265,.126),(0,-.048,0),"5fb39b","Card",MINT)
    p.band(perimeter(.712,.097),perimeter(.675,.098),(0,-.029,0),PALE,"Kraft",KRAFT)
    p.band(perimeter(-.16,.129),perimeter(-.44,.128),(0,-.019,0),"52b3af","Card",MINT)
    p.band(perimeter(-.02,.133),perimeter(-.115,.133),(0,-.022,0),"b6e3c8","Card",MINT)
    # A laminated crest above the ripple sheet. No submerged bank edge or flush water.
    p.band(perimeter(.274,.147),perimeter(.077,.169),(0,-.063,0),"65a78c","Card","478776")
    p.band(perimeter(.079,.174),perimeter(.029,.175),(0,-.042,0),"eeffdf","Card",MINT)
    ripples=book.part("RippleSheet")
    ripples.face(reversed(perimeter(.037,WATER)[:-1]),"7bcfc7","Ripple")
    rng=Random(869)
    for i in range(51):
        a=(i*.199+.293)*pi
        x,z=cos(a)*rng.uniform(.53,5.43),sin(a)*rng.uniform(.28,2.935)
        h=WATER+.006+.002*(i%3)
        w=rng.uniform(.123,.501)
        dye="ceffff" if i%3==0 else "7ed5c8" if i%3==1 else "57b7b6"
        p.face([(x-w,h,z),(x+w,h,z+.063),(x+w*.17,h+.011,z-.022)],dye,"Cellophane")
    # A continuous path around the bay, laid with small honey-coloured sleepers.
    for s in (-1,1):
        indices=list(range(29,67)) if s==-1 else list(range(77,111))
        outers=perimeter(1.313,.117)
        inners=perimeter(.74,.117)
        for j,i in enumerate(indices):
            i%=len(EDGE)
            a,b=inners[i],outers[i]
            c,d=inners[i+1],outers[i+1]
            p.panel([a,b,b.lerp(d,.978),a.lerp(c,.978)],(0,-.108,0),["e2a266","dc9355","eeb06b"][j%3],"Kraft","a86743",SHADOW)
            if j%3==0:
                p.disc(a.lerp(b,.27)+Y*.013,.018,.013,NAVY,"Card",6)
        for width,col in [(.731,CREAM),(1.31,KRAFT)]:
            trace=perimeter(width,.135)
            p.stroke([trace[j%len(EDGE)] for j in range(indices[0],indices[-1]+2)],.028,col)


def rock(p: Part,base: P|Vector,r: float,h: float,dye: str,seed: int) -> None:
    pos=Vector(base)
    top=[]
    low=[]
    for n in range(8):
        a=n*tau/8+seed*.357
        radius=r*(.87+.147*sin(n*1.64+seed))
        v=Vector((cos(a)*radius,0,sin(a)*radius*.66))
        low.append(v+pos)
        top.append(v*.77+pos+Y*h*(.831+.141*cos(a*3)))
    for n in range(8):
        p.face([low[n-1],low[n],top[n],top[n-1]],tint(dye,.126*(n%3),SHADOW),"Torn")
        p.face([top[n-1],top[n],pos+Y*h],tint(dye,.143*(n%3)),"Torn")


def lotus(p: Part,base: P|Vector,r: float,seed: int,bloom: bool) -> None:
    pos=Vector(base)
    pos.y=WATER+.051+.016*sin(seed)
    v=seed*.781
    for i in range(17):
        def petal(a: float) -> Vector:
            angle=a*5.94/17+v
            return pos+Vector((cos(angle)*r,r*(.114+.066*cos(angle*4.3+seed)),sin(angle)*r*.899))
        a=petal(i)
        b=petal(i+1)
        middle=pos.lerp(a,.81)
        p.panel([pos,b,a],(0,-.014,0),("3a9673","418e6c","519e69","65aa61")[i%4],"Leaf","297c6b")
        if i%2==1:
            p.face([pos+Y*.005,middle+Y*.006,middle.lerp(b,.042)+Y*.004],"abd778","Leaf")
    if not bloom:
        return
    q=pos+Vector((-.049,.37+.15*cos(seed),.044))
    p.rod(pos-Y*.069,q,.014,LEAF,"Leaf",5)
    blossom(p,q,.306,"ff829b",9,3,Vector((cos(seed)*.19,1,-.269)),seed)
    for j in range(9):
        a=j*tau/9
        p.blade(q,q+Vector((cos(a)*.12,.226,sin(a)*.12)),Vector((sin(a)*.053,0,-cos(a)*.053)),Y*.027,"ffdccb","Leaf")
    p.disc(q+Y*.104,.066,.072,GOLD,"Card",11)


def reeds(p: Part,q: Vector,seed: int) -> None:
    for j in range(6):
        a=seed+j*2.39
        d=Vector((cos(a),0,sin(a)))
        start=q+Vector((cos(a)*.162,0,sin(a)*.132))
        end=start+Y*(.59+.289*cos(a*4.31))+d*.103
        w=d.cross(Y)*.051
        p.blade(start,end,w,d*.075,CANOPY[1+j%4],"Leaf",vein=True)
        if j%3==0:
            p.rod(start,end,.013,"70a550","Leaf",4,.009)
            p.rod(end-Y*.048,end+Y*.161,.027,"a76335","Kraft",6,.034)
            p.rod(end+Y*.158,end+Y*.209,.013,GOLD,"Gold",5,.005)


def willow(p: Part,seed: int) -> None:
    base=[Vector(q) for q in [(0,-.046,0),(-.127,1.119,.029),(.144,1.883,.022),(.043,2.714,.102),(.247,3.517,.197)]]
    bough(p,base,.211,.067)
    rng=Random(seed)
    for i in range(8):
        a=2.39996*i+seed
        d=Vector((cos(a),0,sin(a)))
        q=d*rng.uniform(.94,1.74)+Y*(3.32+rng.uniform(-.246,.733))
        fork=base[2].lerp(q,.391)+Y*.347
        bough(p,[base[2],fork,q-d*.22+Y*.23,q],.082,.018,6)
        cushion(p,q,.746,.882,CYPRESS[2+i%2],(d+Y*1.2).normalized(),i)
        for strand in range(4):
            angle=a+strand*.245-.323
            side=X*cos(angle)+Z*sin(angle)
            end=q+side*rng.uniform(.36,.82)-Y*rng.uniform(1.42,3.033)
            points=bezier(q,q+side*.736+Y*.47,end+Y*.861-side*.123,end,7)
            p.stroke(points,.013,CYPRESS[1],"Leaf")
            for j,(first,last) in enumerate(zip(points,points[1:])):
                for sign in (-1,1):
                    tip=last+side.cross(Y)*.158*sign-Y*.164
                    p.blade(first,tip,.071*side+Y*.009,.083*side,CANOPY[1+(i+strand+j)%4],"Leaf")


def water_garden(book: Book) -> None:
    rng=Random(8081)
    garden=book.part("ReedBanks")
    for j in range(0,96):
        q=EDGE[j]
        if abs(q.x)<1.901 and abs(q.z)>2.331:
            continue
        if j%3==0 and abs(q.x)>3.01:
            reeds(garden,q-X*.092,j)
        if j%3!=1:
            r=rng.uniform(.114,.399)
            at=q+q.normalized()*rng.uniform(.078,.38)-Y*.083
            rock(garden,at,r,r*.733,rng.choice(["b89a84","c4b693","8d8c7c","a48e78"]),j)
        if j%2 and abs(q.x)>3.87:
            tuft(garden,q+q.normalized()*.332-Y*.061,.606,CANOPY,j)
        if j%3 and 3.8<abs(q.x)<6.37:
            lotus(garden,q*.86,rng.uniform(.176,.336),j,j%5==0)
        if abs(q.x)>2.27 and q.z<0:
            wildflowers(garden,q+q.normalized()*.47-Y*.088,rng.uniform(.29,.56),rng.choice(["e85c87","ca357e","ff9eb7"]),j,6)
    for s in (-1,1):
        where=(-7.16,.101,-1.514) if s<0 else (7.93,.082,.665)
        willow(book.part("WestWillow" if s<0 else "EastWillow",where),s*8268)
        book.block(where,.361,.369,2.311,role="Trunk")
    # Stone at the edge of the shore. Rounded crest and extra planes of torn paper.
    p=book.part("InkRock",(3.153,0,-3.979),(0,-21,0))
    outline=[(-1.013,.114),(-1.172,.441),(-1.106,.792),(-.781,1.078),(-.115,1.17),(.731,1.095),(.987,.872),(1.112,.571),(.815,.204),(.197,.061)]
    p.cut(outline,-.271,.86,"bf957a","Torn","987962","a78a75")
    face=[(u*.895,.61+(v-.61)*.76) for u,v in outline]
    for i in range(len(face)):
        p.face([(*outline[i-1],-.275),(*outline[i],-.275),(*face[i],-.329),(*face[i-1],-.329)],("b69071","d6af93","c7a184")[i%3],"Torn")
    p.cut(face,-.329,.058,"d9b092","Torn","ba9e87")
    for i in range(18):
        x,z=rng.uniform(-1.173,1.197),rng.uniform(-.553,-.228)
        rock(p,(x,.054,z),rng.uniform(.063,.235),rng.uniform(.114,.329),"b0957a",i+81)
        if i%3==1:
            wildflowers(p,(x,.089,z-.086),rng.uniform(.219,.479),BLOOM[i%3],i,7)
    book.block((3.153,.055,-3.979),2.07,.795,1.012,-21,"Planter")


def pontoon_rails(j: int):
    """Keep the brass cap, stem and short kick strip attached to the same leaf."""
    for i,side in enumerate((-1,1)):
        label=f"Rail_Pontoon{j:02}_{i}"
        yield label+"Lip",(side*1.219,.058,0),(.056,.116,.279,0)
        if j%3==1:
            yield label+"Post",(side*1.158,.051,0),(.118,.427,.118,0)
            yield label+"Cap",(side*1.158,.458,0),(.144,.035,.144,0)


def wharf(book: Book) -> None:
    p=book.part("Wharves")
    for sign in (-1,1):
        y=.262
        for i in range(8):
            z=sign*(3.562+i*.148)
            w=3.746-.18*max(0,i-5)
            p.slab((0,.18,z),(w,.144,.141),("e6a85e","c58142","d79750")[i%3],"Kraft","884c36")
            for s in (-1,1):
                p.disc((s*(w*.5-.137),.263,z),.024,.02,CUT,"Card",6)
        book.block((0,0,sign*4.08),3.71,1.19,.264,role="Deck")
        for x in (-1.701,1.701):
            p.rod((x,.077,sign*3.561),(x,.776,sign*3.561),.101,"9e6134","Kraft",8)
            p.rod((x,.769,sign*3.561),(x,.814,sign*3.561),.118,CUT,"Card",8)
            for j in range(3):
                p.disc((x,.532+j*.07,sign*3.561),.113,.043,GOLD,"Gold",10)
            book.block((x,.158,sign*3.561),.211,.211,.647,role="Rail")
        for i in range(3):
            z=sign*(4.744+i*.167)
            h=.209-i*.068
            p.slab((0,h*.5,z),(3.23,h,.162),PALE,"Card",CORE)
            book.block((0,0,z),3.21,.174,h,role="Deck")
        p.ring((0,.276,sign*4.039),.454,.052,.026,GOLD,"Gold",28)
    for i in range(2):
        x,z,yaw=[(-4.767,-3.83,158),(-4.58,3.462,-23)][i]
        bench(book.part(f"Reading{i}",(x,.16,z),(0,yaw,0)))
        book.block((x,.14,z),2.056,.531,.994,yaw,"Bench")
    # A raised reading deck curls over the western bay.
    p=book.part("ReadingDeck")
    for j in range(19):
        t=j/18
        a=-1.639+t*3.26
        x=-5.884+.45*cos(a*1.37)
        p.slab((x,.237,a),(2.07,.182,.171),("cd904d","d8a25f","e7b66a")[j%3],"Kraft",SHADOW)
        for v in (-1,1):
            p.disc((x+v*.867,.336,a),.036,.012,CUT,"Kraft",6)
        if j%3==0:
            p.rod((x+.939,.114,a),(x+.939,.376,a),.086,"8f5133","Kraft",7)
            book.block((x+.949,.324,a),.117,.117,.839,role="Rail")
        book.block((x,0,a),2.078,.193,.335,role="Deck")
    for j in range(0,18,3):
        def rail(n: int) -> Vector:
            v=-1.639+n*3.26/18
            return Vector((-4.934+.45*cos(v*1.37),.333,v))
        handrail(p,rail(j),rail(j+3),1,.679)
    for k in range(4):
        x=-6.538-.151*k
        p.slab((x,.17-.052*k,-.422),(.147,.241-.031*k,1.367),CORE,"Kraft",KRAFT)
        book.block((x,0,-.422),.186,1.377,.283-.067*k,role="Deck")
    # The return pontoon has its own scored planks and folds from the south.
    floating=book.part("ReturnDeck",(0,.195,0))
    for j in range(24):
        panel=book.part(f"Pontoon{j}",(0,0,(j-11.5)*.292),parent=floating)
        for label,at,size in pontoon_rails(j):
            book.part(label,at,parent=panel,role="Rail",extents=size)
        panel.slab((0,0,0),(2.501,.102,.286),("eab77a","efbf81","dba560")[j%3],"Kraft","995939")
        for v in (-1,1):
            x=1.158*v
            panel.disc((x,.068,0),.043,.022,TEAL,"Card",8)
            if j%3==1:
                panel.rod((x,-.081,0),(x,.478,0),.059,TEAL,n=6)
                panel.disc((x,.493,0),.072,.035,GOLD,"Gold",8)
            panel.slab((1.219*v,.116,0),(.056,.116,.279),CUT,"Card",TEAL)


def plumage(p: Part,side: int,young: bool) -> None:
    base=Vector((0,0,0))
    dye="ad9681" if young else SABLE
    for i in range(7):
        height=.045+i*.041
        f=Vector((-.973+i*.088,height+.174,side*(.108+i*.025)))
        mid=Vector((-.27,height*.77,side*.161))
        a=base+Vector((-.24,-.097,side*.107))
        crease=f.lerp(mid,.57)+Vector((-.018,-.136,.035*side))
        tip=Vector((.168-i*.051,-.063,.058*side))
        color=tint(dye,.071*(i%3)) if i!=0 else "eee1d9"
        p.panel([a,crease,f,mid,tip],(0,-.021,-side*.031),color,"Origami",tint(color,.21),DARK)
        p.face([mid,f,crease+Z*.006*side],tint(color,.18,INK),"Origami")
        if i%2:
            p.beam(f,mid,.011,tint(color,.38),"Origami")
    p.blade((.13,.061,0),(-.613,.279,.217*side),(.032,.084,.017*side),(0,.081,.054*side),tint(dye,.13))


def swan(book: Book,index: int,pos: P,young: bool=False) -> None:
    size=.57 if young else 1
    root=book.part(f"Swan{index}",pos,(0,180 if index==1 else 0,0),scale=(size,size,size))
    p=book.part(f"Breast{index}",parent=root)
    dye="9b8d87" if young else DARK
    shape=[(-.928,.506,.013,.035),(-.612,.247,.212,.13),(-.284,.256,.378,.202),(.048,.225,.442,.24),
           (.285,.264,.36,.243),(.427,.302,.271,.212),(.526,.321,.162,.152),(.593,.321,.017,.04)]
    ribs=[]
    for i,(x,y,w,h) in enumerate(shape):
        rib=[Vector((x,y-cos(j*tau/12)*h,sin(j*tau/12)*w)) for j in range(12)]
        if i:
            prev=ribs[-1]
            for k in range(12):
                color=tint(dye,.039*((i+k)%3)) if k not in (1,11,0) else tint(dye,.138,NAVY)
                p.face([rib[k-1],rib[k],prev[k],prev[k-1]],color,"Origami")
        ribs.append(rib)
    p.face(ribs[0],dye,"Origami")
    p.face(reversed(ribs[-1]),dye,"Origami")
    for side in (-1,1):
        p.blade((-.447,.32,0),(-.945,.531,.132*side),(.023,.025,.128),(0,.059,0),tint(dye,.12))
        wing=book.part(f"Wing{index}_{side}",(.173,.342,.254*side),parent=root)
        plumage(wing,side,young)
    p=book.part(f"Neck{index}",parent=root)
    previous=[]
    for j in range(33):
        f=j/32
        q=Vector((.31+.204*sin(tau*f)+.087*f,.32+f*1.16,0))
        r=.148-.075*sqrt(f)
        ring=[q+Vector((cos(k*tau/8)*r,0,sin(k*tau/8)*.834*r)) for k in range(8)]
        if previous:
            for k in range(8):
                col=tint(dye,.046 if k%2 else .117)
                p.face([previous[k-1],ring[k-1],ring[k],previous[k]],col,"Origami")
        previous=ring
    p=book.part(f"Head{index}",(.397,1.48,0),parent=root)
    ring=[]
    for j,(x,y,r) in enumerate([(-.131,-.047,.026),(-.083,.011,.106),(.024,.026,.152),(.126,.01,.129),(.207,-.002,.079)]):
        a=[Vector((x,y+cos(k*tau/10)*r,sin(k*tau/10)*r*.867)) for k in range(10)]
        if ring:
            for i in range(10):
                p.face([ring[i],a[i],a[i-1],ring[i-1]],tint(dye,.033*(i%2)),"Origami")
        else:
            p.face(reversed(a),dye,"Origami")
        ring=a
    p.face(ring,dye,"Origami")
    p.cut([(.164,.038),(.237,.065),(.314,.003),(.451,-.059),(.432,-.104),(.208,-.068)],-.062,.124,"db784e" if young else "e3472b","Origami","f28548")
    p.cut([(.182,-.048),(.427,-.1),(.363,-.126),(.204,-.086)],-.056,.112,"b4272b","Origami")
    p.cut([(.32,.005),(.36,-.016),(.349,-.097),(.313,-.077)],-.064,.128,CREAM,"Book",PALE)
    for sign in (-1,1):
        p.oval((.097,.045,.126*sign),.045,.041,.017*sign,CUT,"Card",14)
        p.oval((.105,.044,.144*sign),.036,.037,.009*sign,INK,"Card",14)
        p.oval((.117,.055,.154*sign),.012,.012,.007*sign,CREAM,"Card",9)
    for k in range(2):
        middle=Vector(pos) + Y*(.00308+.00072*(2*index+k))
        wave=book.part(f"Wave{index}_{k}",middle,scale=(.68+.312*k,1,.716+.334*k))
        wave.ring((0,.011,0),.858,.03,.011,"e7fff7" if k==0 else "8fe5d4","Cellophane",32,18,167,.588)
        wave.ring((0,.01,0),.874,.028,.012,"e8fefa","Frost",32,193,339,.548)


def bottom(p: Part) -> None:
    """Four bevelled chines meet at the underside of the original sole."""
    rails = []
    for x, y, z in ((1.3885, -.043, .491), (1.293, -.089, .462), (1.073, -.164, .197)):
        rails.append([(-x,y,-z), (x,y,-z), (x,y,z), (-x,y,z)])
    for i, (a, b) in enumerate(zip(rails, rails[1:])):
        for j in range(4):
            p.face([a[j-1], a[j], b[j], b[j-1]], ("c25133", "953839")[i], "Kraft")
    p.face(rails[-1], "663639", "Kraft")


def fold_boat(book: Book) -> None:
    root=book.part("Skiff",(0,.207,-2.86))
    p=book.part("Keel",parent=root)
    bottom(book.part("Chines",parent=root))
    p.slab((0,0,0),(2.777,.086,.982),PALE,"Corrugated",KRAFT,RED)
    for k in range(13):
        p.slab(((k-6)*.211,.048,0),(.205,.012,.966),("ffe5ac","ffdaa3","ffcf8d")[k%3],"Card",CORE)
    for side in (-1,1):
        dye="ed772f" if side<0 else TEAL
        p=book.part(f"Bow{side}",(1.38*side,.021,0),(0,0,side*36),parent=root)
        p.panel([(0,0,-.486),(0,0,.486),(1.058*side,0,0)],(0,-.046,0),CREAM,"Origami",CORE,dye)
        for end in (-1,1):
            p.beam((0,.013,.486*end),(1.059*side,.013,0),.037,dye)
            p.face([(0,.009,.467*end),(.291*side,.047,0),(.943*side,.009,0)],"ffe3ab","Origami")
            p.beam((0,.019,.231*end),(.91*side,.023,0),.018,GOLD,"Gold")
        p.disc((.798*side,.027,0),.054,.025,dye,"Card",8)
        p=book.part(f"Gunwale{side}",(0,.016,.48*side),(-64*side,0,0),parent=root)
        p.panel([(-1.379,0,0),(1.38,0,0),(1.633,0,.541*side),(.132,0,.329*side),(-.132,0,.329*side),(-1.633,0,.541*side)],(0,-.044,0),"ffecc4","Origami",CORE,CUT)
        for end in (-1,1):
            p.panel([(0,-.052,0),(1.312*end,-.052,.067*side),(1.59*end,-.052,.517*side)],(0,.018,0),"ffbe59" if end<0 else "6cc6b0","Card",CORE)
            p.beam((1.621*end,.007,.54*side),(.127*end,.007,.326*side),.049,RED,"Kraft")
            p.beam((1.58*end,.022,.48*side),(.168*end,.022,.294*side),.013,GOLD,"Gold")
        p.beam((-.142,.007,.327*side),(.142,.007,.327*side),.049,RED)
        p.beam((-1.38,.009,0),(1.38,.009,0),.047,dye)
        p=book.part(f"Thwart{side}",(.671*side,.06,-.427),parent=root)
        p.slab((0,.077,.451),(.413,.058,1.009),PALE,"Book",dye)
        for y in (.024,.092):
            p.slab((0,y,.451),(.333,.019,.889),CORE,"Kraft",CUT)
        p.slab((0,.129,.451),(.357,.032,.937),dye,"Origami",CREAM)
        p=book.part(f"Oar{side}",(.961*side,.39,0),parent=root)
        p.rod((-.32*side,0,0),(1.21*side,0,0),.036,SHADOW,"Kraft",7)
        p.rod((-.34*side,0,0),(-.158*side,0,0),.051,dye,"Card",7)
        p.flat([(side*.911,0),(1.264*side,-.169),(1.597*side,-.203),(1.644*side,.168),(1.277*side,.181)],.044,.076,dye,"Origami",CORE)
        p.beam((1.337*side,.052,-.171),(1.34*side,.052,.188),.067,CUT)
        p=book.part(f"SkiffWake{side}",parent=root)
        p.stroke(bezier((side*1.621,-.044,-.196),(side*1.658,-.048,-.497),(side*1.898,-.046,-.785),(side*2.22,-.066,-1.03),10),.031,CREAM,"Frost")
    crest=book.part("KeelEmblem",(0,.121,-.496),(0,0,0),parent=root)
    mail_plane(crest,(0,0,-.138),.189,RED)


def make() -> None:
    book=Book("InkLake")
    paper_pond(book)
    wharf(book)
    water_garden(book)
    for i,(x,z) in enumerate([(-2.214,1.118),(2.214,1.118),(-3.24,.946),(-3.639,1.623),(3.499,1.193)]):
        swan(book,i,(x,WATER,z),i>=2)
    fold_boat(book)
    book.save()

