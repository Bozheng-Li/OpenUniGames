"""Small folding models that can be inspected at the case and in the album.

All miniatures occupy a separate mesh on the real plinth. Their stands and
viewing positions share the same floor coordinates as the walking routes.
"""
from math import sin, cos, radians, pi, tau

import shapely as sh
from campus_plan import box_at
from craft import CREAM, GOLD, RED, Y, tint
from scut_levels import INK, STEEL, OAK, EDGE, CLAY
from scut_furniture import JADE, MILK, LIT, grand
from scut_displays import paper_wing

LAKE, TILE, LEAF, RICE = '62b4b9', '39616a', '7da34d', 'f6d49b'


def foundation(p, colour=INK, w=1.314, d=.781):
    for y,h,a,c in ((.023,.046,0,colour),(.052,.014,.023,GOLD),(.073,.032,.041,colour)):
        p.slab((0,y,0),(w-a,h,d-a),c,'Book',EDGE)


def moon(p):
    foundation(p,STEEL)
    p.slab((0,.103,0),(1.202,.034,.668),MILK,'Book',OAK)
    p.slab((0,.417,.153),(.976,.592,.254),INK,'Window',EDGE)
    for i in range(-7,8):
        a=i*.11;z=.072-.703*(1-cos(a))
        p.local((.703*sin(a),0,z),(0,i*6.303,0))
        high=.807 if abs(i)==7 else .736
        low=.124 if abs(i)==7 else .218
        p.slab((0,(high+low)/2,.024),(.081,high-low,.093),CLAY if abs(i)>=4 else '4a8391','Book',EDGE)
        p.slab((-.034,(high+low)/2,-.039),(.018,high-low,.049),'c26445','Book',EDGE)
        for j in range(7):
            c=CREAM if abs(i)<4 else 'c37657'
            p.slab((0,.237+.079*j,-.042),(.082,.017,.046),c)
        p.slab((0,high,-.002),(.086,.022,.131),MILK,'Book',EDGE)
    p.local()
    p.slab((0,.221,-.027),(.493,.036,.221),'993932','Book',GOLD)
    for u in (-.209,-.14,.14,.209):p.slab((u,.17,-.084),(.016,.11,.018),MILK)
    for i in range(8):
        a=i*pi/4
        p.beam((.139*cos(a),.122,-.218+.107*sin(a)),(.228*cos(a),.122,-.218+.124*sin(a)),.008,OAK)
    p.disc((0,.142,-.218),.148,.025,OAK,n=24)
    p.disc((0,.151,-.218),.126,.013,LAKE,n=24)
    p.disc((0,.199,-.218),.059,.052,CREAM,n=14)
    for i in range(6):
        a=i*tau/6
        p.stroke([((.043+.009*j)*cos(a),.188+.066*sin(j*pi/8),-.218+(.043+.009*j)*sin(a)) for j in range(9)],.006,'9de7eb')


def leaves(p,variant):
    foundation(p,CLAY if variant else STEEL)
    for side in (-1,1):
        p.local((side*.278,.174,0),(0,0,side*9))
        p.slab((0,0,0),(.565,.039,.643),CLAY if side<0 else JADE,'Book',GOLD)
        for j in range(4):p.slab((0,.033+.022*j,0),(.543,.019,.623),MILK,'Book',OAK)
        if variant:
            # A river, a walking path and tiny blocks printed across both pages.
            p.stroke([((k-3)*.081,.119,.07*sin(.93*(k+3*side))) for k in range(7)],.023,LAKE)
            p.stroke([(-.23,.12,-.149),(-.07,.12,-.149),(.061,.12,.13),(.216,.12,.13)],.013,CLAY)
            for x,z in ((-.144,.15),(-.066,.208),(.144,-.155),(.155,-.235)):
                p.slab((x,.122,z),(.085,.014,.047),JADE if x<0 else OAK)
            p.disc((.057,.136,.122),.025,.009,RED,n=8)
        else:
            for j in range(5):p.slab((.017,.118,-.24+.033*j),(.39-.031*(j%3),.009,.009),EDGE)
    p.local()
    if variant:
        # Folded paper birds rise out of the binding of an atlas.
        for j in range(3):
            x=(j-1)*.287;y=.469+j*.206
            p.rod((x,.221,.064),(x,y,.064),.009,GOLD,n=6)
            p.local((x,y,.064),(17-5*j,30-32*j,-14+11*j))
            ink=(JADE,CLAY,TILE)[j]
            for sign in (-1,1):
                p.panel([(0,.039,-.054),(.08*sign,.047,.016),(0,-.036,.091)],(0,-.009,0),ink,'Origami',GOLD)
                p.panel([(0,.039,-.054),(.229*sign,.163,.107),(.08*sign,.047,.016)],(0,-.009,0),tint(ink,.3),'Origami',ink)
                p.panel([(.08*sign,.047,.016),(.229*sign,.163,.107),(0,-.036,.091)],(0,-.008,0),ink,'Origami',MILK)
            p.panel([(0,-.03,.073),(0,.016,-.041),(0,.12,.196)],(.016,0,0),ink,'Origami',GOLD)
            p.panel([(0,-.014,-.019),(0,.129,-.146),(0,.042,.015)],(.02,0,0),ink,'Origami',MILK)
            p.panel([(0,.129,-.146),(0,.08,-.204),(0,.09,-.106)],(.019,0,0),GOLD,'Origami',CLAY)
            p.local()
    else:
        for i in range(-3,4):
            x=i*.121;y=.437+.136*cos(i*.74)
            p.slab((x,(y+.29)/2,.139),(.112,y-.29,.055),('b75536',STEEL,'dbab57')[i%3],'Book',OAK)
            for k in range(2):p.slab((x,y-.056-k*.039,.103),(.067,.012,.017),CREAM)
        p.rod((0,.248,.106),(0,.707,.106),.016,INK,n=8)
        p.rod((0,.696,.106),(0,.847,.106),.209,JADE,'Origami',10,.074)
        p.disc((0,.698,.106),.191,.016,LIT,'Lamplight',10)
        p.oval((0,.653,.067),.047,.06,.076,LIT,'Lamplight',10)


def piano(p):
    foundation(p,'873843')
    p.local((-.048,.09,.063),(0,57,0),(.392,.392,.392));grand(p);p.local()
    for x in (-.514,.508):
        p.disc((x,.115,.243),.076,.03,EDGE,n=10)
        p.rod((x,.111,.243),(x,.487,.243),.014,GOLD,'Gold',6)
        p.slab((x,.534,.243),(.17,.138,.036),INK,'Book',OAK)
        for i in range(4):p.slab((x,.507+.018*i,.219),(.134,.005,.011),MILK)


def courtyard(p):
    foundation(p,TILE)
    p.slab((0,.116,0),(1.163,.055,.666),'a8ad9e','Book',EDGE)
    p.slab((0,.151,0),(.49,.013,.392),LAKE,'Book',TILE)
    for j in range(4):
        p.local((0,0,0),(0,j*90,0))
        length=.583 if j%2==0 else .324
        d=.239 if j%2==0 else .425
        if j%2==0:
            for side in (-1,1):p.slab((side*.363,.318,d),(.409,.349,.139),'7b8b89','Kraft',INK)
        else:p.slab((0,.318,d),(.439,.349,.16),'85938a','Kraft',INK)
        for k in (-1,1):
            u=k*length*.83
            p.slab((u,.346,d-.095),(.033,.425,.035),'9c402c','Book',EDGE)
            p.slab((u,.479,d-.096),(.121,.038,.068),OAK,'Kraft',EDGE)
            p.panel([(-length,.656,d),(length,.656,d),(length,.498,d+k*.177),(-length,.498,d+k*.177)],(0,-.027,0),TILE,'Book',INK)
            for m in range(-7,8):
                x=m*length/7
                p.beam((x,.668,d),(x,.512,d+k*.177),.014,'7e9d94')
        p.slab((0,.678,d),(2*length+.061,.041,.042),EDGE,'Book',GOLD)
    p.local()
    for x in (-.154,.154):
        p.slab((x,.317,-.319),(.047,.363,.047),CLAY)
        p.slab((x,.351,-.353),(.032,.197,.014),RED)
    p.slab((0,.465,-.34),(.309,.064,.071),INK,'Book',GOLD)


def truss(p):
    foundation(p,JADE)
    p.slab((0,.103,0),(1.182,.024,.653),LAKE,'Book',TILE)
    for j in range(7):p.slab(((j%3-1)*.183,.119,(j-3)*.088),(.217,.009,.011),CREAM)
    for side in (-1,1):
        p.slab((side*.511,.181,0),(.137,.168,.584),MILK,'Book',EDGE)
        v=side*.178
        p.beam((-.583,.263,v),(.583,.263,v),.044,CLAY,'Kraft')
        points=[(-.535+i*.13375,.277+.243*(i%2),v) for i in range(9)]
        p.stroke(points,.034,RED,'Book')
        p.beam(points[1],points[-2],.044,CLAY)
        for x,y,z in points:
            p.oval((x,y,z-.021),.027,.027,.043,GOLD,'Gold',8)
            if y>.356:p.beam((x,y,-.177),(x,y,.177),.021,INK)
    for i in range(16):p.slab(((i-7.5)*.07,.249,0),(.066,.029,.363),OAK,'Kraft',EDGE)


def basket(p):
    foundation(p,'923e38')
    for i,(x,z,count) in enumerate(((-.263,.029,2),(.283,-.075,1))):
        for layer in range(count):
            y=.091+.163*layer
            p.disc((x,y+.042,z),.246,.042,OAK,n=18)
            p.ring((x,y+.16,z),.247,.027,.131,'db9e5b','Book',20,edge=EDGE)
            for off in (.059,.141):p.ring((x,y+off,z),.255,.019,.018,'a65f35','Book',20)
            for j in range(3):
                a=tau*j/3
                u=x+.112*sin(a);v=z+.112*cos(a)
                p.rod((u,y+.086,v),(u,y+.204,v),.074,'fff2cf','Origami',9,.098)
                p.rod((u,y+.199,v),(u,y+.251,v),.096,CREAM,'Origami',9,.033)
                p.disc((u,y+.257,v),.04,.014,'e59644',n=8)
    for side in (-1,1):p.rod((-.398,.115,-.277+.044*side),(.512,.115,-.277+.044*side),.014,EDGE,n=6)


def sail(p,study=False):
    foundation(p,INK)
    p.slab((0,.101,0),(1.207,.027,.656),LAKE,'Book',EDGE)
    for j in range(7):p.slab(((j%4-1.5)*.221,.119,(j-3)*.09),(.192,.009,.015),CREAM)
    for side in (-1,1):
        p.panel([(-.526,.31,0),(-.363,.31,side*.176),(.354,.31,side*.176),(.56,.356,0),(.292,.126,0),(-.301,.126,0)],(0,-.012,0),CLAY,'Book',EDGE)
    p.flat([(-.532,0),(-.369,-.177),(.362,-.178),(.543,0),(.362,.177),(-.367,.177)],.321,.016,MILK)
    p.rod((.059,.316,0),(.059,.932,0),.014,INK,n=7)
    p.cut([(.063,.932),(.21,.892),(.063,.86)],-.007,.018,RED,'Origami')
    if study:
        p.slab((-.187,.419,0),(.345,.19,.201),MILK,'Book',EDGE)
        p.slab((-.187,.534,0),(.398,.041,.261),STEEL,'Book',INK)
        for i in range(4):
            for side in (-1,1):p.slab((-.302+.078*i,.454,.103*side),(.051,.067,.013),INK)
        p.beam((.078,.731,0),(.411,.602,0),.019,OAK)
        p.rod((.411,.602,0),(.411,.401,0),.007,INK,n=6)
        p.slab((.411,.387,0),(.073,.061,.071),GOLD)
        p.rod((.064,.782,0),(.064,.806,0),.097,STEEL,n=10)
    else:
        for side in (-1,1):
            u=side*.377
            p.panel([(.059,.851,0),(.059+u,.377,0),(.055,.377,-.087*side)],(.0,.009,.012),MILK if side<0 else 'e89753','Origami',GOLD)


def kapok(p):
    foundation(p,JADE)
    for i in range(3):
        x=(i-1)*.319; y=(.598,.796,.471)[i]
        p.beam((0,.093,0),(x,y,0),.032,EDGE)
        p.local((x,y,-.048),(0,(i-1)*22,0))
        for k in range(5):
            a=k*tau/5;u,v=cos(a),sin(a)
            for side in (-1,1):
                p.panel([(0,0,0),(.182*u-.108*v*side,.182*v+.108*u*side,-.026),(.287*u,.287*v,-.122),(.153*u,.153*v,-.082)],(0,0,.023),('c04433','ec7844')[side>0],'Origami',EDGE)
        p.oval((0,0,-.096),.069,.069,.031,GOLD,'Gold',9)
        p.local()


def wings(p):
    foundation(p)
    p.slab((0,.391,0),(1.026,.524,.451),'467587','Window',INK)
    for j in range(2):
        p.local((0,0,0),(0,180*j,0))
        for side in (-1,1):
            for i in range(10):
                u=side*(.063+.048*i)
                p.beam((u,.214,-.251),(u+side*.116,.683,-.251),.022,'bc5c41','Kraft',.067)
            p.slab((side*.535,.426,0),(.046,.398,.44),CLAY,'Book',EDGE)
            p.panel([(side*.149,.093,-.356),(side*.546,.093,-.356),(side*.512,.231,-.217),(side*.132,.231,-.217)],(0,-.017,0),LEAF,'Leaf',JADE)
        for i in range(4):p.slab((0,.245+i*.125,-.232),(1.032,.026,.019),'c37a54','Book',EDGE)
        p.slab((0,.266,-.302),(.554,.112,.102),CREAM,'Book',OAK)
        p.slab((0,.266,-.356),(.518,.069,.019),TILE,'Book',INK)
        for i in range(-5,6):p.slab((i*.047,.266,-.37),(.008,.072,.012),CREAM)
    p.local()
    p.slab((0,.687,0),(1.256,.041,.562),CLAY,'Book',EDGE)
    p.slab((0,.715,0),(.358,.038,.43),LAKE,'Window',TILE)
    for i in range(-3,4):p.slab((0,.735,i*.064),(.371,.017,.014),CREAM)


def chime(p):
    foundation(p,'933e32')
    p.slab((.096,.438,.145),(.982,.682,.268),CLAY,'Kraft',EDGE)
    p.slab((.096,.457,-.011),(.557,.601,.057),TILE,'Window',INK)
    for i in range(-4,5):
        u=.096+.06*i;h=.631+.104*(1-abs(i)/4)
        p.slab((u,.127+h/2,-.052),(.029,h,.061),'a14735','Kraft',EDGE)
    for side in (-1,1):
        p.beam((.096,.879,-.052),(.096+.237*side,.762,-.052),.044,CLAY)
        x=.096+side*.386
        p.oval((x,.585,-.046),.096,.096,.063,EDGE,'Book',22)
        p.oval((x,.585,-.051),.078,.078,.021,LAKE,'Window',22)
        p.slab((x,.782,.139),(.216,.039,.289),TILE)
    p.local((-.474,.09,-.201))
    p.slab((0,.343,0),(.192,.686,.192),CLAY,'Kraft',EDGE)
    for a in (-1,1):
        for b in (-1,1):p.slab((a*.079,.773,b*.079),(.033,.181,.033),EDGE)
    p.rod((0,.862,0),(0,.983,0),.182,TILE,'Origami',4,.017)
    p.oval((0,.557,-.111),.093,.093,.021,INK,'Book',24)
    p.oval((0,.557,-.118),.084,.084,.016,LIT,'Lamplight',24)
    for i in range(12):
        a=tau*i/12;p.oval((.072*cos(a),.557+.072*sin(a),-.124),.005,.005,.012,INK,n=5)
    for x,y in ((-.052,.59),(.043,.604)):p.beam((0,.557,-.131),(x,y,-.131),.012,INK)
    p.local()


def garden(p):
    foundation(p,STEEL)
    for sign in (-1,1):
        for s in (-1,1):p.slab((s*.423,.398,sign*.247),(.034,.624,.036),EDGE)
        p.slab((0,.711,sign*.247),(.993,.049,.039),STEEL)
    for j in range(10):p.slab(((j-4.5)*.107,.752,0),(.045,.041,.677),OAK,'Book',EDGE)
    for j in range(3):
        x=(j-1)*.289
        p.rod((x,.09,0),(x,.271,0),.087,CLAY,'Origami',8,.123)
        p.disc((x,.282,0),.11,.034,EDGE,n=8)
        head=.479+.049*(j%2)
        p.rod((x,.277,0),(x,head,-.058),.012,JADE,n=6)
        for i in range(5):
            a=i*tau/5
            p.blade((x,.308,0),(x+.143*cos(a),.383+.097*(i%2),.133*sin(a)),(-.046*sin(a),0,.046*cos(a)),(0,.037,0),LEAF)
        for k in range(5):
            a=k*tau/5
            p.blade((x,head,-.058),(x+.082*sin(a),head+.084*cos(a),-.091),
                    (.034*cos(a),-.034*sin(a),0),(0,0,-.036),(GOLD,MILK,RED)[j])
        p.oval((x,head,-.095),.026,.026,.03,'ffb444','Origami',8)


def launch(p):
    foundation(p,INK)
    for i in range(3):
        x=(i-1)*.367;y=.327+.201*i;z=(i-1)*.121
        p.stroke([(x-.093,.106,z+.041),(x-.187,y-.084,z),(x,y,z)],.012,GOLD,'Gold')
        p.local((x,y,z),(-2+i*9,(-43,5,51)[i],i*12-9))
        paper_wing(p,(.269,.337,.318)[i],(JADE,CLAY,'617b99')[i]);p.local()
    p.slab((0,.096,-.292),(.991,.017,.049),MILK)
    for j in range(8):p.slab(((j-3.5)*.101,.119,-.292),(.061,.019,.025),INK)


def shuttle(p):
    foundation(p)
    p.slab((0,.106,0),(1.236,.039,.663),'687582','Kraft',INK)
    for i in range(6):p.slab(((i-2.5)*.2,.129,-.245),(.107,.008,.023),MILK)
    p.slab((0,.393,.02),(1.127,.379,.366),MILK,'Book',JADE)
    p.slab((0,.608,.02),(.892,.075,.251),STEEL,'Book',INK)
    for side in (-1,1):
        for j in range(7):
            x=(j-3)*.151
            p.slab((x,.473,.02+side*.188),(.133,.153,.019),'32647b','Window',INK)
        p.slab((0,.333,.02+.196*side),(1.108,.046,.023),JADE)
        p.slab((side*.562,.479,.02),(.022,.146,.332),TILE,'Window',INK)
        for j in (-1,1):
            p.oval((j*.351,.218,side*.189),.092,.092,.056,INK,'Kraft',14)
            p.oval((j*.351,.218,side*.189-.009),.046,.046,.071,CREAM,'Book',12)
            p.slab((side*.566,.288,.02+j*.111),(.032,.048,.089),LIT,'Lamplight')
    for x in (-.082,.421):
        p.slab((x,.377,-.193),(.147,.313,.032),INK)
        for j in (-1,1):p.slab((x+j*.038,.431,-.212),(.059,.157,.016),LAKE)


def dessert(p):
    foundation(p,CLAY)
    for j in (-1,1):
        u=j*.283
        p.disc((u,.127,.043),.231,.028,CREAM,n=18)
        p.rod((u,.142,.043),(u,.386,.043),.098,MILK,'Book',18,.244)
        p.ring((u,.381,.043),.248,.033,.026,'325a82','Book',18)
        p.disc((u,.389,.043),.224,.028,'853930' if j<0 else 'ffde9d',n=18)
        for k in range(12):
            a=k*tau/12
            p.rod((u+.141*cos(a),.386,.043+.138*sin(a)),(u+.141*cos(a),.438,.043+.138*sin(a)),.032,'edd8a6' if j<0 else 'e68b30','Origami',7,.022)
        p.beam((u,.397,.042),(u+j*.087,.573,.213),.036,CREAM)
        p.disc((u,.399,.042),.073,.016,MILK,n=10,depth=.041)


# Stable keys also identify the matching pivots in the two .folio files.
# Each preferred position leaves a clear approach at the front of the case.
TOWN = [
    ('Moon','Library',1,'月弧与喷泉','沿着弧形砖屏转一圈，看看每道竖棂的朝向。广场的小喷泉正对着书楼的入口。',moon,(-5.13,.82,-90)),
    ('Lamp','Library',7,'书页里的灯','把书翻到中间，书脊就成了灯柱。晚自习结束后，窗边的台灯还照着最后一排书。',lambda p:leaves(p,False),(-5.57,1.311,-90)),
    ('Piano','Music',2,'开演之前','绕到琴尾，可以看见撑住琴盖的细杆。回到正面，再数一数琴凳前的踏板。',piano,(-4.96,-3.781,-90)),
    ('Court','Renhou',2,'四水归堂','四面屋檐向天井收拢，屋角压着一排排瓦。把模型转到背面，找一找檐下的木柱。',courtyard,(-5.156,-.62,-90)),
    ('Truss','B1',5,'三角形的桥','从桥面看，两边的桁架像折了两次的纸尺。换到侧面，横梁把两排三角形连成一体。',truss,(-3.143,3.23,0)),
    ('Steam','Meal1',2,'一盅两件','揭开蒸笼，虾饺挨着虾饺。仔细看最下面的一圈竹篾，那是把笼身扎紧的箍。',basket,(-2.471,1.191,0)),
    ('Sail','E1',7,'琴湖来风','两片纸帆向不同方向折起，船头翘出水面。桅杆上还留着一面小红旗。',sail,(-3.35,.547,0)),
    ('Kapok','Center',2,'木棉开了','五张小纸片折出一朵木棉。花瓣内侧朝向金色花心，外侧的折痕把阳光分成两种红。',kapok,(-4.118,2.226,-90)),
]

INTERNATIONAL = [
    ('Wings','Stacks',1,'展开的书楼','从正面看，红色立片朝两边展开。换到斜上方，中间还藏着一块给中庭采光的玻璃顶。',wings,(-5.286,4.874,0)),
    ('Atlas','Stacks',5,'飞出图册','翻开一册地图，三只纸鸟沿着装订线飞了出来。试着把它们和中庭上方的折翼对齐。',lambda p:leaves(p,True),(8.032,3.028,0)),
    ('Chime','D3',5,'钟声与圆窗','让钟楼贴近左边的圆窗，再转过一个角度。两座砖红色翼楼之间，玻璃山墙的尖顶露了出来。',chime,(-5.282,-4.128,90)),
    ('Garden','D1',5,'花架下的午后','从花架的侧面看，横梁托着一排木条。把视线放低，找一找三种颜色的小花。',garden,(-2.424,.257,-90)),
    ('Flight','Create',2,'试飞的弧线','三架纸飞机，一架刚离开手心，一架迎风，一架开始转弯。折翼下面的金线描着试飞的轨迹。',launch,(-5.127,1.14,-90)),
    ('Shuttle','Core',1,'等下一班车','绕到车门这侧，看看前门和后门之间隔了几扇窗。车顶的小方盒是给夏天留的。',shuttle,(-2.407,.769,0)),
    ('Sweet','D5Dining',2,'饭后的糖水','一碗红豆，一碗芒果。两把瓷勺都靠着碗沿，留出中间的位置盛上最后一勺甜。',dessert,(-2.479,.15,-90)),
    ('Survey','B1a',1,'出发去测海','小艇的甲板上有一支短吊杆。沿着吊线往下看，船头挂着一只准备入水的小探头。',lambda p:sail(p,True),(-2.935,1.892,0)),
]


def position(room,preferred):
    """Reserve the actual standing space as well as the display's footprint."""
    x,z,yaw=preferred
    offsets=[(0,0)]+[(r*cos(j*pi/4),r*sin(j*pi/4)) for r in (.53,1.07,1.58,2.17,2.74,3.47,4.25) for j in range(8)]
    for dx,dz in offsets:
        u,v=round(x+dx,3),round(z+dz,3)
        for rot in (yaw,0,90,-90,180):
            if not room.valid(u,v,1.591,.961,rot,.263):continue
            a=radians(rot);xx,zz=u-1.416*sin(a),v-1.416*cos(a)
            if not room.valid(xx,zz,1.321,1.285,rot,.132,False):continue
            return u,v,rot,round(xx,3),round(zz,3)
    raise ValueError(f'No viewing space in {room.key}/{room.i+1}')


def install(room):
    for i,(key,site,level,title,note,make,at) in enumerate(TOWN if room.h.town else INTERNATIONAL):
        if room.key!=site or room.i+1!=level:continue
        x,z,rot,u,v=position(room,at)
        p=room.book.part('Cabinet_'+key,(x,0,z),(0,rot,0),room.p)
        dye=room.h.ink
        p.slab((0,.079,0),(1.474,.142,.839),INK,'Book',EDGE)
        p.slab((0,.455,0),(1.417,.661,.782),dye,'Book',OAK)
        for k in (-1,1):
            p.slab((.666*k,.463,-.394),(.043,.636,.027),OAK)
            p.slab((.572*k,.463,-.401),(.016,.636,.016),GOLD,'Gold')
        p.slab((0,.827,0),(1.561,.097,.913),OAK,'Book',EDGE)
        p.slab((0,.901,0),(1.507,.059,.879),MILK,'Book',GOLD)
        p.slab((0,.561,-.406),(1.014,.314,.038),MILK,'Book',GOLD)
        room.sign(p,title,0,.562,-.433,min(.15,.916/len(title)),INK)
        room.sign(p,'纸景  '+str(i+1).zfill(2),0,.251,-.407,.108,CREAM)
        model=room.book.part('Miniature_'+key,(0,.932,0),parent=p)
        make(model)
        room.book.block((0,0,0),1.591,.961,2.023,role='Table',parent=p)
        room.taken.append(box_at(x,z,1.591,.961,rot))
        # Partitions may cross aisles. Protect the view from the reading point
        # to the display as well as the space occupied by the plinth itself.
        room.taken.append(box_at((x+u)*.5,(z+v)*.5,1.165,1.491,rot))
        room.protected=room.protected.union(box_at(u,v,1.32,1.31,rot))
        room.number+=1
        room.guide.exhibits.append(dict(key=key,site=site,level=level,order=i,title=title,note=note,
                                        x=u,z=v,yaw=rot))
        print('MODEL',key,site,level,x,z,rot,'approach',u,v,flush=True)
