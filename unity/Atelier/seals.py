"""Eleven cut-paper postal devices. The local face is horizontal, the top of a seal points north."""
from __future__ import annotations

from math import pi,cos,sin,tau
from craft import Part,Vector,X,Y,Z,tint,RED,NAVY,CREAM,ROSE,TEAL,GOLD,CORE,KRAFT,SHADOW,PALE,INK,LEAF,SUN

LACQUER=("ca392d","216b7b","11706d","995134","1d5464","367596","b94d24","b4362a","8f442e","24507a","344b76")
WATERMARK=("ffc097","84c6cd","74bfb9","fd9292","71b8a8","8ebce1","f7be49","e78c49","fcb843","8bc2db","96a7cc")


def seal(p: Part,i: int,back: bool=True) -> None:
    """Layer the stamp in a two unit diameter ring. Apply p.local before printing."""
    ink=LACQUER[i]
    shade=WATERMARK[i]
    if back:
        p.disc((0,.014,0),1,.04,ink,"Card",36,edge=CORE)
        p.disc((0,.027,0),.862,.016,CREAM,"Stationery",36)
        for k in range(18):
            a=tau*k/18
            p.disc((.927*cos(a),.026,.927*sin(a)),.029,.013,GOLD,"Gold",6)

    def form(shape,y,c=ink):
        p.flat(shape,.024+y,.025,c,"Origami",KRAFT)

    def line(a,b,width=.057,y=.046,c=ink):
        p.beam((a[0],y+.017,a[1]),(b[0],y+.017,b[1]),width,c,"Card",.022,Y)

    def dot(x,z,r,y=.061,c=ink):
        p.disc((x,y+.027,z),r,.028,c,"Card",16)

    def petals(n,length,width,c,phase=0):
        for j in range(n):
            a=(j+phase)*tau/n
            v=X*cos(a)+Z*sin(a)
            p.blade(Y*.085,v*length+Y*.101,(X*-sin(a)+Z*cos(a))*width,Y*.054,c,"Origami",False,tint(c,.22,SUN))

    if i==0:
        for v in (-1,1):
            form([(v*.031,.102),(v*.753,.541),(v*.751,.323),(v*.114,-.064)],.031)
            form([(v*.272,.029),(v*.658,.294),(v*.626,.092),(v*.226,-.076)],.067,shade)
            form([(v*.251,-.071),(v*.331,-.093),(v*.331,-.444),(v*.259,-.444)],.025)
        form([(-.215,-.497),(.215,-.497),(.222,.077),(-.222,.077)],.052)
        line((-.14,-.232),(.14,-.232),.067,.084,GOLD)
    elif i==1:
        form([(-.739,-.432),(.442,-.245),(.095,.692)],.036)
        form([(.442,-.245),(.095,.692),(.706,-.456)],.039,TEAL)
        form([(-.581,-.349),(.338,-.21),(.065,.483)],.061,shade)
        line((-.311,.086),(.17,.116),.049,.074,CREAM)
        line((-.151,-.277),(.08,.567),.042,.075,CREAM)
        line((-.613,-.454),(.635,-.502),.043,.075,RED)
    elif i==2:
        path=[(-.556,.271),(-.416,.547),(-.177,.491),(-.141,.278),(-.263,.154),(-.359,-.019),(-.223,-.232),(.074,-.243)]
        p.stroke([(x,.057,z) for x,z in path],.128,INK,"Card",.044,Y)
        form([(-.404,-.097),(.195,-.127),(.619,.124),(.487,-.272),(.027,-.455),(-.277,-.378)],.062,INK)
        form([(-.231,-.288),(.018,.106),(.52,.074),(.212,-.291)],.084,NAVY)
        line((-.66,.214),(-.517,.292),.113,.092,RED)
        line((-.388,-.523),(.417,-.523),.043,.057,shade)
        dot(-.392,.447,.035,.069,CREAM)
    elif i==3:
        petals(10,.741,.206,"ec786d")
        dot(0,0,.391,.121,ink)
        line((0,0),(0,.344),.07,.182,CREAM)
        line((0,0),(.216,-.126),.057,.184,GOLD)
        dot(0,0,.073,.178,GOLD)
    elif i==4 or i==10:
        for v in (-1,1):
            form([(0,-.442),(v*.673,-.281),(v*.648,.478),(0,.302)],.031)
            form([(v*.054,-.313),(v*.564,-.176),(v*.564,.379),(v*.054,.234)],.064,shade if i==4 else PALE)
            for k in range(3):
                z=.144-k*.131
                line((v*.123,z),(v*.482,z+.083),.035,.091,CREAM if i==4 else KRAFT)
        if i==4:
            form([(.117,-.107),(.216,-.081),(.234,-.573),(.117,-.496)],.104,RED)
        else:
            for j in range(3):
                v=X*cos(j*pi/3)+Z*sin(j*pi/3)
                p.beam(-v*.16+Y*.164+Z*.521,v*.16+Y*.164+Z*.521,.049,TEAL,"Card",.024,Y)
    elif i==5:
        form([(-.721,.053),(.025,.126),(.37,-.073),(.663,-.203),(.45,-.294),(.402,-.406),(-.29,-.201)],.034)
        form([(-.357,.021),(-.049,.717),(.329,.457),(.209,.037)],.061,shade)
        form([(-.226,.067),(-.061,.636),(.062,.404)],.092,CREAM)
        dot(-.486,.112,.147,.061)
        dot(-.536,.153,.032,.088,CREAM)
        form([(-.758,.078),(-.577,.011),(-.594,.134)],.091,RED)
    elif i==6:
        petals(14,.761,.156,SUN)
        petals(12,.569,.12,GOLD,.5)
        dot(0,0,.298,.132,SHADOW)
        for j in range(9):
            a=2.4*j
            r=.066*(j+.5)**.5
            dot(r*cos(a),r*sin(a),.026,.159,CORE)
    elif i==7:
        for k in range(2):
            r=.418-.144*k
            for v in (-1,1):
                p.ring((v*.29,.063,0),r,.079,.036,ink if k==0 else shade,"Card",16,-90*v,180-90*v)
                line((-.29,v*(r-.039)),(.29,v*(r-.039)),.079,.059,ink if k==0 else shade)
        line((.073,.131),(.073,-.503),.061,.078,NAVY)
    elif i==8:
        for j in range(10):
            a=.252+2.638*j/10
            b=a+.25
            form([(0,-.37),(.727*cos(a),-.221+.83*sin(a)),(.788*cos(.5*(a+b)),-.281+.981*sin(.5*(a+b))),(.727*cos(b),-.221+.83*sin(b))],.051,(SUN,"df8730",GOLD)[j%3])
        line((0,-.369),(-.127,-.681),.091,.068,KRAFT)
    elif i==9:
        form([(-.581,-.482),(-.115,-.482),(-.115,.616),(-.581,.342)],.035)
        form([(.003,-.489),(.499,-.489),(.508,.432),(-.014,.272)],.046,TEAL)
        for k in range(4):
            z=.146-k*.184
            line((-.536,z),(-.177,z),.057,.062,shade)
            u=.071+.106*k
            line((u,-.431),(u,.272),.047,.084,CREAM)

