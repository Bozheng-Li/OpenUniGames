"""Separate proof of the original B101 chapter with a full-height four-storey fanfold."""

from __future__ import annotations

from craft import CORE, CREAM, CUT, GOLD, KRAFT, PALE, TEAL, Book, Part, Vector
from east_binding import MASONRY, OPEN, SEA, STONE
from east_seminar_room import classroom
from east_seminar_stairs import (
    BUCKRAM,
    CELADON,
    CLEAR,
    LECTURE,
    LIMESTONE,
    RUSSET,
    SANDSTONE,
    SPINE,
    WOOD,
    entrance,
)
from east_seminar_upper import cassette
from joinery import SAND, SILL, arch, glass, wall
from lettering import capitals


def _tile(book: Book) -> None:
    p = book.part("SeatNumbers")
    for j in range(10):
        for i in range(14):
            color = ("ffe4b2", "f1c997", "ffdfaf", "f0c792")[(j * 53 + i * 31) % 4]
            p.slab(
                (-4.548 + i * 0.822, LECTURE - 0.004, -2.745 + j * 0.707),
                (0.815, 0.023, 0.7),
                color,
                "Kraft",
                SILL,
            )
    for x in (-3.32, -0.882, 0.882, 3.32):
        p.slab((x, LECTURE + 0.011, -0.033), (0.035, 0.009, 5.701), CREAM, "Card", CORE)
    for i in (-1, 1):
        for j in range(3):
            q = (i * 0.362, LECTURE + 0.016, -2.363 + j * 0.381)
            p.disc(q, 0.044, 0.014, TEAL, "Card", 8)
        for k in range(6):
            x = -4.621 + 0.353 * k
            z = -0.403 + 0.475 * i
            p.slab((x, LECTURE + 0.011, z), (0.193, 0.009, 0.024), SANDSTONE, "Kraft")


def _bay(
    p: Part, x: float, w: float, seed: int, *, z: float = 0, sill: float = 0.707, back: str = CELADON
) -> None:
    # Wall construction terminates just below the ceiling to keep the opening cover free.
    high = CLEAR - 0.124
    top = 2.561
    wall(p, x, sill / 2, z, w + 0.012, sill, 0.176, LIMESTONE, "Card", SILL, back)
    wall(p, x, high / 2 + top / 2, z, w + 0.011, high - top, 0.174, PALE, "Card", CORE, CREAM)
    glass(
        p,
        w - 0.117,
        top - sill,
        x,
        (sill + top) / 2,
        z + 0.013,
        seed,
        max(2, round(w / 0.563)),
        True,
        timber=BUCKRAM,
        clear=True,
        open_height=0.792,
    )
    wall(p, x - w / 2, high / 2, z - 0.037, 0.127, high, 0.222, CUT, "Card", SILL, STONE)
    wall(p, x, 0.113, z - 0.043, w + 0.029, 0.081, 0.214, CREAM, "Card", CORE)
    wall(p, x, 0.188, z - 0.033, w, 0.027, 0.17, SANDSTONE, "Kraft")
    for sign in (-1, 1):
        wall(p, x + sign * 0.414 * w, 0.377, z - 0.014, 0.017, 0.301, 0.047, MASONRY, "Kraft")


def _sides(book: Book) -> None:
    for sign, x in ((-1, -4.976), (1, 6.568)):
        p = book.part("WestLights" if sign == -1 else "EastLights", (x, LECTURE, 0), (0, -90 * sign, 0))
        if sign == -1:
            pairs = ((-3.094, -1.451), (0.651, 2.364), (2.364, 4.001))
        else:
            pairs = ((-3.094, -1.537), (-1.537, 0.535), (0.535, 2.364), (2.364, 4.001))
        for k, (z1, z2) in enumerate(pairs):
            mid = (z1 + z2) * 0.5
            _bay(p, mid * sign, z2 - z1, k + 14, back=SAND)
            # The bay runs from the outside sill at -.043 to +.185 inside.
            book.block((x-sign*.071, LECTURE, mid), .228, z2 - z1, CLEAR - .114)
        if sign > 0:
            # The high light at the landing traces the stair, without a low return over the last tread.
            for j in range(4):
                x0 = -0.791 + j * 0.842
                wall(p, x0, 2.827, -0.064, 0.561, 0.069, 0.08, BUCKRAM)
    p = book.part("RearGallery", (0.821, LECTURE, 4.017), (0, 180, 0))
    for j in range(8):
        _bay(p, (j - 3.5) * 1.451, 1.451, j * 12, sill=0.871)
    book.block((0.821, LECTURE, 3.946), 11.75, .228, CLEAR - 0.128)
    p = book.part("SideDoor", (-5.03, LECTURE, -0.4), (0, 90, 0))
    arch(p, 1.993, 2.639, 0.012, -0.154, PALE, BUCKRAM)
    wall(p, 0, 2.976, -0.179, 2.282, 0.308, 0.271, TEAL, "Kraft", CORE)
    capitals(p, "B 101", (0, 2.976, -0.213), 0.193, PALE)
    for side in (-1, 1):
        z = -0.4 + side * 1.017
        a = book.part(f"SideFold{side}", (-5.01, LECTURE, z), (0, 90, 0))
        wall(a, 0, 1.216, 0.016, 0.069, 2.431, 0.853, RUSSET, "Card", TEAL)
        a.slab((side * 0.038, 1.64, 0.416), (0.024, 1.204, 0.624), SEA, "Frost", SILL)
        a.rod((side * 0.061, 0.952, 0.653), (side * 0.061, 1.251, 0.653), 0.034, GOLD, "Gold", 7)
        book.block((-4.588, LECTURE, z), 0.883, 0.147, 2.431)


def passage_fittings(book: Book, x: float, a: float, b: float) -> None:
    # Each glass sill extends into the corridor on the same side as its glazing.
    face = "West" if x < 0 else "East"
    for i, (low, high) in enumerate(((-3.133, a), (b, 2.368))):
        if high-low >= .177:
            book.part(f"Wall_{face}Sill{i}", (x-.052, LECTURE+.868, (low+high)/2),
                      role="Wall", extents=(.194, .073, high-low-.022, 0))
    for i, edge in enumerate((a, b)):
        book.part(f"Wall_{face}Jamb{i}", (x-.02, LECTURE-.0025, edge),
                  role="Wall", extents=(.159, 2.485, .119, 0))


def _partitions(book: Book) -> None:
    p = book.part("Passage")
    for sign, x in ((-1, -3.657), (1, 4.163)):
        p.local((x, LECTURE, 0), (0, 90, 0))
        a, b = (-1.379, 0.579) if sign < 0 else (-3.027, -1.112)
        for low, high in ((-3.133, a), (b, 2.368)):
            if high - low < 0.177:
                continue
            w = high - low
            mid = (low + high) / 2
            wall(p, -mid, 0.474, 0, w, 0.931, 0.141, CELADON, "Card", CORE, CREAM)
            wall(p, -mid, 2.692, 0, w, 0.893, 0.132, LIMESTONE, "Card", SILL, CREAM)
            glass(p, w - 0.061, 1.303, -mid, 1.589, 0, 29, 3, clear=True)
            for j in range(2):
                wall(p, -mid, 0.161 + 0.059 * j, -0.013, w, 0.02, 0.028, TEAL, "Card", TEAL)
            book.block((x, LECTURE, mid), 0.139, w, 3.066)
        wall(p, -(a + b) * 0.5, 2.796, 0, b - a, 0.66, 0.155, PALE)
        for k in (a, b):
            wall(p, -k, 1.24, -0.02, 0.119, 2.485, 0.159, WOOD, "Kraft", CORE)
        passage_fittings(book, x, a, b)
        capitals(p, "101", (-(a + b) * 0.5, 2.768, -0.041), 0.209, TEAL)
    p.local()
    book.block((4.547, LECTURE, 0.439), 0.139, 4.035, CLEAR, role="Pavilion")


def _entry(book: Book, lid: Part) -> None:
    p = book.part("HibiscusBalcony", Vector((0.821, LECTURE, -3.108)) - SPINE, parent=lid)
    # The lettered arch and the entire window curtain open on the ceiling hinge.
    for x0, x1 in ((-4.978, -3.147), (-3.147, -1.181), (1.181, 2.929), (2.929, 4.782), (4.782, 6.561)):
        x = (x0 + x1) * 0.5 - 0.821
        _bay(p, x, x1 - x0, round(x * 23), z=0.014, sill=0.843)
    for a, b in ((-4.99, -1.129), (1.129, 6.545)):
        book.block(((a + b) * 0.5, LECTURE, -3.125), b - a, 0.134, CLEAR - 0.124)
    p = book.part("FrontPortico", Vector((0, LECTURE, -3.223)) - SPINE, parent=lid)
    arch(p, OPEN * 2, 2.61, 0.012, -0.122, CREAM, WOOD)
    wall(p, 0, 2.853, -0.196, 2.751, 0.481, 0.253, SILL, "Kraft", CORE)
    wall(p, 0, 2.858, -0.224, 2.683, 0.411, 0.084, BUCKRAM, "Card", SILL)
    capitals(p, "B 101", (0, 2.858, -0.273), 0.274, CREAM)
    p.slab((0, 3.183, -0.727), (3.591, 0.074, 1.493), SEA, "Frost", KRAFT)
    for k in range(13):
        x = (k - 6) * 0.294
        p.beam((x, 3.2, -0.019), (x, 3.183, -1.484), 0.056, CUT)
    p.slab((0, 3.147, -1.442), (3.641, 0.087, 0.112), STONE, "Card", SILL)
    for sign in (-1, 1):
        p.beam((sign * 1.584, 2.592, 0.132), (sign * 1.584, 3.141, -1.377), 0.051, TEAL)
        p.slab((sign * 1.136, 1.196, 0.564), (0.071, 2.391, 0.811), PALE, "Card", RUSSET)
        p.slab((sign * 1.089, 1.589, 0.561), (0.023, 1.16, 0.686), SEA, "Frost", CORE)
        p.rod((sign * 1.058, 0.902, 0.731), (sign * 1.058, 1.201, 0.731), 0.039, GOLD, "Gold", 7)
        p.oval((sign * 1.216, 2.857, -0.245), 0.049, 0.049, 0.043, GOLD, "Gold", 7)


def make() -> None:
    book = Book("SeminarBlock")
    entrance(book)
    _tile(book)
    _sides(book)
    _partitions(book)
    _entry(book, cassette(book))
    classroom(book)
    book.save()
