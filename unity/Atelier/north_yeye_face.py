"""The orange and teal faces, with printed whiskers and independently folded ears."""
from __future__ import annotations

from craft import Part, tint
from north_yeye_stock import (
    CARD, CARAMEL, CREAM, EDGE, GOLD, INK, MILK, MINT, PARCHMENT, RED,
    Cat, Edition, corner, cut, line, mark,
)


def _ear(cat: Cat, side: int) -> None:
    ink = cat.ink
    p = cat.part("Ear", (side*.36, 1.28, 0), side=side)
    outline = [(-.327, .014), (.087, .32), (.102, .32), (.19, -.202)]
    face = [(-.264, .014), (.081, .274), (.155, -.186)]
    # The folded lip is visible from the reverse, above the round back of the head.
    cut(p, outline, -.029, .057, INK, side=side, edge=CARAMEL)
    cut(p, face, -.031, .061, ink.fur, side=side, edge=PARCHMENT)
    cut(p, [(-.129, .012), (.054, .167), (.125, -.078)], -.0327, .0029, ink.inner,
        edge=ink.low, side=side)
    cut(p, [(.054, .167), (.125, -.078), (.052, -.02)], -.034, .002,
        "dd6f65", side=side, edge="dd6f65")
    cut(p, [(-.006, .16), (.081, .274), (.101, .19), (.047, .206)], -.0333, .003,
        ink.light, edge=ink.light, side=side)
    line(p, [(.03, .239), (.081, .274), (.092, .219)], -.0343, .007, CREAM, side=side)
    cut(p, [(-.132, .106), (.081, .274), (.016, .137)], .0297, .0024,
        ink.light, side=side)
    cut(p, [(.019, .14), (.081, .274), (.122, .088)], .0296, .0028,
        ink.low, side=side, edge=ink.fur)
    line(p, [(.011, .14), (.081, .274)], .0334, .007, CREAM, side=side)
    if ink.green and side == 1:
        # A pair of short mint folds marks the second sheet in co-op.
        line(p, [(.073, .183), (.123, .201)], -.0363, .016, MINT)
        line(p, [(.081, .16), (.129, .176)], -.0368, .008, CREAM)


def _eye(cat: Cat, s: int) -> None:
    ink = cat.ink
    eye = cat.part("Eye", (s*.23, 1.05, -.05), side=s)
    mark(eye, 0, 0, -.0023, .045, .066, INK, n=20, depth=.004, edge=ink.shade)
    mark(eye, -.001, -.024, -.0037, .034, .033,
         "695135" if ink.green else "764236", n=14)
    mark(eye, -.001, .009, -.0048, .036, .049, "291e2d", n=16)
    mark(eye, -.012, .024, -.006, .0147, .0177, MILK, n=12)
    mark(eye, .018, -.024, -.0061, .006, .007, CREAM, n=8)
    if ink.green:
        corner(eye, -.016, -.037, -.0061, .0063, GOLD)
    brow = cat.part("Brow", (.238*s, 1.162, -.05), side=s)
    cut(brow, [(-.06, -.01), (-.025, .012), (.008, .017), (.053, .003), (.059, -.006),
               (.01, .002), (-.022, -.002), (-.055, -.018)],
        -.0014, .003, ink.shade, side=s, edge=ink.low)


def _forehead(p: Part, ink: Edition) -> None:
    for j in (-1, 0, 1):
        x = .119*j
        y = 1.416-.009*abs(j)
        low = y-.14+.021*abs(j)
        cut(p, [(x-.043, y), (x-.026, y-.062), (x+.006*j, low), (x+.046, y)],
            -.048, .003, ink.low, edge=ink.shade)
        cut(p, [(x+.006*j, low), (x+.046, y), (x+.016, y)],
            -.049, .002, tint(ink.low, .154, ink.fur), edge=ink.low)
    line(p, [(0, 1.451), (0, 1.1)], -.0494, .0136, ink.low)
    line(p, [(-.005, 1.448), (-.005, 1.1)], -.0501, .0049, ink.light)
    for s in (-1, 1):
        line(p, [(.276, 1.394), (.348, 1.36), (.423, 1.307)],
             -.0478, .0096, ink.light, side=s)
        cut(p, [(.501, 1.145), (.56, 1.123), (.566, 1.061), (.514, 1.095)],
            -.0476, .003, ink.low, side=s, edge=ink.low)
        cut(p, [(.517, 1.024), (.563, 1.056), (.566, 1.011), (.54, .997)],
            -.0478, .0028, ink.low, side=s, edge=ink.low)


def _muzzle(p: Part, ink: Edition) -> None:
    mark(p, 0, .888, -.0486, .394, .202, tint(ink.muzzle, .257, ink.low),
         n=40, depth=.003, edge=ink.low)
    mark(p, 0, .89, -.0498, .389, .199, ink.muzzle, n=40, depth=.0023, edge=PARCHMENT)
    # The vertical score does not cross the little black nose.
    line(p, [(0, 1.089), (0, .962)], -.0514, .011, tint(ink.muzzle, .342, CARAMEL))
    line(p, [(0, .882), (0, .708)], -.0516, .011, tint(ink.muzzle, .342, CARAMEL))
    line(p, [(-.005, .881), (-.005, .707)], -.0521, .003, CREAM)
    for s in (-1, 1):
        mark(p, s*.336, .944, -.0514, .078, .032, ink.blush, n=16, depth=.0027)
        for j in range(3):
            x = .313+j*.022
            line(p, [(x, .952), (x+.005, .937)], -.05294, .005,
                 tint(ink.blush, .364, CREAM), side=s)
        for j in range(2):
            y = .955-j*.071
            direction = 1 if not j else -1
            cut(p, [(.402, y-.011), (.402, y+.01), (.625, y+.011+direction*.032),
                    (.621, y-.005+direction*.032), (.522, y-.008+direction*.015)],
                -.0528, .0098, INK, side=s, edge=INK)
        for x, y in ((.156, .935), (.191, .917), (.151, .898)):
            mark(p, x*s, y, -.0515, .006, .005, CARAMEL, n=7)
    cut(p, [(-.057, .961), (-.049, .969), (.048, .969), (.057, .961),
            (.009, .908), (-.009, .908)], -.0563, .0076, INK, edge=CARAMEL)
    cut(p, [(-.048, .963), (.047, .963), (0, .931)],
        -.0572, .002, "72393e", edge=INK)
    line(p, [(-.038, .96), (-.013, .96)], -.0584, .0054, "f7b682")


def _mouth(cat: Cat) -> None:
    # A separate tongue lets the mouth open below the crease without flipping faces.
    p = cat.part("Lip", (0, .908, -.052))
    cut(p, [(-.049, -.01), (-.036, -.024), (-.021, -.031), (0, -.033),
            (.021, -.031), (.036, -.024), (.049, -.01),
            (.024, -.009), (0, -.006), (-.024, -.009)], -.0015, .003, INK, edge=INK)
    cut(p, [(-.026, -.021), (-.01, -.018), (.01, -.018), (.026, -.021),
            (.013, -.026), (-.013, -.026)], -.0023, .002, RED, edge=RED)
    mouth = cat.part("Mouth", (0, .908, -.052))
    cut(mouth, [(-.093, -.024), (-.085, -.009), (-.065, -.019), (-.045, -.021),
                (-.018, -.009), (-.008, .006), (.008, .006), (.018, -.009), (.045, -.021),
                (.065, -.019), (.085, -.009), (.093, -.024), (.067, -.036), (.042, -.037),
                (.014, -.025), (0, -.016), (-.014, -.025), (-.042, -.037), (-.067, -.036)],
        -.0041, .0037, INK, edge=INK)


def _reverse(p: Part, ink: Edition) -> None:
    # Continue the tabby stripes and diagonal folds on the unprinted reverse.
    for j in (-1, 0, 1):
        x = j*.139
        y = 1.439-abs(j)*.025
        cut(p, [(x-.043, y-.007), (x, y), (x+.041, y-.007),
                (x+.018*j, y-.137+abs(j)*.02)],
            .0456, .0022, ink.low, edge=ink.shade)
    line(p, [(0, 1.448), (0, .703)], .0488, .016, ink.low)
    line(p, [(.006, 1.447), (.006, .71)], .0497, .005, PARCHMENT)
    for s in (-1, 1):
        for j in range(2):
            y = 1.153-j*.12
            cut(p, [(.384, y-.022), (.54, y+.024), (.555, y-.028), (.487, y-.061)],
                .0456, .0024, ink.low, side=s, edge=ink.low)
        line(p, [(.11, .794), (.28, .852), (.469, .934)], .0477, .01,
             ink.light, side=s)
    if ink.green:
        corner(p, .282, 1.186, .049, .042, MINT)


def portrait(cat: Cat) -> None:
    ink = cat.ink
    p = cat.part("Head")
    mark(p, 0, 1.03, -CARD/2, .59, .441, INK, depth=CARD, n=52, edge=EDGE)
    mark(p, 0, 1.032, -.0461, .568, .422, ink.fur, depth=.0922, n=52, edge=ink.low)
    _forehead(p, ink)
    _muzzle(p, ink)
    _reverse(p, ink)
    for s in (-1, 1):
        _ear(cat, s)
        _eye(cat, s)
    _mouth(cat)
