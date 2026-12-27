"""Objects to find from the two campus noticeboards. Coordinates are relative to each floor."""
from math import cos, sin, pi, tau
from craft import CREAM, CORE, GOLD, NAVY, KRAFT, TEAL, SHADOW, tint, Vector
from north_stock import DESK
from fixtures import open_book
from gdufe_levels import WHITE, OAK, IRON

RED='b43e32'
INK='234b57'
MINT='95c8b4'
CLAY='a65636'


def recipe(r,x,z,y,label,colour=TEAL,angle=0):
    # A folded triangular card with the same vermilion seal as the poster.
    r.turn(x,z,angle)
    p=r.p
    p.slab((0,y+.16,0),(.697,.321,.045),colour,'Book',CREAM)
    p.beam((0,y+.312,.018),(0,y+.014,.203),.023,WHITE,depth=.627,normal=Vector((1,0,0)))
    p.oval((-.272,y+.165,-.038),.049,.049,.014,GOLD,'Gold',8)
    r.label(label,x+.052*cos(angle*pi/180),y+.171,z-.052*sin(angle*pi/180),.497,.121,angle)


def card(p,x,y,z,ink=TEAL):
    p.slab((x,y+.009,z),(.284,.018,.197),CREAM,'Book',ink)
    p.slab((x,y+.019,z+.065),(.282,.004,.045),ink)
    p.disc((x-.087,y+.024,z-.019),.037,.004,RED,n=8)
    for i in range(3):p.slab((x+.042,y+.021,z-.05+i*.029),(.139,.004,.012),ink)


def diorama(r,x,y,z,water=False):
    # A stepped skyline and a lamplit walk for the design fair. The local
    # history exhibit substitutes the Xijiang pier, ferry and a tiled quay.
    p=r.p;r.turn(x,z)
    p.slab((0,y+.034,0),(2.88,.068,.779),INK,'Kraft',CORE)
    p.slab((0,y+.078,0),(2.798,.026,.704),'67babe' if water else '9ebc84','Card',CORE)
    if water:
        for k in range(9):
            px=(k-4)*.259
            p.slab((px,y+.114,.213),(.251,.062,.257),'d4c4a1')
            if k%2==0:
                p.rod((px,y+.087,.045),(px,y+.257,.045),.027,CLAY,n=5)
        for i in range(7): p.slab((-.58,y+.174,.12-i*.071),(.42,.039,.066),OAK)
        for x0 in (-.8,-.38):
            p.slab((x0,y+.228,-.087),(.027,.016,.48),CREAM)
            for k in (.094,-.257):p.slab((x0,y+.18,k),(.031,.193,.031),CLAY)
        for j in range(3):
            u=(j-1)*.56
            p.slab((u,y+.296,.217),(.472,.316,.207),CREAM,edge=CORE)
            p.slab((u,y+.237,.104),(.085,.17,.023),CLAY)
            for side in (-1,1):
                p.slab((u+.147*side,y+.322,.104),(.091,.097,.021),TEAL)
                p.beam((u,y+.58,.22),(u+.279*side,y+.453,.22),.043,IRON,depth=.33)
        p.flat([(.167,-.235),(.903,-.235),(1.09,-.133),(.91,-.055),(.103,-.055)],y+.167,.064,RED,'Book',CLAY)
        p.slab((.572,y+.21,-.148),(.51,.113,.148),WHITE)
        for k in range(4): p.slab((.417+.107*k,y+.214,-.225),(.078,.061,.013),TEAL)
        p.slab((.57,y+.285,-.148),(.614,.035,.217),IRON)
        for k in range(9):p.slab(((k-4)*.301,y+.097,-.304),(.15,.007,.013),WHITE)
    else:
        p.slab((0,y+.098,-.149),(2.647,.012,.182),'7c878d')
        for k in range(6):
            u=(k-2.5)*.412;h=(.21,.42,.66,.49,.32,.58)[k]
            p.slab((u,y+h*.5+.092,.154),(.302,h,.261),('fdebc7','efe4c9','86aec0')[k%3],edge=CREAM)
            for j in range(round(h/.1)):
                p.slab((u,y+.142+j*.095,.018),(.25,.052,.02),TEAL if j%3 else GOLD)
            p.slab((u,y+.104+h,.154),(.338,.031,.304),IRON)
        for k in range(5):
            xx=(k-2)*.559;p.slab((xx,y+.111,-.149),(.237,.009,.011),CREAM)
            p.rod((xx,y+.093,-.279),(xx,y+.37,-.279),.012,IRON,n=5)
            p.rod((xx,y+.367,-.279),(xx,y+.438,-.279),.046,'ffe171','Lamplight',7,.062)
            p.disc((xx,y+.461,-.279),.071,.021,INK,n=7)


def tea(r):
    p=r.p
    # Low tea tray on each seminar table. Offset notes and cups keep the
    # two sides different and the path through the centre open.
    for side in (-1,1):
        x=side*min(5.18,max(2.9,r.x*.41))
        if side<0:x=max(x,r.layout['stairX']+2.11+min(r.x*.48,4.66,r.x-5.15)/2)
        r.turn(x,.37);y=DESK
        p.slab((0,y+.032,0),(1.51,.064,.689),'7b432f','Kraft',CORE)
        for k in range(10):p.slab(((k-4.5)*.14,y+.074,0),(.124,.02,.61),'b37a4a')
        p.rod((0,y+.087,0),(0,y+.217,0),.123,CLAY,'Kraft',12,.179)
        p.rod((0,y+.217,0),(0,y+.329,0),.179,CLAY,'Kraft',12,.111)
        p.rod((-.072,y+.127,0),(-.301,y+.312,0),.085,CLAY,'Kraft',9,.042)
        p.disc((0,y+.351,0),.121,.028,'793f2c',n=10)
        p.disc((0,y+.385,0),.039,.039,'a55532',n=8)
        for k in range(8):
            a=k*pi/8;b=a+pi/8
            p.rod((.136+.108*sin(a),y+.216+.083*cos(a),0),(.136+.108*sin(b),y+.216+.083*cos(b),0),.02,CLAY,n=5)
        for k in range(4):
            u=.463*(-1 if k<2 else 1);v=.165*(-1 if k%2 else 1)
            p.disc((u,y+.096,v),.126,.015,CREAM,n=11)
            p.rod((u,y+.094,v),(u,y+.202,v),.048,'b0d6c8','Card',10,.087)
            p.disc((u,y+.206,v),.073,.012,'a0551f',n=10)
        card(p,.934,y,-.21,RED)
    recipe(r,5.18-.83,.12,DESK,'茶叙便签',RED)


def courtroom(r,z):
    p=r.p;r.turn(0,z);y=1.23
    # File folders, counsel mics, a turned hardwood gavel, brass cuffs and pad.
    for i in (-1,0,1):
        x=2.36*i
        p.slab((x,y+.017,-.03),(.937,.034,.581),'315d5b','Book',KRAFT)
        card(p,x-.212,y+.035,-.112,RED)
        p.disc((x+.519,y+.045,.216),.098,.049,IRON,n=10)
        p.rod((x+.519,y+.041,.216),(x+.399,y+.326,.057),.013,IRON,n=6)
        p.rod((x+.416,y+.311,.069),(x+.348,y+.399,.004),.031,NAVY,n=6)
    p.disc((.817,y+.074,-.193),.211,.071,'753521','Kraft',16,edge=OAK)
    for j in (-1,1):
        p.rod((.813+j*.091,y+.172,-.19),(.813+j*.146,y+.172,-.19),.098,'532e22',n=12)
        p.rod((.813+j*.079,y+.172,-.19),(.813+j*.096,y+.172,-.19),.096,GOLD,'Gold',12)
    p.rod((.712,y+.172,-.19),(.914,y+.172,-.19),.087,CLAY,n=12)
    p.rod((.813,y+.172,-.19),(.971,y+.052,.312),.031,'75402a',n=8,top=.043)
    for i,label in enumerate(('审判员','审判长','审判员')):
        recipe(r,(i-1)*2.36,z-.383,y,label,RED)
    for i,label in [(-1,'申请方'),(1,'答辩方')]:
        recipe(r,i*3.22+.64,.079,DESK,label,INK)
        r.turn(i*3.22,.37);card(p,.81,DESK,.154)
    for sign in (-1,1):
        r.turn(sign*2.73,r.z-.316)
        for i in range(8):p.slab(((i-3.5)*.139,1.482,0),(.126,2.63,.123+.057*(i%2)),'9e3b31' if i%2 else '7e2427')
    r.turn(0,0)


def bamboo_basket(p,x,y,z):
    for j in range(2):
        p.disc((x,y+.13+j*.136,z),.253,.126,'d69444','Kraft',16,edge='d69444')
        p.ring((x,y+.13+j*.136,z),.263,.046,.036,'ecc07b',n=16)
    for j in range(6):
        a=j*tau/6
        u=x+.138*cos(a);v=z+.138*sin(a)
        p.rod((u,y+.26,v),(u,y+.343,v),.069,'fdf4d7','Kraft',8,.041)
        p.disc((u,y+.35,v),.024,.013,'eb8448',n=6)


def notices(r):
    """Use existing table surfaces so an exhibit never occupies the route to it."""
    s,i,p=r.site.id,r.i,r.p
    if s=='Books' and i==7:
        recipe(r,2.63,-5.11,DESK,'借阅记录',RED)
        r.turn(3.41,-5.02);card(p,.864,DESK,-.233)
    elif s=='Books' and i==5:
        r.board('珠算体验   ·   十三档',-9.416,2.543,-3.42,3.1,.306,INK,-90)
    elif s=='Library' and i==1:
        r.turn(6.1,-5.52);card(p,-.321,1.11,-.258)
        recipe(r,6.1,-5.588,1.11,'借阅证',RED)
    elif s=='Library' and i==2:
        r.board('西江旧码头',-8.12,.588,-.318,1.52,.284,INK)
    elif s=='Library' and i==4:
        recipe(r,5.98,-r.z+1.47,DESK,'灯下书评',INK)
        r.turn(5.72,-r.z+1.76);card(p,-.682,DESK,.12)
    elif s=='Tongxin' and i==2:
        # A freestanding camera points across the lake from the open gallery.
        r.turn(1.25,-9.941);r.solid(0,0,.563,.493,1.54)
        for k in range(3):
            a=k*tau/3;p.rod((.272*sin(a),0,.245*cos(a)),(0,1.222,0),.023,IRON,n=6)
        p.slab((0,1.336,0),(.448,.303,.224),NAVY,edge=CORE)
        p.slab((0,1.536,0),(.229,.112,.163),IRON)
        p.slab((0,1.372,.117),(.318,.174,.021),'a8d8cf','Window')
        p.rod((0,1.361,-.119),(0,1.361,-.334),.144,INK,n=12)
        p.rod((0,1.361,-.334),(0,1.361,-.36),.11,'528c98','Window',12)
        r.board('沁湖取景点',1.25,.923,-9.756,1.31,.25,TEAL,180)
    elif s=='Industry' and i in (3,4):
        r.board('点亮微缩街区' if i==3 else '创业工坊',0,.479,r.z-2.003,2.1,.268,INK)
    elif s=='Lide' and i==3:
        x=max(2.81,r.x*.412);z=-r.z+3.14+2.93*2
        r.turn(x,z);p.slab((-1.037,DESK+.02,0),(.681,.04,.531),TEAL,'Book',CORE)
        p.slab((-1.037,DESK+.052,0),(.645,.024,.497),WHITE,'Book',CREAM)
        for t in (-1,1):
            p.slab((-1.037,DESK+.067,.073*t),(.535,.006,.008),NAVY)
            p.rod((-.847,DESK+.076,-.195),(-.711,DESK+.076,.195),.014,RED,n=5)
        for t in range(-4,5):p.slab((-1.037+t*.058,DESK+.071,0),(.008,.006,.14),TEAL)
        recipe(r,x+.254,z+.22,DESK,'写生本',RED)
    elif s=='MealThree' and i==2:
        x=2.63+2.73*2;z=-r.z+3.08
        recipe(r,x+.184,z+.358,DESK,'毕业聚餐',RED)
        r.turn(x,z);card(p,.931,DESK,-.102);card(p,-.912,DESK,.103,RED)
    elif s=='Lixue' and i==3:
        r.board('社团开放日   ·   作品展示',0,2.54,r.z-.304,4.641,.32,RED)
        recipe(r,-1.021,r.z-1.89,DESK,'展示顺序',TEAL)
    elif s=='Tongde' and i==0:
        r.board('广东财经学院',-3.46,1.623,r.z-.494,2.44,.441,INK)
    elif s=='Gymnasium' and i==1:
        r.board('计分席    02',0,1.02,-r.z+3.173,1.37,.293,INK)
    r.turn(0,0)
