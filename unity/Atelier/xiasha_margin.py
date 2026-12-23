"""Outside the walkable cut of Xiasha. Complete the envelope seen on the return flight.

The marked folds under the three districts are margins of a letter. There
are no extra campus addresses, building footprints or changes to the street plan.
"""
from __future__ import annotations

from math import cos, sin, tau
from random import Random
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0,str(HERE))

from craft import ATLAS, Book, Part, Vector, Y, KRAFT, NAVY, CORE, CREAM, TEAL, RED, GOLD, CUT, tint

PAPER = "dfbf89"
PAVEMENT = "eac18b"
TREES = ("507d64","7eb262","99bc58","4f9674","8dac61")


def poplar(p: Part, x: float, z: float, h: float, rng: Random, ground: float=-.047) -> None:
    """A pleated paper crown with its seam running up the narrow side."""
    hue = rng.choice(TREES)
    centre = Vector((x,ground,z))
    top = centre+Vector((rng.uniform(-.37,.37),h,rng.uniform(-.26,.26)))
    foot = centre.lerp(top,.287)
    p.rod(centre,foot,.036*h,"774133","Kraft",6,.017*h)
    rings = []
    phase = rng.random()
    for offset, width in ((.456,.191),(.686,.169)):
        ring = []
        for n in range(10):
            a = phase+n*tau/10
            radius = width*h*(.72 if n%2 else 1)
            ring.append(centre.lerp(top,offset)+Vector((radius*cos(a),0,radius*sin(a))))
        rings.append(ring)
    low,high = rings
    for j in range(10):
        dye = tint(hue,.118 if j%2 else -.072)
        p.face([foot,low[j-1],low[j]],tint(dye,-.1),"Leaf")
        p.face([low[j-1],high[j-1],high[j],low[j]],dye,"Leaf")
        p.face([high[j],high[j-1],top],tint(dye,.131),"Leaf")


def porch(p: Part, x: float) -> None:
    """A pair of folded benches and an illuminated rain canopy across Xuezheng Street."""
    p.local((x,.012,-11.362))
    for dx in (-2.406,0,2.406):
        p.rod((dx,0,-.407),(dx,2.31,-.407),.067,NAVY,"Kraft",6)
        p.slab((dx,.118,-.407),(.272,.236,.276),TEAL,"Kraft",CORE)
        p.slab((dx,2.355,.081),(.158,.094,1.482),TEAL,"Kraft",CORE)
    p.panel([(-2.806,2.403,-.686),(-2.806,2.403,.851),(2.806,2.403,.851),(2.806,2.403,-.686)],
            (0,.092,0),TEAL,"Book",KRAFT)
    p.slab((0,2.487,.919),(5.659,.247,.131),RED,"Kraft",CORE)
    for side in (-1,1):
        u=1.203*side
        p.slab((u,2.343,.587),(1.931,.119,.296),"ffeab4","Lamplight",CORE)
        p.slab((u,1.428,-.463),(2.254,1.358,.062),"a6cbd1","Cellophane")
        p.slab((u,.683,-.463),(2.254,.13,.099),TEAL)
        p.slab((u,2.174,-.463),(2.254,.131,.123),NAVY)
        p.slab((u,.456,.083),(2.094,.095,.612),"c97548","Kraft",CORE)
        for n in (-1,1):
            p.slab((u+n*.771,.204,.091),(.168,.408,.457),NAVY,"Card",TEAL)
    p.local()


def xuezheng(p: Part) -> None:
    # The existing roadway ends at -8.772. Continue the card on its far side.
    p.slab((2.05,-.018,-10.778),(271.812,.06,3.996),PAVEMENT,"Kraft",CORE)
    p.slab((2.05,.039,-8.867),(271.812,.053,.16),"ded5b9","Book",KRAFT)
    for i in range(134):
        x = i*2.013-131.83
        p.slab((x,.0161,-10.84),(.032,.008,3.757),"c3977b")
    for x in (-88.57,-10.78,10.78,75.51,93.17):
        porch(p,x)
    rng = Random(4273)
    for i in range(54):
        x = -131.06+5.026*i
        poplar(p,x,-14.42,rng.uniform(3.47,6.76),rng)
        if i%3==2:
            u=x-2.21
            p.rod((u,.012,-9.61),(u,3.86,-9.61),.059,TEAL,"Book",6,.036)
            p.rod((u,.012,-9.61),(u,.379,-9.61),.114,NAVY,"Kraft",7,.084)
            p.beam((u,3.913,-9.61),(u,3.913,-8.959),.111,NAVY)
            p.slab((u,3.778,-8.967),(.287,.158,.389),"fff2b3","Lamplight",CORE)
    for x in (2.288,84.2):
        for side in (-1,1):
            p.rod((x+side*1.25,.012,-9.232),(x+side*1.25,.847,-9.232),.103,TEAL,"Kraft",7,.086)
            p.disc((x+side*1.25,.881,-9.232),.092,.034,GOLD,"Gold",8)


def tide(p: Part) -> None:
    """The eastern strip of water on the district overview, outside the campus."""
    rng = Random(1102)
    # Keep a clear margin beyond the north-east living quarter and RiverWalk.
    bank = [(-73,166),(-14,164),(41,165),(116,169),(162,171),(223,168)]
    def ribbon(a: float,b: float,y: float,colour: str) -> None:
        p.band([(x+a,y,z) for z,x in bank],[(x+b,y,z) for z,x in bank],(0,-.061,0),colour,"Kraft",CORE)
    ribbon(-3.531,-.974,.014,"d7b584")
    ribbon(-.973,-.453,.18,TEAL)
    ribbon(-.452,0,.083,"efd399")
    ribbon(.001,2.44,.028,"90c6b4")
    ribbon(2.441,59,-.012,"559eab")
    ribbon(59.001,116,-.091,"448899")
    for i in range(17):
        z = i*16.4-62
        x = min(bank,key=lambda b:abs(b[0]-z))[1]-6.12
        poplar(p,x,z,rng.uniform(4.71,7.169),rng,ground=-.153 if z>218 else -.047)
    for i in range(123):
        x,z = rng.uniform(177,213),-63+2.231*i
        p.flat([(x,z),(x+.168,z-.088),(x+.242,z+rng.uniform(1.2,4.2))],
               .001,.013,"aadad2" if i%3 else CREAM)
    for x,z in ((185,-15),(204,62),(190,139)):
        p.local((x,-.015,z),(0,90,0))
        p.cut([(-3.31,.643),(-2.41,-.203),(2.407,-.203),(3.34,.718)],
              -.708,1.416,NAVY,"Kraft",KRAFT)
        p.slab((-.63,1.109,0),(2.645,.927,1.26),CREAM,"Kraft",CORE)
        p.slab((-.63,1.612,0),(2.748,.12,1.441),TEAL,"Kraft",CORE)
        for side in (-1,1):
            for j in range(4):
                p.slab((-1.56+.62*j,1.15,.651*side),(.447,.413,.04),"468993")
            p.flat([(3,.694*side),(9.411,2.458*side),(10.52,3.031*side)],.023,.03,"d5ede3")
        p.rod((.9,.704,0),(.9,2.742,0),.052,KRAFT,n=5)
        p.cut([(.962,2.674),(.962,2.014),(1.89,2.372)],-.03,.06,RED,"Book")
        p.local()


def postmark(p: Part, x: float, z: float, yaw: float) -> None:
    """Blind-embossed forwarding mark, printed flat on the letter."""
    p.local((x,0,z),(0,yaw,0))
    ink = "44878b"
    for r,w in ((11,.446),(9.987,.137),(8.641,.258)):
        p.ring((0,.065,0),r,w,.033,ink,n=76)
    for i in range(36):
        a = tau*i/36
        p.disc((cos(a)*9.287,.069,sin(a)*9.287),.22,.037,ink,"Book",7)
    tip = (5.83,4.07)
    for tri,hue in (([(-6.63,1.049),(-1.89,-.923),tip],ink),
                    ([(-1.46,-1.194),(1.403,-4.122),tip],TEAL),
                    ([(-1.837,-1.527),(-1.336,-4.291),(-.297,-3.064)],"c68552")):
        p.flat(tri,.071,.039,hue)
    for j in range(4):
        for sign in (-1,1):
            y=.062+j*.002
            for i in range(3):
                p.ring((sign*(14.41+5.63*i),y,1.197*j-1.793),2.782,.224,.028,ink,n=17,
                       start=0 if i%2 else 180,end=180 if i%2 else 360,ratio=.36)
    p.local()


def airmail(p: Part, x: float,z: float, length: float, width: float, yaw: float=0) -> None:
    p.local((x,.059,z),(0,yaw,0))
    p.slab((0,-.024,0),(length,.111,width),CUT,"Kraft",KRAFT)
    for sign in (-1,1):
        p.slab((0,.047,sign*(width*.5-.31)),(length-.22,.031,.156),"d49368")
    spacing = 5.2
    for i in range(int((length-width)/spacing)):
        off=-length*.5+i*spacing+1.13
        tone="e67a62" if i%2 else "3d8e99"
        p.flat([(off+u+d*2.146, (.5-u/(width*.643))*(width-1.632))
                for u,d in ((0,0),(0,1),(width*.643,1),(width*.643,0))],
               .062,.031,tone)
    p.local()


def stationery(p: Part) -> None:
    # Do not bridge any of the eleven cut-out hinge wells. The extension is
    # made of four rails instead of a solid sheet under the walking board.
    for x,z,w,d in ((-8,-102.5,606,71),(-8,246.5,606,57),
                    (-288,75.5,46,285),(249.5,75.5,91,285)):
        p.slab((x,-.584,z),(w,.862,d),PAPER,"Kraft",CORE)
    panels = [(-51.22,-73.017,416.241,107.32),(-82.437,157.643,84.06,61.828),
              (-209.031,39.001,133.215,103.002),(-55,224.83,443.56,45.65)]
    for x,z,w,d in panels:
        p.slab((x,-.077,z),(w,.218,d),"f7dfa9","Kraft",CUT)
        for sign in (-1,1):
            for offset,hue in ((.632,CORE),(1.124,CUT)):
                p.beam((x+sign*(w*.5-offset),.051,z-d*.5+1.128),
                       (x+sign*(1+offset),.051,z+d*.124),.247,hue,depth=.035,normal=Y)
    airmail(p,-54.071,-24.82,409.52,7.267)
    airmail(p,-57.189,-114.719,403.411,7.664)
    airmail(p,-82.437,131.81,82.97,5.681)
    airmail(p,-146.182,39.001,100.881,5.176,90)
    airmail(p,-57.719,207.78,431.87,8.432)
    postmark(p,2.21,-47.43,-11)
    postmark(p,-79.6,161.42,17)
    postmark(p,-175.597,45.091,76)
    # A row of address slots on the envelope, beyond the collector's page.
    for x in (-110,97):
        for i in range(6):
            a=x+(i-2.5)*6.831
            for sign in (-1,1):
                p.slab((a+sign*2.598,.058,-40.183),(.282,.052,7.16),"d88a71")
                p.slab((a,.057,-40.183+sign*3.441),(4.911,.05,.284),"d88a71")
        for i,w in enumerate((51.62,41.26,65.2)):
            p.slab((x+w*.5-24.361,.058,-62.02-5.464*i),(w,.052,.331),"cb9876")


def shade(p: Part) -> None:
    rng=Random(3353)
    for n in range(19):
        poplar(p,-140.152,-5.5+5.68*n,rng.uniform(3.7,6.3),rng)
    for n in range(70):
        x=-245.7+5.764*n
        z=196.671 if x<-130 else 184.072 if x>-32.68 else 120.07
        poplar(p,x,z,rng.uniform(3.797,6.23),rng)
    for n in range(53):
        x=-130.488+5.147*n
        if -6.44<x<6.44 or 80<x<88:
            continue
        poplar(p,x,-18.97,rng.uniform(2.618,4.959),rng)


def trim(book: Book) -> None:
    for title,build in (("Promenade",xuezheng), ("Qiantang",tide),
                        ("Letter",stationery), ("Pleats",shade)):
        build(book.part("Margin_"+title))


def finish_lane(mesh) -> None:
    """Tuck the two ivory strips just inside the diagonal cut at Jinshagang."""
    points = ATLAS["side"][114]["points"]
    end,prev = [Vector((point["x"],point["z"],0)) for point in points[-2:][::-1]]
    inward = (prev-end).normalized()
    card = {i for i,m in enumerate(mesh.materials) if m.get("stock",m.name) == "Card"}
    tips = {i for f in mesh.polygons if f.material_index in card for i in f.vertices}
    for i in tips:
        delta = mesh.vertices[i].co-end
        if delta.length < .825 and abs(delta.dot(inward)) < .005:
            mesh.vertices[i].co += inward*.018
    mesh.update()


def reseat() -> None:
    """Cut the shoulders of the raised inlays, leaving the tread and hinge surfaces intact."""
    import bpy
    from trimming import process

    objects = bpy.context.scene.objects
    for obj in objects:
        if obj.type != "MESH":
            continue
        if obj.name == "SidePath114":
            finish_lane(obj.data)
        if obj.name.startswith("Margin_"):
            passes = (False, True, False)
        elif obj.name.startswith("SidePath") or obj.name in {"Lamp0", "FirstLetter", "RiverWalk"}:
            # RiverWalk only has matching vertical end caps at the two curbs.
            # All the other lamps use Lamp0's linked die.
            passes = (False, True)
        else:
            continue
        for bevel in passes:
            count, area = process(obj.data, {}, glazing=True, bevels=bevel)
            if count:
                print("TUCK", obj.name, count, round(area, 7))


if __name__ == "__main__":
    import bpy
    from press import export

    path = HERE / "Models" / "Grounds.blend"
    bpy.ops.wm.open_mainfile(filepath=str(path), load_ui=False)
    if not bpy.context.scene.objects.get("Margin_Letter"):
        raise RuntimeError("Build the four margin pieces on Grounds first")
    reseat()
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
    export(HERE / "Exports" / "Grounds.folio")
