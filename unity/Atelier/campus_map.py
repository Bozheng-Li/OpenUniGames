"""Print the original cut plans for the pocket atlas. Requires only Pillow."""
from __future__ import annotations

import json
from math import cos, radians, sin
from pathlib import Path

from PIL import Image, ImageDraw

from campus_ink import crowns, sport
from campus_seals import print_seals

PAPER = Path(__file__).resolve().parents[1] / "Assets" / "Campuses" / "Resources"
CREAM = "#fffbed"
NAVY = "#173451"
SKIP = {"green", "park", "road", "yard", "dock", "pool", "trail", "circle"}


def atlas(name: str) -> None:
    data = json.loads((PAPER / f"{name}Plan.json").read_text(encoding="utf-8"))
    edge = data["edge"]
    x0, x1 = min(edge[::2]), max(edge[::2])
    z0, z1 = min(edge[1::2]), max(edge[1::2])
    density = 4096 / (x1 - x0)
    size = (4096, round((z1 - z0) * density))
    page = Image.new("RGBA", size, "#d8e2bd")
    draw = ImageDraw.Draw(page)

    def pixel(x: float, z: float) -> tuple[int, int]:
        return round((x-x0)*density), round((z1-z)*density)

    def rim(points: list[float]) -> list[tuple[int, int]]:
        return [pixel(x,z) for x,z in zip(points[::2],points[1::2],strict=True)]

    def disk(p: tuple[int,int], r: float, fill: str) -> None:
        x,y=p
        draw.ellipse((x-r,y-r,x+r,y+r),fill)

    def line(points: list[tuple[int,int]], width: float, fill: str) -> None:
        pen=max(1,round(width*density))
        draw.line(points,fill,pen,joint="curve")
        for p in points:
            disk(p,pen*.5,fill)

    def floor(s: dict, ink: str | None, shift: tuple[float,float]=(0,0), inset: float=0,
              outline: str | None=None) -> None:
        w=s.get("w",s.get("width"))*.5-inset
        d=s.get("d",s.get("depth"))*.5-inset
        a=radians(s["angle"])
        pts=[pixel(s["x"]+shift[0]+x*cos(a)+z*sin(a),s["z"]+shift[1]+z*cos(a)-x*sin(a))
             for x,z in ((-w,-d),(-w,d),(w,d),(w,-d))]
        draw.polygon(pts,ink,outline,width=3)

    if data.get("relief"):
        for i in range(13):
            x=-22-i*2.65
            z=-56-i*2.65
            draw.polygon([pixel(x0,z0),pixel(x,z0),pixel(x,z-11),
                          pixel(x-3,z-2),pixel(x-8,z),pixel(x0,z)],("#a0c499","#b6cfa0")[i%2])
    # Read the actual planted avenues from the latest outdoor model.
    trees=Path(__file__).resolve().parent/"Exports"/f"{name}Gardens.folio"
    for j,(x,z,scale) in enumerate(crowns(trees)):
        radius=density*scale
        disk(pixel(x+.33,z-.28),radius*1.21,"#a2ba8b")
        disk(pixel(x,z),radius*1.24,"#699575")
        disk(pixel(x-.21,z+.17),radius*1.02,("#92b574","#9fb876","#7bad8b","#bcca8c")[j%4])
    for s in data["sites"]:
        if s["form"] in {"green", "park", "yard", "circle"}:
            if s["form"]=="park":
                x,z=s["front"]
                disk(pixel(x,z),density*4.7,"#618970")
                disk(pixel(x,z),density*3,"#b1cc89")
            else:
                floor(s,"#eeb482" if s["id"] in ("Plaza","Youth") else "#f7eacc")
    for add, ink in ((.55,"#c2b595"),(0,CREAM)):
        for road in data["roads"]:
            tone=ink
            if add==0 and road["kind"]=="street":
                tone="#8395a0"
            if add==0 and road["kind"]=="lane":
                tone="#ffedc4"
            line(rim(road["line"]),road["width"]+add,tone)
    for road in data["roads"]:
        if road["kind"]=="street":
            line(rim(road["line"]),.18,CREAM)
    for s in data["sites"]:
        if s["form"] in SKIP or s["form"] in ("bridge","court","field","cricket"):
            continue
        x,z=s["x"],s["z"]
        line([pixel(x,z),pixel(*s["front"])],min(2.7,s["w"]*.5),CREAM)
    if name=="Jiaogong":
        pad=pixel(126,3)
        for r,color in ((3.41,"#c77959"),(3.26,"#86ad76"),(1.94,CREAM),(1.7,NAVY),(.77,"#ffd246")):
            disk(pad,r*density,color)
        for s in data["sites"]:
            if s["id"]=="OldCourt":
                sport(s,draw,pixel,density)
            if s["id"]=="Parking":
                floor(s,"#95a599",outline=CREAM)
                for side in (-1,1):
                    for j in range(8):
                        x=s["x"]+(j-3.5)*1.84
                        line([pixel(x,s["z"]+side*1.34),pixel(x,s["z"]+side*4.1)],.16,CREAM)
    for w in data["waters"]:
        poly=rim(w["bank"])
        line(poly+poly[:1],1.1,"#fff5c9")
        draw.polygon(poly,"#74c9c4","#369c9c",width=6)
        draw.line(poly+poly[:1],"#489e9b",5)
    for bridge in data.get("crossings", []):
        floor(bridge,"#e2a264",outline=NAVY)
    for s in data["sites"]:
        form=s["form"]
        if form=="pool" and s["id"]=="Swimming":
            for j in range(1,8):
                z=s["z"]+s["d"]*(j/8-.5)
                line([pixel(s["x"]+sign*s["w"]*.47,z) for sign in (-1,1)],.17,CREAM)
        if form in SKIP or form=="pavilion":
            if s["id"] in ("Chulan","Pavilion","Clouds"):
                x,z=s["front"]
                disk(pixel(x,z),density*3.5,"#903d33")
                disk(pixel(x,z),density*2.6,"#de8151")
                disk(pixel(x,z),density*.7,CREAM)
            continue
        if form in {"court", "field", "cricket"}:
            sport(s,draw,pixel,density)
            continue
        if form=="bridge":
            floor(s,"#c45835",outline=NAVY)
            floor(s,"#ffd246",inset=.46)
            for a in range(-16,17,2):
                if abs(a)>7:
                    line([pixel(a,-1.12),pixel(a,1.12)],.24,"#8b4a38")
            continue
        slabs=[s,*s.get("wings",[])]
        for slab in slabs:
            floor(slab,"#998a72",(.41,-.62))
        ink=("#e96742" if s["id"] in ("Museum","Library","WestLibrary","Culture")
             else "#698497" if s.get("room") else "#dd9568" if name=="Jiaogong" else "#e5b36f")
        if name=="GdutDxc":
            ink={"cube": "#364758", "engineering": "#5180a3" if s["id"] in ("Eng1","Eng2") else "#c1614e",
                 "lab": "#4c9987", "teaching": "#89ad71", "dining": "#e68747"}.get(form,ink)
        for slab in slabs:
            floor(slab,ink,outline="#735349")
            if min(slab["w"],slab["d"])>3.8:
                floor(slab,None,inset=.39,outline=CREAM)
        if s["id"]=="Courtyard":
            floor(s,"#99b677",inset=4.32,outline=CREAM)
        if form=="cube":
            floor(s,"#a1bfc5",inset=6.5,outline=CREAM)
            for col,row,dye in ((1,-1,"#399855"),(-1,-1,"#4791cf"),(1,1,"#f7be51"),(-1,1,"#e87c41")):
                x,z=s["x"]+col*6,s["z"]+row*6
                draw.rectangle([pixel(x-1.6,z+1.6),pixel(x+1.6,z-1.6)],dye)
        if s.get("room"):
            disk(pixel(*s["front"]),density*.91,NAVY)
    mask=Image.new("L",size)
    ImageDraw.Draw(mask).polygon(rim(edge),255)
    draw.line(rim(edge)+rim(edge)[:1],"#996048",max(4,round(density*.56)))
    page.putalpha(mask)
    page=page.resize((2048,size[1]//2),Image.Resampling.LANCZOS)
    page.save(PAPER/f"{name}Ink.png")
    marks=[s["id"] for s in data["sites"] if s.get("note")]
    if name=="GdutDxc":
        from gdut_seals import GdutDie
        print_seals(marks,PAPER/f"{name}Seals.png",GdutDie)
    else:
        print_seals(marks,PAPER/f"{name}Seals.png")


if __name__=="__main__":
    for campus in ("Jiaogong","Tonglu","GdutDxc"):
        atlas(campus)
