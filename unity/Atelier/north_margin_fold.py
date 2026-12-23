"""Mechanism of the four keepsake spreads. Positions are authored in sheet units."""
from __future__ import annotations

from dataclasses import dataclass
from math import acos, cos, degrees, pi, radians, sin

from craft import Book, P, Part, Matrix
from north_margin_spine import bind
from north_margin_stock import (
    CORE, GOLD, HONEY, KRAFT, MILK, OAT, cut, paper, pin, place, rect, trace, unit,
)

SPINE = -135.0
PAGE = 46.0
LEFT = -39.5
D = 385.0
ARM = 430.0
PARALLEL = 136.0
OUTER = 1145.0
SHORT = 228.0
SIDE_BIAS = 104.0
IDS = ("Ripple", "Seat", "Vein", "Light")


def ease(t: float, a: float, b: float) -> float:
    u = max(0, min(1, (t-a)/(b-a)))
    return u*u*(3-2*u)


@dataclass(frozen=True)
class Cue:
    joint: str
    axis: str
    start: float
    stop: float
    initial: float
    change: float
    swing: float = 0

    def angle(self, t: float) -> float:
        u = ease(t, self.start, self.stop)
        return self.initial+self.change*u+self.swing*sin(pi*u)


ANIMATION = (
    (Cue("Hull", "Z", .23, .98, -4, 4, 7), Cue("Canvas", "Y", .35, .97, 0, 1, 12),
     Cue("Feather", "Z", .36, .89, -14, 20, 12), Cue("Echo", "Z", .54, .98, 3, -3, -6),
     Cue("Lotus", "Z", .61, .97, -16, 24)),
    (Cue("FirstHalf", "Z", .35, .9, 14, -22), Cue("SecondHalf", "Z", .54, 1, -9, 31, 10),
     Cue("Flight", "Z", .34, .89, 8, -42, -8), Cue("Neck", "Z", .55, .99, 4, -9, -12)),
    (Cue("LeafL", "Z", .26, .89, -23, 23), Cue("LeafR", "Z", .31, .94, 23, -23),
     Cue("Slip", "Z", .52, .98, -14, 21), Cue("Nib", "Z", .4, .91, -17, 18),
     Cue("Tassel", "Z", .52, .96, -5, 10, 12)),
    (Cue("Shoulder", "Z", .35, .86, -18, 18), Cue("Elbow", "Z", .38, .9, -16, 16),
     Cue("Shade", "Z", .4, .95, 37, -37, 4), Cue("Ribbon", "Z", .62, .99, -31, 36),
     Cue("Minute", "Z", .25, .99, 60, -30), Cue("Hour", "Z", .25, .99, 65, -2.5)),
)


def poses(i: int, t: float) -> dict[str, P]:
    theta = 178*(1-t)
    beta = theta*.5 + degrees(acos(D/ARM*cos(radians(theta*.5))))
    a = 68*ease(t, .34, .83)
    b = 68*ease(t, .53, .95)
    turns = {"Page": theta, "Arm": beta, "Brace": beta, "Lock": -beta, "Tray": -beta,
             "LiftL": a, "LinkL": a, "SideL": -a, "LiftR": -b, "LinkR": -b, "SideR": b}
    out = {k: (0, v, 0) for k, v in turns.items()}
    for cue in ANIMATION[i]:
        angle = cue.angle(t)
        out[cue.joint] = (0, angle, 0) if cue.axis == "Y" else (0, 0, angle)
    return out


def rod(p: Part, length: float, y: float, sign: int, color: str) -> None:
    with place(p, y=y, sx=sign):
        body = [(0, -11), (length, -11), (length, 11), (0, 11)]
        cut(p, body, -1.9, color, 3.8, edge=CORE)
        trace(p, [(10, -7), (length-10, -7)], 2.4, 1.9, HONEY)
        for x in [0, length]:
            p.rod((x, -15.5, 0), (x, 15.5, 0), 4.2, KRAFT, n=8)
            p.rod((x, -17, 0), (x, -14, 0), 5.4, GOLD, n=8)
            p.rod((x, 14, 0), (x, 17, 0), 5.4, GOLD, n=8)


def cleat(p: Part, x: float, y: float, plane: float, hinge: float) -> None:
    span = plane-hinge
    with place(p, x, y, -plane):
        rect(p, -18, -21, 36, 42, 0, KRAFT, 2)
        for dy in [-15, 15]:
            p.slab((0, dy, -span*.5), (15, 4, span), KRAFT, edge=OAT)
        rect(p, -11, -15, 6, 30, 2, CORE, span-6)
        pin(p, 0, 0, span, 5.8)


def surround(p: Part, side: int, ink: str) -> None:
    with place(p, sx=side):
        for row in [-1, 1]:
            with place(p, 0, 20, sy=row):
                trace(p, [(46, 604), (1410, 604), (1448, 566), (1448, 419)], 4.5, .6, ink)
                trace(p, [(1320, 590), (1401, 590), (1434, 557), (1434, 491)], 3, 1, MILK)
                cut(p, [(1408, 603), (1447, 603), (1447, 565)], 1.6, HONEY, 1.3)
                cut(p, [(1447, 565), (1428, 584), (1447, 603)], 3, GOLD, .78)
        for j in range(25):
            y = -539+j*46
            rect(p, 33, y, 5.1, 19, .61, ink, .8)


class Spread:
    """One pair of inlaid plates, a locked V and two outboard parallel lifts."""

    def __init__(self, book: Book, index: int, border: str) -> None:
        self.book = book
        self.index = index
        self.home = poses(index, 1)
        self.key = IDS[index]
        self.root = paper(book.part(self.key, ((index%2-.5)*3.41, (.5-index//2)*1.64, 0)))
        self.page = self.part("Page", self.root, (0, 0, SPINE))
        bind(self.root, self.page, LEFT, PAGE, SPINE, border)
        self.left = self.part("LeftPrint", self.root, (0, 0, LEFT))
        self.right = self.part("RightPrint", self.page, (0, 0, PAGE))
        # The narrow right-hand well uses thinner marbled stock under its linkage.
        self.right.frame = self.right.frame @ Matrix.Diagonal((1, 1, .38, 1))
        surround(self.left, -1, border)
        surround(self.right, 1, border)
        arm = self.part("Arm", self.root, (-D, 0, SPINE))
        brace = self.part("Brace", self.root, (-D-PARALLEL, 0, SPINE))
        lock = self.part("Lock", self.page, (D, 0, 0))
        self.tray = self.part("Tray", arm, (ARM, 0, 0))
        rod(arm, ARM, -105, 1, border)
        rod(brace, ARM, -185, 1, border)
        rod(lock, ARM, -145, -1, border)
        cleat(self.root, -D, -105, LEFT, SPINE)
        cleat(self.root, -D-PARALLEL, -185, LEFT, SPINE)
        cleat(self.page, D, -145, PAGE, 0)
        rect(self.tray, -155, -202, 174, 114, 3.5, KRAFT, 2)
        for x, y in [(0, -105), (0, -145), (-PARALLEL, -185)]:
            pin(self.tray, x, y, 5.5, 8)
        self.a = self._lift(-1, self.root, LEFT, -64)
        self.b = self._lift(1, self.page, PAGE, 34.5)

    def part(self, suffix: str, parent: Part, at: P = (0, 0, 0)) -> Part:
        angles = self.home.get(suffix, (0, 0, 0))
        return paper(self.book.part(self.key+"_"+suffix, unit(at), angles, parent))

    def _lift(self, side: int, mount: Part, wall: float, hinge: float) -> Part:
        suffix = "L" if side < 0 else "R"
        lift = self.part("Lift"+suffix, mount, (side*OUTER, 0, hinge))
        link = self.part("Link"+suffix, mount, (side*(OUTER+SIDE_BIAS), 0, hinge))
        carrier = self.part("Side"+suffix, lift, (-side*SHORT, 0, 0))
        rod(lift, SHORT, -178, -side, KRAFT)
        rod(link, SHORT, -248, -side, KRAFT)
        cleat(mount, side*OUTER, -178, wall, hinge)
        cleat(mount, side*(OUTER+SIDE_BIAS), -248, wall, hinge)
        with place(carrier, sx=side):
            rect(carrier, -15, -263, 135, 102, 3, KRAFT, 1.5)
            for x, y in [(0, -178), (SIDE_BIAS, -248)]:
                pin(carrier, x, y, 4.5, 7.2)
        return carrier
