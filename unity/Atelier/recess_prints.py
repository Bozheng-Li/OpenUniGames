"""Draw the original cut-paper game tables and loose pieces. Python 3 + Pillow + numpy.
Run from any directory. The file contains no photographs or external artwork.
"""
from pathlib import Path
from math import sin,cos,radians,pi
from random import Random
import numpy as np
from PIL import Image,ImageDraw,ImageFilter

DEST=Path(__file__).resolve().parent.parent/'Assets/Campuses/Resources/Recess'
DEST.mkdir(parents=True,exist_ok=True)
INK='203550'; RED='d94830'; GOLD='ffbf45'; PAPER='fff2d4'; MILK='fffbe8'; LEAF='226961'
S=3

def rgba(c):
    if isinstance(c,tuple):return c
    return tuple(bytes.fromhex(c))+( (255,) if len(c)==6 else () )

def point(x,y):return (round(x*S),round(y*S))
def flat(pts):return [point(x,y) for x,y in pts]

def canvas(w=200,h=200,c='00000000'):
    global im,d
    im=Image.new('RGBA',point(w,h),rgba(c));d=ImageDraw.Draw(im,'RGBA')
def rect(x,y,w,h,c,r=0):
    d.rounded_rectangle([point(x,y),point(x+w,y+h)],round(r*S),fill=rgba(c))
def oval(x,y,rx,ry,c):d.ellipse([point(x-rx,y-ry),point(x+rx,y+ry)],fill=rgba(c))
def disk(x,y,r,c):oval(x,y,r,r,c)
def cut(c,*pts):d.polygon(flat(pts),rgba(c))
def line(c,w,*pts):d.line(flat(pts),fill=rgba(c),width=round(w*S),joint='curve')
def arc(x,y,w,h,a,b,c,t):d.arc([point(x-w,y-h),point(x+w,y+h)],a,b,fill=rgba(c),width=round(t*S))
def curve(x,y,rx,ry,start,end):
    return [(x+rx*cos(radians(a)),y+ry*sin(radians(a))) for a in np.linspace(start,end,30)]
def fold(x,y,w,h,a,c1,c2):
    f=lambda u,v:(x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v)
    cut(c1,f(0,0),f(w*.35,-h*.8),f(w*.74,-h*.6),f(w,0))
    cut(c2,f(0,0),f(w*.36,h*.51),f(w*.63,h*.6),f(w,0))
def star(x,y,r,c=MILK):
    cut(c,*[(x+r*(1 if j%2==0 else .29)*cos(j*pi/4),y+r*(1 if j%2==0 else .29)*sin(j*pi/4)) for j in range(8)])
def bloom(x,y,r,c1=RED,c2='fc7650'):
    for n in range(5):
        a=(n+.05)*2*pi/5
        fold(x,y,.94*r,.41*r,a,c1,c2)
    disk(x,y,r*.24,GOLD); disk(x,y,r*.13,'ffecab')
def branch(x,y,dx,dy,c1,c2):
    line(c1,3,(x,y),(x+dx,y+dy))
    a=np.arctan2(dy,dx)
    for k in range(7):
        t=.08+.13*k
        fold(x+dx*t,y+dy*t,44-3*k,11-k*.5,a+(-1)**k*.92,c1,c2)
    fold(x+dx,y+dy,24,7,a,c1,c2)

def shade(piece,dy=6,blur=4,alpha=105):
    out=Image.new('RGBA',piece.size,(48,31,45,0))
    out.putalpha(piece.getchannel('A').filter(ImageFilter.GaussianBlur(blur*S)).point(lambda x:x*alpha/255))
    res=Image.new('RGBA',piece.size)
    res.alpha_composite(out,point(1,dy));res.alpha_composite(piece)
    return res

def place(src,x,y,w,angle=0,shadow=0):
    p=src.resize(point(w,w*src.height/src.width),Image.Resampling.LANCZOS)
    if angle:p=p.rotate(angle,Image.Resampling.BICUBIC,expand=True)
    if shadow:p=shade(p,shadow,2)
    im.alpha_composite(p,(round(x*S-p.width/2),round(y*S-p.height/2)))

def save(img,name,w):
    # Gentle fibres on the cut paper, deterministic even when rerendering one sheet.
    size=(w,round(img.height*w/img.width));img=img.resize(size,Image.Resampling.LANCZOS)
    a=np.array(img,dtype=np.float32);rng=np.random.default_rng(4412)
    paper=rng.normal(0,2.9,(size[1],size[0],1))
    paper+=np.roll(paper,1,axis=1)*.38
    a[:,:,:3]+=paper
    a=np.clip(a,0,255).astype('uint8');a[a[:,:,3]==0]=0
    Image.fromarray(a).save(DEST/(name+'.png'),compress_level=8)

# A bamboo steamer and four dim sum, plus a porcelain cup.
def basket():
    oval(100,127,86,53,'843e28');rect(14,85,172,38,'a9592e')
    for i in range(18):
        a=i*pi/18;b=(i+1)*pi/18
        cut(['d2803d','d98d47','c87839'][i%3],(100+86*cos(a),90+52*sin(a)),(100+86*cos(b),90+52*sin(b)),
            (100+86*cos(b),121+52*sin(b)),(100+86*cos(a),121+52*sin(a)))
    for y in (100,117):line('f8b864',3,*curve(100,y,85,52,0,180))
    oval(100,90,86,55,'a3552b');oval(100,86,86,55,'ffc76b');oval(100,86,77,48,'98502c');oval(100,90,72,41,'ce813e')
    cut('efbf72',*[(100+69*cos(i*pi/5),90+38*sin(i*pi/5)) for i in range(10)])
    for n in range(-2,3):line('ffda94',2,(100+n*22,61+abs(n)*5),(100+n*22,121-abs(n)*5))
    arc(100,85,83,53,185,346,'ffdfa1',3)

def dumpling(x,y,s):
    def pts(*xy):return [(x+u*s,y+v*s) for u,v in xy]
    cut('9b552d',*pts((-43,4),(-19,17),(24,19),(48,8),(34,-17),(-4,-22)))
    cut('f3be87',*pts((-43,1),(-31,-19),(-4,-34),(28,-25),(42,-11),(46,4),(21,13),(-15,14)))
    cut('ff8d52',*pts((-38,-2),(-20,-21),(9,-27),(28,-19),(34,-9),(24,4),(-17,8)))
    for i in range(6):
        u=-42+i*12;v=-6-23*sin((i+.5)*pi/6)
        cut(['fff7dc','ffedd1','fffdf2'][i%3],*pts((u,-2),(u+3,v),(u+12,v-5),(u+22,0),(u+9,7)))
        cut('f7d7b0',*pts((u+12,v-4),(u+14,1),(u+17,7),(u+21,1)))
    line(MILK,3*s,*pts((-39,-3),(-18,6),(10,8),(36,4)))

def snack(i):
    canvas();basket()
    if i==0:
        dumpling(76,72,.92);dumpling(124,84,.93);dumpling(84,113,.96)
    if i==1:
        for x,y in [(71,77),(127,79),(97,112)]:
            oval(x,y-1,30,14,'8e4927');cut('f98729',(x-29,y-36),(x-21,y),(x+2,y+6),(x+21,y+1),(x+29,y-36))
            for j in range(7):
                p=x-29+j*8
                cut(['ffa722','ffdd61','ffbd35'][j%3],(p,y-40),(p+13,y-34),(x+(p-x)*.74+6,y+2),(x+(p-x)*.74,y+3))
            oval(x,y-34,29,16,'ffe379');oval(x,y-34,22,11,'d1663e')
            for u,v in [(-9,-5),(-2,4),(8,-1)]:
                disk(x+u,y-35+v,6,'ff7225');disk(x+u-1,y-36+v,3,'ffbf36')
            fold(x+10,y-38,17,7,-.6,LEAF,'83a943')
    if i==2:
        for x,y,s in [(74,70,.92),(125,83,.83),(92,111,.93)]:
            oval(x+2,y,36*s,14*s,'9e4a2c');oval(x,y-13,34*s,23*s,'dcac70');oval(x,y-19,35*s,25*s,'ffedc2');oval(x-2,y-23,32*s,22*s,'fffae5')
            for a in [-1.12,-.2,.6,1.45,2.3,3.65]:fold(x-2,y-39,17*s,4,a,'f3d6aa','fff4cc')
            disk(x-2,y-39,3.5,'ee7b61')
    if i==3:
        for x,y in [(73,72),(126,90),(82,110)]:
            oval(x,y,36,17,'a14527');oval(x,y-9,37,21,'d65e23');oval(x,y-15,38,22,'ffd880')
            for j in range(14):
                a=j*pi/7
                oval(x+33*cos(a),y-15+18*sin(a),6,5,'ffb53f')
            oval(x,y-15,29,16,'e1791e');oval(x,y-17,26,14,'ffde53');arc(x,y-16,22,11,200,277,'ffffa5',4)
    if i==4:
        canvas();oval(100,148,86,32,'92522c');oval(100,142,86,32,'ffedbe');oval(100,143,74,25,'47918a');oval(100,139,67,21,'d3dbc3');
        oval(100,138,36,14,'256560');rect(66,120,68,15,'427978');oval(100,129,34,12,'ffffff')
        cut('97ced0',(34,65),(46,110),(68,129),(102,135),(129,130),(153,112),(166,65));cut('f9f6de',(34,65),(46,110),(68,129),(110,135),(129,130),(139,78))
        oval(100,67,67,34,LEAF);oval(100,64,67,32,MILK);oval(100,66,58,25,'995532');oval(100,69,55,21,'df8126')
        arc(100,68,48,17,182,255,'ffcc62',4);fold(93,74,29,8,-.6,'489253',LEAF);fold(96,69,23,7,3.41,LEAF,'89aa50')
        bloom(95,115,14);line('31837b',4,*curve(100,77,60,28,18,162))
    return shade(im,6,3,95)

snacks=[snack(i) for i in range(5)]

# Folded boat seen from above, floating lights, and a low bank of stone.
canvas()
cut('914c36',(100,11),(153,101),(100,183),(47,101));cut('ffb444',(100,8),(150,101),(100,174),(50,101))
cut('ffedb0',(100,8),(100,174),(50,101));cut(RED,(100,26),(139,99),(100,159),(61,99))
cut('fe7651',(100,26),(100,159),(61,99));cut('fff5db',(100,26),(99,166),(71,93));cut('efc094',(100,26),(99,166),(129,93));cut('ffc033',(98,20),(98,170),(88,108))
bloom(100,105,18); boat=shade(im,4,4,90)
canvas()
for j in range(9):fold(100,117,94,(27 if j%2==0 else 20),j*pi*2/9,LEAF,'489984')
for j in range(9):fold(100,113,82,30,(j+.3)*pi*2/9,'fb7959','ffb682')
for j in range(7):fold(100,110,65,33,(j+.6)*pi*2/7,'ffcf5b','ffef98')
disk(100,104,34,'ffab33');disk(100,104,28,'fff0b0')
cut('ff9f20',(76,90),(81,63),(99,22),(121,67),(123,90),(105,104),(93,104));cut('ffffd3',(87,87),(100,47),(114,89),(100,103));star(52,48,15);star(141,39,9)
light=shade(im,5,3,80)
canvas();oval(103,134,91,33,'295268');oval(102,122,85,25,'8ad3c7')
for x,y,r in [(64,109,52),(121,113,69),(89,143,34)]:
    cut('263853',(x-r,y-3),(x-r*.5,y-.98*r),(x+r*.21,y-r),(x+r*.76,y-.56*r),(x+r,y+.11*r),(x+r*.35,y+.27*r),(x-r*.62,y+.29*r))
    cut('527185',(x-r,y-3),(x-r*.5,y-.98*r),(x+r*.21,y-r),(x+.05*r,y-.21*r),(x-r*.62,y+.29*r))
    cut('95a9ab',(x-r*.5,y-.98*r),(x+r*.21,y-r),(x+r*.76,y-.56*r),(x-.12*r,y-.47*r))
    cut('6b8693',(x-r,y-3),(x-r*.5,y-.98*r),(x-.12*r,y-.47*r))
line('fff2d4',5,(45,153),(96,158),(130,152)); rock=shade(im,4,2,60)

def cat():
    canvas()
    cut('b74123',(24,96),(22,18),(78,43),(107,32),(129,39),(177,16),(176,112),(154,142),(104,160),(50,141))
    cut('ffac37',(24,94),(21,14),(70,41),(101,30),(131,38),(177,14),(176,110),(154,135),(101,152),(49,136))
    cut('ff8052',(27,25),(53,44),(29,64));cut('ff8052',(169,25),(146,44),(169,64))
    cut('ffe296',(26,79),(70,41),(101,30),(90,87),(32,109));cut('f88723',(101,30),(131,38),(169,73),(142,92))
    cut('f49032',(26,79),(74,43),(56,76));cut('ffe599',(84,36),(96,61),(100,30));cut('d26220',(117,34),(132,39),(114,63))
    cut('fff1cb',(100,68),(120,94),(155,91),(176,105),(153,136),(100,152),(47,136),(26,100),(51,91),(80,96))
    cut('fff9e8',(100,68),(100,152),(47,135),(26,101),(53,91),(80,96))
    for x in (64,136):
        oval(x,81,7,10,INK);disk(x-2,77,2.7,MILK);oval(x-1,102,12,6,'ff9b75')
    cut('773724',(92,94),(108,94),(100,102));arc(91,101,10,10,0,159,INK,2.5);arc(109,101,10,10,21,180,INK,2.5)
    for s in (-1,1):
        for dy in (1,12):line('b7643b',2.8,(100+s*53,99+dy),(100+s*91,96+1.62*dy))
    cut('b03823',(45,129),(101,144),(153,130),(141,158),(104,178),(60,157));cut(RED,(45,129),(105,142),(104,178),(57,152))
    disk(100,157,13,'bf651d');disk(100,153,13,GOLD);star(100,152,10)
    return shade(im,4,3)
kitty=cat()
canvas()
for j in range(2):
    r=85-j*15; c=['ffc753','ef7032'][j]
    cut(c,*[(100+cos(a*pi/5-pi*.5)*(r if a%2==0 else r*.55),95+sin(a*pi/5-pi*.5)*(r if a%2==0 else r*.55)) for a in range(10)])
for j in range(5):
    a=2*pi*j/5-pi/2
    cut('ffdb6b',(100,95),(100+80*cos(a),95+80*sin(a)),(100+43*cos(a-.628),95+43*sin(a-.628)))
    cut('ff9c26',(100,95),(100+80*cos(a),95+80*sin(a)),(100+43*cos(a+.628),95+43*sin(a+.628)))
star(100,95,24,MILK);medal=shade(im,6,3)

def bell(i):
    canvas();dark=['91342a','9f5c1f','125059','383464'][i];base=['ea573b','faa328','31ab9b','7878ca'][i];hi=['ff996c','ffd570','79dbc5','b4acfb'][i]
    line(GOLD,6,(100,15),(100,62));oval(100,25,32,10,dark);rect(68,26,64,20,dark);oval(100,41,32,10,base)
    cut(dark,(65,37),(136,37),(165,68),(165,122),(126,153),(70,153),(36,120),(36,68))
    cut(base,(65,37),(136,37),(156,67),(151,119),(122,146),(76,146),(36,119),(36,68))
    cut(hi,(65,37),(97,37),(82,71),(82,118),(99,146),(76,146),(53,119),(53,68))
    cut(hi,(97,37),(116,37),(124,66),(121,115),(103,146),(98,146))
    line('fff2ad',4,(38,66),(71,72),(117,72),(160,66));line(GOLD,4,(38,120),(76,115),(125,115),(157,120))
    rect(74,145,52,13,dark);rect(80,143,41,5,GOLD);line(GOLD,6,(100,154),(100,184));disk(100,166,8,base)
    disk(100,93,30,MILK);disk(100,93,26,dark)
    if i==0: disk(100,93,13,GOLD)
    if i==1: cut(MILK,(100,75),(117,105),(83,105))
    if i==2: rect(87,80,26,26,GOLD,2)
    if i==3: star(100,93,20,MILK)
    return shade(im,5,2,80)
shades=[bell(i) for i in range(4)]
canvas();bloom(100,97,86,'e44931','fa7552');kapok=shade(im,5,2)
canvas();disk(100,95,76,'234f62');disk(100,95,69,'f7dda0');disk(100,95,57,'347580');disk(100,95,49,'14384a');star(100,95,37,GOLD);star(100,95,19,MILK);lamp=shade(im,6,4)
loose=snacks+[boat,light,rock,kitty,medal]+shades+[kapok,lamp]
canvas(800,800)
for i,p in enumerate(loose):im.alpha_composite(p,point(i%4*200,i//4*200))
save(im,'Pieces',1024)

# The covers are built from paper layers in the order in which they overlap.
def sky(w,h,a,b):
    canvas(w,h)
    for y in range(h):
        t=y/h
        rect(0,y,w,1,tuple(round(p+(q-p)*t) for p,q in zip(rgba(a),rgba(b))))

def cloud(x,y,s,c):
    for u,v,r in [(-46,0,15),(-25,-4,23),(0,-12,32),(25,-4,22),(47,0,13)]:
        disk(x+u*s,y+v*s,r*s,c)
    rect(x-73*s,y-4*s,146*s,18*s,c,9*s)
    rect(x-45*s,y+23*s,66*s,4*s,c,2*s)

def hill(y,c1,c2):
    for i in range(4):
        x=153*i
        cut(c1,(x-158,305),(x-120,y+63),(x,y+15-9*(i%2)),(x+100,y+22),(x+169,305))
        cut(c2,(x,305),(x+100,y+22),(x+169,305))

def lake(w,y,h,blue,teal,s):
    rng=Random(342)
    for row in range(h):
        t=row/h
        rect(0,y+row,w,1,tuple(round(p+(q-p)*t) for p,q in zip(rgba(blue),rgba(teal))))
    for n in range(22):
        u=rng.random()*w; v=y+rng.random()*h
        cut(rng.choice(s),(u-26,v),(u+30,v-2),(u+98,v+12),(u+34,v+9))
    for n in range(90):
        v=y+rng.random()*h
        rect(rng.random()*w,v,7+rng.random()*39,1+rng.random()*2,rng.choice(s),1.5)

def hide(x,y,r,col):
    oval(x,y,r,r*.43,col);cut('236861',(x,y),(x+r,y-10),(x+r*1.2,y+6))

def sparkle(rng,w,h,n):
    for _ in range(n):
        x,y=rng.uniform(0,w),rng.uniform(0,h)
        if rng.random()<.72:disk(x,y,rng.uniform(.5,1.6),'ffeda0')
        else:star(x,y,rng.uniform(2,7),'ffde80')

def bunting(y):
    for i in range(12):
        x=i*42
        rect(x,y,42,41,RED if i%2==0 else 'ffe1a0');oval(x+21,y+40,21,17,'a03926' if i%2==0 else 'eba956')
        rect(x,y+27,42,14,'ca3529' if i%2==0 else 'f5c27b');oval(x+21,y+40,21,12,'ca3529' if i%2==0 else 'f5c27b')
    rect(0,y,504,5,'f59b3f')

sky(500,500,'ffb05d','ffeab0')
disk(276,160,129,'ffe29a');disk(276,160,109,'fff0bd');cloud(66,103,.51,'fff7d4');cloud(442,171,.61,'fff7d4')
for x in [-10,419]:
    rect(x,129,92,155,'d86032');rect(x-9,118,110,13,'ab482c');rect(x-15,112,120,8,'f78235')
    for i in range(3):
        for j in range(4):
            rect(x+8+28*i,141+j*36,18,24,'792f2b');rect(x+12+28*i,145+j*36,10,20,'ef9d47')
for x in [115,386]:
    line('75412b',10,(x,249),(x-4,165),(x+24,104));line('75412b',5,(x,180),(x-36,116))
    for a,b,c in [(0,35,'559359'),(-35,17,LEAF),(27,16,'96b456'),(31,-11,'bad35b'),(-12,0,'98b947')]:disk(x+a,119+b,30,c)
    for a,b in [(-27,9),(19,19),(31,-10)]:bloom(x+a,118+b,16)
place(kitty,246,193,220,-6)
rect(0,250,500,250,'b44828');rect(0,248,500,9,'ffe591');rect(0,264,500,236,'c6532d')
for x in range(-70,610,67):
    cut('bb4c2a',(x,265),(x+36,265),(x*1.44-77,500),(x*1.44-128,500))
for y in range(289,501,49):line('d86531',2,(0,y),(500,y))
for x in [198,312]:
    oval(x+1,255,31,21,'982c1c');oval(x,248,29,17,'ffb84e');oval(x,244,24,15,'ffe2a6')
    for x2 in [x-9,x+7]:line('ee9a46',2,(x2,242),(x2,256))
place(snacks[4],82,258,134,9,6);place(snacks[3],409,289,165,-10,4)
place(snacks[1],351,404,206,-9,6);place(snacks[0],158,377,246,9,8)
for x,y in [(136,219),(161,195),(327,237)]:
    line(MILK,5,(x,y),(x+9,y-13),(x+2,y-28),(x+8,y-40));star(x+16,y-22,4)
bunting(-1);branch(-5,176,49,-103,LEAF,'62944f');branch(491,139,-44,-66,LEAF,'62944f')
for x,y,r in [(4,76,50),(52,86,25),(475,81,33),(473,425,30),(302,293,16),(24,454,35)]:bloom(x,y,r,'da3526','ff7852')
for p in [(145,102,10),(366,73,9),(427,202,10),(321,165,5),(440,375,9)]:star(*p)
save(im,'Tea',800)

sky(500,500,'64bfc1','fff1ba');disk(365,133,79,'ffe391');disk(365,133,69,'fff3bf')
cloud(264,86,.57,'fff3cf');cloud(93,101,.8,'fff4cf');cloud(441,142,.65,'fff4cf')
hill(122,'7ab6a3','559b90');hill(163,'498b7a','3d847e')
for x,y,w,h in [(116,144,87,85),(207,107,65,128),(276,144,108,86)]:
    rect(x,y,w,h,'f9dc9b');rect(x-6,y-4,w+12,10,'d46e48');rect(x,y+9,10,h-9,'d58a63')
    for n in range(int(w/15)-1):
        for j in range(int(h/26)):
            rect(x+n*15+11,y+15+j*24,10,18,'28637a');rect(x+n*15+11,y+22+j*24,10,11,'478290')
    for j in range(int(h/26)):rect(x-3,y+31+j*24,w+7,4,'ffe9ae')
for x in range(0,500,26):
    y=abs(x-240)*-.09+222
    disk(x,y,24,'438d67');disk(x+6,y-6,19,'86b858')
lake(500,223,277,'4ba9a7','13586a',['57b6ae','449898','83ccc3','398e91'])
for x in [0,164,328]:
    arc(x+82,237,90,61,180,360,'337d77',20);arc(x+82,232,91,57,180,360,'ed9e75',17);arc(x+82,227,91,57,180,360,'fff1be',12)
rect(0,165,500,10,PAPER);rect(0,172,500,4,'b8653b');rect(0,153,500,4,'f7f5cc')
for x in range(0,500,17):rect(x,152,4,17,'fff8d8')
for x,y,r in [(45,464,78),(448,482,115),(520,346,75),(444,384,45),(-16,313,87),(44,326,26)]:
    hide(x,y,r,'1d6059');oval(x,y-6,r,r*.4,'72ad5a');cut('438e5a',(x,y-6),*curve(x,y-6,r,r*.4,22,178))
place(light,393,410,113,-8);place(light,112,305,72,9);place(light,428,262,48)
for n in range(4):line('8bcfc5',3,(156-12*n,408+15*n),(298-7*n,441+15*n))
place(kitty,236,276,141,9,3)
cut('bc3f29',(86,304),(213,367),(398,303),(296,400),(172,396));cut('f97b3e',(86,304),(214,366),(173,396));cut('ffcc51',(213,367),(398,303),(296,400));cut('fff4b9',(86,304),(221,334),(398,303),(206,368));cut('fff8df',(207,368),(278,286),(302,345));cut('f49d36',(207,368),(278,286),(250,345));bloom(296,367,18)
for p in [(361,309,9),(64,255,8),(156,405,8),(257,443,9),(433,310,9),(209,253,5),(115,215,7)]:star(*p)
for x in [0,500]:
    for i in range(3):branch(x,-14,(-1 if x else 1)*(100-i*29),77+i*24,'185e56','389262')
save(im,'Boat',800)

def curtain(x,y,w,h):
    for i,col in enumerate(['4e294e','8f3454','b74757','c4585a','6d274b','95375d','5f234b']):
        cut(col,(x+w*i/7,y),(x+w*(i+1)/7,y),(x+w*(i+1)/9,y+h),(x+w*i/9,y+h))
    line('ffbd59',7,(x,y+h*.61),(x+w*.87,y+h*.62))
def keybed(x,y,count,w,h):
    rect(x-3,y-6,count*w+5,h+8,'291d42')
    for i in range(count):
        rect(x+i*w,y,w-3,h,'cc8864',3);rect(x+i*w,y,w-3,h-9,'ffedc5',3);rect(x+i*w,y,w-3,h-15,'fff7db',3)
    for i in range(count-1):
        if i%7 not in (2,6):
            rect(x+(i+.68)*w,y-5,.58*w,h*.64,'192343',2);rect(x+(i+.73)*w,y-5,.43*w,h*.51,'404566',2)

sky(500,500,'30234f','ad4763');disk(256,237,161,'9c456a');disk(256,237,146,'c25b67');disk(256,237,131,'f49a62');disk(256,237,125,'ffcf73')
cut('ffdf98',(196,0),(311,0),(391,354),(117,354));line('ffbb6a',3,*curve(251,-487,497,622,58,122))
sparkle(Random(803),500,324,73)
for x in [105,404,192,319]:
    y=202 if x in [105,404] else 125
    line('ffbe72',2,(x,0),(x,y-28));place(shades[[105,404,192,319].index(x)],x,y-38,96)
curtain(0,0,90,385);curtain(500,0,-90,385)
for x in [5,159,335,506]:
    oval(x,0,101,53,'f1a051');oval(x,-9,103,55,'ae3d53');oval(x,-22,105,50,'d35559')
place(kitty,246,247,178,-9)
for x,y,r in [(142,229,9),(159,184,6),(357,199,9),(375,272,7),(106,102,6),(309,89,7)]:star(x,y,r)
rect(0,301,500,204,'432647');rect(0,299,500,6,GOLD);rect(0,308,500,7,'b35443')
keybed(-9,353,13,40,117)
for i in range(4):
    x=98+101*i
    cut('461f3e',(x-25,318),(x+25,318),(x+19,348),(x-19,348));rect(x-25,315,50,28,['e95b43','ffb32c','4ba79e','9699d9'][i],6);star(x,329,10)
for x in [183,305]:
    oval(x+4,309,32,18,'673146');oval(x,300,31,20,'fb9d43');oval(x,295,24,16,'ffe1a0')
    for k in [-10,5]:line('ed9b48',2,(x+k,292),(x+k,309))
rect(0,483,500,3,GOLD);save(im,'Echo',800)

def bridge(x,y,w,scale):
    for i in range(6):
        px=x+i*w/5
        rect(px-6*scale,y-68*scale,12*scale,117*scale,'343954');rect(px-6*scale,y-68*scale,4*scale,87*scale,'f0904c');rect(px-9*scale,y+15*scale,18*scale,29*scale,'243556')
        if i<5:
            lx=px+w/10
            line('ffb554',2,(lx,y-61*scale),(lx,y-36*scale));place(shades[1],lx,y-33*scale,41*scale)
    rect(x-12*scale,y-17*scale,w+25*scale,3*scale,'ffc969');rect(x-12*scale,y,w+25*scale,14*scale,'a34939');rect(x-17*scale,y+1*scale,w+34*scale,4*scale,'ffbd68')
    for i in range(40):rect(x+w*i/39,y-16*scale,3*scale,17*scale,'c2603b')
    rect(x-22*scale,y-69*scale,w+44*scale,9*scale,'ef7f3e');rect(x-12*scale,y-76*scale,w+24*scale,8*scale,'345674');rect(x-27*scale,y-65*scale,w+53*scale,4*scale,'ffda78')

sky(500,500,'112849','565e9a');disk(314,114,77,'50598b');disk(314,114,64,'78729b');disk(314,114,51,'fff1a7');disk(331,99,41,'50598b')
sparkle(Random(123),500,195,95)
for x,y in [(50,178),(180,154),(371,183),(441,160)]:
    rect(x,y,64,96,'283654');rect(x,y,5,96,'d57e4b');rect(x-5,y-3,74,5,'c46248')
    for k in range(4):
        for i in range(3):rect(x+9+i*18,y+9+16*k,11,7,('fdb761' if (k*3+i)%4==0 else '536a8c'))
rect(116,95,39,162,'823f40');rect(115,95,9,162,'b95241');rect(107,91,54,8,'ec8441');rect(110,85,49,9,'192d49');rect(120,79,29,8,'ec8441')
disk(135,119,14,'432f43');disk(135,119,11,'ffe39c');line(INK,2,(135,112),(135,119),(142,121))
for i in range(3):rect(122+10*i,145,5,52,'e78649')
for x in range(0,500,19):disk(x,224,20+(x*5)%17,'175065')
lake(500,239,261,'174564','092540',['265773','1a3b60','36607f','396785']);bridge(27,250,446,1.04)
for x in [71,161,250,339,428]:
    for j in range(6):
        w=41-j*6
        rect(x-w*.5+sin(j*2)*6,282+j*9,w,5,'ffac50' if j<2 else 'b3744e',2)
place(kitty,91,407,132,8,3)
for x,y,r in [(40,450,16),(185,412,16),(185,363,15),(290,363,16),(290,433,17),(435,433,26)]:
    if x!=40:line('d98438',14,last,(x,y));line('ffe58a',6,last,(x,y))
    last=(x,y)
for x,y in [(185,412),(185,363),(290,363),(290,433),(431,433)]:disk(x,y,12,'b36340');disk(x,y,9,'ffdb66');star(x,y,9)
line('f19437',4,(432,428),(432,409));place(shades[0],429,372,111)
for x in [0,500]:
    for k in range(3):branch(x,8,(-1 if x else 1)*(85-k*38),35+k*24,'143451','225469')
for x,y,r in [(113,334,6),(320,345,9),(152,445,11),(385,392,5),(469,307,7),(79,120,9),(222,104,7),(240,473,8)]:star(x,y,r)
save(im,'Bridge',800)

# Wide stage backdrops leave room for the live cut-outs. The central 664
# units of the lake are the playable channel, not part of the shore.
W,H=1036,400
sky(W,H,'ffcd87','ffefbe')
for x in range(0,W,58):rect(x,0,2,130,'f9bf72')
for x in [-25,W-74]:
    rect(x,20,100,155,'b96535');rect(x+10,27,80,149,'ffaa51')
    for i in range(5):rect(x+i*20,26,5,155,'a44e2e')
    for y in (30,79):rect(x,y,96,5,'a44e2e')
for x in range(0,1050,49):
    c='d74728' if x//49%2==0 else 'ffedb2';rect(x,0,49,11,c);oval(x+24,10,24,15,c)
rect(0,103,W,297,'b74c2e');rect(0,100,W,8,'853c2b');rect(0,97,W,5,'ed8b43')
for i in range(-4,17):
    x=i*87
    cut('c55730',(x,108),(x+34,108),(x*1.25-93,400),(x*1.25-130,400))
for y in [133,192,262,337]:line('a74628',3,(0,y),(W,y))
for x in (0,W):
    sign=1 if not x else -1
    branch(x,357,sign*42,60,LEAF,'60944c');branch(x,335,sign*88,43,LEAF,'7b9c46');bloom(x+sign*51,370,29)
    bloom(x+sign*126,361,14);bloom(x+sign*103,379,10)
for x in [22,1012]:bloom(x,66,31,'c83624','ff8646')
save(im,'TeaTable',1554)

canvas(W,H,'479b95');lake(W,0,H,'379591','1b6d7b',['489f9d','61b3a9','388c92','2e8989','5aafa5'])
rng=Random(362)
for x in [0,W]:
    s=1 if not x else -1
    for j in range(2):
        yy=[(x+s*rng.randint(72-j*34,147-j*27),k*35) for k in range(14)]
        cut(['d6b06d','77a45f'][j],(x,-1),*yy,(x,410))
    for j in range(20):
        y=25*j; q=x+s*rng.randrange(60);r=rng.randrange(20,60)
        disk(q,y,r,'165655');disk(q+5*s,y-6,r-5,'24725b');fold(q,y,41,12,rng.random()*pi*2,'468859','6fa258')
    for j in range(9):
        q=x+s*rng.randint(100,159);y=10+j*53; r=rng.randint(11,26)
        oval(q,y,r,r*.67,'276d65');oval(q,y-3,r,r*.63,'86b75a');cut('66a553',(q,y-4),*curve(q,y-3,r,r*.63,20,155))
        if j%4==3:bloom(q,y-4,r*.86,'ec8aa0','ffe2be')
    for j in range(3):branch(x,114+j*163,s*82,-64,'174d45','429564')
    for j in range(4):bloom(x+s*rng.randint(22,61),j*110+17,15,'e3ba5d','ffdb80')
for x in range(186,851,166):
    for y in range(2,H,26):rect(x-1,y,2,12,'74c2b6')
save(im,'BoatTable',1554)

sky(W,H,'302448','82516f');sparkle(Random(17),W,325,159)
for x in (0,W):
    s=1 if not x else -1
    curtain(x,0,s*170,340)
    for i in range(5):
        oval(x+s*(72+i*112),-6,119,43,'f29445');oval(x+s*(72+i*112),-9,119,40,'bf5059');oval(x+s*(72+i*112),-15,117,35,'983c58')
rect(0,322,W,100,'412442');rect(0,319,W,5,'fa9d55');keybed(-5,345,42,25,61)
for x in (55,984):star(x,118,12);star(x-10,93,6)
save(im,'EchoTable',1554)

sky(W,H,'132548','354b78');sparkle(Random(7513),W,300,240)
for x in range(0,1060,18):disk(x,289,29+int(14*sin(x)),'183f59')
disk(95,81,55,'354a72');disk(95,81,41,'ffedaa');disk(109,72,33,'354a72')
for x in [33,137,799,989]:
    rect(x,218,45,90,'122a4b');rect(x,217,5,87,'c45a39')
    for i in range(3):
        for j in range(4):rect(x+10+i*11,228+j*16,5,9,'db8b50' if (i+j)%3==0 else '38607d')
lake(W,293,107,'153659','0a2444',['2a486d','205175','335575','1a4762']);bridge(-6,304,244,.8);bridge(794,304,244,.8)
for x in range(17,1036,49):
    if 248<x<787: continue
    for i in range(5):rect(x-10+i*2,334+i*8,22-i*4,3,'eb9551' if i<2 else 'af6b49')
for x in [0,W]:
    s=1 if not x else -1
    for i in range(3):branch(x,12,s*(103-i*37),42+i*29,'122a44','20546a')
    for i in range(3):branch(x,408,s*(94-i*36),-19-i*28,'142744','235471')
save(im,'BridgeTable',1554)
