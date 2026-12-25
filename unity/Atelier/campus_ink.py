"""Small stencils for the fold-out maps. Positions come from the pressed trees and courts."""
from __future__ import annotations

import gzip
from collections.abc import Callable, Iterator
from math import cos, pi, radians, sin, tau
from pathlib import Path
from struct import iter_unpack, unpack
from typing import BinaryIO

from PIL.ImageDraw import ImageDraw

CREAM = "#fffbed"
Pixel = Callable[[float, float], tuple[int, int]]


def crowns(path: Path) -> Iterator[tuple[float, float, float]]:
    """Read each unique crown once, including its hand-trimmed branch spread."""
    sizes={}
    def size(stream: BinaryIO) -> int:
        return unpack("<I", stream.read(4))[0]

    with gzip.open(path, "rb") as src:
        if src.read(8) != b"FOLIO04\n":
            raise ValueError(f"Print the new stencil after updating the folio reader for {path}")
        for index in range(size(src)):
            name = src.read(size(src))
            parent, x, _, z, *pose = unpack("<i10f", src.read(44))
            tree=name.startswith(b"Crown_") and parent == -1
            src.read(size(src) + 16)
            owner=size(src)
            if owner != index:
                if tree:
                    yield x,z,pose[-1]*sizes[owner]
                continue
            vertices, slots = size(src), size(src)
            if tree:
                points=iter_unpack("<f4xf24x",src.read(vertices*36))
                sizes[index]=max(u*u+v*v for u,v in points)**.5/2.5
                yield x,z,pose[-1]*sizes[index]
            else:
                src.seek(vertices * 36, 1)
            for _ in range(slots):
                src.seek(size(src), 1)
                src.seek(size(src) * 4, 1)
        if src.read(1):
            raise ValueError(f"Unexpected trailing mesh buffers in {path}")


def sport(s: dict, draw: ImageDraw, pixel: Pixel, density: float, *, blue: bool = False) -> None:
    angle = radians(s["angle"])
    w, d = s["w"], s["d"]
    ink = max(2, round(.165 * density))

    def local(x: float, z: float) -> tuple[int, int]:
        return pixel(s["x"] + x*cos(angle) + z*sin(angle),
                     s["z"] + z*cos(angle) - x*sin(angle))

    def box(x: float, z: float, a: float, b: float, fill: str | None) -> None:
        corners = [local(x+u, z+v) for u, v in ((-a, -b), (-a, b), (a, b), (a, -b))]
        draw.polygon(corners, fill, CREAM, width=ink)

    def circle(x: float, z: float, radius: float) -> None:
        ring = [local(x + radius*cos(t*tau/32), z + radius*sin(t*tau/32)) for t in range(32)]
        draw.polygon(ring, None, CREAM, width=ink)

    if s["form"] == "cricket":
        for inset,dye in ((0,"#609157"),(.66,"#85ad5c"),(3,"#76a354")):
            oval=[local((w*.5-inset)*cos(i*tau/64),(d*.5-inset)*sin(i*tau/64)) for i in range(64)]
            draw.polygon(oval,dye,CREAM if inset==.66 else None,width=ink)
        box(0,0,5,.97,"#f1bb74")
        for x in (-4.18,4.18):
            draw.line([local(x,-1.1),local(x,1.1)],CREAM,width=ink)
        return

    if s["form"] == "field" or s["id"] == "OldCourt":
        cross, along = min(w, d), max(w, d)
        span = (along-cross)*.5
        vertical = w < d
        # Use the same long axis as campus_sport.field, including the
        # oblique 74° turn of the Tonglu athletics grounds.
        lanes = ("#2465aa", CREAM, "#4788ce") if blue else ("#c1533c", "#ffcb97", "#d26a41")
        for fraction, color in zip((0, .05, .066, .12), (*lanes, "#64956a"), strict=True):
            radius = cross*(.5-fraction)
            turns = []
            for sign in (-1, 1):
                for i in range(33):
                    t = pi*(i/32-.5)
                    a, b = sign*(span+radius*cos(t)), sign*radius*sin(t)
                    turns.append(local(b, a) if vertical else local(a, b))
            draw.polygon(turns, color)
        if s["id"] == "OldCourt":
            box(0, 0, 6.825, 1.895, "#508681")
            for side in (-1,1):
                box(side*5.73,0,1.055,.91,"#e9ac51")
                for n in range(4):
                    draw.line([local(x*side,(n-1.5)*1.68) for x in (14,17.67)],"#ae8e68",ink)
            circle(0,0,.75)
            draw.line([local(0,-1.895),local(0,1.895)],CREAM,ink)
            return
        a, b = cross*.277, along*.316
        box(0, 0, a if vertical else b, b if vertical else a, "#73ab69")
        for sign in (-1, 1):
            if vertical:
                box(0, sign*b*.87, a*.49, b*.13, None)
            else:
                box(sign*b*.87, 0, b*.13, a*.49, None)
        circle(0, 0, a*.32)
        end = (a, 0) if vertical else (0, a)
        draw.line([local(*end), local(-end[0], -end[1])], CREAM, width=ink)
        return

    count = 2 if s["id"] == "Ball" else 1
    tennis = s["id"] in {"Racquets", "TeachingCourt"}
    a, b = w/count*.43, d*.397
    box(0, 0, w/2, d/2, "#2465aa" if blue else "#cb7653")
    for j in range(count):
        x = (j-(count-1)*.5)*w/count
        box(x, 0, a, b, "#7ad7cf" if blue else "#5a9ba7" if tennis else "#438275")
        if tennis:
            box(x, 0, a*.79, b, None)
            box(x, 0, a*.79, b*.61, None)
            draw.line([local(x, -b*.61), local(x, b*.61)], CREAM, width=ink)
        else:
            circle(x, 0, min(a, b)*.31)
            for sign in (-1, 1):
                box(x, b*sign*.844, .36*a, b*.15, "#dfa852")
        draw.line([local(x-a, 0), local(x+a, 0)], CREAM, width=ink)


def huanshi(data: dict, s: dict, draw: ImageDraw, pixel: Pixel, density: float) -> None:
    """Keep the four flights and the two street lanes distinct at pocket scale."""
    x,z=s["x"],s["z"]
    half=s["d"]/2
    span=data["overpass"][0]
    approach=next(p for p in data["sites"] if p["id"]=="SouthSteps")
    reach=x-approach["x"]-1
    rail="#175856"
    pink="#ce3567"

    def box(left, bottom, right, top, ink, edge=None):
        draw.rectangle([pixel(left,top),pixel(right,bottom)],ink,edge,width=round(.15*density))

    box(min(data["edge"][::2]),z-.4,max(data["edge"][::2]),z+.4,"#538153")
    box(x-half,z-span,x+half,z+span,rail)
    box(x-half+.4,z-span+.4,x+half-.4,z+span-.4,"#ffdb67")
    for sign in (-1,1):
        landing=z+sign*(span-half)
        box(x-reach,landing-half,x+reach,landing+half,rail)
        box(x-reach,landing-half+.4,x+reach,landing+half-.4,"#ffdb67")
        box(x-half+.4,landing-.6*sign-half+.4,x+half-.4,landing-.6*sign+half-.4,"#ffdb67")
        for side in (-1,1):
            for i in range(9):
                u=x+side*(half+(reach-half)*(i+.5)/9)
                box(u-.109,landing-half+.46,u+.109,landing+half-.46,"#996147")
        u=x+sign*half
        for j in range(12):
            v=z+(j-5.5)*(span-s["d"])/6
            draw.ellipse([pixel(u-.51,v+.51),pixel(u+.51,v-.51)],pink)
