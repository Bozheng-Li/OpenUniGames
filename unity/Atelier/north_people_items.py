"""Personal things. The hinge of the little book runs along its paper spine."""
from __future__ import annotations

from craft import Book, Part, Vector
from north_people_stock import (
    BASE, BLUE, BRAN, CORAL, CREAM, EDGE, GOLD, INK, KRAFT, MILK, MINT, NAVY,
    RED, SKY, SPRUCE, SUN, TEAL, WINE, Person, bead, child, shape, strip,
)


def _print(p: Part, side: int, z: float, row: int = 0) -> None:
    for k in range(8):
        y = .116-(k+row)*.021
        x = .138-.024*(k%3)
        strip(p, [(.029, y), (x, y)], z, .0036, NAVY if k else RED, side=side, depth=.0018)


def _reader(book: Book, who: Person, body: Part) -> None:
    p = child(book, who, body, "Item", (0, 1.066-BASE, -.318), rot=(-37, 0, 0))
    fold = 8
    for s in (-1, 1):
        p.local(rot=(0, -fold*s, 0))
        shape(p, [(0, -.087), (.193, -.087), (.192, .168), (0, .168)],
              -.022, .012, TEAL, edge=SPRUCE, side=s)
        shape(p, [(0, -.078), (.181, -.078), (.181, .156), (0, .156)],
              -.011, .024, MILK, edge=EDGE, side=s)
        _print(p, s, .016)
        for i in range(2):
            strip(p, [(.015, -.064+i*.204), (.177, -.064+i*.204)], -.0237, .005, GOLD, side=s)
        strip(p, [(.167, -.064), (.167, .139)], -.0237, .005, GOLD, side=s)
    p.local(rot=(0, -fold, 0))
    # The cover, its folded bird and ribbon are visible from across the footpath.
    p.rod((0, -.092, -.012), (0, .169, -.012), .017, SPRUCE, "Card", 7)
    shape(p, [(.039, .073), (.147, .103), (.098, .036), (.089, .061)],
          -.026, .006, CREAM)
    shape(p, [(.147, .103), (.089, .061), (.104, .026)], -.032, .006, GOLD)
    p.local(rot=(0, fold, 0))
    strip(p, [(-.13, .059), (-.046, .059)], -.025, .009, CREAM)
    strip(p, [(-.117, .031), (-.051, .031)], -.025, .006, MINT)
    shape(p, [(-.061, -.047), (-.061, -.124), (-.049, -.111), (-.038, -.127),
              (-.038, -.046)], .003, .004, RED, edge=WINE)
    p.local()
    page = child(book, who, p, "Page", (0, 0, .025), rot=(0, -fold, 0))
    shape(page, [(.001, -.069), (.156, -.068), (.17, -.048), (.17, .145), (.001, .145)],
          -.002, .004, CREAM, edge=GOLD)
    shape(page, [(.156, -.069), (.155, -.047), (.171, -.048)], .002, .003, SUN)
    _print(page, 1, .004)
    _print(page, 1, -.005, 1)


def _texts(p: Part) -> None:
    for i, (ink, w, yaw) in enumerate(((WINE, .314, 7), (TEAL, .295, -4), (NAVY, .27, 2))):
        p.local((0, .039+i*.059, 0), (0, yaw, 0))
        p.slab((0, .022, 0), (w-.023, .047, .164), CREAM)
        for y in (-.001, .044):
            p.slab((0, y, 0), (w, .01, .188), ink)
        p.slab((0, .024, -.089), (w, .052, .018), ink)
        p.slab((-.006, .024, -.099), (.123, .009, .003), GOLD)
        for s in (-1, 1):
            p.slab((s*w*.392, .022, -.1), (.012, .049, .005), GOLD)
    p.local()
    p.slab((.059, .105, 0), (.032, .208, .217), BRAN)
    p.slab((.059, .169, -.112), (.041, .026, .014), GOLD)
    shape(p, [(-.114, .093), (-.113, .033), (-.096, .045), (-.081, .031), (-.081, .093)],
          -.118, .017, CORAL)


def _tea(p: Part) -> None:
    p.rod((0, -.084, 0), (0, .085, 0), .052, "e5a767", n=12, top=.066)
    p.rod((0, -.065, 0), (0, .044, 0), .057, TEAL, n=12, top=.066)
    p.rod((0, .068, 0), (0, .093, 0), .072, CREAM, n=12, top=.071)
    p.disc((0, .106, 0), .065, .016, MILK, n=12, edge=MINT)
    p.stroke([(-.01, .1, 0), (-.016, .191, 0), (-.047, .227, 0)], .013, WINE)
    bead(p, (-.013, -.006, -.067), .024, CREAM, edge=GOLD)
    shape(p, [(-.026, -.011), (.002, .009), (-.001, -.008), (-.016, -.016)],
          -.07, .005, TEAL)


def _dart(p: Part) -> None:
    tail, tip = (.117, .043, .006), (-.205, .103, -.077)
    p.panel([tip, tail, (.083, -.011, .003)], (0, 0, .006), EDGE, "Card", GOLD)
    for side in (-1, 1):
        edge = (.103, .054+side*.012, side*.109)
        p.panel([tip, edge, tail], (0, -.007, 0), CREAM if side > 0 else MILK, "Card", KRAFT)
        p.panel([edge, (.071, .071, side*.082), (.096, .058, side*.051)],
                (0, .006, 0), CORAL, "Card", RED)


def _catalogue(p: Part) -> None:
    for k in range(3):
        p.local((-.09, -.052, -.031+.016*k), (0, 0, -7+9*k))
        shape(p, [(-.121, 0), (.109, 0), (.109, .131), (.072, .144),
                  (.067, .172), (.014, .172), (.003, .141), (-.121, .141)],
              -.002, .011, (CREAM, MINT, SKY)[k], edge=KRAFT)
        strip(p, [(-.105, .112), (.081, .112)], -.006, .008, TEAL)
        for i in range(5):
            strip(p, [(-.098, .086-.016*i), (.014+.021*(i%3), .086-.016*i)],
                  -.005, .004, BLUE)
        for i in range(7):
            p.slab((.046+.008*i, .046, -.007), (.003+.002*(i%2), .044, .004), INK)
        bead(p, (-.086, .119, -.009), .009, RED)
    p.local()


def _scroll(p: Part) -> None:
    for i in range(2):
        r, x = (.049, 0) if i == 0 else (.036, .069)
        h = .231-.034*i
        p.rod((x, -h, 0), (x, h, 0), r, CREAM if i == 0 else "edc792", n=11)
        for s in (-1, 1):
            p.disc((x, h*s+.003, 0), r*.664, .006, BRAN, n=10)
            p.disc((x, h*s+.004, 0), r*.432, .008, EDGE, n=10)
            p.rod((x, s*(h-.023), 0), (x, s*(h-.015), 0), r+.003, GOLD, n=11)
        strip(p, [(x-.011, -.16), (x-.007, h-.039)], -r-.001, .004, KRAFT)
    p.rod((.026, -.021, 0), (.026, .023, 0), .09, RED, n=9, top=.077)
    for s in (-1, 1):
        shape(p, [(0, 0), (.013, -.019), (.058, -.107), (.031, -.095),
                  (.01, -.119), (-.008, -.01)], -.083, .01, RED, edge=WINE, side=s)
    bead(p, (.013, 0, -.094), .027, GOLD, depth=.014, edge=BRAN)


def _letter(p: Part) -> None:
    shape(p, [(-.103, -.061), (.106, -.061), (.106, .06), (-.103, .06)],
          0, .017, CREAM, edge=EDGE)
    shape(p, [(-.104, .06), (.108, .06), (0, -.023)], -.008, .011, "ffe1a2")
    for s in (-1, 1):
        strip(p, [(.105, -.059), (.024, -.009)], -.004, .003, KRAFT, side=s)
    bead(p, (0, -.01, -.013), .02, RED, depth=.008, edge=WINE)


def props(book: Book, who: Person, body: Part, hands: tuple[Part, Part]) -> None:
    if who.id == "Lin":
        _reader(book, who, body)
        return
    index, offset, rot, draw = {
        "He": (0, (-.047, -.011, .037), (0, 0, 1), _texts),
        "Yue": (0, (-.053, .011, -.017), (0, 0, 3), _tea),
        "Bo": (1, (.012, .017, -.011), (-8, -18, -3), _dart),
        "Qiao": (0, (.023, 0, .029), (0, -8, 0), _catalogue),
        "Xu": (0, (-.043, .005, .015), (-4, 0, -14), _scroll),
        "An": (1, (-.033, -.046, -.005), (-5, 0, -14), _letter),
    }[who.id]
    pose = who.right if index else who.left
    q = Vector(pose.palm)-Vector(pose.elbow)+Vector(offset)
    p = child(book, who, hands[index], "Item", q, rot=rot)
    draw(p)
