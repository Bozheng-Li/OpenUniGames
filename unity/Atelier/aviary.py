"""At Pigeon Court the missing stamp is pulled along a scored arc between two pale wings."""
from __future__ import annotations

from math import sin,cos,pi,tau,atan2,degrees,sqrt
from random import Random

from craft import Part,Book,Vector,X,Y,Z,ZERO,P,arc,turn,bezier,tint,CUT,CREAM,PALE,CORE,TEAL,MINT,KRAFT,INK,SHADOW,GOLD,SUN,RED,NAVY,ROSE
from fixtures import handrail,bicycle,bench
from lettering import capitals,mail_plane
from garden import CANOPY,BLOOM,LEMON,cushion,flower_bed,tuft,tree
from joinery import wall,glass,SHUTTER,SAND,PUTTY,SPINES

CHERRY="e35643"
MARL="e7d1b4"
FROST="daebdc"
INKBLUE="54798a"
SKY="b4d6cf"
BISCUIT="cd8138"
CEDAR="9d482a"
PATINA="0d646a"
AXIS="d4a06f"
RADIUS=2.46


def shell(p: Part,series: list[tuple[float,float,float,float]],side: int,c: str,stock: str="Origami") -> None:
    """One closed hull, with a folded keel, upper spine and alternating triangular facets."""
    loops=[]
    for z,y,w,h in series:
        loop=[]
        for j in range(side):
            a=tau*j/side
            loop.append(Vector((sin(a)*w,y+h*cos(a),z)))
        loops.append(loop)
    for row,(a,b) in enumerate(zip(loops,loops[1:])):
        for k in range(side):
            u,v,r,s=a[k-1],a[k],b[k],b[k-1]
            p.face([r,v,u],tint(c,.046 if k%3 else .111,"b3ac97"),stock)
            p.face([u,s,r],c if row%2 else tint(c,.071),stock)
    p.face(reversed(loops[0]),tint(c,.197,SHADOW),stock)
    p.face(loops[-1],c,stock)


def sphere(p: Part,at: P,r: float,c: str) -> None:
    x,y,z=at
    p.local((x,y,z),(90,0,0))
    shell(p,[(r*sin(v),0,r*cos(v),r*cos(v)) for v in (-1.467,-.832,-.414,0,.417,.942,1.483)],10,c,"Kraft")
    p.local()


def flagstone(book: Book) -> None:
    p=book.part("ScoreLines")
    p.disc((0,.062,0),5.807,.163,MARL,"Kraft",84,edge=CORE)
    p.disc((0,.079,0),5.644,.081,"ecd1a6","Card",84,edge=SHADOW)
    rng=Random(910)
    for j in range(10):
        r=1.104+j*.491
        count=12+4*j
        for k in range(count):
            a=(k+(j%2)*.39)*360/count
            c=rng.choice(("ecc28e","edcb9e","eac09a","f3d5ac","e7c093"))
            p.ring((0,.092,0),r,.481,.019,c,"Kraft",4,a+.12,a+360/count-.13,edge="d8b181")
    for r,w,c in ((5.753,.066,PUTTY),(5.542,.111,TEAL),(4.576,.054,SAND),(3.586,.039,PATINA),
                  (3.549,.061,AXIS),(3.266,.025,TEAL),(2.83,.052,PATINA),(2.166,.068,AXIS),(1.545,.045,TEAL)):
        p.ring((0,.106,0),r,w,.028,c,"Card",96,edge=CORE)
    p.disc((0,.117,0),1.468,.04,PUTTY,"Card",64,edge="af7653")
    p.disc((0,.134,0),1.382,.032,PALE,"Card",64)
    p.ring((0,.152,0),1.281,.033,.032,CORE,"Kraft",64)
    p.ring((0,.112,0),2.61,.301,.03,"f4b14a","Kraft",112)
    p.ring((0,.119,0),2.594,.268,.05,"ffedaf","Card",112)
    for k in range(112):
        a=k*tau/112
        p.beam((RADIUS*cos(a),.129,RADIUS*sin(a)),(RADIUS*cos(a+.03),.129,RADIUS*sin(a+.03)),.027,TEAL if k%14 else RED,depth=.015,normal=Y)
    for j in range(8):
        theta=j*pi/4
        u=Vector((cos(theta),0,sin(theta)))
        v=u.cross(Y)
        p.flat([(q.x,q.z) for q in (u*.135+v*.051,u*.593+v*.291,u*1.214,u*.796-v*.129)],.163,.024,
               TEAL if j%2 else CHERRY,"Origami",CORE)
        p.flat([(q.x,q.z) for q in (u*.135+v*.056,u*1.216,u*.795-v*.193)],.166,.022,
               PATINA if j%2 else RUSSET,"Origami",CORE)
        p.local(u*RADIUS+Y*.138,(0,-j*45,0))
        p.flat([(-.311,-.182),(-.191,-.078),(0,.138),(.192,-.081),(.297,-.179),
                (.17,.151),(0,.294),(-.178,.132)],.025,.039,CHERRY if j==4 else TEAL,"Origami",CORE)
        p.local()
    p.disc((0,.187,0),.161,.037,GOLD,"Gold",14)
    for step in range(3):
        r=5.207+.371*step
        p.ring((0,.152+.105*step,0),r,.382,.118+.121*step,PALE,"Card",48,36,145,edge=PUTTY)
        p.ring((0,.166+.105*step,0),r-.313,.04,.022,TEAL,"Card",48,36,145,edge=CORE)
    # The outer edge of the stepped fan faces the D block. Two extra shallow
    # folds turn the perches into a reversible staircase at the middle aisle.
    for j,height in enumerate((.249,.137)):
        r=6.304+j*.355
        p.ring((0,height,0),r,.362,height-.009,PALE,"Card",12,77,103,edge=PUTTY)
        p.ring((0,height+.014,0),r-.056,.033,.024,TEAL,"Card",12,77,103,edge=CORE)
        for step in range(7):
            a=78.9+3.7*step
            t=a*pi/180
            book.block(((r-.178)*cos(t),.014,(r-.178)*sin(t)),.384,.431,height-.014,-a,"Deck")
    for k in range(16):
        t=(31+k*7.25)*pi/180
        if k in (5,6,7,8,9,10,11,12):continue
        q=(4.38*cos(t),.314,4.38*sin(t))
        sphere(p,q,.214,MARL)
        p.disc((q[0],.123,q[2]),.158,.029,KRAFT)
        book.block((q[0],.08,q[2]),.335,.335,.487,role="Seat")
    book.block((0,.023,0),7.743,7.739,.105,role="Deck")
    for j in range(1,4):
        book.block((0,.023,0),7.743,7.739,.105,22.5*j,"Deck")
    for j in range(3):
        for k in range(16):
            a=38.6+k*6.9
            r=5.02+.371*j
            book.block((r*cos(a*pi/180),.046,r*sin(a*pi/180)),.397,.649,.117+j*.105,-a,"Deck")


RUSSET="bc5140"


def coops(book: Book) -> None:
    """Tongue-and-groove timber boards, cubbies open on the courtyard side, ribbed edge of the roof."""
    for n,side in enumerate((-1,1)):
        q=(side*3.607,.198,4.761+.321*n)
        yaw=side*34
        p=book.part(f"Dovecote{n}",q,(0,yaw,0))
        book.block(q,1.857,1.282,2.819,yaw)
        wall(p,0,.499,-.618,1.814,1.035,1.252,CREAM,"Corrugated",MARL,PALE)
        p.slab((0,.132,0),(2.008,.178,1.373),MARL,"Kraft",KRAFT)
        for i in range(8):
            c=("ebad58","da8e44","edac57","e09a4e")[(i+n)%4]
            for s in (-1,1):
                p.slab((s*.875,1.048+.183*i,.02),(.132,.18,1.24),c,"Kraft",c)
                wall(p,s*.746,1.049+.183*i,-.614,.294,.18,.131,c,"Kraft",CORE)
            p.slab((0,1.047+.183*i,.643),(1.892,.18,.142),c,"Kraft",c)
        wall(p,0,1.74,.486,1.692,1.528,.107,SHUTTER,"Kraft",SHADOW)
        for x in (-.67,0,.67):
            p.slab((x,1.732,.081),(.061,1.438,.833),BISCUIT,"Kraft",SHADOW)
        for y in (1.03,1.696,2.358):
            p.slab((0,y,.031),(1.688,.062,.923),BISCUIT,"Kraft",CEDAR)
            p.slab((0,y,-.447),(1.729,.085,.042),CORE,"Kraft",SHADOW)
        p.slab((0,.966,-.089),(1.941,.132,1.617),PALE,"Card",CORE)
        for s in (-1,1):
            p.slab((s*.691,1.704,-.642),(.061,1.51,.099),BUCKRAM,"Card",PATINA)
            p.slab((s*.791,1.704,-.693),(.185,1.51,.04),SKY,"Frost",SKY)
            for r in range(4):
                p.beam((s*(.697+r*.053),.998,-.714),(s*(.697+r*.053),2.372,-.714),.014,TEAL)
            p.rod((s*.831,2.328,-.724),(s*.832,2.321,-.684),.047,CORE,"Gold",7)
        p.slab((0,2.461,.044),(2.167,.147,1.692),CORE,"Kraft",KRAFT)
        for s in (-1,1):
            p.cut([(-.942,2.463),(.004,2.814),(.942,2.463)],s*.67,.051,BISCUIT,"Kraft",KRAFT)
            p.panel([(0,2.832,-.922),(1.182*s,2.461,-.922),(1.182*s,2.461,.948),(0,2.832,.948)],
                    (0,-.079,0),BUCKRAM,"Corrugated",KRAFT)
            for j in range(8):
                dx=j*.15
                p.rod((dx*s,2.84-.317*dx,-.939),(dx*s,2.84-.317*dx,.943),.049,TEAL,"Card",6)
                p.rod((dx*s,2.84-.317*dx,-.952),(dx*s,2.84-.317*dx,-.94),.029,SHUTTER,"Card",6)
        p.slab((0,2.859,0),(.104,.121,1.949),SHUTTER,"Card",TEAL)
        mail_plane(p,(0,.55,-.704),.369,RED)
        for i in range(3):
            u=(-.426+.444*i,2.839-.125*abs(i-1),-.412-.081*i)
            squab=book.part(f"Roost{n}_{i}",u,(0,165-14*n+i*15,0),parent=p,scale=(.71,.71,.71))
            body(squab,i%2)
            squab.local((0,.362,.221))
            head(squab,i%2)
            squab.local()
            for s in (-1,1):
                squab.local((s*.107,.329,.092),(0,s*72,-s*12))
                wing(squab,s,i%2)
                squab.local((s*.065,.149,0))
                foot(squab)


BUCKRAM="38616c"


def plaza(book: Book) -> None:
    for side in (-1,1):
        q=(5.262*side,.111,.493)
        pit=book.part(f"TreeSeat{side}",q)
        pit.disc((0,.27,0),.913,.318,BISCUIT,"Kraft",24,edge=MARL)
        pit.disc((0,.286,0),.77,.074,PATINA,"Leaf",24,edge=SHADOW)
        pit.ring((0,.367,0),.944,.243,.134,CREAM,"Card",24,edge=CORE)
        for j in range(14):
            a=j*tau/14
            tuft(pit,(.591*cos(a),.308,.591*sin(a)),.262,CANOPY,j*199+10,6)
        book.block(q,1.636,1.634,.415,role="Planter")
        book.block(q,.319,.317,3.612,role="Trunk")
        tree(book.part(f"BlossomStand{side}",(q[0],.321,.478),scale=(.881,1.128,.881)),
             446+side*4,BLOOM if side<0 else LEMON,True)
        q=(4.363*side,.091,-1.994)
        bench(book.part(f"StoneBench{side}",q,(0,side*65,0)))
        book.block(q,1.935,.51,.951,65*side,"Seat")
        q=(5.18*side,.021,2.157)
        flower_bed(book.part(f"Jasmine{side}"),q,.881,.516,(CREAM,PALE,SUN,ROSE),94+side,29)
        book.block(q,1.353,.901,.523,role="Planter")
    board=book.part("Bulletin",(-3.856,.071,-3.953),(0,-41,0))
    for side in (-1,1):
        board.rod((side*.782,0,0),(side*.782,1.928,0),.052,TEAL,n=6)
        board.disc((side*.782,.161,0),.137,.172,CORE)
        board.disc((side*.782,1.984,0),.119,.138,GOLD)
    wall(board,0,1.318,-.141,1.796,1.179,.169,TEAL,"Card",CREAM,CORE)
    wall(board,0,1.322,-.162,1.678,1.062,.046,"bf8251","Kraft",CORE)
    for i in range(5):
        x=-.544+.282*i
        board.local((x,1.228+.176*cos(i*4.081),-.183-i*.032),(0,0,-9+3.28*i))
        wall(board,0,0,0,.477,.566,.019,(CREAM,"fbc65e",PALE,"e7ece1",ROSE)[i],"Book",CORE)
        mail_plane(board,(0,.069,-.019),.182,RED if i%2==0 else TEAL)
        for k in range(3):
            wall(board,-.044,-.07-.042*k,-.006,.266-.026*k,.019,.009,NAVY,"Stationery",CORE)
        board.oval((0,.228,-.028),.027,.027,.032,RED)
    board.local()
    board.slab((0,2.02,0),(2.113,.091,.616),MARL,"Corrugated",KRAFT)
    book.block((-3.856,0,-3.953),1.878,.399,2.01,-41)
    for k in range(3):
        q=(3.076+k*.491,.087,-4.832+k*.122)
        bicycle(book.part(f"Bike{ k }",q,(0,73+5*k,0)),(TEAL,RED,SUN)[k])
        book.block(q,1.947,.436,1.166,73+5*k,"Rail")


def body(p: Part,dye: int) -> None:
    c=(CREAM,FROST,"819ab2",PALE)[dye]
    shell(p,[(-.32,.264,.039,.037),(-.19,.272,.132,.089),(-.091,.25,.171,.135),
             (.074,.262,.164,.152),(.181,.244,.136,.117),(.252,.262,.078,.079),(.277,.266,.02,.023)],10,c)
    for j in range(5):
        x=(j-2)*.071
        p.blade((0,.251,-.14),(x,.332-.014*abs(j-2),-.516+.008*abs(j-2)),X*.064,Y*.031,
                tint(c,.051*j,"50718c"),fold=tint(c,.27,INKBLUE))
    for side in (-1,1):
        p.cut([(0,.142),(.133*side,.272),(.116*side,.357),(.03*side,.388)],.168,.026,
              "dbdee1" if dye!=2 else PATINA,"Origami",SKY)
        p.beam((side*.019,.209,.238),(side*.11,.279,.165),.016,TEAL if dye==2 else "e8d5b5")


def head(p: Part,dye: int) -> None:
    c=(CREAM,"e7ebe2","436e7c","fff8d8")[dye]
    # Paired folded lozenges make the elastic throat, eyes sit on their own discs.
    shell(p,[(-.122,.028,.018,.018),(-.061,.052,.091,.129),(.024,.084,.109,.138),
             (.093,.084,.083,.107),(.128,.067,.052,.052),(.144,.083,.025,.024)],10,c)
    for s in (-1,1):
        p.blade((0,-.178,-.104),(s*.028,.137,.052),X*.109,Vector((.034*s,.014,.03)),
                c if dye!=2 else "247e83",fold=c)
        axis=Vector((s*.925,0,.389))
        q=Vector((s*.084,.106,.078))
        p.rod(q,q+axis*.025,.033,"e9a863","Gold",10)
        p.rod(q+axis*.022,q+axis*.031,.024,INK,"Card",11)
        p.rod(q+axis*.031+Y*.009,q+axis*.034+Y*.009,.008,CREAM,"Card",8)
    p.panel([(-.048,.065,.109),(0,.109,.132),(.048,.065,.109),(0,.039,.232)],(0,-.017,0),CHERRY,"Origami",RUSSET)
    p.blade((0,.011,.112),(0,.031,.214),X*.041,Y*.013,"c24c3d")
    p.beam((-.023,.083,.132),(.022,.084,.128),.029,PALE)


def wing(p: Part,s: int,dye: int) -> None:
    # Wings originate at the scapula. Folding them aft hides the primary feathers under the coverts.
    c=(CREAM,PALE,"859eb4",FROST)[dye]
    outline=[(0,.008,.142),(s*.161,.047,.21),(s*.282,.033,.178),(s*.421,.024,.124),
             (s*.603,.005,-.018),(s*.391,-.017,-.223),(s*.13,-.049,-.243),(0,-.023,-.133)]
    p.panel(outline,(0,-.018,0),c,"Origami",CORE,SKY)
    for i in range(7):
        t=i/6
        root=Vector((s*.166,.023,.172-.219*t))
        tip=Vector((s*(.688-.364*t),.037-.059*t,.028-.339*t))
        p.blade(root,tip,Vector((0,0,.059)),Y*.034,tint(c,.031*i,INKBLUE),fold=tint(c,.083+.032*i,INKBLUE))
        if i>1:p.beam(root.lerp(tip,.52)+Y*.024,root.lerp(tip,.82)+Y*.013,.009,SKY)
    for i in range(4):
        p.blade((0,.014,.07),(s*(.32-.031*i),.071,.174-i*.096),Vector((0,0,.079)),Y*.042,
                c if i%2 else tint(c,.063,INKBLUE))


def foot(p: Part) -> None:
    p.stroke([(0,.013,0),(0,-.064,-.041),(0,-.139,.026)],.021,RUSSET)
    for i in (-1,0,1):
        p.beam((0,-.137,.024),(i*.042,-.144,.125-abs(i)*.031),.018,CHERRY)
    p.beam((0,-.135,.022),(0,-.146,-.02),.019,RUSSET)


def birds(book: Book) -> None:
    seed=Random(498)
    samples={}
    def reuse(kind: str,form: tuple,pivot: Part,label: str,draw,at: Vector|P) -> Part:
        key=kind,form
        if key in samples:
            return book.link(samples[key],label,at,parent=pivot)
        part=book.part(label,at,parent=pivot)
        samples[key]=part
        draw(part,*form)
        return part
    for i in range(16):
        a=i*.817+pi
        r=RADIUS if i==0 else seed.uniform(.821,3.951)
        size=1.387 if i==0 else seed.uniform(.769,1.181)
        dye=1 if i==0 else (2 if i%3==1 or i==5 else (3 if i%4==0 else i%2))
        root=book.part(f"Pigeon{i}",(r*cos(a),.147,r*sin(a)),(0,seed.uniform(-180,180),0),scale=(size,size,size))
        belly=reuse("hull",(dye,),root,f"Keel{i}",body,ZERO)
        throat=reuse("head",(dye,),belly,f"Crop{i}",head,(0,.349,.187))
        for s in (-1,1):
            reuse("wing",(s,dye),belly,f"Pinion{i}_{s}",wing,(s*.108,.311,.091))
            reuse("paw",(),root,f"Foot{i}_{s}",foot,(s*.058,.155,-.007))
        if i==0:
            p=book.part("RunnerPost",(.006,-.103,.244),(0,0,0),parent=throat)
            for s in (-1,1):
                for j in range(6):
                    p.oval((.135*s,-.133+.053*j,.007),.023,.027,.016,CUT,n=7)
                    p.oval((-.131+.053*j,.127*s,.007),.027,.023,.016,CUT,n=7)
            wall(p,0,0,0,.264,.257,.024,GOLD,"Gold",KRAFT,GOLD)
            wall(p,0,0,-.011,.243,.227,.014,PALE,"Stationery",KRAFT,PALE)
            p.rod((0,.128,.051),(0,.149,-.011),.016,RED,n=7)
    for i in range(6):
        p=book.part(f"Score{i}")
        a=pi+i*pi/4
        u=Vector((cos(a),0,sin(a)))
        v=u.cross(Y)
        for k in range(7):
            angle=a-.748+k*.104
            q=Vector((cos(angle),0,sin(angle)))*RADIUS
            p.disc(q+Y*.167,.063,.019,GOLD,"Gold",9,edge=CORE)
        for s in (-1,1):
            origin=u*(RADIUS+s*.303)+Y*.133
            for k in range(3):
                ends=origin+u*(s*(.239+.057*k))+v*(.42-.14*k)
                p.blade(origin,ends,u*.106,Y*.053,CUT,vein=True)
        # End plates for the lead bird's silhouette.
        p.disc(u*RADIUS+Y*.166,.123,.024,RED if i==0 else PATINA,"Card",10,edge=CORE)


def make() -> None:
    book=Book("PigeonCourt")
    flagstone(book)
    coops(book)
    plaza(book)
    birds(book)
    book.save()

