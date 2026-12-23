"""Forty-five arcaded residence wings in three related architectural families."""
from __future__ import annotations

from craft import (
    Book, Part, CORE, CREAM, CUT, GOLD, KRAFT, MINT, PALE, ROSE, SUN, TEAL, tint,
)
from lettering import capitals
from north_stock import BRICK, OPEN, RAIL, STOREY, WARM, DOOR
from quartier_stock import (
    CAP, FROST, INK, LEVEL, LINTEL, MALT, MILK, WINE, Dress, Stamp, eaves, pane, rect, roof_box,
)

_SPAN = 10.4
_DEPTH = 4.43
_LAUNDRY = (MINT, ROSE, "e28d52", "6193b6", "fff2cd", "d97167", "569677")


def _run(stamp: Stamp) -> tuple[float, float, int, float]:
    half = _SPAN*.5
    hand = -1 if stamp.version%2 == 0 else 1
    if stamp.series == "Q" and stamp.version in (0, 2):
        return -.05, -_SPAN*.5+.198, 5, (_SPAN-.396)/5
    shaft = 1.638 if stamp.series == "J" else 1.815
    return hand*(half-shaft*.5), -half+.127+(shaft if hand < 0 else 0), 4, (_SPAN-shaft-.254)/4


def _rail(p: Part, width: float, y: float, front: float, hue: str, posts: int,
          *, solid: bool = False) -> None:
    p.slab((0, y+RAIL-.056, front), (width, .096, .081), hue, "Card", CORE)
    rect(p, 0, y+(.288 if solid else .19), front-.034, width, .496 if solid else .286, MILK)
    for i in range(posts+1):
        x = (i/posts-.5)*(width-.048)
        rect(p, x, y+.607, front-.044, .042, .78, hue)
    rect(p, 0, y+.751, front-.046, width, .034, hue)


def _well(p: Part, stamp: Stamp, x: float, back: float) -> None:
    dye = stamp.dye
    if x == -.05:
        return
    w = 1.542 if stamp.series == "J" else 1.741
    depth = .477 if stamp.series == "J" else .58
    p.slab((x, LINTEL+7.732, -back-depth*.5), (w, 15.473, depth+.05), dye.stair, "Card", MALT)
    for i in range(6):
        y = LINTEL+STOREY*i
        p.local((x, y, -back-depth-.029))
        pane(p, 0, .358, w-.399, 1.84, 27+i, MILK, tall=True)
        p.slab((0, .204, -.08), (w-.108, .129, .199), CUT, "Card", CORE)
        if stamp.series == "Y":
            rect(p, 0, 2.33, -.015, w-.1, .068, FROST)
    p.local()
    p.slab((x, CAP+.413, -back-depth*.46), (w+.277, .187, depth+.586), CREAM, "Card", CORE)
    for side in (-1, 1):
        p.slab((x+side*(w*.5-.018), LINTEL+7.635, -back-depth-.012),
               (.119, 15.286, .131), MILK, "Card", MALT)


def _boxed(p: Part, stamp: Stamp, y: float, row: int, start: float, n: int, bay: float) -> None:
    dye = stamp.dye
    w = n*bay
    p.local((start+w*.5, y, -_DEPTH*.5))
    p.slab((0, .004, -.342), (w+.114, .164, .726), MILK, "Card", MALT)
    p.slab((0, .137, -.634), (w+.148, .157, .143), FROST, "Card", CORE)
    _rail(p, w, .068, -.616, dye.rail, n*6, solid=bool(stamp.version%2))
    for j in range(n+1):
        u = (j-n*.5)*bay
        if not row:
            p.slab((u, 7.674, -.273), (.141, 15.231, .696), MILK, "Card", FROST)
            p.slab((u, 15.382, -.328), (.207, .374, .578), PALE)
        if (j+row)%3 == 0:
            rect(p, u, 1.744, -.631, .079, 1.09, dye.shoulder)


def _bays(p: Part, stamp: Stamp, y: float, row: int, start: float, n: int, bay: float) -> None:
    dye = stamp.dye
    for j in range(n):
        x = start+(j+.5)*bay
        grouped = (stamp.series == "J" and (row+stamp.version)%2 == 0)
        if grouped and j%2:
            continue
        if grouped:
            x += bay*.5
        w = (2 if grouped else 1)*bay-.14
        p.local((x, y, -_DEPTH*.5))
        h = w*.5
        contour = [(-h, .043), (h, .043), (h, -.361), (h-.183, -.618),
                   (-h+.183, -.618), (-h, -.361)]
        p.flat(contour, .112, .148, FROST, "Card", MILK)
        _rail(p, w-.33, .107, -.576, dye.rail, 10 if grouped else 5)
        for s in (-1, 1):
            p.slab((s*(h-.16), .581, -.557), (.075, .991, .108), PALE, "Card", CORE)
            p.panel([(s*(h-.151), .97, -.551), (s*(h-.037), .97, -.281),
                     (s*(h-.037), .229, -.281), (s*(h-.151), .229, -.551)],
                    (-s*.04, 0, .016), dye.rail, "Card", PALE)
        if (row+j)%3 == 1:
            p.slab((0, 2.241, -.184), (w-.17, .087, .453), CUT, "Card", dye.stair)


def _rear(p: Part, stamp: Stamp, y: float, row: int) -> None:
    dye = stamp.dye
    d = _DEPTH*.5
    p.local((0, y, d), (0, 180, 0))
    count = 5 if stamp.series == "Q" else 6
    bay = (_SPAN-.19)/count
    for j in range(count):
        x = (j+.5-count*.5)*bay
        seed = 3*row+j+stamp.version*2
        pane(p, x, .598, bay*.709, 1.391, seed, PALE if j%2 else FROST, light=seed%4 != 1)
        if seed%4 == 0:
            p.slab((x, .386, -.15), (bay*.498, .32, .328), CUT, "Card", MALT)
            rect(p, x, .387, -.323, bay*.397, .175, dye.rail)
            for sx in (-.088, 0, .088):
                rect(p, x+sx, .389, -.331, .029, .201, FROST)
    p.slab((0, .097, -.015), (_SPAN+.034, .112, .202), FROST, "Card", MALT)
    if stamp.series == "Y" and row%2:
        p.slab((0, 2.084, -.154), (_SPAN-.164, .083, .348), MILK, "Card", CORE)
    for side in (-1, 1):
        p.local((side*_SPAN*.5, y, 0), (0, -90*side, 0))
        pane(p, -.738, .469, 1.268, 1.711, side+row+7, MILK)
        pane(p, .953, .708, .897, 1.219, row+6, CUT, light=row%2 == 1)
        rect(p, .183, 1.178, -.021, .163, 2.317, dye.siding)
        p.slab((0, .052, -.026), (_DEPTH-.165, .13, .143), CUT, "Card", MALT)
    p.local()


def _crown(p: Part, stamp: Stamp) -> None:
    dye = stamp.dye
    if stamp.series in ("Y", "J"):
        pitch = .912 if stamp.series == "J" else .686
        eaves(p, _SPAN, _DEPTH+.636, CAP+.168, pitch, dye.roof, ribs=16)
        for x in (-_SPAN*.42, _SPAN*.42):
            roof_box(p, x, CAP+.357, .41, .537, .514, pitch+.55, dye.siding)
        if stamp.series == "Y":
            for i in (-1, 0, 1):
                p.local((i*2.93, CAP+.245, -1.581))
                p.slab((0, .46, 0), (1.494, .922, 1.057), MALT, "Card", PALE)
                pane(p, 0, .297, .936, .509, i+4, front=-.532)
                eaves(p, 1.398, .932, .981, .264, dye.rail, ribs=4)
    else:
        p.slab((0, CAP+.095, -.25), (_SPAN+.308, .227, _DEPTH+.836), dye.roof, "Card", FROST)
        for s in (-1, 1):
            p.slab((0, CAP+.347, s*(_DEPTH*.5+.329)-.239), (_SPAN+.227, .347, .127),
                   FROST, "Card", CORE)
            p.slab((s*(_SPAN*.5+.037), CAP+.39, -.247), (.14, .446, _DEPTH+.524),
                   MILK, "Card", MALT)
            roof_box(p, s*3.956, CAP+.206, .653, 1.132, .784, .552, FROST)
        p.slab((0, CAP+.574, .153), (3.442, .765, 1.886), PALE, "Card", MALT)
        p.slab((0, CAP+.972, .153), (3.648, .153, 2.034), MILK, "Card", CORE)
        for j in range(4):
            rect(p, (j-1.5)*.802, CAP+.642, -.798, .625, .362, dye.rail, "Window")
    p.local()


def _run_of_rooms(p: Part, stamp: Stamp) -> None:
    dye = stamp.dye
    shaft, start, n, bay = _run(stamp)
    p.slab((0, LINTEL+7.5, 0), (_SPAN, 15, _DEPTH), dye.siding, "Card", dye.shoulder, PALE)
    for row in range(6):
        y = LINTEL+row*STOREY
        p.local((0, y, -_DEPTH*.5))
        for j in range(n):
            x = start+(j+.5)*bay
            seed = 7*row+3*j+stamp.version
            pane(p, x, .324, bay*.745, 1.784, seed, MILK if j%3 else FROST, tall=True)
            if seed%4 == 3:
                rect(p, x+bay*.317, 1.467, -.079, .084, .624, CUT)
        if stamp.series == "Q":
            _boxed(p, stamp, y, row, start, n, bay)
        else:
            _bays(p, stamp, y, row, start, n, bay)
        _rear(p, stamp, y, row)
    _well(p, stamp, shaft, _DEPTH*.5)
    for side in (-1, 1):
        for z in (-_DEPTH*.5+.05, _DEPTH*.5-.05):
            p.slab((side*(_SPAN*.5-.058), LINTEL+7.57, z), (.205, 15.244, .226), MILK, "Card", CORE)
    _crown(p, stamp)


def _foyer(book: Book, p: Part, stamp: Stamp) -> None:
    w, d, dye = stamp.width, stamp.depth, stamp.dye
    p.local(stamp.origin(), (0, stamp.yaw, 0))
    p.slab((0, LEVEL*.5, 0), (w, LEVEL, d), PALE, "Card", CORE)
    stamp.mark(book, (0, 0, 0), w, d, LEVEL, "Deck")
    p.slab((0, LINTEL-.071, 0), (w+.146, .179, d+.22), MILK, "Card", CORE)
    for z in (-d*.5+.238, d*.5-.238):
        for x in (-w*.5+.235, -1.41, 1.41, w*.5-.235):
            p.slab((x, 1.506, z), (.246, 2.872, .243), MILK, "Card", FROST)
            p.slab((x, .366, z), (.342, .443, .342), dye.stair)
            p.slab((x, 2.794, z), (.419, .209, .422), WARM, "Card", MALT)
            stamp.mark(book, (x, LEVEL, z), .331, .331, 2.796, "Trunk")
        p.slab((0, LINTEL-.222, z), (w+.096, .199, .276), dye.plate)
    p.slab((0, 1.51, .32), (2.713, 2.759, 2.277), dye.siding, "Card", dye.shoulder)
    stamp.mark(book, (0, LEVEL, .32), 2.744, 2.351, 2.791)
    for s in (-1, 1):
        p.local(stamp.origin((0, LEVEL, .32+s*1.139)), (0, stamp.yaw+(180 if s > 0 else 0), 0))
        p.slab((0, DOOR*.5+.085, -.052), (OPEN+.277, DOOR+.183, .139), dye.plate, "Card", CORE)
        p.slab((0, DOOR*.5, -.119), (OPEN, DOOR, .083), dye.rail, "Card", FROST)
        for side in (-1, 1):
            u = side*OPEN*.25
            pane(p, u, .652, OPEN*.392, 1.501, stamp.number+side, FROST, front=-.169)
            p.slab((.105*side, 1.005, -.307), (.047, .382, .073), GOLD)
            rect(p, u, .308, -.168, .787, .358, INK)
        p.slab((0, 2.517, -.251), (2.496, .142, .548), CUT, "Card", CORE)
        p.slab((0, 2.423, -.354), (.917, .068, .183), CUT, "Window")
    p.local(stamp.origin((0, 0, -d*.5)), (0, stamp.yaw, 0))
    p.slab((0, 2.814, -.143), (3.31, .229, .624), MILK, "Card", CORE)
    p.slab((0, 2.678, -.438), (1.334, .549, .112), MALT, "Card", dye.plate)
    capitals(p, str(stamp.number), (0, 2.679, -.512), .351, CUT)
    for s in (-1, 1):
        p.slab((s*1.252, 2.795, -.467), (.661, .051, .066), dye.rail)
        p.slab((s*1.365, 2.546, -.211), (.103, .273, .129), dye.stair)
    for i in range(4):
        rect(p, 0, .043+i*.028, -.009, OPEN, .012, MALT if i%2 else CREAM)


def _laundry(p: Part, x: float, y: float, z: float, seed: int) -> None:
    c = _LAUNDRY[seed % len(_LAUNDRY)]
    p.slab((x, y+.192, z+.048), (.632, .425, .109), c, "Card", CUT)
    p.cut([(x-.339, y+.434), (x+.291, y+.42), (x+.339, y-.351),
           (x-.226, y-.414), (x-.318, y-.259)], z-.062, .076, c, "Card", CORE)
    for j in range(2):
        rect(p, x+.026, y-.199+j*.089, z-.072, .525, .034, CUT)
        p.slab((x+(j-.5)*.421, y+.43, z+.027), (.056, .124, .164), MALT)


def _occupied(p: Part, stamp: Stamp) -> None:
    shaft, start, n, bay = _run(stamp)
    p.local(stamp.origin(), (0, stamp.yaw, 0), (stamp.width/_SPAN, 1, stamp.depth/_DEPTH))
    z = -_DEPTH*.5
    high = 1 if stamp.version < 2 else 2
    sign_x = shaft if shaft != -.05 else start+bay*(n//2+.5)
    face = z-(.704 if stamp.series == "Q" else .723)
    p.slab((sign_x, LINTEL+high*STOREY+.744, face+.135), (1.09, .662, .28), CORE)
    p.slab((sign_x, LINTEL+high*STOREY+.744, face), (1.286, .881, .138), MALT,
           "Card", stamp.dye.plate)
    capitals(p, str(stamp.number), (sign_x, LINTEL+high*STOREY+.752, face-.099), .549, CUT)
    for dx in (-.557, .557):
        rect(p, sign_x+dx, LINTEL+high*STOREY+1.049, face-.079, .052, .051, GOLD)
    for row in range(6):
        seed = stamp.number*13+row*7+stamp.version
        if seed%5 == 0:
            continue
        col = (seed+row//2) % n
        x = start+(col+.5)*bay
        if abs(x-sign_x) < .824 and row == high:
            continue
        y = LINTEL+row*STOREY
        if seed%3:
            _laundry(p, x, y+.786, z-.734, seed)
        else:
            p.slab((x, y+.591, z-.511), (.711, .224, .197), BRICK, "Card", MALT)
            for i in range(4):
                dx = x+(i-1.5)*.137
                p.cut([(dx-.059, y+.661), (dx-.127, y+.902), (dx+.037, y+.826),
                       (dx+.095, y+.695)], z-.542-i*.009, .03, MINT if i%2 else "578960")
            p.slab((x+.142, y+.884, z-.578), (.166, .152, .061), ROSE if row%2 else GOLD)
    if stamp.series == "Q":
        side = -1 if stamp.number%2 else 1
        for j in range(2+stamp.number%3):
            x = (j-1.5)*.817
            p.panel([(x-.329, CAP+.256, -1.946), (x-.329, CAP+.57, -.998),
                     (x+.329, CAP+.57, -.998), (x+.329, CAP+.256, -1.946)],
                    (0, -.073, 0), "447288", "Card", FROST)
            p.slab((x, CAP+.36, -1.131), (.463, .321, .093), MILK)
        roof_box(p, side*2.758, CAP+.207, .347, .713, 1.204, .663, FROST)
    else:
        side = -1 if stamp.number%2 else 1
        roof_box(p, side*2.238, CAP+.592, -.377, .512, .532,
                 .945+.123*(stamp.number%3), stamp.dye.siding)


def houses(book: Book, rows: list[Stamp]) -> None:
    forms: dict[int, Part] = {}
    print_run = book.part("NumberedPorches")
    for lot in rows:
        at = lot.origin()
        scale = (lot.width/_SPAN, 1, lot.depth/_DEPTH)
        turn = (0, lot.yaw, 0)
        if lot.version not in forms:
            p = book.part(lot.key, at, turn, scale=scale)
            _run_of_rooms(p, lot)
            forms[lot.version] = p
        else:
            book.link(forms[lot.version], lot.key, at, turn, scale=scale)
        _foyer(book, print_run, lot)
        _occupied(print_run, lot)
