"""Two-sided event posters cut in relief, one picture per invitation."""
from math import pi, sin, cos, tau
from craft import tint

MILK, DARK, RED, LAKE, SUN, JADE = 'fff4d7','18384a','c35037','246f78','ffbe50','79c5ad'
PALETTES = {
    'RedWall':('a4362e','f7d394','f9f0d7','校史导览'),
    'Pomegranate':('313e61','edd7ab','aa4c38','模拟法庭'),
    'Ball':('215f75','a3d8ce','ef7040','球馆看台'),
    'Bell':('752e2d','f7d696','b8562e','经济书区'),
    'Grass':('2c5573','bedbd8','f36f43','数字学习'),
    'Square':('287970','ffe2a9','b3553b','项目路演'),
    'FirstMeal':('af4035','ffc56a','993a29','荔景餐厅'),
    'Qiaoxin':('304d77','a8d9ca','e58249','静音自习'),
    'Cycas':('286c5a','e3daa0','c75631','借阅咨询'),
    'Plaza':('315978','9cd4db','c15c36','地方文献'),
    'Lawn':('533e72','303455','e88a5c','默识廊'),
    'QinWalk':('1e686f','b4e1d5','ee7a46','临湖连廊'),
    'Junction':('763547','e7b399','983d39','模拟法庭'),
    'Heart':('95524a','f6d8be','47856e','书院茶座'),
    'WestGate':('305591','f9c561','a5373f','智慧教室'),
    'Pier':('315d59','9bc4c2','d0623f','毕业聚餐'),
}


def motif(p,slug,ink,base,dye):
    # Coordinates are in the .99 x .71 m illustration window. Each higher
    # layer lies closer to the reader, even when viewed from the other side.
    def point(x,y,k):return x,y,-.158-k*.004
    def tile(x,y,w,h,c,k=1):p.slab(point(x,y,k),(w,h,.004),c,'Book')
    def coin(x,y,w,h,c,k=1,n=18):p.oval(point(x,y,k),w,h,.0035,c,'Book',n)
    def line(x,y,u,v,c,w=.014,k=2):p.beam(point(x,y,k),point(u,v,k),w,c,'Book',depth=.0036)
    def cut(coords,c,k=1):p.cut(coords,-.159-k*.004,.0037,c,'Book')
    tile(0,0,1.058,.747,base,0)
    coin(.328,.187,.117,.117,SUN)
    for j in range(4):tile(-.387+j*.039,.29,.022,.024,ink,1)
    if slug=='RedWall':
        for s in (-1,1):
            cut([(s*.48,-.201),(s*.48,.068),(s*.198,.014),(s*.198,-.201)],RED,2)
            for j in range(3):line(s*.469,-.159+j*.082,s*.208,-.169+j*.068,'ed9d60',.008,3)
            tile(s*.144,-.03,.057,.347,MILK,3)
        tile(0,.15,.512,.063,DARK,3);tile(0,.188,.562,.037,MILK,4)
        for j in range(4):tile(0,-.194-.031*j,.298+j*.084,.024,ink,4)
    elif slug=='Pomegranate':
        line(-.306,-.17,.061,.159,DARK,.057,2)
        for a in (-.083,0,.083):line(a-.076,.251-a,a+.131,.044-a,dye,.119,3)
        line(-.078,.252,.13,.041,SUN,.038,4)
        tile(.126,-.205,.424,.074,DARK,4);tile(.127,-.15,.358,.036,dye,5)
        for i in range(3):line(.196,-.087,.351+i*.031,-.021+i*.044,MILK,.016,5)
    elif slug=='Ball':
        tile(-.179,0,.037,.681,MILK);tile(0,.029,1,.029,MILK)
        coin(.02,.014,.287,.287,DARK,2,24);coin(.02,.014,.269,.269,dye,3,24)
        for i in range(10):
            a,b=pi*i/10,pi*(i+1)/10
            for s in (-1,1):line(.021+s*(.24-.101*sin(a)),.014+.151*cos(a),.021+s*(.24-.101*sin(b)),.014+.151*cos(b),DARK,.017,4)
        line(-.239,.014,.279,.014,DARK,.021,4);line(.02,-.245,.02,.273,DARK,.021,4)
    elif slug=='Bell':
        tile(0,0,.829,.496,ink,2);tile(0,0,.763,.421,MILK,3)
        for j in range(9):
            x=(j-4)*.083;tile(x,0,.011,.421,DARK,4)
            for i in range(4):coin(x,.139 if i==3 else -.171+.058*i+.046*(i>=j%4),.038,.024,dye if j%2 else ink,5,8)
        tile(0,.062,.79,.023,ink,6)
    elif slug=='Grass':
        tile(-.04,-.019,.504,.566,ink,2);tile(-.065,.01,.484,.55,MILK,3)
        for j in range(6):tile(-.109,.19-.065*j,.314 if j%2==0 else .234,.026,ink,4)
        line(.008,-.17,.28,.214,dye,.064,5);line(.28,.214,.329,.283,DARK,.062,5)
        cut([(-.051,-.25),(-.017,-.147),(.037,-.184)],DARK,6)
    elif slug=='Square':
        for j,h in enumerate((.281,.358,.517,.391,.196)):
            x=(j-2)*.167;tile(x,h/2-.224,.163,h,ink if j%2 else dye,2)
            for i in range(int(h/.083)):tile(x,-.173+.083*i,.119,.035,MILK if i%2 else SUN,3)
        tile(0,-.24,.916,.051,DARK,4)
    elif slug=='FirstMeal':
        for j in range(2):
            y=-.169+.141*j
            tile(0,y,.643,.14,ink,2);tile(0,y,.616,.101,'ee9854',3)
            for k in range(9):tile((k-4)*.063,y,.011,.091,RED,4)
        coin(0,.043,.318,.088,dye,4)
        for j in range(3):
            x=(j-1)*.17;coin(x,.091,.085,.082,MILK,5);coin(x,.114,.035,.022,SUN,6)
            line(x,.191,x-.024,.238,ink,.014,4);line(x-.024,.238,x,.291,ink,.014,4)
    elif slug=='Qiaoxin':
        for i in range(3):tile(0,-.152-.054*i,.78-i*.186,.021,LAKE)
        def y(x):return .119-.913*x*x
        for i in range(16):
            a,b=(i-8)*.056,(i-7)*.056
            for u,w,c in ((0,.074,MILK),(.118,.019,ink)):line(a,y(a)+u,b,y(b)+u,c,w,3)
            if i%2==0:tile(a,y(a)+.077,.018,.109,ink,4)
        line(.116,-.253,.423,.209,dye,.045,5)
    elif slug=='Cycas':
        tile(0,0,.751,.437,ink,2);tile(0,-.023,.7,.331,MILK,3)
        tile(-.208,-.02,.165,.213,JADE,4);coin(-.207,.016,.047,.046,ink,5)
        coin(-.207,-.09,.081,.055,ink,5)
        for j in range(3):tile(.121,.063-.061*j,.281,.021,ink,4)
        coin(.236,-.081,.081,.081,dye,5);coin(.236,-.081,.056,.056,MILK,6)
    elif slug=='Plaza':
        for j in range(4):tile(0,-.106-.054*j,.924-.092*j,.024,LAKE)
        cut([(-.41,.009),(.342,.009),(.211,-.126),(-.242,-.126)],DARK,3)
        tile(-.052,.033,.025,.534,ink,3)
        cut([(-.031,.282),(.213,.048),(-.031,.048)],MILK,4)
        cut([(-.078,.202),(-.274,.048),(-.078,.048)],dye,4)
    elif slug=='Lawn':
        tile(0,-.244,.664,.046,MILK,2);line(-.24,-.204,-.307,.076,JADE,.028,2);line(-.307,.076,-.062,.214,JADE,.026,2)
        cut([(-.118,.121),(.041,.121),(.234,-.212),(-.221,-.212)],SUN,2)
        cut([(-.212,.097),(-.108,.245),(.016,.245),(.128,.097)],dye,3)
        for i in range(2):tile(.061,-.197+i*.053,.316,.047,ink if i else RED,4)
    elif slug=='QinWalk':
        tile(0,0,.678,.341,DARK,2);tile(0,.19,.245,.093,DARK,2)
        tile(0,-.03,.673,.127,dye,3);tile(.235,.097,.102,.039,MILK,3)
        for i,c in enumerate((MILK,LAKE,DARK,'559eae')):coin(-.026,0,.199-i*.042,.199-i*.042,c,4+i)
        coin(.015,.042,.038,.038,MILK,8)
    elif slug=='Junction':
        tile(0,0,.027,.515,DARK);tile(0,-.246,.454,.049,ink,2)
        line(-.33,.128,.33,.232,DARK,.028,2)
        for s in (-1,1):
            x=s*.25;h=.17+s*.04
            for u in (-.139,.139):line(x,h,x+u,h-.251,ink,.015,2)
            cut([(x-.157,h-.251),(x+.157,h-.251),(x+.076,h-.331),(x-.076,h-.331)],dye,3)
    elif slug=='Heart':
        coin(.213,-.001,.113,.104,ink,2);coin(.213,-.001,.081,.068,base,3)
        cut([(-.293,.133),(.221,.133),(.143,-.147),(-.222,-.147)],ink,4)
        coin(-.033,.128,.256,.049,RED,5);coin(-.033,.128,.222,.031,dye,6)
        tile(-.047,-.19,.654,.033,dye,4)
        for x in (-.066,0):coin(x,.211,.051,.051,RED,5)
        cut([(-.116,.212),(.05,.212),(-.033,.113)],RED,6)
    elif slug=='WestGate':
        for i in (-1,1):line(-.16,0,.33,i*.251,ink,.061,2)
        cut([(-.313,.091),(-.313,-.09),(.304,-.237),(.304,.237)],MILK,3)
        tile(-.211,0,.258,.221,dye,4);tile(.297,0,.061,.545,ink,4)
        line(-.219,-.084,-.157,-.261,DARK,.063,4)
        for i in (-1,0,1):line(.371,.092*i,.465,.149*i,dye,.022,3)
    elif slug=='Pier':
        for j in range(3):
            x=(j-1)*.27
            tile(x,.175,.013,.261,DARK,2);coin(x,.141,.112,.129,dye if j!=1 else RED,3)
            tile(x,.144,.041,.229,SUN,4);tile(x,.006,.042,.027,DARK,5)
        cut([(-.36,-.036),(.36,-.036),(.251,-.21),(-.247,-.21)],MILK,3)
        tile(0,-.231,.439,.042,ink,4)
    else:raise KeyError(slug)
    for s in (-1,1):tile(s*.486,-.283,.014,.091,ink,7)


def poster(p,slug):
    ink,base,dye,_=PALETTES[slug]
    for side in (-1,1):
        for z in (-.414,.414):p.beam((side*.552,0,z),(side*.552,1.946,0),.057,'855337')
        p.local((0,0,0),(0,0 if side<0 else 180,0))
        p.slab((0,1.132,-.091),(1.139,1.614,.051),MILK,'Kraft','b69261')
        p.slab((0,1.665,-.127),(1.077,.449,.044),ink)
        p.slab((0,.551,-.127),(1.054,.25,.042),ink)
        p.slab((-.449,1.498,-.153),(.112,.021,.006),SUN)
        p.slab((.223,1.498,-.153),(.45,.013,.006),base)
        p.cut([(.368,.364),(.548,.364),(.548,.536)],-.164,.014,SUN,edge=ink)
        p.local((0,1.061,0),(0,0 if side<0 else 180,0));motif(p,slug,ink,base,dye);p.local()
    p.rod((-.626,1.971,0),(.626,1.971,0),.044,'cda259','Gold',8)
