"""Two north ribbons of water, paper cut banks and two traversable laminated arches."""
from __future__ import annotations

from math import atan2, cos, degrees, hypot, pi, sin

from craft import Book, Part, CORE, CREAM, CUT, GOLD, KRAFT, MINT, PALE, Vector, Y
from north_stock import BRICK, RAIL, WARM
from north_life import _press
from quartier_stock import DATA, FROST, MALT, PINE, local

_BLUE = "5399a7"
_SILT = "357184"
_GREEN = "9ab478"
_WATER = .092


def _span(p: Part, q: Vector, r: Vector, half: float, side: int,
          shift: float, width: float, y: float, colour: str) -> None:
    a, b = side*(half-shift), side*(half-shift-width)
    p.face([(q.x, y, q.z+a), (r.x, y, r.z+a), (r.x, y, r.z+b),
            (q.x, y, q.z+b)][::side], colour)


def _reeds(p: Part, base: Vector, seed: int) -> None:
    for index in range(7):
        a = seed*.76+index*2.411
        dew = Vector((cos(a), 0, sin(a)))
        bottom = base+dew*(.043+.039*(index%4))
        tip = bottom+dew*(.253+.108*sin(index))+Y*(.3+.188*sin(seed+index))
        p.blade(bottom, tip, Vector((-.114*sin(a), 0, .114*cos(a))),
                dew*.046, ("7a9b64", "adc276", "5a8e68")[index%3], vein=False)
    for index in (0, 1):
        top = base+Y*(.55+.166*index)+Vector((.048-.129*index, 0, .097))
        p.beam(base, top, .023, "6f9458")
        p.rod(top-Y*.031, top+Y*.101, .042, KRAFT, n=5)


def _pool(p: Part, width: float, seed: int) -> None:
    p.slab((0, _WATER-.038, 0), (width, .061, 3.928), _BLUE, "Card", _SILT)
    for i in range(int(width/2.43)):
        x = -.5*width+.917+2.394*i
        z = .966*sin(i*2.639+seed)
        p.flat([(x-.864, z-.038), (x-.223, z+.026), (x+.717, z-.022),
                (x+.233, z-.121), (x-.576, z-.077)], .107, .018, "8dbcb6")
        p.flat([(x-.417, z+.166), (x+.32, z+.231), (x+.127, z+.138)],
               .111, .013, "cae4d1")


def _bank(book: Book, p: Part, a: Vector, b: Vector, width: float, i: int) -> None:
    dx, dz = b.x-a.x, b.z-a.z
    length = hypot(dx, dz)
    half = width*.5
    yaw = -degrees(atan2(dz, dx))
    book.block((a+b)*.5, length+.062, width*dx/length-.029, 2.264, yaw, role="Water")
    for sign in (-1, 1):
        x0, x1 = a.x, b.x
        left, right = a.z+half*sign, b.z+half*sign
        p.flat([(x0, left+.104), (x1, right+.104), (x1, right-.104), (x0, left-.104)],
               .219, .19, MALT, "Card", "b98358")
        p.flat([(x0, left+.136), (x1, right+.136), (x1, right-.136), (x0, left-.136)],
               .267, .058, CREAM, "Card", CORE)
        _span(p, a, b, half, sign, .106, .312, .117, _SILT)
        _span(p, a, b, half, sign, .427, .089, .115, "9bc8c2")
        n = max(1, round(length/5.18))
        for j in range(n):
            seed = j+11*i+int(sign > 0)
            u = a.lerp(b, (j+.419+.073*sin(seed))/n)
            v = u+Vector((0, .114, sign*(half-.31)))
            if (seed+int(sign < 0))%3 or length > 12:
                _reeds(p, v, seed)
            if (seed+sign)%4 == 0:
                for k in range(2):
                    spot = v+Vector((.237+.28*k, .017+.021*k, -sign*(.495+.217*sin(seed))))
                    p.disc(spot, .151+.038*k, .023, ("88b68b", "bed188")[k], n=8)
            for dx in (-.357, .364):
                p.slab((v.x+dx, .269, v.z+sign*.311), (.034, .017, .224), "be8c65")


def _canal(book: Book, p: Part, line: list[Vector], width: float) -> None:
    half = width*.5
    for i, (a, b) in enumerate(zip(line, line[1:])):
        p.flat([(a.x, a.z-half), (a.x, a.z+half), (b.x, b.z+half), (b.x, b.z-half)],
               _WATER, .068, _BLUE, "Card", _SILT)
        _bank(book, p, a, b, width, i)
        for j in range(round((b-a).length/1.734)):
            count = round((b-a).length/1.734)
            v = a.lerp(b, (j+.491)/count)
            r = .457+.202*sin(i*12+j)
            x, z = v.x, v.z+.929*sin(i*1.794-j*2.517)
            p.flat([(x-r, z), (x-.19, z+.081), (x+r, z-.067), (x-.13, z-.091)],
                   .109, .019, "8fbdbc" if (i+j)%3 else "d6e0c1")
            if (i+j)%2 == 0:
                p.flat([(x-r*.337, z+.21), (x+.131, z+.257), (x+r, z+.163)],
                       .113, .018, "70b3ae")
    for end in (line[0], line[-1]):
        p.slab(end+Y*.13, (.146, .21, width+.087), FROST, "Card", MALT)


def _bridge(book: Book, item: dict, index: int) -> None:
    x, low, high = item["x"], item["start"], item["end"]
    origin = local(book.name, x, (low+high)*.5)
    p = book.part("WestArch" if not index else "EastArch", origin)
    half, length = item["width"]*.5, high-low
    dye = BRICK if not index else PINE
    samples = [(-length*.5+length*j/12, .061+.468*sin(j*pi/12)) for j in range(13)]
    for i, ((a, h), (b, k)) in enumerate(zip(samples, samples[1:])):
        p.panel([(-half, h, a), (half, h, a), (half, k, b), (-half, k, b)],
                (0, -.108, 0), "f4d09c" if i%3 else "ffdfab", "Card", CORE)
        rise = abs(h-k)
        book.block(origin+Vector((0, min(h, k), (a+b)*.5)), half*2, b-a+.004,
                   rise, 0 if k >= h else 180, role="Ramp", rise=rise)
        p.slab((0, h+.003, a), (half*2-.07, .011, .022), "cc9662")
        for s in (-1, 1):
            def rail(delta: float, y: float, w: float, c: str, depth: float) -> None:
                u = s*(half+delta)
                p.beam((u, h+y, a), (u, k+y, b), w, c, depth=depth)
            rail(-.385, .007, .069, CREAM, .013)
            rail(-.546, .009, .037, dye, .011)
            rail(-.022, -.092, .163, dye, .191)
            rail(-.057, RAIL, .113, PALE, .104)
            rail(-.057, RAIL-.089, .087, dye, .061)
            rail(-.057, .299, .094, dye, .102)
            rail(-.095, -.163, .051, MALT, .072)
            for sign in (-1, 1):
                t = .5+sign*.174
                p.slab((s*(half-.052), h+(k-h)*t+.611, a+t*(b-a)),
                       (.06, .626, .052), dye)
    for s in (-1, 1):
        book.block(origin+Vector((s*(half-.052), 0, 0)), .176, length+.087, 1.792, role="Rail")
        for i, (z, h) in enumerate(samples):
            post = i%3 == 0
            size = .155 if post else .071
            u = s*(half-.052)
            p.slab((u, h+.479, z), (size, 1.167, size), CREAM, "Card", MALT)
            if post:
                p.slab((u, h+1.097, z), (.217, .129, .217), dye, "Card", CORE)
                p.rod((u, h+1.149, z), (u, h+1.273, z), .107, GOLD, n=8, top=.042)
                p.slab((u, h+.093, z), (.221, .24, .219), WARM, "Card", CORE)
        for end in (-1, 1):
            z = end*2.234
            p.slab((s*(half-.114), .195, z), (.448, .345, .577), MALT, "Card", CORE)
            p.slab((s*(half-.114), .376, z), (.489, .086, .648), PALE, "Card", CORE)
    p.slab((0, .063, length*.5), (2*half, .016, .021), MALT)


def build(river: dict) -> None:
    book = Book(river["group"])
    p = book.part("Channel")
    line = [local(book.name, x, z) for x, z in river["centre"]]
    if book.name == "WillowReach":
        _canal(book, p, line, river["width"])
    else:
        first = line[0]
        for i, item in enumerate(DATA["bridges"]):
            midpoint = local(book.name, item["x"], 120.6)
            offset = Vector((item["width"]*.5, 0, 0))
            last = midpoint-offset
            _bank(book, p, first, last, river["width"], i)
            first = midpoint+offset
            _bridge(book, item, i)
        _bank(book, p, first, line[-1], river["width"], 2)
        water = book.part("Canal", (line[0]+line[1])*.5)
        _pool(water, (line[1]-line[0]).length, 4)
        for end in (line[0], line[-1]):
            p.slab(end+Y*.13, (.146, .21, river["width"]+.087), FROST, "Card", MALT)
    _press(book)


def make() -> None:
    for river in DATA["rivers"]:
        build(river)
