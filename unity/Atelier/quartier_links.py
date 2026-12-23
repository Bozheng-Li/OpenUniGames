"""Parallel deck galleries across the open arcades and infill stairs between paired wings."""
from __future__ import annotations

from craft import Book, Part, CREAM, CUT, CORE, PALE
from north_stock import STOREY, WARM
from quartier_stock import DATA, STAMPS, CAP, FROST, LINTEL, MALT, MILK, Stamp, span


def _gallery(p: Part, source: Stamp, length: float, *, enclosed: bool) -> None:
    dye = source.dye
    width = 2.74 if enclosed else 1.64
    trim = width*.5
    p.slab((0, CAP+.122, 0), (width+.271, .247, length+.247), dye.roof, "Card", CORE)
    p.slab((0, CAP+.291, 0), (width+.088, .099, length+.215), CUT, "Card", WARM)
    for i in range(6):
        y = LINTEL+i*STOREY
        p.slab((0, y, 0), (width+.113, .168, length+.161), PALE, "Card", CORE)
        for sign in (-1, 1):
            x = sign*trim
            p.slab((x, y+.314, 0), (.129, .547, length), dye.stair, "Card", FROST)
            p.slab((x, y+.63, 0), (.163, .107, length+.061), CREAM, "Card", MALT)
            if enclosed:
                p.slab((x-sign*.061, y+1.481, 0), (.078, 1.663, length+.017), dye.rail, "Window")
                p.slab((x, y+1.989, 0), (.062, .064, length), FROST)
                p.slab((x, y+2.336, 0), (.162, .228, length), CREAM, "Card", CORE)
            else:
                p.slab((x, y+1.069, 0), (.068, .085, length), dye.rail)
                for j in range(13):
                    p.slab((x, y+.854, length*((j+.5)/13-.5)), (.023, .386, .043), dye.rail)
    for s in (-1, 1):
        for i in range(3 if enclosed else 4):
            z = (i/(2 if enclosed else 3)-.5)*(length-.106)
            p.slab((trim*s, LINTEL+7.514, z), (.174, 15.166, .142), MILK, "Card", FROST)
    if not enclosed:
        for i in range(3):
            p.slab((0, LINTEL-.103, length*(i-1)*.318), (width-.21, .089, .208), dye.rail)
            p.slab((0, LINTEL-.167, length*(i-1)*.318), (.61, .047, .145), CUT, "Window")


def galleries(book: Book) -> None:
    for pair in DATA["joins"]:
        a, b = STAMPS[pair["a"]], STAMPS[pair["b"]]
        if a.page != book.name:
            continue
        side = pair["side"]
        if side == "end":
            start = a.origin((a.width*.5-.008, 0, 0))
            stop = b.origin((-b.width*.5+.008, 0, 0), page=a.page)
        else:
            sign = -1 if side == "west" else 1
            start = a.origin((sign*(a.width*.5-.852), 0, a.depth*.5-.164))
            stop = b.origin((sign*(b.width*.5-.852), 0, -b.depth*.5+.242))
        p = book.part(f"Gallery_{a.key}_{b.key}", (start+stop)*.5, (0, span(start, stop), 0))
        _gallery(p, a, (stop-start).length, enclosed=side == "end")
