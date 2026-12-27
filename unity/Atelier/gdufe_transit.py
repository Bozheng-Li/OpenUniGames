"""Open-sided campus shuttle shelters and secured cycle spaces, in metres."""
from math import cos, sin, radians, tau
from campus_plan import box_at
from craft import CORE, NAVY, CREAM, GOLD, tint

IRON, TIMBER, JADE, GLASS = '39515e', 'c2854e', '216965', '789ca3'
WHITE, OCHRE = 'fff8df','edb644'


def station(kerb,coord):
    # The curb faces the passenger doors (+X of the vehicle). Leave the
    # middle of the waiting platform and both end accesses fully traversable.
    x,z,angle=coord
    n=kerb.count['bus']
    name='Street_Stop_'+str(n)
    book=kerb.book
    p=book.part(name,(x,.033,z),(0,angle,0))
    def obstacle(u,y,v,w,d,h,role='Wall'):
        book.block((u,y,v),w,d,h,role=role,parent=p)
    dx,dz=cos(radians(angle)),sin(radians(angle))
    kerb.used.append(box_at(x+2.82*dx,z-2.82*dz,3.14,9.27,angle))
    p.slab((2.78,.036,0),(2.88,.092,9.03),'d5d5c9','Kraft',CORE)
    obstacle(2.78,0,0,2.88,9.03,.082,'Deck')
    for j in range(17):
        a=(j-8)*.545
        p.slab((2.78,.084,a),(2.84,.004,.013),'a1aaa4')
        p.slab((1.451,.085,a),(.174,.012,.513),OCHRE if j%2==0 else IRON)
        if 1.81<a<3.25:
            for u in range(4):
                for v in range(5):p.disc((1.69+u*.112,.096,a+(v-2)*.105),.028,.012,OCHRE,n=6)
        else:
            for u in range(3):p.slab((1.826+.091*u,.095,a),(.051,.018,.468),OCHRE)
    for j in range(4):
        a=(j-1.5)*1.997
        p.slab((3.79,1.347,a),(.121,2.557,.102),IRON,edge=CORE)
        p.slab((3.79,.216,a),(.242,.313,.235),IRON,edge=CORE)
        p.beam((3.79,2.181,a),(1.87,2.796,a),.078,IRON)
        obstacle(3.79,.082,a,.153,.144,2.63)
        if j>0:
            p.slab((3.83,1.291,a-.997),(.038,1.993,1.884),'91bbbe','Cellophane',IRON)
            for h in (.36,.794,1.115,2.252):
                p.slab((3.795,h,a-.997),(.052,.035,1.932),JADE if h>1 else IRON)
    obstacle(3.81,.18,0,.133,5.99,2.144)
    # A long folded ridge and nine translucent overlapping sheets.
    for j in range(9):
        t=(j-4)*.716
        p.panel([(1.584,2.848,t-.35),(1.584,2.848,t+.35),(4.114,2.612,t+.35),(4.114,2.612,t-.35)],
                (0,-.064,0),'9ec6c9' if j%2 else 'accdd0','Frost',IRON)
        p.beam((1.579,2.84,t-.35),(4.109,2.613,t-.35),.039,IRON)
    p.slab((1.598,2.784,0),(.158,.398,6.62),JADE,edge=IRON)
    p.slab((1.501,2.581,0),(.039,.047,6.61),OCHRE)
    p.slab((4.068,2.544,0),(.109,.166,6.611),IRON)
    obstacle(2.827,2.539,0,2.621,6.617,.445)
    for side in (-1,1):
        p.slab((2.932,2.544,side*1.586),(.181,.052,2.38),'fff4bd','Lamplight')
        p.slab((3.331,.286,.79+side*1.297),(.459,.378,.126),IRON,edge=CORE)
    for j in range(4):
        p.slab((3.31+(j-1.5)*.131,.487,.79),(.116,.073,3.61),TIMBER,edge='914f31')
    for j in range(3):p.slab((3.604,.672+j*.114,.79),(.079,.094,3.61),TIMBER,edge=CORE)
    for k in (-1,0,1):
        v=.79+1.778*k
        p.beam((3.561,.516,v),(3.531,.726,v),.043,IRON)
        p.beam((3.531,.726,v),(3.094,.726,v),.052,IRON)
        p.beam((3.094,.726,v),(3.094,.512,v),.037,IRON)
    obstacle(3.337,.082,.79,.642,3.688,.861,'Bench')
    # A legible line diagram, inset stop marker and a separate route flag.
    p.slab((3.68,1.34,-1.99),(.091,1.529,1.631),WHITE,edge=IRON)
    p.slab((3.615,1.936,-1.99),(.046,.312,1.604),JADE)
    p.slab((3.603,1.497,-1.99),(.018,.047,1.192),JADE)
    for j in range(3):
        t=-1.99+.591*(j-1)
        p.rod((3.585,1.497,t),(3.618,1.497,t),.073,OCHRE if j==1 else JADE,n=12)
        p.rod((3.577,1.497,t),(3.591,1.497,t),.036,WHITE,n=8)
    for j in range(3):p.slab((3.612,.774+.096*j,-1.99),(.019,.027,1.229 if j!=1 else .911),GLASS)
    p.rod((2.49,.082,3.847),(2.49,2.77,3.847),.044,IRON,n=8)
    p.disc((2.49,.15,3.847),.184,.116,IRON,n=8)
    p.slab((2.49,2.35,3.847),(.125,.897,.894),JADE,edge=WHITE)
    p.slab((2.49,1.475,3.847),(.103,.791,.693),WHITE,edge=IRON)
    for j in range(6):p.slab((2.43,1.234+j*.084,3.847),(.023,.033,.404+.112*(j%2)),GLASS)
    obstacle(2.49,.082,3.847,.243,.464,2.776)
    school=kerb.plan.name=='GdufeGz'
    local=min(kerb.plan.sites.values(),key=lambda q:(q.x-x)**2+(q.z-z)**2)
    title={'YouweiNine':'有为书院','Youwei':'有为书院','House32':'32 栋','WestHouse':'西区宿舍','HouseCourt':'宿舍区',
           'Industry':'产教楼 A 座','IndustryB':'产教楼 B 座','Grass':'图书馆','Track':'田径场','Shore':'涟湖'}.get(local.id,local.title.split(' · ')[0])
    header=('穗' if school else '佛')+str(n)+'    '+title+'站    ·    校园接驳'
    kerb.label(name,header,1.49,2.805,0,5.96,.253,WHITE,90)
    kerb.label(name,'校园线    乘车指南',3.579,1.94,-1.99,1.449,.142,WHITE,90)
    kerb.label(name,'上车处',3.582,1.235,-1.99,1.259,.154,JADE,90)
    for face in (-1,1):kerb.label(name,('穗' if school else '佛')+str(n),2.41 if face>0 else 2.57,2.35,3.847,.734,.279,WHITE,90*face)
    print(kerb.plan.name,header,round(x,2),round(z,2),round(angle,2))


def rack(p):
    # Slots, locks, front-wheel rails and the end parking paddles are shared
    # by all three-bike modules. The open side of the rack faces the path.
    for k in (-1,1):
        p.slab((1.42*k,.023,0),(.079,.011,2.03),'ffffdc')
        p.slab((0,.024,.993*k),(2.87,.012,.066),'ffffdc')
        p.rod((1.334*k,.031,.596),(1.334*k,1.04,.596),.041,IRON,n=6)
        p.slab((1.334*k,.91,.596),(.222,.236,.046),JADE,edge=CORE)
        p.slab((1.281*k,.912,.569),(.021,.135,.016),WHITE)
        p.oval((1.32*k,.938,.561),.053,.046,.026,WHITE,n=10)
        p.oval((1.32*k,.938,.551),.029,.026,.019,JADE,n=10)
    p.rod((-1.32,.117,.758),(1.32,.117,.758),.043,IRON,n=7)
    for k in (-1,0,1):
        for s in (-1,1):
            x=k*.889+s*.096
            p.stroke([(x,.072,.323),(x,.462,.493),(x,.568,.719),(x,.103,.781)],.038,IRON)
        p.slab((k*.889,.129,.812),(.29,.17,.1),OCHRE,edge=IRON)
        for j in (-1,0,1):p.slab((k*.889+j*.063,.131,.871),(.027,.096,.012),IRON)


def car_trim(p,x,z,sill,h,ink,van,bus):
    if bus:
        p.slab((0,.758,z+.027),(.781,.18,.055),IRON)
        for k in range(-3,4):p.slab((k*.094,.756,z+.06),(.034,.15,.013),'a5b7b6')
        for j in range(5):p.slab((0,.719+j*.053,-z-.034),(1.165,.029,.011),IRON)
        p.slab((0,2.43,-z+.096),(1.42,.264,.101),IRON)
        for s in (-1,1):
            p.slab((s*(x+.029),1.138,0),(.067,.091,6.766),OCHRE)
            p.slab((s*(x+.036),.47,0),(.071,.057,3.69),WHITE)
            p.slab((s*(x+.031),.826,-2.746),(.03,.06,.881),WHITE)
            for k in range(3):p.slab((s*(x-.155),1.505+k*.188,-z-.061),(.133,.116,.041),'e66c49','Lamplight')
        for k in (1.66,1.83):p.slab((x+.107,k,z-1.45),(.043,.039,1.106),OCHRE)
        return
    if not van:
        # The bonnet and boot are full solid volumes. They taper into sloped
        # windscreens, with a rear parcel shelf and a dark bumper strip.
        for side in (-1,1):
            p.slab((0,sill-.021,side*(z-.346)),(x*2-.036,.114,.708),ink,edge=tint(ink,-.2))
            p.slab((side*(x+.019),.661,0),(.054,.048,2.311),tint(ink,.19))
            for k in (-1,1):
                for j in range(5):
                    a=tau*j/5
                    p.beam((side*(x+.074),.312,k*1.305),(side*(x+.074),.312+.151*cos(a),k*1.305+.151*sin(a)),.026,WHITE)
        p.slab((0,.704,z+.019),(.752,.112,.034),IRON)
        for k in range(-2,3):p.slab((k*.126,.704,z+.041),(.033,.096,.021),'a5b7b6')
    else:
        for k in (-1,1):p.slab((k*.429,1.081,-z-.016),(.827,1.337,.068),ink,edge=IRON)
        p.slab((0,1.144,-z-.082),(.034,1.597,.061),IRON)
        for k in (-1,1):p.slab((k*.103,1.04,-z-.129),(.128,.043,.043),IRON)
    for k in range(2):
        u=.38-k*.868
        p.beam((u,sill+.05,z-(.14 if van else .689)),(u+.39,sill+.182,z-(.165 if van else .867)),.025,IRON)
    for side in (-1,1):
        p.slab((side*.748,sill-.16,-z-.053),(.173,.122,.037),'c53527','Lamplight')
        p.slab((side*(x+.182),sill+.238,z*.56),(.026,.083,.124),'a7ccd4','Window')
