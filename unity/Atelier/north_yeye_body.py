"""Folded paws, a blank stamp and the folded reverse of the little traveller."""
from __future__ import annotations

from craft import Part, tint
from north_yeye_stock import (
    CARD, CARAMEL, CREAM, EDGE, GOLD, MILK, MINT, PARCHMENT, RED,
    Cat, Edition, cut, line, mark, pin,
)


def _body(cat: Cat) -> Part:
    p = cat.part("Body")
    ink = cat.ink
    shape = [(-.33, .273), (-.313, .245), (.309, .245), (.33, .273), (.33, .765),
             (.304, .793), (-.304, .793), (-.33, .765)]
    cut(p, shape, -CARD/2, CARD, ink.fur, edge=EDGE)
    # Turn the lower hem back over the core. Leave the middle of the breast clear.
    cut(p, [(-.33, .281), (.33, .281), (.309, .244), (-.311, .244)],
        -.0463, .003, ink.low, edge=PARCHMENT)
    cut(p, [(-.327, .28), (.327, .28), (.304, .255), (-.308, .255)],
        -.0471, .0018, ink.fur, edge=PARCHMENT)
    cut(p, [(-.28, .309), (.28, .309), (0, .729)],
        -.0466, .0033, MILK, edge=PARCHMENT)
    cut(p, [(-.28, .309), (-.193, .309), (0, .729)],
        -.0475, .0018, CREAM, edge=PARCHMENT)
    for s in (-1, 1):
        line(p, [(.171, .302), (.26, .302)], -.046, .006, ink.light, side=s)
        line(p, [(.147, .281), (.295, .281)], -.0477, .008, ink.shade, side=s)
        cut(p, [(.178, .302), (.271, .309), (.305, .35), (.289, .315), (.269, .299)],
            .044, .003, ink.light, edge=ink.low, side=s)
        cut(p, [(.318, .562), (.201, .516), (.184, .481), (.319, .526)],
            .044, .0028, ink.low, edge=ink.low, side=s)
        cut(p, [(.321, .486), (.212, .452), (.204, .419), (.319, .449)],
            .044, .0028, ink.low, edge=ink.low, side=s)
    line(p, [(0, .252), (0, .316)], -.048, .012, ink.low)
    line(p, [(0, .263), (0, .646)], .0464, .013, ink.low)
    line(p, [(.006, .274), (.006, .608)], .0473, .005, PARCHMENT)
    _post(cat)
    _back(p, ink)
    return p


def _post(cat: Cat) -> None:
    p = cat.part("Stamp", (0, .449, -.046))
    # Die-cut tabs on all four sides of a completely unprinted central rectangle.
    base = [(-.126, -.112), (-.114, -.124), (.112, -.124), (.126, -.111),
            (.126, .111), (.115, .124), (-.113, .124), (-.126, .112)]
    cut(p, base, -.002, .003, EDGE, edge=CARAMEL)
    cut(p, [(x*.96, y*.955) for x, y in base], -.0034, .0026, MILK, edge=CREAM)
    for s in (-1, 1):
        for i in range(-2, 3):
            t = i*.046
            p.slab((t, s*.119, -.0021), (.029, .017, .0032), MILK, "Card", EDGE)
            p.slab((s*.12, t, -.0021), (.015, .03, .0032), MILK, "Card", EDGE)
        for i in range(-1, 2):
            line(p, [(.104, i*.072-.022), (.104, i*.072+.022)], -.005, .012,
                 CARAMEL, side=s)
        line(p, [(-.079, s*.103), (.079, s*.103)], -.0048, .005, PARCHMENT)
    cut(p, [(.081, .083), (.093, .083), (.093, .096)], -.006, .002,
        MINT if cat.ink.green else EDGE, edge=CREAM)


def _back(p: Part, ink: Edition) -> None:
    # A folded envelope pocket on the reverse of the front stamp.
    dye = MINT if ink.green else PARCHMENT
    cut(p, [(-.142, .391), (-.124, .369), (.124, .369), (.142, .391),
            (.142, .545), (-.142, .545)], .0445, .0036, dye, edge=CARAMEL)
    for s in (-1, 1):
        cut(p, [(.139, .387), (.139, .544), (0, .454)],
            .0472, .0024, tint(dye, .182, CREAM), side=s)
        line(p, [(.137, .39), (.034, .455)], .05, .007, CARAMEL, side=s)
    cut(p, [(-.141, .541), (-.016, .447), (.016, .447), (.142, .541)],
        .0496, .0027, CREAM, edge=EDGE)
    mark(p, 0, .453, .052, .029, .029, RED, n=12, depth=.0028)
    mark(p, 0, .453, .054, .02, .02, ink.shade, n=10, depth=.0021)
    mark(p, 0, .454, .056, .012, .012, GOLD, n=7, depth=.0016)
    line(p, [(-.117, .388), (-.074, .388)], .0494, .006, CREAM)
    line(p, [(-.108, .399), (-.077, .399)], .0494, .004, CREAM)


def _leg(cat: Cat, s: int) -> None:
    ink = cat.ink
    p = cat.part("Leg", (.204*s, .265, 0), side=s)
    cut(p, [(-.122, .004), (-.096, .046), (.079, .045), (.124, .013),
            (.124, -.235), (.101, -.264), (-.102, -.264), (-.124, -.23)],
        -.031, .062, ink.fur, side=s)
    cut(p, [(-.124, -.072), (-.122, -.114), (.1257, -.102), (.1257, -.056)],
        -.0329, .0658, ink.low, edge=ink.shade, side=s)
    cut(p, [(-.124, -.094), (-.122, -.119), (.1273, -.108), (.1273, -.084)],
        -.0342, .0684, ink.light, edge=ink.fur, side=s)
    boot = [(-.126, -.163), (-.089, -.133), (.087, -.134), (.126, -.164), (.126, -.237),
            (.105, -.265), (-.103, -.265), (-.126, -.239)]
    cut(p, boot, -.035, .07, MILK, side=s)
    cut(p, [(-.126, -.23), (.126, -.23), (.105, -.265), (-.103, -.265)],
        -.0368, .0736, EDGE, edge=CARAMEL, side=s)
    line(p, [(-.121, -.225), (.119, -.225)], -.0379, .007,
         MINT if ink.green else ink.low)
    line(p, [(-.118, -.162), (.117, -.162)], -.0373, .009, PARCHMENT)
    for j in (-1, 1):
        line(p, [(.039*j, -.214), (.043*j, -.192)], -.0371, .008, CARAMEL)
    cut(p, [(-.065, -.192), (-.046, -.156), (.046, -.156), (.065, -.192),
            (.05, -.216), (-.05, -.216)], .035, .0028, CREAM, side=s)
    line(p, [(0, -.16), (0, -.214)], .039, .009, PARCHMENT)
    pin(p, 0, -.046, -.034, .019)


def _arm(cat: Cat, s: int) -> None:
    ink = cat.ink
    p = cat.part("Arm", (s*.298, .563, -.033), side=s)
    cut(p, [(-.053, -.014), (-.04, .037), (-.002, .054), (.05, .037), (.079, -.013),
            (.132, -.137), (.093, -.19), (.02, -.198), (-.021, -.136)],
        -.0155, .058, ink.fur, edge=EDGE, side=s)
    cut(p, [(-.015, -.115), (.105, -.075), (.117, -.103), (-.001, -.15)],
        -.0171, .061, ink.low, edge=ink.low, side=s)
    cut(p, [(.006, -.152), (.118, -.111), (.145, -.143), (.133, -.189), (.041, -.208)],
        -.0179, .063, CREAM, edge=CARAMEL, side=s)
    cut(p, [(.004, -.181), (.03, -.151), (.133, -.12), (.156, -.152), (.166, -.206),
            (.138, -.241), (.082, -.248), (.045, -.215), (.018, -.216)],
        -.0195, .065, MILK, side=s)
    cut(p, [(-.003, -.17), (.013, -.154), (.047, -.17), (.056, -.201),
            (.033, -.222), (.007, -.205)], -.021, .028, CREAM, side=s)
    line(p, [(.024, -.139), (.126, -.103)], -.0199, .009,
         MINT if ink.green else ink.light, side=s)
    for j in range(2):
        x = .093+j*.032
        line(p, [(x, -.233+j*.006), (x-.008, -.211+j*.006)],
             -.0214, .007, CARAMEL, side=s)
        mark(p, x*s, -.207, .045, .01, .014, ink.inner, n=8)
    mark(p, .095*s, -.174, .045, .025, .021, ink.blush, n=9, depth=.0022)
    pin(p, 0, .001, -.0175, .029)
    line(p, [(.041, .011), (.072, -.047)], -.0169, .008, ink.light, side=s)


def _tail(cat: Cat) -> None:
    ink = cat.ink
    p = cat.part("Tail", (-.25, .33, .032))
    cut(p, [(0, -.04), (-.39, .04), (-.57, .33), (-.43, .44), (-.28, .17), (0, .11)],
        -.021, .042, ink.fur, edge=EDGE)
    cut(p, [(-.39, .04), (-.57, .33), (-.43, .44), (-.28, .17)], -.023, .046,
        ink.light, edge=ink.fur)
    cut(p, [(-.376, .06), (-.344, .199), (-.28, .17)], -.0243, .0486,
        ink.low, edge=ink.shade)
    cut(p, [(-.127, -.013), (-.18, -.002), (-.15, .143), (-.106, .135)],
        -.023, .046, ink.low, edge=ink.shade)
    cut(p, [(-.412, .075), (-.448, .133), (-.32, .24), (-.285, .177)],
        -.0251, .05, ink.low, edge=ink.shade)
    cut(p, [(-.57, .33), (-.43, .44), (-.34, .28), (-.48, .19)],
        -.0268, .0536, MILK, edge=PARCHMENT)
    cut(p, [(-.57, .33), (-.51, .302), (-.48, .19)],
        -.028, .056, CREAM, edge=PARCHMENT)
    line(p, [(-.477, .217), (-.356, .29)], -.029, .008, MINT if ink.green else EDGE)
    line(p, [(-.477, .217), (-.356, .29)], .029, .008, MINT if ink.green else EDGE)
    line(p, [(-.285, .058), (-.218, .044)], -.023, .009, ink.shade)
    pin(p, -.04, .026, .023, .043, rear=True)


def suit(cat: Cat) -> Part:
    body = _body(cat)
    for s in (-1, 1):
        _leg(cat, s)
        _arm(cat, s)
    _tail(cat)
    return body
