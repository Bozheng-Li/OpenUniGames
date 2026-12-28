"""Street furniture shared by the two campuses. The fair tables are alternate
places to hear about the corresponding student activities, away from traffic.
"""
from math import cos,sin,tau,pi,radians,atan2,degrees
import shapely as sh
from campus_plan import box_at,GROUND
from craft import CREAM,GOLD,tint
from scut_levels import STEEL,INK,CLAY,OAK,EDGE
from scut_activities import roll
import scut_cabinets as models

NOSE='7b3a31'
CLOTH, JADE, HONEY, LAMP='ffedc9','28735e','eeae44','ffe6a3'


def mascot(p,c,style):
    # An illustrated paper cutout for the club, folded paws holding a flyer.
    fur=('dda255','fbebd0','bb8a68','e6bb70')[style%4]
    pts=[(-.31,1.431),(-.354,1.864),(-.162,1.736),(0,1.762),(.157,1.728),(.361,1.853),(.322,1.432),(.257,1.277),(0,1.193),(-.243,1.266)]
    p.cut(pts,.256,.183,fur,'Origami',EDGE,fur)
    p.cut([(-.228,.187),(-.292,.966),(-.173,1.241),(.165,1.245),(.28,.957),(.236,.164)],.264,.233,c,'Book',EDGE)
    for s in (-1,1):
        p.cut([(s*.299,1.727),(s*.309,1.803),(s*.212,1.724)],.243,.029,'d4795a')
        p.oval((s*.151,1.479,.226),.041,.054,.043,INK,n=9)
        p.oval((s*.143,1.496,.214),.013,.014,.02,CREAM,n=7)
        for k in range(3):p.beam((s*.244,1.406-k*.026,.221),(s*.427,1.439-k*.053,.223),.009,INK)
        p.beam((s*.201,1.151,.382),(s*.197,1.039,.026),.157,c)
        p.oval((s*.169,1.049,-.036),.069,.076,.115,fur,n=9)
        p.slab((s*.143,.111,.325),(.207,.22,.29),INK,'Kraft',EDGE)
    p.oval((0,1.411,.209),.041,.026,.046,NOSE,n=8)
    p.stroke([(-.084,1.369,.231),(-.05,1.346,.228),(0,1.381,.228),(.051,1.343,.228),(.077,1.368,.227)],.015,INK)
    p.slab((0,1.07,.019),(.297,.26,.033),CLOTH,'Book')
    for j in range(4):p.slab((0,1.005+j*.042,-.008),(.153+.032*(j%2),.015,.013),c)


def booth(st,site,index):
    pos=st.near(site,3.587,2.217,True,.225,index%2)
    if not pos:return False
    x,z,yaw=pos
    a=radians(yaw);front_x=x-1.611*sin(a);front_z=z-1.611*cos(a)
    if not st.spare_for_feet(front_x,front_z):return False
    base=box_at(x,z,3.587,2.217,yaw)
    if st.original.intersects(base):return False
    p=st.prop('Fair',x,z,3.587,2.217,yaw)
    st.placed.append(box_at(front_x,front_z,1.317,1.107,yaw))
    event,club,title=roll(st.town)[index][:3]
    color=('29596c','9e3c32','28715a','a75030','2f7282','93413a','9e512f','315982')[index]
    for s in (-1,1):
        for t in (-1,1):
            p.slab((s*1.502,1.178,.808*t),(.067,2.347,.069),STEEL,'Kraft',INK)
            p.slab((s*1.502,.078,.808*t),(.211,.156,.231),INK)
        p.slab((s*1.501,2.268,0),(.082,.092,1.858),STEEL)
        p.slab((0,2.288,s*.807),(3.097,.063,.081),INK)
        p.slab((s*1.083,.391,-.468),(.089,.79,.59),STEEL)
        p.slab((s*1.196,.405,.092),(.376,.769,.389),OAK,'Book',EDGE)
    for j in range(10):
        l=(j-5)*.342;r=l+.341
        c=color if j%2==0 else CLOTH
        for s in (-1,1):
            p.panel([(l,2.881,0),(r,2.881,0),(r,2.343,s*1.039),(l,2.343,s*1.039)],(0,-.032,0),c,'Origami',EDGE)
            p.cut([(l,2.337),(r,2.337),(r,2.204),((r+l)*.5,2.089),(l,2.204)],s*1.039,.033,c,'Book',EDGE)
    p.slab((0,2.339,-1.057),(2.319,.393,.078),GOLD)
    p.slab((0,2.339,-1.099),(2.278,.351,.012),color,'Kraft')
    st.g.label(p,club+'   ·   招新',0,2.34,-1.109,.202)
    p.slab((0,.837,-.493),(2.72,.101,.796),OAK,'Book',EDGE)
    p.slab((0,.455,-.861),(2.713,.781,.045),color,'Book')
    p.slab((0,.731,-.895),(2.715,.055,.023),HONEY)
    st.g.label(p,title,0,.51,-.909,min(.21,2.216/len(title)))
    st.g.label(p,'校园寻迹    /    现场报名',0,.228,-.911,.112,'f8d18e')
    p.slab((0,1.547,.785),(2.972,1.392,.056),CLOTH,'Book')
    p.slab((0,1.524,.828),(2.774,1.184,.035),color,'Book')
    st.g.label(p,club,0,1.826,.863,.218,CLOTH,180)
    st.g.label(p,title,0,1.501,.863,.17,CLOTH,180)
    st.g.label(p,'请到正面报名',0,1.173,.863,.136,'ffda93',180)
    for sign in (-1,1):
        p.slab((sign*1.25,1.518,.858),(.014,1.004,.014),HONEY)
        for h in (1.016,2.02):p.oval((sign*1.25,h,.85),.039,.039,.02,HONEY,n=8)
    for j in range(9):
        u=(j-4)*.309
        p.cut([(u-.135,2.164),(u+.136,2.164),(u,1.917)],.72,.022,(color,CLAY,HONEY,STEEL)[j%4],'Origami')
    for sign in (-1,1):
        u=sign*.951
        p.slab((u,1.447,.741),(.676,.783,.034),color,'Book')
        p.oval((u,1.618,.712),.122,.124,.027,HONEY,n=14)
        for j in range(4):p.slab((u,1.176+j*.066,.713),(.483-.057*(j%2),.027,.021),CLOTH)
    mascot(p,color,index)
    for j in range(3):
        u=-1.133+.233*j
        p.slab((u,.948,-.472),(.212,.107,.337),CLOTH,'Kraft',EDGE)
        p.slab((u,1.014,-.469),(.209,.027,.335),(CLAY,JADE,HONEY)[j],'Book',INK)
        for k in range(3):p.slab((u,1.031,-.497+.043*k),(.145,.009,.018),CREAM)
    p.slab((.213,.907,-.472),(.487,.036,.579),INK)
    p.slab((.213,.928,-.476),(.436,.012,.522),CLOTH)
    for j in range(6):p.slab((.213,.937,-.672+.064*j),(.367,.005,.011),OAK)
    p.rod((.263,.949,-.598),(.41,.949,-.333),.016,CLAY,n=6)
    # A sample of the club project doubles as a clue to the corresponding
    # indoor display. Keep the table models separate from collectible pivots.
    sample=({0:models.moon,1:models.piano,2:models.truss,6:lambda q:models.leaves(q,False)} if st.town
            else {0:models.wings,2:models.garden,3:models.sail,4:models.launch})[index]
    stand=st.b.part(p.name+'_Sample',(.906,.889,-.452),(0,-13,0),p,(.538,)*3)
    sample(stand)
    # Mark the two wings so the fair is recognisable from either walkway.
    for sign in (-1,1):
        u=sign*1.49
        p.slab((u,1.425,0),(.039,1.298,1.118),color,'Book')
        p.slab((u+sign*.032,1.42,0),(.031,1.202,1.03),CLOTH,'Book')
        st.g.label(p,club,u+sign*.058,1.631,0,min(.15,.873/len(club)),INK,-90*sign)
        st.g.label(p,'社团招新',u+sign*.058,1.251,0,.143,color,-90*sign)
        st.b.block((u,0,0),.116,1.234,2.07,parent=p)
    st.b.block((0,0,-.422),2.731,.929,.911,parent=p)
    st.b.block((0,0,.437),3.077,.832,2.321,parent=p)
    for s in (-1,1):st.b.block((1.5*s,0,-.808),.188,.192,2.321,parent=p)
    st.b.block((0,2.164,0),3.462,2.089,.786,parent=p)
    st.g.stops[index].update(stall=p.name,stallX=round(front_x,4),stallZ=round(front_z,4))
    print('FAIR',site,event,p.name,round(x,3),round(z,3),round(yaw,2),flush=True)
    return True



def timetable(st,p,x,z,stops,current):
    # Use both sides of a single post. Print each face in its own local
    # direction to preserve reading order on the road and pavement sides.
    sites=('SouthGate','Library','Renhou','Meal1','E1') if st.town else ('D1','Stacks','D3','D5Dining','Arena')
    st.g.platforms.append(dict(part=p.name,index=current,title=stops[current],site=sites[current]))
    p.slab((x,1.537,z),(1.289,1.767,.084),INK,'Book')
    for side in (-1,1):
        u=x+side*.418
        depth=z+side*(.201 if side>0 else .078)
        yaw=0 if side<0 else 180
        p.slab((x,1.537,depth),(1.234,1.69,.046),CLOTH,'Book')
        p.slab((x,2.186,depth+side*.031),(1.18,.264,.026),JADE)
        st.g.label(p,'校内环线',x,2.193,depth+side*.058,.158,CREAM,yaw)
        p.slab((u,1.439,depth+side*.038),(.037,1.016,.021),STEEL)
        for j,name in enumerate(stops):
            y=1.941-.25*j
            if j==current:
                p.slab((x-side*.083,y,depth+side*.039),(.898,.211,.024),CLAY)
            p.oval((u,y,depth+side*.058),.081,.081,.024,CLAY if j==current else JADE,n=12)
            p.oval((u,y,depth+side*.074),.039,.039,.019,CLOTH,n=10)
            st.g.label(p,name,x-side*.083,y,depth+side*.078,min(.137,.788/len(name)),CREAM if j==current else INK,yaw)


def shelter(st,key,stops,current):
    q=st.near(key,4.899,1.885,True,.036,0)
    if not q:return False
    x,z,yaw=q
    if not st.town and current==0:
        # Keep the three archways clear when arriving along the south axis.
        for v in (-128.92,-127.14,-125.71,-129.02):
            for u in (11.64,13.5,-11.64,-13.5):
                angle=90 if u>0 else -90
                if st.can(u,v,4.899,1.885,angle) and st.spare_for_feet(u-(1.38 if u>0 else -1.38),v) and not st.original.intersects(box_at(u,v,4.9,1.89,angle)):
                    x,z,yaw=u,v,angle
                    break
            if abs(x)>10:break
    if st.original.intersects(box_at(x,z,4.9,1.89,yaw)):return False
    stance=box_at(x-1.39*sin(radians(yaw)),z-1.39*cos(radians(yaw)),1.24,1.062,yaw)
    st.placed.append(stance)
    p=st.prop('Shelter',x,z,4.899,1.885,yaw)
    p.slab((0,.019,0),(4.881,.049,1.871),'ccc0a4','Kraft',EDGE)
    for i in range(9):p.slab(((i-4)*.532,.052,0),(.023,.018,1.823),'9b8a70')
    for side in (-1,1):
        u=side*2.139
        p.slab((u,1.397,.547),(.114,2.761,.123),INK,'Kraft',EDGE)
        p.slab((u,.167,.547),(.291,.344,.278),STEEL)
        p.beam((u,2.052,.543),(u,2.716,-.526),.077,STEEL)
        p.slab((u,2.668,.019),(.121,.115,1.771),JADE)
    p.slab((0,1.613,.61),(4.269,1.934,.036),'83bfcc','Cellophane')
    p.slab((0,1.536,.621),(4.287,.078,.072),STEEL)
    p.slab((0,2.802,.013),(4.825,.172,1.768),JADE,'Book',INK)
    for i in range(17):p.slab(((i-8)*.287,2.91,.015),(.046,.061,1.791),STEEL)
    for side in (-1,1):
        p.slab((0,2.794,side*.906),(4.812,.332,.061),STEEL,'Book')
        p.slab((0,2.632,side*.913),(4.81,.035,.074),GOLD,'Gold')
        st.g.label(p,'校园巴士    /    '+stops[current]+'站',0,2.797,side*.953,.194,CREAM,0 if side<0 else 180)
    for j in range(4):
        u=-1.921+j*.609
        for i in range(3):p.slab((u+i*.16,.067,-.703),(.116,.012,.197),HONEY,'Kraft')
    for i in range(2):p.slab((i*2.16-1.08,2.693,-.219),(1.61,.035,.147),LAMP,'Lamplight')
    timetable(st,p,1.355,.531,stops,current)
    for i in range(3):
        u=-1.568+i*.884
        p.slab((u,.244,.236),(.118,.417,.519),INK)
        p.slab((u,.571,.213),(.071,.428,.049),STEEL)
        p.slab((u,.766,.081),(.077,.053,.357),OAK)
    for i in range(5):p.slab((-.749,.467,.047+i*.096),(2.552,.077,.086),OAK,'Kraft',EDGE)
    for i in range(3):p.slab((-.749,.738+i*.127,.491),(2.552,.101,.074),OAK,'Book',EDGE)
    st.b.block((0,0,.449),4.403,.451,2.718,parent=p)
    st.b.block((-.742,0,.237),2.569,.543,1.087,role='Bench',parent=p)
    st.b.block((0,2.568,0),4.828,1.83,.398,parent=p)
    print('SHELTER',key,x,z,yaw,flush=True)
    return True


def repair(st,key):
    q=st.near(key,1.321,.949,True,.047,1)
    if not q:return False
    x,z,yaw=q
    if st.original.intersects(box_at(x,z,1.321,.949,yaw)):return False
    p=st.prop('Repair',x,z,1.321,.949,yaw)
    p.slab((0,.073,0),(1.235,.127,.842),STEEL,'Book',INK)
    p.slab((-.187,.987,.173),(.684,1.741,.294),CLAY,'Book',EDGE)
    p.slab((-.187,1.776,.049),(.916,.269,.186),INK,'Book',GOLD)
    st.g.label(p,'单车快修',-.187,1.775,-.061,.134)
    p.slab((-.187,1.043,.014),(.566,.958,.061),CLOTH,'Kraft')
    for j in range(3):
        u=-.382+j*.198
        p.slab((u,1.033,-.071),(.049,.502,.047),STEEL)
        p.slab((u,.793,-.087),(.073,.266,.081),JADE if j==1 else CLAY)
        p.oval((u,1.32,-.101),.067,.083,.059,INK,n=9)
        p.oval((u,1.36,-.117),.034,.066,.021,CLOTH,n=8)
    p.rod((.366,.113,.04),(.366,1.173,.04),.084,JADE,n=9)
    p.rod((.366,1.193,.044),(.366,1.59,.046),.037,STEEL,n=7)
    p.slab((.366,1.574,.031),(.424,.087,.089),INK)
    p.oval((.369,.934,-.058),.116,.116,.081,INK,n=16)
    p.oval((.369,.934,-.073),.097,.097,.017,CLOTH,n=16)
    p.beam((.369,.934,-.091),(.409,1.004,-.091),.015,CLAY)
    p.stroke([(.33,.264,.073),(.11,.249,-.134),(.07,.466,-.206),(.115,.949,-.206),(.259,1.058,-.126)],.027,INK)
    st.b.block((0,0,.027),1.151,.543,1.921,parent=p)
    return True


def covers(st):
    # Inspection covers, saw cuts and reflective road studs lie flush with
    # the pavement. Skip junctions, banks and sport surfaces.
    p=st.b.part('RoadFittings')
    for i,(way,width,kind) in enumerate(zip(st.plan.sidewalks,st.plan.widths,st.plan.kinds)):
        if kind not in ('lane','street') or width<3:continue
        for j in range(8,int(way.length)-3,23):
            a,b=way.interpolate(j-.8),way.interpolate(j+.8)
            if a.distance(b)<1.58:continue
            angle=atan2(b.x-a.x,b.y-a.y)
            x=(a.x+b.x)/2+.245*width*cos(angle);z=(a.y+b.y)/2-.245*width*sin(angle)
            at=sh.Point(x,z)
            if abs(st.plan.floor(x,z)-GROUND)>.015 or not st.plan.pavement.contains(at.buffer(.41)):continue
            if min((w.distance(at)-st.plan.widths[k]/2 for k,w in enumerate(st.plan.sidewalks) if k!=i),default=9)<1.54:continue
            p.local((x,GROUND,z),(0,degrees(angle),0))
            p.disc((0,.023,0),.329,.019,'67685d','Kraft',14)
            p.ring((0,.03,0),.309,.035,.012,'a29c85','Kraft',14)
            for k in range(-3,4):
                span=.454-.027*k*k
                p.slab((0,.03,k*.069),(span,.012,.024),'959480')
            for k in (-1,1):p.slab((k*.208,.039,0),(.051,.017,.063),INK)
            if kind=='street':
                for k in (-1,1):p.slab((-.245*width,.044,1.248*k),(.135,.027,.144),HONEY,'Book',EDGE)
    p.local()


def campus_life(st):
    line=('南门','文雅广场','琴湖','第一饭堂','北门') if st.town else ('南门','东区','湖畔','学生宿舍','北门')
    if not st.town:
        stop=next(x for x in st.b.parts if x.name=='PaperBusStop')
        timetable(st,stop,1.36,.166,line,3)
        st.placed.append(box_at(-27,69.39,1.24,1.062,180))
        for i in range(3):stop.slab((-.633,.751+i*.118,.126),(2.729,.089,.071),OAK,'Book',EDGE)
        for i in range(6):stop.slab(((i-2.5)*.752,.263,.038),(.109,.482,.382),INK)
    for current,area in ([(0,['SouthPlaza','SouthGate']), (1,['Plaza','Arbor','Boxue']), (2,['Qin','Pavilion','Renhou']), (3,['Meal1','Crossing','EastOne']), (4,['NorthGate','E1'])] if st.town else
                          [(0,['SouthGate','SouthTrack']), (1,['ReadingTerrace','EastYard','F3']), (2,['Core','CoreBridge','Bank']), (4,['NorthGate','NorthYard'])]):
        for key in area:
            if shelter(st,key,line,current):break
    groups=([(1,['Music','Arbor','WestGate']), (2,['B1','B2','Plaza']), (0,['Library','SouthPlaza','Boxue']), (6,['Center','E1','NorthGate'])] if st.town else
            [(4,['Create','D5Dining','EastBridge']), (3,['B1a','C1','Chime']), (0,['Stacks','ReadingTerrace','Plaza']), (2,['D1','Core','NorthYard'])])
    for index,group in groups:
        for key in group:
            if booth(st,key,index):break
    for key in (('A1','C7','Center','B9','B5','Meal1','GradYard') if st.town else ('F3','D1','D3','Health','F5c','Core','Bus')):
        repair(st,key)
    if st.count['Fair']!=4:raise ValueError('Check fair aisles')
    covers(st)
