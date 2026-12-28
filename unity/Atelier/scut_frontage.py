"""Human-scale entrances, brick reveals, lattice windows and clockwork.

Attach fittings within the existing wall, pier or canopy envelopes. All printed
schedules are fictional prompts for the campus walks.
"""
from math import cos, sin, tau, pi, ceil
from craft import CREAM, GOLD, tint
from joinery import wall
from scut_levels import INK, OAK, STEEL, EDGE, CLAY

JAMB, TILE, STONE, BRASS, LAMP = '733929', '436166', 'ded1af', 'd9a25d', 'ffe9a8'


def lattice_bay(p,a,b,y,h,level,face):
    # Grey brick spandrels and recessed red wood screens. Keep the central
    # door and the open, unglazed sky well separate from these perimeter bays.
    w=b-a; center=(a+b)/2
    sill=.894 if level else 1.001
    head=h-.507; area=head-sill
    fields=max(1,round(w/2.537))
    pitch=w/fields
    brick='7c8783' if level else '737e7e'
    wall(p,center,y+sill/2,.002,w,sill,.164,brick,'Kraft',TILE,'cec5ad')
    wall(p,center,y+head+.256,.001,w,.512,.167,brick,'Kraft',TILE,'e2ccb0')
    for j in range(1,6):
        yp=y+sill*j/6
        p.slab((center,yp,-.006),(w-.006,.013,.021),'a2a596')
        for i in range(ceil(w/.691)):
            u=a+.691*(i+(.3 if j%2==0 else .8))
            if u<b:p.slab((u,yp-.081,-.006),(.012,.132,.018),'9e9e90')
    p.slab((center,y+.134,-.023),(w,.217,.178),'46545a','Kraft',TILE)
    p.slab((center,y+sill-.049,-.04),(w,.11,.221),'aaa797','Book',TILE)
    p.slab((center,y+head+.09,-.052),(w,.199,.242),JAMB,'Book',EDGE)
    p.slab((center,y+head+.201,-.065),(w,.041,.263),OAK)
    for k in range(fields):
        u=a+(k+.5)*pitch; v=y+sill+area/2
        solid=(face%2==1 and (not level or k==0 or k==fields-1)) or (face==2 and k%3==1)
        for side in (-1,1):
            xx=u+side*(pitch-.146)/2
            p.slab((xx,v,.029),(.146,area,.287),brick if solid else JAMB,'Kraft',EDGE)
            if not solid:
                p.slab((xx,y+sill+.071,-.073),(.151,.142,.156),OAK)
                p.slab((xx,y+head-.119,-.058),(.157,.23,.174),'863828','Book',BRASS)
        if solid:
            wall(p,u,v,0,pitch-.278,area,.166,brick,'Kraft',TILE,'eee0c4')
            for j in range(1,12):p.slab((u,y+sill+area*j/12,-.003),(pitch-.215,.014,.019),'959b90')
            continue
        opening=pitch-.281
        wall(p,u,v,.095,opening,area,.019,'7b9f99','Cellophane',TILE)
        n=4 if opening>1.74 else 3
        width=opening/n
        for i in range(n):
            xx=u+(i-(n-1)/2)*width
            for side in (-1,1):
                p.slab((xx+side*(width-.032)/2,v,.006),(.034,area,.101),'8c4631','Book',EDGE)
            for dy in (-1,1):
                p.slab((xx,v+dy*(area/2-.231),.006),(width,.049,.111),JAMB)
                p.slab((xx,v+dy*(area/2-.102),.006),(width,.036,.103),OAK)
            for j in (-1,0,1):
                p.slab((xx+j*width*.226,v,.014),(.02,area-.462,.044),JAMB)
            for j in (-1,1):p.slab((xx,v+j*.204,.017),(width,.023,.059),JAMB)
            if face==0:
                diamond=[(xx+.144*cos(j*pi/2),v+.201*sin(j*pi/2),-.029) for j in range(5)]
                p.stroke(diamond,.032,BRASS if i%2 else OAK,'Book')


def heritage_portal(h,p):
    z=-h.z
    for side in (-1,1):
        u=side*1.324
        # Open timber leaves, brass ring knockers and pivot shoes.
        p.slab((u,1.282,z-.055),(.187,2.337,.182),JAMB,'Book',EDGE)
        for t in (.312,1.348,2.316):p.slab((u,t,z-.152),(.168,.045,.035),BRASS,'Gold')
        p.oval((u,1.281,z-.164),.068,.081,.046,GOLD,'Gold',10)
        p.stroke([(u+.064*cos(i*pi/7),1.215+.078*sin(i*pi/7),z-.191) for i in range(15)],.016,BRASS,'Gold')
        x=side*1.59
        for i in range(3):p.slab((x,.536+.067*i,z-.246),(.502-.045*i,.057,.471-.016*i),'aaa395','Kraft',TILE)
        for i in range(3):p.slab((x,2.719+.131*i,z-.249),(.372+i*.19,.122,.421+i*.15),JAMB,'Kraft',BRASS)
        # Bamboo ribs, painted bands and folded paper tassels.
        x=2.05*side
        for i in range(10):
            a=tau*i/10
            p.beam((x+.245*cos(a),2.387,z-.68+.245*sin(a)),(x+.227*cos(a),2.975,z-.68+.227*sin(a)),.019,'f69147')
        for y in (2.387,2.965):p.ring((x,y,z-.68),.254,.021,.04,GOLD,'Gold',10)
        for j in (-1,0,1):p.rod((x,2.336,z-.68),(x+.041*j,2.098,z-.68),.014,'ae402e',n=5,top=.023)
    for side in (-1,1):
        p.slab((side*4.64,h.top-.215,z-.147),(6.65,.221,.344),JAMB,'Book',OAK)
        for j in range(14):
            u=side*(1.683+j*.458)
            p.slab((u,h.top-.124,z-.292),(.132,.147,.701),EDGE,'Book',JAMB)
            p.oval((u,h.top-.129,z-.66),.047,.047,.028,BRASS,'Gold',8)
    for j in range(-32,33):
        x=j*(h.x+.353)/32
        p.oval((x,h.top+.097,z-.812),.088,.087,.096,TILE,'Book',10)
        p.oval((x,h.top+.097,z-.825),.047,.046,.016,'87a29b','Kraft',8)


def poster(h,p,x,z,title,tag,kind):
    # Shallow, glazed notice frames sit on the solid outer bays.
    bg=('8b3131','295862','31556c','8d472d')[kind]
    p.slab((x,1.577,z),(1.232,1.718,.096),INK,'Book',BRASS)
    p.slab((x,1.577,z-.062),(1.151,1.631,.044),CREAM,'Book',EDGE)
    p.slab((x,1.728,z-.097),(1.046,1.208,.035),bg,'Book',OAK)
    if kind<2:
        for i in range(9):
            u=x+(i-4)*.097
            high=.151+.25*(.5+.5*cos(i*1.614))
            p.slab((u,1.449+high/2,z-.125),(.067,high,.014),BRASS if i%2 else 'f4cdae')
        for k in range(11):
            u=x+(k-5)*.079
            p.slab((u,1.316,z-.126),(.07,.163,.018),CREAM)
            if k%7 not in (2,6):p.slab((u+.039,1.351,z-.145),(.035,.101,.022),INK)
    else:
        for side in (-1,1):
            pts=[(x,1.381,z-.128),(x+side*.434,1.491,z-.128),(x+side*.434,1.929,z-.128),(x,1.821,z-.128)]
            p.panel(pts,(0,0,.016),CREAM,'Book',OAK)
            for k in range(5):p.beam((x+.046*side,1.743-.055*k,z-.139),(x+.36*side,1.826-.055*k,z-.139),.012,bg)
        p.slab((x,1.555,z-.136),(.019,.432,.019),GOLD,'Gold')
    h.label(p,title,x,2.121,z-.134,min(.164,.891/len(title)),CREAM)
    h.label(p,tag,x,.957,z-.099,min(.139,.964/len(tag)),INK)
    p.slab((x,2.452,z-.012),(1.311,.064,.196),STEEL,'Book',BRASS)
    p.slab((x,2.408,z-.086),(.948,.026,.033),LAMP,'Lamplight')


def entrances(h,p):
    z=-h.z
    if h.key=='Renhou':
        heritage_portal(h,p)
        return
    if h.key=='Music':
        poster(h,p,-3.68,z-.102,'春季演出','一层   钢琴舞台',0)
        poster(h,p,3.68,z-.102,'弦乐合奏','三层   排练室',1)
        for side in (-1,1):
            for k in range(4):
                u=side*(2.771+.799*k)
                p.slab((u,3.168,z-.096),(.115,.851,.223),BRASS,'Gold')
                p.slab((u,3.113,z-.176),(.036,.681,.126),LAMP,'Lamplight')
            a=side*1.069
            p.rod((a,3.673,z-.08),(a,2.803,z-1.377),.031,STEEL,n=6)
        for i in range(9):p.slab(((i-4)*.558,2.613,z-.749),(.067,.049,1.331),OAK)
    if h.key in ('Library','Stacks'):
        town=h.key=='Library'
        x=2.739 if not town else 2.67
        poster(h,p,-x,z-.118,'书楼导览','一层   建筑展' if town else '一层   古籍展',2)
        poster(h,p,x,z-.118,'读者服务','二层   借还书',3)
        depth=2.27 if town else 2.813
        y=h.heights[1]-(.582 if town else .355)
        for side in (-1,1):
            for i in range(7):
                u=side*(.41+i*.392)
                p.slab((u,y,z-depth*.46),(.073,.077,depth*.819),OAK,'Kraft',EDGE)
            for i in range(2):
                u=side*(1.162+i*1.569)
                p.disc((u,y-.054,z-depth*.568),.133,.034,INK,n=12)
                p.disc((u,y-.085,z-depth*.568),.107,.019,LAMP,'Lamplight',12)
            if town:
                for u in (side*3.58,side*5.23):
                    for v in (.48,.545,2.827,3.052):p.ring((u,v,z-1.52),.269,.051,.046,BRASS,'Gold',12)
                    p.slab((u,2.358,z-1.743),(.231,.92,.084),INK,'Kraft',GOLD)
                    p.slab((u,2.36,z-1.792),(.116,.736,.037),LAMP,'Lamplight')
            else:
                # Narrow joint lines follow the inclined edges of the lawns.
                a,b=side*4.74,side*3.31
                for j in range(1,10):
                    f=j/10
                    p.slab((a+(b-a)*f,.05+(h.heights[1]-.31)*f,z-3.214),(.34,.035,.06),INK)
                for i in range(5):
                    p.slab((side*(1.128+i*.418),h.heights[1]-.079,z-2.988),(.043,.374,.143),STEEL)
        # Brass safety stripe at shoulder height on the open leaves.
        for side in (-1,1):
            for j in range(6):p.slab((side*(1.379+j*.168),1.354,z-.136),(.127,.053,.028),BRASS,'Gold')



def brick_arch(p,x,spring,r,z,depth):
    """Radial voussoirs and barrel seams stop at each spring line."""
    count=29 if r>3 else 21
    for i in range(count):
        a=pi*(i+.034)/count;b=pi*(i+.966)/count
        outer=r+(.214 if i==count//2 else .152)
        profile=[(x-s*cos(t),spring+s*sin(t)) for s,t in ((r,a),(r,b),(outer,b),(outer,a))]
        dye=('8b4234','a05742','a9614a','994232')[i%4]
        for v in (z-.087,z+depth+.06):p.cut(profile,v,.043,BRASS if i==count//2 else dye,'Kraft',JAMB)
        if i%2:continue
        u=x-(r-.008)*cos(a);y=spring+(r-.008)*sin(a)
        p.beam((u,y,z),(u,y,z+depth),.021,'c28468')
    for j in range(1,4):
        v=z+depth*j/4
        p.stroke([(x-(r-.012)*cos(i*pi/32),spring+(r-.012)*sin(i*pi/32),v) for i in range(33)],.036,'904833','Kraft')
    for side in (-1,1):
        u=x+side*(r+.146)
        for j in range(9):p.slab((u,j*spring/9+.046,z-.068),(.142,.017,.049),'c58568')
        p.slab((u,spring-.025,z-.053),(.364,.124,.153),JAMB,'Book',EDGE)
        p.slab((u,.213,z-.065),(.312,.426,.114),'746454','Kraft',EDGE)
        for j in range(3):p.slab((u,.419+j*.024,z-.071),(.331,.021,.168),'b5a08c')


def gate_detail(p):
    for side in (-1,1):
        # Tile caps, lower coping and shaded inspection lights in the reveals.
        for j in range(32):
            u=side*(.223+j*.431)
            y=7.426-2.687*abs(u)/13.9
            for v in (-2.176,2.128):p.oval((u,y,v),.076,.067,.056,TILE,'Book',10)
        for j in range(10):
            u=side*(.7+j*1.354)
            y=7.19-.193*abs(u)
            p.slab((u,y,-1.933),(.167,.192,.413),JAMB,'Book',EDGE)
            p.slab((u,y-.124,-1.893),(.259,.072,.297),BRASS,'Kraft',JAMB)
        for x in (side*8-.78,side*8+.78):
            for y in (2.833,3.183):p.ring((x,y,0),.266,.029,.037,GOLD,'Gold',10)
            for i in range(10):
                a=i*tau/10
                p.beam((x+.257*cos(a),2.817,.257*sin(a)),(x+.237*cos(a),3.171,.237*sin(a)),.016,BRASS)
            for i in (-1,0,1):p.rod((x,2.798,0),(x+i*.046,2.576,0),.015,CLAY,n=6,top=.026)
        for u in (side*4,side*11.856):
            p.slab((u,2.316,-1.867),(.271,.792,.162),JAMB,'Book',EDGE)
            p.slab((u,2.336,-1.974),(.134,.538,.078),LAMP,'Lamplight')
            for y in (2.021,2.643):p.slab((u,y,-1.952),(.307,.066,.167),TILE)
            p.slab((u,.223,-1.784),(1.589 if abs(u)<5 else 2.927,.437,.086),'736150','Book',EDGE)
    p.rod((0,7.451,-2.19),(0,7.451,2.19),.119,TILE,'Book',12)


def clockwork(book,p,h):
    # Four independent hand pivots all read the same Guangzhou local time.
    for side in range(4):
        p.local((0,0,0),(0,90*side,0))
        for i in range(60):
            if i%5==0:continue
            a=tau*i/60
            p.beam((.697*sin(a),14.39+.697*cos(a),-1.287),(.749*sin(a),14.39+.749*cos(a),-1.287),.022,INK)
        p.oval((0,14.39,-1.401),.079,.079,.042,BRASS,'Gold',16)
        for i in range(4):
            y=1.127+3.094*i
            for j in range(7):p.slab((0,y+j*.427,-1.174),(2.281,.012,.036),'af624b')
        for x in (-.969,.969):
            p.slab((x,7.079,-1.168),(.079,12.962,.084),'af634d','Kraft',JAMB)
            p.slab((x,13.096,-1.219),(.154,.183,.121),STONE)
        for y in (.536,.751,13.271,15.628,h+1.128,h+3.41):
            p.slab((0,y,-1.176),(2.49,.083,.175),JAMB,'Kraft',BRASS)
        for j in range(9):p.slab(((j-4)*.231,h+.579,-1.087),(.043,1.056,.057),TILE)
        p.slab((0,h+.543,-1.115),(2.153,.062,.074),BRASS)
        axis=book.part('Dial_'+str(side),(0,14.39,0),(0,90*side,0),p)
        for tag,v,extent,width,rotation in (('Hour',-1.324,.496,.057,52),('Minute',-1.358,.689,.038,-48)):
            hand=book.part(tag+'_'+str(side),(0,0,v),(0,0,rotation),axis)
            hand.cut([(-width*.42,-.117),(-width,.161),(0,extent),(width,.161),(width*.42,-.117)],0,.032,INK,'Book',JAMB)
    p.local()
    # Open bell chamber with a suspended crown, flared skirt and clapper.
    p.rod((0,h+2.77,0),(0,h+3.56,0),.107,JAMB,n=8)
    for y,t,r,top in ((1.396,.128,.681,.647),(1.524,.347,.664,.457),(1.871,.694,.461,.383),(2.565,.213,.386,.184)):
        p.rod((0,h+y,0),(0,h+y+t,0),r,'c28745','Gold',16,top)
    for y,r in ((1.407,.694),(1.558,.641),(1.926,.463),(2.476,.423)):
        p.ring((0,h+y,0),r,.052,.057,BRASS,'Gold',16)
    p.rod((0,h+1.023,0),(0,h+1.446,0),.034,INK,n=8)
    p.disc((0,h+1.158,0),.109,.146,INK,n=10)
