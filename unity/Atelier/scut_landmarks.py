"""Spaces composed around an actual stage, light well, oculus or reading desk.
The exhibition content and furniture layouts are interpretations for the game.
"""
from math import sin, cos, pi, tau
from campus_plan import box_at
from craft import CORE, CREAM, GOLD, RED, Y, tint
from scut_levels import INK, STEEL, OAK, EDGE, CLAY
from scut_furniture import JADE, MILK, LIT, platform, chair, grand, monitor
from scut_displays import paper_wing

MAHOGANY, WINE, IVORY, SLATE = '6e352c', '932c37', 'e8c597', '395661'


def drapes(p,x,z,y,top,width,shade):
    for k in range(9):
        a=x+width*(k/9-.5);b=a+width/9
        za=z-.146*(k%2);zb=z-.146*(1-k%2)
        p.panel([(a,y,za),(b,y,zb),(b,top,zb),(a,top,za)],(0,0,.029),
                tint(shade,.129 if k%2 else -.12),'Kraft',MAHOGANY)
        for h in (.094,.142):p.beam((a,y+h,za-.013),(b,y+h,zb-.013),.022,GOLD,'Gold')
    p.slab((x,y+1.138,z-.151),(width,.114,.053),GOLD,'Gold')


def music_stand(p):
    for side in (-1,1):
        p.beam((0,.151,0),(.286*side,.024,-.128),.027,INK)
        p.oval((side*.224,1.102,.037),.023,.022,.036,GOLD,n=7)
    p.beam((0,.146,0),(0,.024,.203),.028,INK)
    p.rod((0,.124,0),(0,1.14,0),.021,STEEL,n=7)
    p.slab((0,1.172,.015),(.58,.434,.047),INK,'Book',EDGE)
    p.slab((0,.965,-.022),(.581,.038,.121),EDGE)
    for side in (-1,1):
        p.slab((.128*side,1.169,-.018),(.244,.358,.023),MILK,'Book',OAK)
        for j in range(6):p.slab((side*.128,1.277-j*.041,-.035),(.179-.041*(j%3),.009,.013),SLATE)


def rehearsal_seat(p):
    chair(p,0,-.381,-1,WINE)
    p.local((0,0,.387),(0,180,0));music_stand(p);p.local()


def strings(p):
    # Two hand-cut string instruments on a padded rack, with bridges and bows.
    p.slab((0,.073,0),(1.873,.146,.643),MAHOGANY,'Book',EDGE)
    p.slab((0,.171,0),(1.764,.073,.586),INK,'Book',GOLD)
    for side in (-1,1):
        x=side*.438
        p.slab((x,.87,.177),(.05,1.393,.054),STEEL)
        p.slab((x,1.484,.117),(.274,.045,.164),STEEL)
        p.rod((x,.182,0),(x,.444,0),.024,INK,n=6)
        for y,r in ((.574,.232),(.832,.171)):
            p.oval((x,y,-.117),r,r*.95,.224,'a5512a','Kraft',18,EDGE)
            p.oval((x,y,-.131),r-.027,r*.95-.027,.026,'d08a43','Book',18)
        p.slab((x,1.218,-.116),(.073,.946,.071),EDGE)
        p.slab((x,1.184,-.153),(.054,.801,.024),INK)
        for j in range(4):
            p.slab((x+.051*(1 if j%2 else -1),1.581+j*.041,-.128),(.071,.02,.025),INK)
            p.beam((x+.013*(j-1.5),.461,-.216),(x+.009*(j-1.5),1.651,-.176),.004,CREAM)
        p.slab((x,.686,-.176),(.116,.051,.096),MILK)
        p.beam((x+.208,.201,-.13),(x+.302,1.366,.029),.017,EDGE)
        p.oval((x,1.72,-.143),.067,.068,.081,OAK,'Kraft',10)


def concert(room):
    # The platform stops before the staircase. The balcony looks through the
    # actual opening above the piano. A full raised stage on 3F would cap the well.
    p=room.p;z=room.z;u=-1.56;r=3.173;depth=3.662;y=.143;v=z-depth/2-.284
    podium=box_at(u,v,2*r,depth,0)
    assert room.base.covers(podium)
    room.stage=podium,y
    p.slab((u,y/2,v),(2*r,y,depth),'b97147','Book',EDGE)
    room.book.block((u,0,v),2*r,depth,y,role='Deck',parent=p)
    for j in range(12):
        p.slab((u,y+.004,z-.464-j*.301),(2*r-.057,.005,.012),EDGE)
        for k in range(3):p.slab((u+(k-1)*1.69+.44*(j%2),y+.005,z-.464-j*.301),(.011,.005,.292),EDGE)
    for n in range(7):
        x=u+(n-3)*.852
        p.slab((x,.078,v-depth/2-.009),(.356,.043,.024),LIT,'Lamplight')
    piano=room.book.part('Piano_Music_0',(-1.971,y,z-1.989),(0,22,0),p)
    grand(piano)
    room.book.block((0,.003,0),1.562,2.16,1.826,parent=piano)
    room.book.block((0,0,-1.348),.837,.467,.536,role='Seat',parent=piano)
    room.taken.extend([box_at(-1.971,z-1.989,1.562,2.16,22),box_at(-2.476,z-3.239,.837,.467,22)])
    stand=room.book.part('Conductor',(.036,y,z-2.18),(0,-24,0),p)
    music_stand(stand)
    room.book.block((0,0,0),.615,.471,1.389,parent=stand)
    room.taken.append(box_at(.036,z-2.18,.615,.471,-24))
    # Graduated wooden diffusers across the full double-height rear wall.
    p.slab((u,1.786,z-.239),(6.071,3.217,.104),MAHOGANY,'Book',EDGE)
    for j in range(22):
        x=u+(j-10.5)*.213;high=2.037+.973*(.5+.5*cos(j*.578))
        p.slab((x,.221+high/2,z-.364),(.166,high,.146),('a95738','ce8957','dbab72')[j%3],'Book',EDGE)
        p.slab((x,.228+high,z-.392),(.161,.034,.145),LIT,'Lamplight')
    for side in (-1,1):
        x=u+side*(r-.373)
        drapes(p,x,z-.491,.187,3.481,.784,WINE)
        room.book.block((x,0,z-.521),.826,.26,3.46,parent=p)
        room.taken.append(box_at(x,z-.521,.826,.26,0))
        for j in range(3):
            xv=u+side*(.597+j*.689)
            p.rod((xv,4.59,1.419),(xv,4.277,1.419),.032,INK,n=6)
            p.rod((xv,4.347,1.419),(xv,4.076,1.557),.104,INK,n=9,top=.154)
            p.rod((xv,4.083,1.552),(xv,4.032,1.583),.131,LIT,'Lamplight',10)
    p.slab((-1.868,4.617,1.419),(5.303,.101,.107),SLATE,'Book',EDGE)
    for x in (-4.268,.532):p.rod((x,4.608,1.419),(x,6.747,1.419),.026,INK,n=6)
    room.add('strings',-5.316,.021,1.911,.678,1.811,strings,-90)
    from scut_rooms import seat
    for j in range(4):
        for x in (-4.978,-3.346,-1.713,1.684,3.353):
            room.add('seat',x,.792-j*1.298,1.464,.828,.977,seat,role='Seat')


def rehearsal(room):
    p=room.p;z=room.z
    room.board(-2.384,z-.472,0,'slate','弦乐合奏排练')
    room.add('strings',2.444,z-.58,1.92,.686,1.817,strings)
    room.add('strings',-room.x+.637,2.745,1.92,.686,1.817,strings,-90)
    room.shelf(-room.x+.564,-2.834,-90,True)
    for j in range(3):
        for x in (-4.27,-3.04,-1.81,1.82,3.133):
            a=19 if x<0 else -18
            room.add('practice',x,2.949-2.31*j,.738,1.422,1.409,rehearsal_seat,a,role='Seat',gap=.145)
    for j in range(9):
        x=(j-4)*1.076
        high=room.dy-.406-.061*(j%2)
        p.slab((x,high,1.114),(.542,.158,4.643),('c07a54','a95837')[j%2],'Book',EDGE)
        for v in (-.694,2.81):p.slab((x,(room.dy+high)/2,v),(.019,room.dy-high,.019),INK)
    room.sofa(-2.437,-z+.883,180)
    room.board(3.043,-z+.407,180,'exhibit','排练时间表')


def balcony(room):
    from scut_rooms import seat
    p=room.p
    for x in (-3.177,-1.618,1.677,3.292):
        for z in (-4.667,-3.454):room.add('seat',x,z,1.461,.824,.985,seat,role='Seat')
    # Brass rails follow the opening without extending over the lower concert seats.
    x,z,w,d=room.h.wells[0]
    for side in (-1,1):
        p.slab((x,1.035,z+side*d/2),(w,.061,.12),GOLD,'Gold')
        p.slab((x+side*w/2,1.035,z),(.118,.061,d),GOLD,'Gold')
    for i in range(10):
        u=x+(i-4.5)*.518
        p.slab((u,-.128,z-d/2+.044),(.49,.257,.093),WINE,'Kraft',MAHOGANY)
        p.slab((u,-.234,z-d/2+.103),(.476,.031,.026),GOLD,'Gold')
    for side in (-1,1):room.board(side*2.36,room.z-.471,0,'exhibit','音乐社场刊' if side<0 else '演出季')
    for x in (-4.468,-2.205,.053):
        for j in range(5):p.slab((x,1.679+.149*j,room.z-.263),(2.152,.031,.047),MAHOGANY)
    room.shelf(4.869,room.z-.467,0,True)


def lattice(p,width,height):
    # A continuous wood grid with alternating recessed diamond motifs.
    for side in (-1,1):
        p.slab((side*width/2,0,0),(.059,height+.071,.093),MAHOGANY,'Book',EDGE)
        p.slab((0,side*height/2,0),(width,.059,.097),MAHOGANY,'Book',EDGE)
    for i in range(5):
        x=width*(i-2)*.193
        p.slab((x,0,0),(.029,height,.047),EDGE)
        for side in (-1,1):
            y=side*height*.251
            p.stroke([(x-.087,y,0),(x,y+.134,0),(x+.087,y,0),(x,y-.134,0),(x-.087,y,0)],.027,OAK,'Kraft')
    for i in (-1,0,1):p.slab((0,height*.305*i,0),(width,.036,.059),EDGE)


def joinery(p):
    platform(p,c=MAHOGANY)
    for i in range(3):
        u=(i-1)*.692
        p.slab((u,.973,0),(.596,.095,.584),SLATE,'Book',GOLD)
        p.slab((u,1.221,.031),(.176,.431,.191),EDGE,'Book',MAHOGANY)
        for k in range(i+1):
            y=1.337+.104*k
            p.slab((u,y,0),(.323+k*.097,.091,.206),OAK,'Book',EDGE)
            p.slab((u,y+.053,0),(.146,.076,.309+.058*k),MAHOGANY,'Book',EDGE)
        p.slab((u,1.435+.105*i,0),(.572,.068,.484),SLATE,'Book',EDGE)
        for k in range(4):p.slab((u+.128*(k-1.5),1.479+.105*i,0),(.047,.048,.483),'70847d','Book',INK)


def heritage(room):
    p=room.p;x,z,w,d=room.h.wells[0]
    for side in (-1,1):
        for sign in (-1,1):
            a=x+side*(w/2+.146);b=z+sign*d/2
            for j in range(3):
                p.slab((a,room.dy-.514+j*.12,b),(.386+j*.226,.126,.379+j*.224),
                       (MAHOGANY,OAK,EDGE)[j],'Book',MAHOGANY)
            p.slab((a,.176,b),(.287,.353,.287),SLATE,'Book',INK)
        top=room.dy-.336
        p.slab((x,top,z+side*d/2),(w+.38,.238,.171),MAHOGANY,'Book',EDGE)
        p.slab((x,top-.049,z+side*(d/2+.092)),(w-.143,.043,.022),GOLD,'Gold')
        p.slab((x+side*(w/2+.141),top,z),(.163,.23,d+.08),EDGE,'Kraft',MAHOGANY)
        for i in range(5):
            v=z+(i-2)*.637
            p.slab((x+side*(w/2+1.286),top+.117,v),(2.293,.14,.093),OAK,'Book',EDGE)
    if room.i==0:
        p.slab((x,.011,z),(w,.021,d),'8f9c90','Kraft',EDGE)
        for j in range(7):
            v=z+(j-3)*.482
            for i in range(5):
                u=x+(i-2)*.694
                p.slab((u,.025,v),(.683,.013,.467),('a4ae9c','b7b6a8','a9a592')[(i+2*j)%3],'Kraft',SLATE)
        for side in (-1,1):
            for sign in (-1,1):
                a=x+side*(w/2-.083);b=z+sign*(d/2-.117)
                p.disc((a,.044,b),.127,.012,SLATE,n=12)
                for j in range(4):p.slab((a+(j-1.5)*.042,.045,b),(.014,.016,.152),INK)
        room.partition(-3.92,.634,6.797,90,'乡土建筑展',True)
        room.add('joinery',-6.283,.737,2.31,.894,1.789,joinery,-90)
        room.board(2.562,room.z-.546,0,'exhibit','青砖的烧制')
        room.sofa(-2.77,room.z-.906)
        room.pot(-6.447,-room.z+.991)
    else:
        for key,u,v,rot in (('梁架与瓦作',-7.262,2.496,-90),('柱础与斗拱',-3.486,4.565,0),('木构的榫接',3.383,4.556,0)):
            stand=room.add('joinery',u,v,2.319,.898,1.789,joinery,rot)
            if stand:room.sign(stand,key,0,.473,-.442,.134,INK)
        room.sofa(-5.96,-room.z+.902,180)
        room.board(2.873,-room.z+.413,180,'exhibit','木作图纸')
        room.chair_pair(6.19,-room.z+1.436,180,'design')
    for side in (-1,1):
        for j in range(3):
            u=side*(2.793+j*1.811)
            p.local((u,1.629,room.z-.231));lattice(p,1.48,1.886)
        p.local()
    for side in (-1,1):
        u=-3.367 if side<0 else 1.906
        p.rod((u,room.dy-.193,3.235),(u,room.dy-.691,3.235),.022,EDGE,n=6)
        p.rod((u,room.dy-.976,3.235),(u,room.dy-.558,3.235),.211,RED,'Origami',10,.183)
        p.disc((u,room.dy-.959,3.235),.18,.04,LIT,'Lamplight',10)
        p.rod((u,room.dy-1.144,3.235),(u,room.dy-.979,3.235),.031,GOLD,n=6)


def scope(p):
    # A tabletop telescope on a tripod with two rotating paper collars.
    for i in range(3):
        a=i*tau/3
        u=.434*cos(a);v=.434*sin(a)
        p.beam((u,.049,v),(0,1.191,0),.051,OAK,'Kraft')
        p.disc((u,.056,v),.055,.052,INK,n=8)
        p.beam((u*.51,.583,v*.51),(0,.583,0),.028,INK)
    p.disc((0,1.19,0),.153,.107,STEEL,n=12)
    p.rod((0,1.174,0),(0,1.399,0),.051,INK,n=9)
    p.rod((0,1.287,.352),(0,1.544,-.413),.089,IVORY,'Book',14,.142)
    for z,r,c in ((-.434,.151,STEEL),(-.201,.138,INK),(.164,.112,'b97735'),(.328,.096,STEEL)):
        p.rod((0,1.407-.336*z,z),(0,1.388-.336*z,z+.053),r,c,'Kraft',14)
    p.rod((0,1.56,-.447),(0,1.54,-.393),.123,'488098','Window',14)
    p.rod((0,1.224,.528),(0,1.305,.289),.047,INK,n=10)
    p.rod((0,1.226,.52),(0,1.256,.436),.057,STEEL,n=10)
    for k in (-1,1):p.oval((k*.143,1.38,-.028),.034,.034,.062,GOLD,'Gold',9)


def star_chart(p):
    # Three graduated rings tilt in different directions around the spindle.
    p.disc((0,.105,0),.653,.103,INK,n=23,edge=EDGE)
    p.rod((0,.104,0),(0,.882,0),.265,STEEL,n=12,top=.169)
    p.disc((0,.889,0),.481,.077,OAK,n=18)
    p.rod((0,.853,0),(0,1.538,0),.034,GOLD,n=7)
    p.rod((0,1.326,0),(0,1.612,0),.122,GOLD,'Origami',10)
    for j,(pitch,rot,radius) in enumerate(((12,21,.44),(68,36,.541),(95,112,.613))):
        p.local((0,1.459,0),(pitch,rot,0))
        p.ring((0,.012,0),radius,.034,.034,('bf823d',JADE,CLAY)[j],'Book',30,edge=GOLD)
        for i in range(12):
            a=i*tau/12
            p.beam(((radius-.063)*sin(a),.019,(radius-.063)*cos(a)),
                   (radius*sin(a),.019,radius*cos(a)),.013,MILK)
        p.local()


def window_gallery(room):
    p=room.p
    # The circular openings span the upper landing. Install sighting equipment
    # on the solid west floor. The east flight and both exits stay unobstructed.
    for i,(u,v,rot) in enumerate(((-9.934,-6.81,0),(-11.743,-5.11,-27),(-8.148,-5.393,21))):
        room.add('scopeStand',u,v,1.009,1.149,1.74,scope,rot,gap=.46)
    room.add('armillary',-8.342,1.438,1.353,1.353,2.102,star_chart,gap=.65)
    room.add('armillary',6.474,2.506,1.353,1.353,2.102,star_chart,gap=.65)
    room.partition(-6.17,3.273,8.14,90,'天文观测记录')
    room.partition(5.056,2.493,9.614,-90,'光学展示区')
    for side in (-1,1):
        room.board(side*9.441,room.z-.478,0,'slate','光线与透镜' if side>0 else '行星轨道')
        room.work(side*10.334,4.593,0,'optics')
        room.work(side*11.901,1.431,side*90,'optics')
        room.sofa(side*2.784,1.564,0)
        room.chair_pair(side*3.076,5.667,0,'design')
        room.board(side*2.753,room.z-.527,0,'exhibit','实验开放日')
    # Overhead constellation cut from card. Do not cover the sight line.
    z=-2.152
    path=[(-3.993,2.691,z),(-2.228,2.998,z+.186),(-1.038,2.689,z-.33),(.719,2.982,z-.06),
          (1.613,2.69,z-.583),(3.223,2.747,z-.331),(3.138,3.098,z+.34),(.719,2.982,z-.06)]
    p.stroke(path,.022,GOLD,'Gold')
    for x,y,z in path[:-1]:
        p.rod((x,y,z),(x,room.dy-.157,z),.013,INK,n=6)
        p.rod((x,y-.102,z),(x,y+.087,z),.084,LIT,'Lamplight',8)
    for i in range(24):
        a=tau*i/24;u=-9.928;v=-6.626
        p.beam((u+1.064*cos(a),.014,v+1.064*sin(a)),(u+(1.136+.085*(i%3==0))*cos(a),.014,v+(1.136+.085*(i%3==0))*sin(a)),.026,STEEL,normal=Y,depth=.009)
    p.ring((-9.928,.013,-6.626),1.301,.032,.006,CLAY,'Book',40)
    p.slab((-9.89,2.663,-4.322),(3.43,.461,.104),INK,'Book',EDGE)
    for u in (-11.32,-8.48):p.slab((u,3.092,-4.32),(.022,.549,.03),STEEL)
    room.sign(p,'圆窗观测廊',-9.89,2.668,-4.246,.201,CREAM,180)


def arbour(room):
    p=room.p
    for side in (-1,1):
        v=.218+side*2.551
        for i in range(14):
            x=-7.164+.419*i
            if i%3!=1:continue
            y=2.306+.096*(i%4)
            p.rod((x,y,v),(x,2.81,v),.015,SLATE,n=6)
            p.rod((x,y-.094,v),(x,y+.104,v),.119,LIT,'Lamplight',9,.097)
            p.disc((x,y+.131,v),.144,.072,STEEL,n=9)
        for i in range(6):
            x=-7.241+.999*i
            p.stroke([(x+.077*k,2.817-.084*sin(pi*k/13),v-.031*side) for k in range(14)],.014,JADE)
            for k in range(1,12,2):
                a=x+.077*k;y=2.832-.084*sin(pi*k/13)
                p.blade((a,y,v),(a+.062,y-.183,v-.104*side),(.077,0,.057),(0,.038,.017),'84a34f')
    for j in range(20):
        x=-7.363+j*.304
        p.slab((x,.011,.223),(.296,.016,5.443),('c59169','cc9a6b','c7976a')[j%3],'Book',EDGE)
        for s in (-1,1):p.disc((x,.021,.223+s*2.655),.016,.005,EDGE,n=6)
    def potting(c):
        platform(c,c=STEEL)
        for i in range(4):
            u=-.819+i*.343
            c.rod((u,.927,.111),(u,1.197,.111),.091,CLAY,'Origami',9,.144)
            c.disc((u,1.202,.111),.129,.027,EDGE,n=9)
            for j in range(3):
                a=j*tau/3
                c.blade((u,1.187,.111),(u+.122*sin(a),1.312+.043*j,.111+.104*cos(a)),(.029,.016,.051),(0,.051,0),JADE)
            c.slab((u,1.329,-.026),(.029,.254,.017),OAK)
            c.slab((u,1.439,-.031),(.178,.086,.027),MILK,'Book',EDGE)
        c.rod((.74,.927,0),(.74,1.299,0),.183,JADE,'Kraft',11)
        c.rod((.812,1.077,.013),(1.093,1.376,.014),.054,STEEL,n=8,top=.082)
        c.stroke([(.563,1.235,0),(.517,1.464,0),(.797,1.508,0),(.872,1.234,0)],.031,JADE)
    u=room.add('potting',-6.519,.328,2.31,.902,1.518,potting,-90)
    if u:room.sign(u,'种植日志',0,.495,-.461,.163,INK)
    room.board(-3.877,4.839,0,'exhibit','屋顶植物图鉴')


def hangar(room):
    # A mobile hangs through the centre of the four galleries above the floor.
    p=room.p
    if room.i==0:
        for i in range(11):
            a=i*2.34;u=-.41+1.063*cos(a);v=1.063*sin(a);y=3.134+.747*i
            p.rod((u,y,v),(u,room.h.top-.328,v),.012,STEEL,n=6)
            p.local((u,y,v),(-7+i%4*7,72+i*38,12-i%4*8))
            paper_wing(p,.526 if i%2 else .458,(STEEL,CLAY,JADE)[i%3]);p.local()
    elif room.i==1:
        room.add('armillary',-5.924,3.943,1.353,1.353,2.102,star_chart)
        room.chair_pair(-5.16,-4.694,180,'design')
        room.work(4.037,3.951,0,'robot')
    elif room.i==2:
        room.board(-6.622,5.771,0,'exhibit','试飞进度')
        room.work(-5.317,-.191,-90,'robot')
    x,z,w,d=room.h.wells[0]
    for i in range(4):
        p.local((x,0,z),(0,i*90,0))
        p.slab((0,room.dy-.312,2.22),(4.542,.137,.19),MILK,'Book',OAK)
        p.slab((0,room.dy-.389,2.26),(4.331,.033,.077),LIT,'Lamplight')
    p.local()


def showcase(room):
    if room.key=='Music':
        (concert,balcony,rehearsal)[room.i](room)
        return True
    if room.key=='Renhou':
        heritage(room)
        return True
    if room.key=='D3' and room.i==4:
        window_gallery(room)
        return True
    if room.key=='D1' and room.i==4:arbour(room)
    if room.key=='Create':hangar(room)
    return False
