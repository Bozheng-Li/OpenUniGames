"""Common register marks and pigments for the small edition of campus portraits."""
from __future__ import annotations

from dataclasses import dataclass
from typing import NamedTuple

from craft import Book, Part, P, Vector, ZERO, Y, Z, tint
from north_stock import AVATAR

CREAM = "fff2cf"
MILK = "fffbe8"
GOLD = "ecad47"
KRAFT = "d79053"
BRAN = "8d492e"
EDGE = "ecc086"
RED = "cd3634"
WINE = "8e283a"
CORAL = "ea6046"
NAVY = "1d3554"
BLUE = "33587d"
DENIM = "52779a"
TEAL = "177675"
SPRUCE = "1d5856"
MINT = "93cab2"
SUN = "ffb44a"
SKY = "a1d5dc"
INK = "221e32"
CHEEK = "ec8770"
COCOA = "583338"
LIP = "853436"

BASE = AVATAR*.49875
THIGH = .361
KNEE = BASE-THIGH
HIP = .086
STEPS = 1.074
PLANE = tuple[float, float]


class Gesture(NamedTuple):
    elbow: P
    palm: P


@dataclass(frozen=True, slots=True, kw_only=True)
class Person:
    """An adult portrait. Elbows and palms are set in the closed gallery pose.

    The two arms are recorded in anatomical order. Since the portraits face -Z,
    a person's left shoulder appears to the right when viewed from the front.
    """

    id: str
    neck: float
    width: float
    coat: str
    shirt: str
    cuffs: str
    pants: str
    shoe: str
    bag: str
    skin: str
    hair: str
    left: Gesture
    right: Gesture

    @property
    def shoulder(self) -> float:
        return self.neck-.066

    @property
    def shadow(self) -> str:
        return tint(self.skin, .427, BRAN)

    @property
    def highlight(self) -> str:
        return tint(self.hair, .198, "eba778")

    @property
    def trim(self) -> str:
        return tint(self.coat, .329, INK)


PEOPLE = (
    Person(id="Lin", neck=1.279, width=.182, coat=RED, shirt=CREAM, cuffs=WINE, pants=NAVY,
           shoe="b24936", bag=TEAL, skin="f9c38d", hair="452633",
           left=Gesture((.227, .984, -.035), (.178, 1.017, -.256)),
           right=Gesture((-.231, .991, -.051), (-.176, 1.023, -.268))),
    Person(id="He", neck=1.338, width=.202, coat=NAVY, shirt=SKY, cuffs=RED, pants=DENIM,
           shoe=RED, bag="9b5135", skin="e8a873", hair="222036",
           left=Gesture((.235, 1.012, -.014), (.103, .997, -.219)),
           right=Gesture((-.357, 1.095, -.032), (-.397, 1.307, -.113))),
    Person(id="Yue", neck=1.255, width=.178, coat="b63a42", shirt=MILK, cuffs=NAVY, pants=DENIM,
           shoe="b9483e", bag=WINE, skin="f3bf88", hair="69333a",
           left=Gesture((.231, .997, -.03), (.156, 1.073, -.241)),
           right=Gesture((-.22, .977, -.029), (-.127, .925, -.234))),
    Person(id="Bo", neck=1.309, width=.197, coat=BLUE, shirt="f3b957", cuffs=CREAM, pants=NAVY,
           shoe="ce553f", bag="d38536", skin="ce835f", hair="302033",
           left=Gesture((.211, 1.009, .013), (.174, .923, -.207)),
           right=Gesture((-.253, 1.029, -.035), (-.284, 1.125, -.251))),
    Person(id="Qiao", neck=1.291, width=.181, coat="284868", shirt=MILK, cuffs=SPRUCE,
           pants="303753", shoe=WINE, bag=BRAN, skin="eab57c", hair="2c2530",
           left=Gesture((.224, 1.008, .022), (.133, 1.084, -.176)),
           right=Gesture((-.213, .999, -.019), (-.06, 1.003, -.204))),
    Person(id="Xu", neck=1.335, width=.211, coat=NAVY, shirt="ecdbc0", cuffs="313047",
           pants="4d5365", shoe="553338", bag="99573c", skin="dba077", hair="51414c",
           left=Gesture((.261, 1.028, -.026), (.193, 1.074, -.247)),
           right=Gesture((-.32, 1.082, -.039), (-.421, 1.218, -.197))),
    Person(id="An", neck=1.297, width=.19, coat=RED, shirt=NAVY, cuffs="253959", pants=BLUE,
           shoe=TEAL, bag="be8040", skin="f5b578", hair="302238",
           left=Gesture((.226, 1.007, .027), (.222, .775, -.009)),
           right=Gesture((-.224, 1.002, .026), (-.221, .77, -.015))),
)


def shape(p: Part, points: list[PLANE], z: float, depth: float, color: str,
          *, edge: str = EDGE, rear: str | None = None, side: int = 1) -> None:
    p.cut([(u*side, v) for u, v in points], z, depth, color, "Card", edge, rear or color)


def strip(p: Part, points: list[PLANE], z: float, width: float, ink: str, *,
          side: int = 1, depth: float = .003) -> None:
    p.stroke([(u*side, v, z) for u, v in points], width, ink, "Card", depth)


def bead(p: Part, pos: P | Vector, r: float, ink: str, *, h: float | None = None,
         depth: float = .006, n: int = 9, edge: str | None = None) -> None:
    p.oval(pos, r, h or r, depth, ink, n=n, edge=edge or ink)


def label(person: Person, joint: str, side: int = 0) -> str:
    return f"{person.id}_{joint}"+("L" if side > 0 else "R" if side < 0 else "")


def child(book: Book, person: Person, parent: Part, joint: str, origin: P | Vector = ZERO,
          *, side: int = 0, rot: P = ZERO) -> Part:
    return book.part(label(person, joint, side), origin, rot, parent)


def segment(p: Part, a: P | Vector, b: P | Vector, wide: float, narrow: float, d: float,
            color: str, *, edge: str = EDGE, fold: bool = True) -> None:
    """Cut a folded hexahedral sleeve around a true shoulder-to-elbow vector."""
    a, b = Vector(a), Vector(b)
    v = (b-a).normalized()
    across = v.cross(Z if abs(v.z) < .884 else Y).normalized()
    front = v.cross(across).normalized()
    if front.z > 0:
        front = -front
    w, n = wide*.5, narrow*.5
    corners = [a-across*w, a+across*w, b+across*n, b-across*n]
    p.panel([point+front*(d*.5) for point in corners], -front*d, color, "Card", edge, color)
    if fold:
        p.face([a+.36*across*w+front*(d*.51), b+.73*across*n+front*(d*.511),
                b+across*n+front*(d*.511), a+across*w+front*(d*.51)], tint(color, .191, INK))
        p.face([a-.92*across*w+front*(d*.513), a-.59*across*w+front*(d*.513),
                a.lerp(b, .786)-.711*across*n+front*(d*.513)], tint(color, .192))
