"""Deckled gatefold letter, visible stitches, punched tags and envelope-shaped HUD."""
from __future__ import annotations

from PIL import Image,ImageDraw
from endpaper import finish, RAND, BONE, NAVY, RED, GOLD


def title() -> None:
    size=(976,1312)
    paper=Image.new("RGBA",size)
    draw=ImageDraw.Draw(paper)
    outer=[(49,61),(692,48),(900,50),(933,1216),(898,1255),(57,1266),(33,1244)]
    for dx,dy,c in [(18,24,"#542c24a0"),(7,16,"#92512c"),(3,11,"#f6bf66"),(0,0,NAVY)]:
        draw.polygon([(x+dx,y+dy) for x,y in outer],c)
    corners=[(52,56),(635,57),(910,76),(903,1154),(887,1244),(79,1257)]
    for dx,dy,c in [(4,8,"#c4874f"),(0,5,"#f1da9f"),(-3,0,BONE)]:
        draw.polygon([(x+dx,y+dy) for x,y in corners],c)
    for x in range(99,835,52):
        for y in (96,1217):
            draw.polygon([(x,y),(x+21,y),(x+27,y-11),(x+6,y-11)],RED)
            draw.polygon([(x+26,y),(x+47,y),(x+53,y-11),(x+32,y-11)],NAVY)
    draw.polygon([(726,47),(825,45),(824,181),(777,151),(727,182)],"#b0843c")
    draw.polygon([(721,41),(821,41),(818,176),(772,143),(723,179)],RED)
    for x in (732,809):
        draw.line((x,55,x,135),"#ffac70",3)
    for y in range(255,1111,151):
        draw.ellipse((72,y-8,94,y+14),"#ae794c")
        draw.ellipse((72,y-8,91,y+11),NAVY)
        draw.line((40,y+5,82,y+6),"#80532e",11)
        draw.line((38,y,82,y+1),"#e6c188",8)
        draw.line((38,y,82,y+1),"#ffedbc",4)
    for y in range(540,1050,94):
        draw.line((140,y,850,y),"#e3ceaa",2)
    draw.polygon([(805,1250),(897,1159),(809,1160)],"#c89356")
    draw.polygon([(799,1244),(896,1154),(802,1158)],"#f5d899")
    finish(paper,"Cover",.105)


def sticker() -> None:
    label=Image.new("RGBA",(640,186))
    d=ImageDraw.Draw(label)
    top=[(x,RAND.randint(8,12)) for x in range(14,558,9)]
    end=[(559,10),(629,88),(562,171)]
    bottom=[(x,RAND.randint(168,173)) for x in range(550,9,-8)]
    for dx,dy,c in [(7,9,"#713d29ab"),(3,5,"#d7aa69"),(0,0,BONE)]:
        d.polygon([(x+dx,y+dy) for x,y in top+end+bottom],c)
    d.line((25,16,25,170),RED,12)
    d.line((38,16,38,170),"#ffe387",4)
    d.ellipse((548,73,578,103),"#d39a66")
    d.ellipse((552,77,574,99),NAVY)
    finish(label,"PlaceTag",.11)
    flap=Image.new("RGBA",(450,294))
    d=ImageDraw.Draw(flap)
    points=[(12,19),(428,9),(435,264),(20,278)]
    for dx,dy,c in [(8,10,"#6f3d2fca"),(3,5,"#d29a5a"),(0,0,BONE)]:
        d.polygon([(x+dx,y+dy) for x,y in points],c)
    d.polygon([(15,24),(220,161),(428,10),(428,65),(221,195),(15,83)],"#eed3aa")
    d.polygon([(20,34),(219,175),(426,26)],"#fbf0d4")
    d.line((18,264,162,151),"#caa573",3)
    d.line((432,257,280,148),"#caa573",3)
    finish(flap,"Pocket",.1)
    paper=Image.new("RGBA",(820,220))
    d=ImageDraw.Draw(paper)
    edges=[(x,RAND.randint(6,11)) for x in range(14,805,10)]
    edges.extend([(802,165),(655,168),(647,203),(603,165)])
    edges.extend([(x,RAND.randint(160,167)) for x in range(593,8,-9)])
    for dx,dy,c in [(7,7,"#884f38c4"),(3,3,"#ddb779"),(0,0,BONE)]:
        d.polygon([(x+dx,y+dy) for x,y in edges],c)
    finish(paper,"Bubble",.086)


def flyleaf() -> None:
    panel=Image.new("RGBA",(1136,1120))
    d=ImageDraw.Draw(panel)
    points=[(28,44),(1111,35),(1110,980),(1015,1074),(27,1081)]
    for dx,dy,c in [(12,20,"#462936cd"),(7,11,"#985335"),(4,6,"#eabe73"),(0,0,BONE)]:
        d.polygon([(x+dx,y+dy) for x,y in points],c)
    d.polygon([(1008,980),(1110,980),(1014,1074)],"#f1c980")
    for x in range(66,1064,21):
        d.line((x,196,x+12,196),"#b88052",3)
    finish(panel,"Flyleaf",.11)


if __name__=="__main__":
    title()
    sticker()
    flyleaf()
