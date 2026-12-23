"""The two refectories, the last east court, and small service buildings on maps 04–06."""
from __future__ import annotations

from math import cos, sin, tau
from craft import Book, Part, CORE, CREAM, CUT, GOLD, MINT, PALE, SUN, Vector
from lettering import capitals
from north_stock import BRICK, OAK, STOREY, WARM, WINE
from quartier_stock import (
    DATA, FROST, INK, LEVEL, MALT, MILK, PINE, Stamp, eaves, local, pane, rect, roof_box,
)


def _doors(p: Part, at: float, width: float, n: int, colour: str) -> None:
    unit = width/n
    p.slab((0, LEVEL+1.264, at-.078), (width+.194, 2.528, .163), colour, "Card", MALT)
    for i in range(n):
        x = unit*(i-(n-1)*.5)
        p.slab((x, LEVEL+1.157, at-.165), (unit-.041, 2.314, .089), PINE, "Card", FROST)
        pane(p, x, .535, unit-.154, 1.748, 4+i, PALE, front=at-.215)
        rect(p, x, .361, at-.217, unit-.165, .222, INK)
        p.slab((x+(.284 if i%2 == 0 else -.284)*unit, 1.22, at-.362), (.067, .42, .075), GOLD)


def _stack(p: Part, x: float, y: float, z: float, h: float, ink: str) -> None:
    p.rod((x, y-.039, z), (x, y+h, z), .37, ink, n=10, top=.261)
    for f in (.23, .67, .794, .923):
        p.rod((x, y+h*f, z), (x, y+h*f+.158, z), .392-.105*f, FROST, n=10)
    p.disc((x, y+h+.052, z), .329, .137, CREAM, n=11)
    p.disc((x, y+h+.132, z), .236, .043, INK, n=11)


def _bolt(p: Part, x: float, y: float, z: float) -> None:
    p.cut([(x-.412, y-.358), (x+.412, y-.358), (x, y+.385)], z, .051, SUN, "Card", CORE)
    p.cut([(x+.094, y+.21), (x-.112, y-.044), (x-.032, y-.047), (x-.062, y-.236),
           (x+.119, y+.008), (x+.011, y+.005)], z-.009, .022, INK)


def _small_works(book: Book, stamp: Stamp) -> None:
    p = book.part(stamp.key, stamp.origin(), (0, stamp.yaw, 0))
    w, d = stamp.width, stamp.depth
    plant, office = stamp.kind == "plant", stamp.kind == "service"
    height = 8.076 if office else 3.962 if plant else 2.831
    hue = ("b96048" if stamp.key in {"General3", "BoilerC2", "PowerQ10"}
           else "dbac74" if office or plant else PINE)
    p.slab((0, height*.5, 0), (w, height, d), MILK, "Card", hue, WARM)
    p.slab((0, .135, 0), (w+.071, .268, d+.081), hue, "Card", CORE)
    stamp.mark(book, (0, 0, 0), w, d, height)
    front = -d*.5
    if office:
        _doors(p, front, 1.93, 2, hue)
        for s in (-1, 1):
            pane(p, s*2.451, .816, 2.174, 1.457, 7+s, PINE, front=front)
        for row in (1, 2):
            base = 2.851+(row-1)*STOREY
            p.slab((0, base+.029, 0), (w+.15, .169, d+.402), CUT, "Card", MALT)
            for j in range(4):
                pane(p, (j-1.5)*1.871, base+.473, 1.526, 1.467, j+2*row, PINE, front=front)
        p.slab((0, 2.792, front-.152), (3.146, .206, .672), hue, "Card", CORE)
        p.slab((0, 3.109, front-.432), (.891, .744, .177), WINE)
        capitals(p, stamp.key[-1], (0, 3.108, front-.538), .452, CREAM)
        if stamp.key == "General2":
            eaves(p, w, d, height+.018, .657, hue)
        else:
            p.slab((0, height+.075, 0), (w+.366, .179, d+.349), hue, "Card", PALE)
            roof_box(p, 2.047, height+.127, .283, 1.322, 1.164, .876)
    elif plant:
        p.slab((0, 1.632, front-.084), (3.132, 3.015, .19), INK)
        for j in range(12):
            p.slab((0, .344+j*.211, front-.192), (2.842, .179, .077), FROST, "Card", CORE)
        for side in (-1, 1):
            pane(p, .385*w*side, .937, .711, 1.83, 8+side, PINE, front=front)
        eaves(p, w, d, height+.023, .63, hue)
        _stack(p, -w*.321, height+.148, .64, 4.016, BRICK)
        roof_box(p, 1.522, height+.469, 0, .782, 1.032, .672, WARM)
        if stamp.key == "BoilerC2":
            p.slab((0, 3.428, front-.074), (1.394, .51, .156), WINE)
            capitals(p, "C2", (0, 3.44, front-.176), .315, CUT)
    else:
        for i in (-1, 1):
            x = w*.198*i
            p.slab((x, 1.203, front-.038), (w*.386, 2.164, .11), hue, "Card", CORE)
            for j in range(6):
                rect(p, x, .461+j*.102, front-.112, w*.297, .044, INK)
            p.slab((.112*i, 1.175, front-.137), (.054, .293, .069), GOLD)
        _bolt(p, 0, 1.771, front-.165)
        p.slab((0, height, 0), (w+.343, .176, d+.322), hue, "Card", CORE)
        p.slab((0, height+.092, 0), (w+.153, .047, d+.162), CUT)
        roof_box(p, -.17, height+.1, -.12, w*.512, d*.357, .251)
    for side in (-1, 1):
        p.local((w*.5*side, 0, 0), (0, -90*side, 0))
        for j in range(stamp.floors):
            if office or plant:
                pane(p, 0, 1.037+j*STOREY, d*.574, 1.204, 2+j, PALE)
            else:
                for k in range(7):
                    rect(p, 0, 1.125+k*.143, -.018, d*.61, .076, INK)
    p.local((0, 0, d*.5), (0, 180, 0))
    for j in range(stamp.floors):
        for k in range(3 if office or plant else 1):
            pane(p, (k-1)*w*.288 if office or plant else 0, 1.086+j*STOREY,
                 w*.222 if office or plant else w*.536, 1.092, 3+j+k, PINE)


def _rosette(p: Part, y: float, z: float, moon: bool) -> None:
    p.oval((0, y, z), .864, .864, .19, WINE if moon else PINE, n=22, edge=CORE)
    if moon:
        p.oval((0, y, z-.048), .592, .592, .073, GOLD, n=21)
        p.oval((.191, y+.099, z-.062), .508, .508, .029, WINE, n=20)
        for x, dy in ((.301, .19), (-.014, .014), (.216, -.18)):
            p.cut([(x-.082, y+dy), (x, y+.139+dy), (x+.082, y+dy), (x, y+dy-.118)],
                  z-.091, .032, CUT)
    else:
        for i in range(3):
            p.stroke([((j-5)*.10, y+.201*(i-1)+.084*sin(j*.676), z-.061)
                      for j in range(11)], .063, CUT)


def _dining(book: Book, lot: Stamp) -> None:
    moon = lot.key == "Mingyue"
    w, d = lot.width, lot.depth
    front = -d*.5
    ink = WINE if moon else PINE
    p = book.part(lot.key, lot.origin())
    p.slab((0, .0775, 0), (w, .155, d), CUT, "Card", CORE)
    lot.mark(book, (0, 0, 0), w, d, LEVEL, "Deck")
    p.slab((0, 1.612, .921), (w-.118, 2.961, d-1.842), MILK, "Card", MALT)
    lot.mark(book, (0, LEVEL, .888), w-.118, d-1.774, 2.946)
    _doors(p, front+1.842, 3.882, 4, ink)
    for s in (-1, 1):
        pane(p, s*w*.341, .75, w*.231, 1.691, 4+s, ink, front=front+1.842)
        for f in (.186, .449):
            x = s*f*w
            p.slab((x, 1.623, front+.406), (.271, 2.96, .348), PALE, "Card", MALT)
            p.slab((x, .381, front+.406), (.416, .486, .472), ink)
            lot.mark(book, (x, LEVEL, front+.406), .39, .463, 2.9, "Trunk")
    for row in range(2):
        y = 3.083+row*2.686
        p.local()
        p.slab((0, y+1.3, .078), (w-.514, 2.623, d-.528), WARM, "Card", MALT)
        p.slab((0, y-.03, -.096), (w+.367, .197, d+.566), PALE, "Card", CORE)
        p.slab((0, y+.079, -.104), (w+.406, .116, d+.604), ink)
        for side in (-1, 1):
            p.local((0, y, .078+side*(d*.5-.263)), (0, 0 if side < 0 else 180, 0))
            n = 7 if moon else 6
            pitch = (w-.887)/n
            for j in range(n):
                x = (j+.5-n*.5)*pitch
                pane(p, x, .4, pitch-.162, 1.883, row*2+j, PALE)
                if j%2 == 0:
                    p.slab((x-pitch*.47, 1.354, -.161), (.118, 2.641, .346), MILK, "Card", CORE)
            p.local((side*(w*.5-.256), y, 0), (0, -side*90, 0))
            for j in range(4):
                pane(p, (j-1.5)*(d-.718)/4, .51, (d-.729)*.207, 1.828, row+j+4)
    p.local((0, 0, d*.5), (0, 180, 0))
    for i in range(5):
        pane(p, (i-2)*w*.185, .798, w*.14, 1.577, i)
    p.local()
    p.slab((0, 8.392, .083), (w+.474, .301, d+.687), ink, "Card", PALE)
    p.slab((0, 8.626, .161), (w+.193, .164, d+.324), PALE, "Card", CORE)
    if moon:
        # Crescent arcade on the curved north edge, under a stepped hip roof.
        n = 12
        for row in range(2):
            y = 3.088+row*2.698
            for j in range(n):
                a = (j-5.5)*.132
                x = 6.24*sin(a)
                z = d*.5-1.923+2.236*cos(a)
                p.local((x, y, z), (0, 180+a*21, 0))
                p.slab((0, 1.331, .041), (.872, 2.61, .22), PALE, "Card", CORE)
                pane(p, 0, .494, .633, 1.639, j)
        p.local((0, 8.723, .31))
        eaves(p, w*.728, d*.569, 0, 1.273, "ae6346", ribs=14)
        p.local()
        for s in (-1, 1):
            roof_box(p, s*(w*.5-.83), 8.697, -1.081, .848, 1.241, .622)
    else:
        # A fan of paired balcony leaves projects over the entrance vestibule.
        for i in range(9):
            a = (i-4)*.267
            p.local((2.731*sin(a), 0, front+2.136-2.667*cos(a)), (0, -a*57.296, 0))
            p.slab((0, 5.716, .171), (.804, 5.202, .536), PINE, "Card", CORE)
            for row in (0, 1):
                pane(p, 0, 3.311+2.624*row, .59, 1.998, i+row, front=-.107)
                p.slab((0, 3.172+2.62*row, -.147), (.839, .207, .565), CUT, "Card", MALT)
        p.local()
        for i in (-1, 1):
            roof_box(p, i*3.984, 8.693, 2.812, 1.473, 1.896, .884, MINT)
            p.slab((0, 9.077, i*2.155), (4.783, .754, 1.896), PINE, "Card", FROST)
            for j in range(5):
                rect(p, (j-2)*.918, 9.171, i*2.155-.957, .744, .354, "365c6e", "Window")
            p.slab((0, 9.517, i*2.155), (4.985, .178, 2.118), PALE, "Card", MALT)
    _rosette(p, 5.768, front-(.619 if moon else .911), moon)


def _graduate(book: Book, site: Stamp) -> None:
    yard = book.part("GraduateCommon", local(book.name, 146.65, 141.12))
    yard.flat([(-3.06, -6.47), (3.243, -6.47), (4.975, 5.789), (-3.06, 5.789)],
              .083, .064, "e6cf9d", "Card", CORE)
    book.block(local(book.name, 146.65, 141.12), 6.343, 12.249, .083, role="Deck")
    for i in range(6):
        yard.slab((-.01, .086, (i-2.5)*.634), (6.061, .008, .036), PALE)
    for side in (-1, 1):
        z0 = side*4.029
        v = Vector((.652, .081, z0))
        yard.disc(v+Vector((0, .322, 0)), 1.175, .335, "689556", n=12, edge=PINE)
        yard.ring(v+Vector((0, .439, 0)), 1.235, .262, .139, CUT, n=12, edge=MALT)
        book.block(local(book.name, 147.302, 141.12+z0), 1.966, 1.966, .514, role="Planter")
        for i in range(9):
            a = i*tau/9
            x = .652+.668*cos(a)
            z = z0+.668*sin(a)
            yard.rod((x, .391, z), (x-.111, .782, z+.064), .223, MINT if i%2 else PINE,
                     n=5, top=.116)
            if i%2:
                yard.disc((x-.111, .807, z+.064), .158, .119, SUN if side > 0 else "e88864", n=6)
        yard.slab((-1.285, .368, z0), (.554, .486, 2.733), OAK, "Card", PALE)
        for j in range(4):
            yard.slab((-1.531+.164*j, .619, z0), (.141, .081, 2.806), BRICK)
        book.block(local(book.name, 145.365, 141.12+z0), .669, 2.816, .661, role="Bench")
    wings = next(item["wings"] for item in DATA["places"] if item["id"] == site.key)
    for i, wing in enumerate(wings):
        x, z = wing["centre"]
        w, d, yaw = wing["width"], wing["depth"], wing["yaw"]
        if i == 1:
            w, d, yaw = d, w, -90
        loc = local(book.name, x, z)
        p = book.part(("GraduateSouth", "GraduateLodge", "GraduateNorth")[i], loc, (0, yaw, 0))
        book.block(loc, w, d, 2.906, yaw)
        top = 6*STOREY+.526
        p.slab((0, top*.5, 0), (w, top, d), "ddb682", "Card", "b56c52")
        for s in (-1, 1):
            p.local((0, 0, s*d*.5), (0, 180 if s > 0 else 0, 0))
            n = 6 if i < 2 else 7
            unit = (w-.313)/n
            for j in range(n):
                u = (j+.5-n*.5)*unit
                for row in range(6):
                    if not row and i == 1 and j in (2, 3) and s < 0:
                        continue
                    pane(p, u, .663+row*STOREY, unit*.781, 1.748, row+3*j)
                    if (row+j+i)%3 == 0:
                        p.slab((u, .52+row*STOREY, -.197), (unit*.883, .13, .443), MILK, "Card", MALT)
                        rect(p, u, .856+row*STOREY, -.394, unit*.792, .366, PINE)
                if j%2 == 0:
                    p.slab((u-unit*.488, top*.5, -.082), (.136, top+.136, .221), PALE)
            if i == 1 and s < 0:
                _doors(p, 0, 3.774, 4, PINE)
                p.slab((0, 2.699, -.408), (4.315, .208, .962), PALE, "Card", MALT)
            p.local((s*w*.5, 0, 0), (0, -90*s, 0))
            for j in range(6):
                pane(p, 0, j*STOREY+.814, 1.912, 1.36, j)
        p.local()
        for j in range(6):
            p.slab((0, .34+j*STOREY, 0), (w+.083, .129, d+.136), PALE, "Card", CORE)
        eaves(p, w, d, top+.035, .771, "82634d", ribs=14)


def facilities(book: Book, sites: list[Stamp]) -> None:
    for item in sites:
        if item.kind == "graduate":
            _graduate(book, item)
        elif item.kind == "refectory":
            _dining(book, item)
        else:
            _small_works(book, item)
