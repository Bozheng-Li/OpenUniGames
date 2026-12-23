"""Finish the cut perimeters, street ends and the Fuchun side of the fold."""
from __future__ import annotations

from math import atan2, ceil, cos, degrees, sin
from random import Random

import shapely as sh

from campus_plan import Plan
from craft import Book, Part, NAVY, TEAL, CORE, CREAM, KRAFT, RED, GOLD, Vector, tint


def hem(book: Book, plan: Plan) -> None:
    """A low sill sits just inside the top cut. Handrails trace the real slopes."""
    p = book.part("PageRail")
    rim = plan.edge.buffer(-.15, join_style="mitre").boundary
    # Split at every fold of the mountain before interpolating either edge.
    for facet in plan.facets():
        for line in sh.get_parts(rim & facet):
            if not isinstance(line, sh.LineString):
                continue
            coords = list(line.coords)
            for (x,z), (u,v) in zip(coords, coords[1:]):
                run = Vector((u-x,0,v-z))
                size = run.length
                if size < .05:
                    continue
                y0, y1 = plan.floor(x,z), plan.floor(u,v)
                start = Vector((x,y0,z))
                delta = Vector((u,y1,v))-start
                yaw = degrees(atan2(-run.z,run.x))
                centre = start + delta*.5
                street = plan.ways["street"].distance(sh.Point(centre.x,centre.z)) < .61
                step = ceil(size/(2.12 if street else 3.4))
                base = "b95c39" if plan.old else "c6a372"
                h = Vector((0,.094,0))
                p.beam(start+h,start+delta+h,.215,base,"Kraft",.186,Vector((0,1,0)))
                for height, width, color in ((.21,.108,CREAM),(.675,.085,NAVY if plan.old else TEAL),(.729,.034,GOLD)):
                    lift = Vector((0,height,0))
                    p.beam(start+lift,start+delta+lift,width,color,"Card",normal=Vector((0,1,0)))
                for j in range(step):
                    mid = start+delta*((j+.5)/step)
                    color = RED if street and j%2==0 else NAVY if plan.old else KRAFT
                    p.rod(mid+Vector((0,.177,0)),mid+Vector((0,.732,0)),.071,color,n=6)
                    p.disc(mid+Vector((0,.769,0)),.083,.056,CREAM,n=6)
                # A sloping return is split into short solids so the lens
                # follows the visible height as well as the player's footprint.
                sections = max(1,ceil(abs(y0-y1)/.093))
                for j in range(sections):
                    at = start+delta*((j+.5)/sections)
                    book.block(at-Vector((0,.05,0)),size/sections,.213,.817,yaw,"Rail",p)


def street_edges(p: Part, rng: Random) -> None:
    # The paper city has no additional playable addresses. A cross street
    # runs past the tip of each folded avenue in the southern margin.
    p.slab((56,-1.63,2),(491,.49,212),"c7b18f","Kraft",CORE)
    for x,z,length,width in [(0,3,177,8),(217,5,172,6)]:
        p.slab((x,-1.331,z),(width,.082,length),"879399","Kraft")
        for i in range(-21,22):
            p.slab((x,-1.28,z+i*4),(.12,.012,1.8),CREAM)
    p.slab((50,-1.172,-51),(402,.19,8.6),"86939c","Kraft",CORE)
    for i in range(-30,51):
        p.slab((i*5,-1.064,-51),(2.65,.014,.14),CREAM)
    for side in (-1,1):
        for z in range(-55,71,11):
            x = (-112 if side<0 else 223)+side*rng.uniform(10,15)
            w,h = rng.uniform(7,10),rng.uniform(4,14)
            dye = rng.choice(("dfb486","c27d5e","92a7ab","d4bba0"))
            p.slab((x,h/2-1,z),(w,h+2.1,9.4),dye,"Torn",tint(dye,.25))
            p.slab((x,h+.17,z),(w+.29,.33,9.66),CORE,"Kraft",CREAM)
            for y in range(2,int(h),3):
                p.slab((x-(w/2+.02)*side,y,z),(.04,1.13,8.15),"738b92")


def river_edges(p: Part, rng: Random) -> None:
    # Overlapping silhouettes are made from separate front and reverse
    # panels. Keep each fold beyond the walkable river bank.
    for layer, (radius,hue) in enumerate(((227,"8cb2a2"),(189,"629c86"),(159,"468475"))):
        points = []
        for j in range(53):
            a = -1.79 + j*.072
            x = -32 + (radius+57)*sin(a)
            z = -24 + radius*cos(a)
            y = rng.uniform(8,19) + 8*(2-layer) + 7*sin(a*5+layer)
            points.append((x,y,z))
        for j,(a,b) in enumerate(zip(points,points[1:])):
            x,y,z=a
            u,h,v=b
            ridge=((x+u)*.5,-5,(z+v)*.5-2.4)
            dye=tint(hue,.021*(j%6))
            for face,fill in (([a,b,ridge],dye),([a,ridge,(x,-5,z)],tint(hue,-.095)),
                              ([(u,-5,v),ridge,b],tint(hue,.126))):
                p.panel(face,(0,0,.17),fill,"Torn",CORE)
    # Continue the river below the northwest cut. The small page of
    # Wangjiang remains on the visible bank.
    strip = [(-265,-63),(-140,62),(-78,105),(89,150),(96,185),(-87,143),(-168,93),(-292,-31)]
    p.flat(strip,-1.26,.58,"71b9bc","Card",TEAL)
    for _ in range(210):
        t=rng.random()
        x=-236+293*t
        z=x+202 if x<-140 else (62+(x+140)*.68 if x<-78 else 104+(x+78)*.27)
        reach=rng.uniform(.45,4.1)
        margin=rng.uniform(4.5,24)
        p.flat([(x-reach,z+margin),(x,z+margin+.17),(x+reach,z+margin),(x,z+margin-.22)],
               -1.21,.022,"e0e9d3" if rng.random()<.5 else "86cdcd")
    p.slab((-39,-4.25,-16),(459,1.91,379),"acc279","Origami",CORE)
