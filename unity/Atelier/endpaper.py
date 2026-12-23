"""Unprinted case binding and shaped stationery, at two device pixels per point."""
from __future__ import annotations

from pathlib import Path
from random import Random

from PIL import Image,ImageOps,ImageDraw,ImageChops

ASSETS=Path(__file__).resolve().parents[1]/"Assets"/"Studio"
OUTPUT=ASSETS/"Resources"/"Stationery"
RAND=Random(195010)
INK="#392536"
NAVY="#173451"
BONE="#fffbed"
GOLD="#ffd246"
RED="#e53c2a"


def sheet(size: tuple[int,int], points: list[tuple[int,int]], ink: str) -> Image.Image:
    card=Image.new("RGBA",size)
    ImageDraw.Draw(card).polygon(points,fill=ink)
    return card


def finish(paper: Image.Image, name: str, contrast: float, stock: str="Book") -> None:
    tile=ImageOps.autocontrast(Image.open(ASSETS/"Grains"/f"{stock}.png").convert("L"))
    tile=tile.point(lambda v:round(128+(v-128)*contrast))
    grain=Image.new("L",paper.size)
    for x in range(0,grain.width,tile.width):
        for y in range(0,grain.height,tile.height):
            grain.paste(tile,(x,y))
    result=ImageChops.add(paper.convert("RGB"),grain.convert("RGB"),offset=-128)
    result.putalpha(paper.getchannel("A"))
    result.save(OUTPUT/f"{name}.png",compress_level=5)


def spread() -> None:
    book=Image.new("RGBA",(2560,1440))
    draw=ImageDraw.Draw(book)
    for x,y,c in [(18,22,"#4f3225cc"),(9,16,"#985532"),(3,6,"#e6a153"),(0,0,"#31505a")]:
        def point(x0: int,y0: int) -> tuple[int,int]:
            return x0+x,y0+y
        draw.polygon([point(57,72),point(1832,58),point(2500,63),point(2502,1372),
                      point(1840,1365),point(65,1372)],c)
    for margin,pad,c in [(9,28,"#a67e5b"),(4,21,"#f2d9ae"),(3,14,"#d3aa80"),(1,11,"#fae7bb"),(0,7,"#d9b885"),(0,0,BONE)]:
        draw.polygon([(76-margin,85+pad),(1355,83),(1720,84),(1827,92),
                      (1900,83),(2480+margin,84+pad),(2480+margin,1326+pad),
                      (1920,1326+pad),(1831,1342+pad),(1660,1328+pad),(81-margin,1332+pad)],c)
    for x in range(-48,49):
        depth=(1-abs(x/49))**2
        source=(255,251,237)
        hue=tuple(round(c-depth*a) for c,a in zip(source,(39,50,61)))
        draw.line((1831+x,93,1831+x,1344-abs(x)//6),hue,1)
    for y in range(131,1310,91):
        for x in (1813,1849):
            draw.ellipse((x-6,y-5,x+6,y+10),"#e9c491")
            draw.ellipse((x-5,y-5,x+5,y+6),"#845832")
        draw.line((1813,y+4,1849,y+6),"#ad733d",6)
        draw.line((1813,y,1849,y+2),"#4a6264",5)
        draw.line((1813,y-1,1849,y+1),"#9fb0a7",1)
    draw.line((1878,219,2446,219),"#debb88",2)
    draw.line((1878,225,2446,225),"#e8d3af",2)
    draw.line((2445,1275,2480,1236),"#a48152",3)
    draw.polygon([(2395,1328),(2479,1244),(2479,1326)],"#c18c57")
    draw.polygon([(2395,1328),(2479,1244),(2394,1249)],"#f3d494")
    draw.line((2394,1250,2476,1245),BONE,3)
    finish(book,"Binding",.09)


def ribbon() -> None:
    for name,width,height,cut in [("Band",568,82,18),("Stub",264,82,17),("Caption",740,118,18)]:
        points=[(0,0),(width-cut,0),(width,height//2),(width-cut,height-1),(1,height-1),(cut,height//2)]
        result=sheet((width,height),points,"#f6f6f6")
        finish(result,name,.102,"Card")
    tape=Image.new("RGBA",(310,64))
    d=ImageDraw.Draw(tape)
    points=[(RAND.randrange(0,14),y) for y in range(0,64,4)]
    points.extend([(RAND.randrange(296,310),y) for y in range(63,-1,-4)])
    d.polygon(points,"#f1c350cc")
    for x in range(21,297,18):
        d.line((x+16,3,x,58),"#ffe9a6ba",6)
    finish(tape,"TapeStrip",.138,"Washi")


def accents() -> None:
    fold=Image.new("RGBA",(128,128))
    d=ImageDraw.Draw(fold)
    d.polygon([(74,126),(9,67),(69,8),(127,67)],"#7f4939b2")
    d.polygon([(65,119),(5,59),(65,0),(125,59)],BONE)
    d.polygon([(65,111),(13,59),(65,8),(117,59)],GOLD)
    d.polygon([(65,111),(13,59),(65,59)],"#e88625")
    d.polygon([(65,8),(117,59),(65,50)],"#ffea99")
    d.line((13,59,117,59),"#ad6a25",4)
    d.ellipse((50,44,80,74),NAVY)
    finish(fold,"Goal",.09)
    compass=Image.new("RGBA",(192,192))
    d=ImageDraw.Draw(compass)
    d.ellipse((4,4,188,188),BONE,"#a5754b",5)
    d.ellipse((15,15,177,177),None,"#d4ab6e",3)
    d.polygon([(96,28),(122,96),(70,96)],RED)
    d.polygon([(96,164),(122,96),(70,96)],NAVY)
    d.polygon([(96,164),(96,96),(70,96)],"#467286")
    d.polygon([(96,28),(96,96),(70,96)],"#c73824")
    d.ellipse((86,86,106,106),GOLD,"#805838",3)
    finish(compass,"North",.09)


if __name__=="__main__":
    spread()
    ribbon()
    accents()
