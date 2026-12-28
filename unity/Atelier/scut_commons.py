"""Distinct counters, study booths and circulation details for shared rooms."""
from math import cos, sin, tau
from craft import GOLD, CREAM, CORE, Y, tint
from scut_levels import OAK, EDGE, CLAY, INK, STEEL
from scut_furniture import JADE, MILK, LIT, monitor, chair, platform, study_pair, lounge
from scut_reading import terminals, serials, folios


def lectern(p):
    for side in (-1,1):
        p.slab((side*.451,.555,0),(.083,1.094,.611),OAK,'Book',EDGE)
        p.rod((side*.346,1.174,-.162),(side*.322,1.415,.039),.018,INK,n=6)
        p.rod((side*.322,1.415,.039),(side*.321,1.423,.141),.031,INK,n=7)
    p.slab((0,.586,-.241),(.918,1.045,.077),STEEL,'Book',GOLD)
    p.slab((0,1.143,0),(1.119,.089,.707),OAK,'Book',EDGE)
    p.slab((0,1.201,.012),(.432,.026,.346),MILK,'Book',EDGE)
    for j in range(5):p.slab((0,1.218,j*.043-.096),(.352-j*.017,.007,.009),INK)
    p.oval((0,.699,-.318),.155,.155,.06,GOLD,'Gold',14)
    p.oval((0,.707,-.334),.114,.114,.023,STEEL,n=14)


def booth(p):
    # Individual acoustic carrel. The low window faces the reading hall.
    study_pair(p,'lamp',1)
    for side in (-1,1):
        p.slab((side*.944,.708,-.213),(.046,1.407,1.306),'54857d','Kraft',EDGE)
        p.slab((side*.944,1.424,-.213),(.055,.047,1.317),OAK,'Book',EDGE)
    p.slab((0,1.078,.384),(1.87,.668,.056),STEEL,'Book',EDGE)
    p.slab((0,1.498,.381),(1.948,.167,.037),'85b2b2','Cellophane')
    p.slab((0,1.592,.386),(1.972,.031,.059),OAK)
    p.slab((0,1.037,.003),(.042,.557,.723),JADE,'Kraft',EDGE)


def locker(p):
    for col in range(5):
        x=(col-2)*.403
        for row in range(4):
            y=.333+row*.439
            p.slab((x,y,.023),(.397,.433,.49),STEEL,'Kraft',INK)
            tone=(MILK,'8ebdb3','e1b77f')[(col+row*2)%3]
            p.slab((x,y,-.238),(.366,.399,.049),tone,'Book',EDGE)
            p.slab((x+.128,y,-.284),(.037,.121,.045),INK)
            p.slab((x-.091,y+.119,-.272),(.098,.036,.021),STEEL)
            for i in range(3):p.slab((x-.062+.044*i,y-.124,-.269),(.023,.041,.011),INK)
    p.slab((0,.076,0),(2.023,.143,.514),INK,'Book',EDGE)
    p.slab((0,1.904,0),(2.081,.074,.552),OAK,'Book',EDGE)


def study_pod(p):
    lounge(p,STEEL)
    for side in (-1,1):
        p.slab((side*.984,1.013,.071),(.084,1.941,.958),'446f76','Kraft',INK)
        p.slab((side*.933,1.217,.087),(.029,1.237,.827),'68989a','Book',EDGE)
    p.slab((0,1.414,.422),(1.964,1.07,.083),'487c80','Kraft',EDGE)
    p.slab((0,2.003,.052),(2.102,.098,1.055),OAK,'Book',EDGE)
    p.slab((0,1.937,0),(1.573,.033,.119),LIT,'Lamplight')
    for i in range(6):p.slab(((i-2.5)*.282,1.46,.373),(.027,.773,.045),STEEL)
    p.slab((0,.697,-.362),(1.342,.061,.384),'dfb48a','Book',EDGE)
    p.rod((0,.023,-.379),(0,.686,-.379),.046,STEEL,n=7)
    p.slab((0,.757,-.326),(.465,.041,.251),INK,'Book',OAK)
    p.slab((0,.911,-.426),(.469,.302,.03),SLATE,'Book',INK)


SLATE='526970'


def arrival(p):
    p.slab((0,.078,0),(.739,.142,.538),INK,'Kraft',EDGE)
    p.slab((0,.926,0),(.592,1.605,.298),MILK,'Book',OAK)
    p.slab((0,1.412,-.163),(.534,.849,.064),INK,'Book',EDGE)
    p.slab((0,1.411,-.208),(.467,.764,.033),STEEL,'Window',INK)
    p.slab((0,1.591,-.23),(.292,.138,.021),'c1e3bc')
    for i in range(3):
        p.slab((-.036,1.396-i*.127,-.235),(.31,.071,.026),MILK)
        p.oval((.141,1.397-.127*i,-.249),.025,.024,.023,GOLD,n=7)
    p.slab((0,.783,-.176),(.483,.08,.082),INK,'Kraft',OAK)
    p.slab((0,.739,-.242),(.277,.132,.052),MILK)
    for i in range(4):p.slab((0,.7+i*.021,-.273),(.173,.008,.014),STEEL)


def tea_corner(p):
    platform(p,c=JADE)
    p.slab((-.659,1.356,0),(.637,.865,.624),INK,'Kraft',EDGE)
    p.slab((-.659,1.323,-.306),(.544,.467,.063),STEEL,'Book',OAK)
    p.slab((-.659,1.309,-.346),(.453,.263,.022),SLATE)
    for j in (-1,1):
        x=-.659+.139*j
        p.slab((x,1.436,-.382),(.063,.132,.074),MILK)
        p.slab((x,1.478,-.397),(.064,.031,.061),CLAY if j<0 else '4f87aa')
        p.rod((x,1.169,-.358),(x,1.288,-.358),.044,MILK,n=7,top=.061)
    p.slab((.502,1.168,.043),(.864,.484,.496),MILK,'Book',EDGE)
    p.slab((.413,1.173,-.22),(.614,.359,.061),INK,'Book',OAK)
    p.slab((.409,1.18,-.254),(.512,.262,.029),STEEL,'Window',INK)
    for j in range(2):p.oval((.821,1.246-j*.169,-.258),.053,.053,.047,STEEL,n=10)
    for j in range(3):
        x=.276+j*.217
        p.rod((x,1.429,.053),(x,1.677,.053),.091,('bf6d41',STEEL,JADE)[j],'Book',9)
        p.disc((x,1.712,.053),.101,.049,OAK,n=9)
        p.slab((x,1.559,-.035),(.109,.076,.02),MILK)


def steamer(p):
    platform(p,c='9e452f')
    for i in range(3):
        u=(i-1)*.648
        for j in range(1+int(i==0)):
            y=.938+.183*j
            p.disc((u,y+.034,0),.287,.034,EDGE,n=16)
            p.ring((u,y+.166,0),.289,.027,.154,'d78b47','Book',18,edge=EDGE)
            p.ring((u,y+.082,0),.292,.031,.026,OAK,'Book',18)
            for k in range(5):
                a=k*tau/5
                x=u+.155*cos(a);z=.155*sin(a)
                p.rod((x,y+.055,z),(x,y+.189,z),.078,MILK,'Origami',8,.06)
                p.disc((x,y+.193,z),.037,.018,'eca349' if i==1 else CREAM,n=7)
    for side in (-1,1):p.slab((1.077*side,1.319,.294),(.044,.754,.046),STEEL)
    p.slab((0,1.674,0),(2.245,.067,.738),JADE,'Book',GOLD)
    p.slab((0,1.631,-.183),(1.943,.032,.127),LIT,'Lamplight')
    p.slab((0,2.248,-.203),(1.872,.423,.128),CLAY,'Book',GOLD)
    for side in (-1,1):p.slab((side*.68,1.918,-.194),(.032,.443,.031),STEEL)
    p.slab((0,1.294,-.353),(2.171,.666,.014),'90c4cc','Cellophane')


def table_service(room):
    x,z=room.x,room.z
    if room.use=='tea':
        for j,txt in enumerate(('虾饺','凤爪','叉烧包')):
            u=(j-1)*2.583
            stand=room.add('steamer',u,z-1.02,2.312,.91,2.465,steamer)
            if stand:room.sign(stand,txt,0,2.249,-.292,.213)
    if room.key in ('GradYard','F5c','E1') and room.use=='cafe':
        for j,label in enumerate(('饮水区','热餐区','茶具柜')):
            u=(j-1)*2.462
            station=room.add('microwave',u,z-1.013,2.312,.938,1.816,tea_corner)
            if station:room.sign(station,label,0,.429,-.444,.144,INK)
    if room.use=='dorm':
        room.add('locker',-2.817,z-.582,2.121,.633,1.978,locker)
        room.add('microwave',2.754,z-.881,2.312,.938,1.816,tea_corner)
    if room.use in ('food','tea','feast'):
        room.add('kiosk',-x+.736,-z+1.414,.824,.633,1.881,arrival,-90)
        room.add('kiosk',-x+.736,-z+2.487,.824,.633,1.881,arrival,-90)
    if room.key in ('Core','A5','Center') and room.use=='desk':
        for j in range(2):
            station=room.add('kiosk',-x+.79,-1.39-1.258*j,.824,.633,1.881,arrival,-90)
            if station:room.sign(station,'取号' if j==0 else '查询',0,.481,-.167,.111,INK)
        room.add('locker',-3.613,-z+.659,2.121,.633,1.978,locker,180)
        for j,label in enumerate(('咨询','综合服务','领取材料')):
            u=(j-1)*2.688
            p=room.p
            p.slab((u,2.421,z-1.847),(2.408,.476,.125),room.dye,'Book',GOLD)
            room.sign(p,str(j+1).zfill(2)+'   '+label,u,2.421,z-1.928,.175)
            for side in (-1,1):p.slab((u+side*.881,(room.dy+2.527)/2,z-1.847),(.028,room.dy-2.527,.027),STEEL)
        for j in range(2):room.sofa(-3.351,.257-j*1.669,180)


def kiosk(room,u,v,yaw=0):
    station=room.add('kiosk',u,v,.824,.633,1.884,arrival,yaw)
    if station:room.sign(station,'检索',0,.476,-.169,.118,INK)


def open_plan(room):
    p=room.p;x,z=room.x,room.z;town=room.key=='Library'
    if room.i==0:
        for i in range(2):
            if town:kiosk(room,2.337+1.078*i,-z+.779,180)
            else:kiosk(room,2.211+1.038*i,-z+2.237,180)
        if town:
            room.partition(-9.513,1.545,7.717,90,'读者自习区')
            for i in range(3):room.chair_pair(-12.213,3.424-i*2.552,-90,'lamp')
            room.partition(6.477,1.627,7.614,-90,'校园建筑展')
            for v in (-.168,2.812):
                room.board(9.391,v+1.227,0,'exhibit','一座书楼的诞生' if v>0 else '广场与水岸')
                room.work(9.456,v,0,'model')
            room.add('pod',-6.533,4.933,2.137,1.115,2.061,study_pod)
            room.round(-6.818,-.966)
        else:
            room.partition(-10.421,1.697,7.413,90,'古籍装帧展')
            for v in (-2.71,1.412,5.121):
                desk=room.add('folios',-12.459,v,2.314,.978,1.502,folios,-90,gap=.411)
                if desk:room.sign(desk,'线装与书函',0,.514,-.459,.138,INK)
            room.add('pod',-7.722,-8.673,2.137,1.146,2.081,study_pod,180)
            room.board(-8.281,8.541,0,'exhibit','古籍修复手记')
            room.sofa(4.841,-4.151,90)
        for side in (-1,1):
            ux=side*(4.33 if town else 4.475)
            for v in ((-.774,2.865) if town else (-4.418,4.513)):
                if room.valid(ux,v,.316,.317):
                    def post(q):
                        q.slab((0,1.538,0),(.281,3.073,.264),MILK,'Book',OAK)
                        q.slab((0,.161,0),(.309,.317,.316),INK,'Kraft',EDGE)
                        q.slab((0,3.213,0),(.303,.544,.297),OAK,'Book',EDGE)
                        for j in range(3):q.slab((0,2.753+j*.127,0),(.311,.043,.307),JADE)
                    room.add('column',ux,v,.317,.338,3.49,post,role='Wall')
    if room.use=='share':
        # Separate one-person carrels from the larger project discussion bays.
        for j,(u,topic) in enumerate(((-10.816,'静音自习室'),(-6.382,'研讨室 01'),(6.092,'研讨室 02'))):
            # Leave a 1.6 m cross-aisle between the reading bays and the
            # east stair. The two doors open onto the central gallery.
            v=(1.178 if u>0 else .224) if town else .539
            if j==1 and town:continue
            room.partition(u,v,7.512 if town else 11.319,90 if u<0 else -90,topic)
        for j in range(3 if town else 5):
            room.add('carrel',-13.652,-z+1.959+j*3.233,2.047,1.545,1.618,booth,-90,gap=.584)
        for u in (-8.332,8.361):
            room.round(u,z-2.513)
            room.board(u,z-.59,0,'slate','分组讨论')
            room.add('pod',u,-z+1.037,2.137,1.146,2.081,study_pod,180)
        if not town:
            for j in range(3):room.chair_pair(-8.338,3.732-2.458*j,0,'screen')
            for i in range(2):room.add('pod',13.91,4.139-i*8.252,2.137,1.146,2.081,study_pod,90)
            room.work(10.451,4.233,0,'robot')
            room.work(-5.735,-6.681,180,'model')
            room.work(5.859,-7.559,180,'model')
        else:
            room.chair_pair(-8.43,-.056,0,'screen')
            room.work(4.116,-.688,-90,'model')
            room.sofa(4.875,4.516)
        for i in range(3):
            u=2.921+i*2.471
            room.chair_pair(u,-z+1.038,180,'lamp')
    if room.use=='auditorium':
        room.add('lectern',-3.964,z-1.451,1.137,.736,1.48,lectern)
        for side in (-1,1):
            room.partition(side*9.185,.058,9.78,side*90,'同声传译' if side<0 else '会务休息区',True)
            room.sofa(side*12.318,z-1.062)
            room.chair_pair(side*10.722,-z+1.341,180,'screen')
            if side<0:
                for j in range(2):room.chair_pair(-12.794,.609-2.347*j,-90,'screen')
            room.board(side*11.998,z-.37,0,'exhibit','学术讲座预告')
            for i in range(8):
                u=side*(4.606+i*.532)
                high=2.196+.202*cos(i*1.672)
                p.slab((u,1.545,z-.313),(.371,high,.184),'c8875a' if i%2 else 'a45e3b','Book',EDGE)
                p.slab((u,1.532,z-.414),(.057,high-.307,.039),GOLD,'Gold')
            for j in range(4):
                u=side*(3.821+j*1.329)
                p.slab((u,2.914,-.187),(.537,.14,8.613),'c28755','Book',EDGE)
                p.slab((u,2.835,-.187),(.119,.035,8.442),LIT,'Lamplight')
        p.slab((0,2.878,z-.641),(7.112,.332,.168),room.h.ink,'Book',GOLD)
        room.sign(p,'第八层的光     /     学术报告厅',0,2.878,z-.742,.184)
        # A projecting screen in the centre of the skylight would float over a void.
        for v in (-2.649,2.697):
            p.slab((0,2.866,v),(5.891,.134,.177),INK,'Book',EDGE)
        p.slab((0,2.657,-2.616),(.658,.224,.447),MILK,'Book',EDGE)
        p.oval((.163,2.652,-2.387),.074,.074,.041,LIT,'Lamplight',12)


def enhance(room):
    if room.key in ('Library','Stacks'):open_plan(room)
    if room.use in ('tea','cafe','food','feast','dorm','desk'):table_service(room)
