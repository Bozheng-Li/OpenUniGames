"""Original die cuts for the folding desk, alignment flower and joint tabs."""
from __future__ import annotations

from math import cos, radians, sin

from PIL import Image, ImageDraw

from endpaper import BONE, GOLD, NAVY, RAND, RED, finish, sheet

CORK = "#9b5736"
WARM = "#e0b780"
PEACOCK = "#226369"


def deck(width: int, height: int, name: str) -> None:
    # Deckled corners, two register punches and the turned-up tip of the ticket.
    cut = min(36, int(height * .19))
    pts = [(1, 5), (40, 2), (width - 8, 1), (width - 1, 12),
           (width - 1, height - cut), (width - cut, height - 2), (1, height - 4)]
    pts.extend((RAND.randrange(0, 4), y) for y in range(height - 5, 6, -3))
    card = sheet((width, height), pts, BONE)
    draw = ImageDraw.Draw(card)
    draw.polygon([(width - cut - 2, height - 2), (width - cut - 1, height - cut - 1),
                  (width - 1, height - cut)], "#efcd89")
    draw.line([(width - cut - 4, height - 2), (width - cut - 3, height - cut - 3),
               (width - 2, height - cut - 3)], "#d4aa77", 2)
    mark = min(19, height // 15)
    for y in (height // 4, height * 3 // 4):
        draw.ellipse((-mark, y - mark, mark, y + mark), "#edc390")
        draw.ellipse((-mark + 2, y - mark + 2, mark - 2, y + mark - 2), (0, 0, 0, 0))
    for x in range(37, width - 34, 17):
        draw.line([(x, height - 15), (x + 9, height - 15)], "#d6b992", 2)
    draw.line([(27, 13), (27, height - 14)], "#e99177", 3)
    draw.line([(33, 13), (33, height - 14)], "#eebb99", 1)
    finish(card, name, .159)


def petal(mark: bool) -> None:
    pts = [(8, 22), (45, 14), (136, 5), (223, 14), (264, 20),
           (210, 174), (137, 193), (62, 175)]
    leaf = sheet((272, 200), pts, GOLD if mark else "#f9e5b4")
    draw = ImageDraw.Draw(leaf)
    draw.polygon([pts[0], pts[1], pts[2], (137, 59), (62, 175)],
                 "#ffeb76" if mark else "#fff4d4")
    draw.polygon([(138, 54), pts[3], pts[4], pts[5], pts[6]],
                 "#efa22c" if mark else "#ebcb88")
    draw.polygon([pts[0], pts[2], (137, 53)], BONE if not mark else "#fff198")
    draw.polygon([pts[4], pts[2], (137, 53)], "#ffda5e" if mark else "#fff0bd")
    draw.line([*pts, pts[0]], CORK if mark else "#d0a469", 3)
    for y in range(51, 164, 19):
        draw.line([(136, y), (136, y+9)], CORK if mark else "#cca260", 3)
    if mark:
        draw.polygon([(88, 81), (136, 111), (183, 81), (136, 156)], RED)
        draw.polygon([(136, 111), (183, 81), (136, 156)], "#ab321f")
        draw.line([(88, 79), (136, 109), (183, 79)], BONE, 4)
    else:
        draw.line([(107, 107), (136, 93), (165, 107)], "#c19062", 5)
        draw.line([(107, 111), (136, 97), (165, 111)], BONE, 3)
    finish(leaf, "Valley" if mark else "Ridge", .193, "Card")


def dot(color: str, name: str) -> None:
    paper = Image.new("RGBA", (152, 152))
    pen = ImageDraw.Draw(paper)
    for r, dx, dy, tint in [(67, 2, 6, CORK), (66, 0, 1, BONE), (59, 0, 0, color)]:
        angles = range(0, 360, 15)
        pts = [(76 + dx + r*cos(radians(a)), 76 + dy + r*sin(radians(a))) for a in angles]
        pen.polygon(pts, tint)
    for a in range(0, 360, 20):
        pen.arc((24, 24, 128, 128), a, a+8, BONE, 2)
    finish(paper, name, .21)


def rosette() -> None:
    card = Image.new("RGBA", (864, 864))
    pen = ImageDraw.Draw(card)
    for r, dy, tint in [(415, 9, CORK), (414, 6, "#efbc72"), (411, 0, BONE), (390, 0, "#e8b679"),
                        (387, 0, BONE), (369, 0, "#e5be8b"), (206, 0, "#c67f45"), (199, 0, BONE),
                        (171, 0, WARM), (167, 0, "#fff7d9")]:
        pen.ellipse((432-r, 432-r+dy, 432+r, 432+r+dy), tint)
    for a in range(0, 360, 3):
        ca, sa = cos(radians(a)), sin(radians(a))
        long_tick = a % 15 == 0
        p = 372 if long_tick else 376
        pen.line((432 + ca*p, 432 + sa*p, 432 + ca*385, 432 + sa*385), CORK, 3 if long_tick else 2)
    for a in range(0, 360, 10):
        pen.arc((247, 247, 617, 617), a, a + 4, CORK, 3)
    finish(card, "Wheel", .138)


def main() -> None:
    deck(848, 318, "CardStock")
    deck(1616, 178, "Slip")
    deck(960, 874, "Petition")
    rosette()
    petal(True)
    petal(False)
    for ink, name in [(RED, "RedPin"), (NAVY, "InkPin"), (PEACOCK, "GreenPin"), (GOLD, "Tack")]:
        dot(ink, name)


if __name__ == "__main__":
    main()
