"""Build a separate, full-height edition without modifying the playable Library."""
from __future__ import annotations

from craft import Book, Part, Vector, X, Y, Z, CORE, CREAM, CUT, GOLD, KRAFT, TEAL
from library import BAY, LINTEL, SPINE, at, foyer, reading_room
from north_library_panels import BIND, BRASS, PAPER, PEACH, curved_stacks, upper_ranges, west_facade
from north_library_roof import floors, roof
from north_library_stair import rotunda
from north_life import _press
from north_stock import AVATAR, CHAIR, DOOR, STOREY


def _spine(book: Book) -> Part:
    """Return the counter-rotating upper drawing frame at the original paper origin.

    In Unity, UpperFold.localRotation = Quaternion.Inverse(ReadingCover.localRotation)
    keeps the upper rooms upright whether the pivot is north or south of the hall.
    """
    hinge = book.part("ReadingCover", SPINE)
    joint = book.part("UpperFold", -Z*SPINE.z, parent=hinge)
    upper = book.part("ReadingOrder", -Y*LINTEL, parent=joint)
    links = book.part("GalleryBraces", -SPINE, parent=hinge)
    shoes = book.part("ReadingSockets")
    for side in (-1, 1):
        x = side*3.544
        links.slab((x, LINTEL-.121, .035), (.205, .112, 8.321), BIND, "Card", PEACH)
        links.slab((x, LINTEL-.193, .035), (.079, .032, 8.166), BRASS, "Gold")
        for z in (-4.131, 0, 4.24):
            q = Vector((x, LINTEL, z))
            links.rod(q-X*.144, q+X*.144, .099, CREAM, "Card", 9)
            links.rod(q-X*.159, q+X*.159, .058, GOLD, "Gold", 9)
            if z:
                shoes.slab(q-Y*.146, (.289, .137, .304), PAPER, "Card", CORE)
                shoes.slab(q-Y*.233, (.311, .056, .319), TEAL)
                shoes.slab(q-Y*1.466, (.151, 2.514, .167), CREAM, "Card", PEACH)
                shoes.slab(q-Y*2.556, (.215, .412, .262), BIND)
                book.block((x, .104, z), .177, .194, 2.759, role="Trunk")
                links.rod(q-X*.108, q+X*.108, .158, PEACH, "Card", 10)
                links.rod(q-X*.137, q+X*.137, .068, GOLD, "Gold", 8)
            else:
                upper.slab(q-Y*.027, (.389, .163, .477), PAPER, "Card", CORE)
    return upper


def _fittings(book: Book, upper: Part) -> None:
    """Preserve every shelf, snow page, desk, stair, plate and light pivot."""
    # The foyer generator measures its raised front against SPINE. Compensating
    # this translation lets it ride the upright carrier in either direction.
    rail = book.part("VestibuleCarrier", SPINE, parent=upper)
    foyer(book, rail)
    reading_room(book)
    parts = {p.name: p for p in book.parts}
    # Keep the under-stair blocker inside both ramp edges by at least a body radius.
    skirt = next(p for p in book.parts if p.role == "Pavilion")
    w, h, _, lift = skirt.extents
    skirt.extents = (w, h, 4.228, lift)
    # Settle the row of brass joints into the end brackets at the north edge.
    door = parts["FrontDoors"]
    door.vertices = [(x*.918 if z > -.111 else x, z, y) for x, z, y in door.vertices]
    door.lookup.clear()
    # The antique stool has a 0.614 seat. Shorten its legs to the measured height.
    for i in range(2):
        chair = parts[f"WoodChair{i}"]
        scale = CHAIR/.614
        chair.vertices = [(x, z, y*scale if y < .614 else y-.614+CHAIR)
                          for x, z, y in chair.vertices]
        chair.lookup.clear()
    # A shorter cable keeps the central lantern above the through aisle.
    for i in range(7):
        pendant = parts[f"ReadingStar{i}"]
        # ReadingOrder is at the world origin while closed. Keep the light offsets.
        pendant.parent = upper
        if i == 3:
            pendant.vertices = [(x, z, y*.271) for x, z, y in pendant.vertices]
        else:
            pendant.vertices = [(x, z, y*.67 if y > -.302 else y+.302*.33)
                                for x, z, y in pendant.vertices]
        pendant.lookup.clear()
    truss = book.part("LampRail", parent=upper)
    truss.slab((0, 2.748, 2.207), (13.968, .098, .103), BIND, "Card", PEACH)
    truss.slab((0, 2.693, 2.207), (13.987, .022, .073), BRASS, "Gold")
    for side in (-1, 1):
        # Both hangers reach the rear deck beyond the open mezzanine stairwell.
        x = side*6.869
        truss.slab((x, 2.604, 2.207), (.223, .332, .289), CREAM, "Card", CORE)
        truss.slab((x, 2.741, 3.021), (.264, .108, .249), BRASS, "Gold", CORE)
        truss.beam((x, 2.728, 2.207), (x, 2.728, 3.021), .099, BRASS, "Gold")
        truss.beam((x, 2.511, 2.261), (x, 2.719, 3.021), .071, BRASS, "Gold")
        for z, y in ((2.207, 2.511), (3.021, 2.726)):
            q = Vector((x, y, z))
            truss.rod(q-X*.152, q+X*.152, .041, GOLD, "Gold", 8)
    for i in range(7):
        q = parts[f"ReadingStar{i}"].matrix.translation
        truss.beam((q.x, 2.758, 2.207), (q.x, 2.758, q.z), .082, BIND)
        truss.rod(q-Y*.013, q+Y*.076, .079, BIND, "Card", 9)
        truss.rod(q+Y*.061, q+Y*.105, .117, BRASS, "Gold", 9)
    front = book.part("ClockVeranda", parent=upper)
    for k in range(-5, 5):
        if k in (-1, 0):
            continue
        q = at((k+.5)*BAY, LINTEL-.173, -.199)
        front.disc(q, .074, .071, BIND, n=8)
        front.disc(q-Y*.068, .057, .014, "ffe79e", "Lamplight", 8)
    for s in (-1, 1):
        q = at(s*BAY, .136, -.333)
        front.slab(q+Y*.173, (.254, .353, .251), PAPER, "Card", PEACH)
        front.slab(q+Y*.335, (.273, .053, .257), GOLD, "Gold", KRAFT)
        front.slab(q+Y*2.439, (.276, .112, .266), CREAM, "Card", CORE)
    front.slab((0, 2.453, -3.86), (3.177, .025, .082), GOLD, "Gold", CUT)


def make() -> None:
    if not AVATAR < DOOR < min(STOREY, LINTEL):
        raise ValueError("Check the five-storey library gauge")
    book = Book("ReadingHall")
    upper = _spine(book)
    _fittings(book, upper)
    floors(book, upper)
    curved_stacks(book, upper)
    upper_ranges(book, upper)
    west_facade(book, upper)
    rotunda(book, upper)
    roof(book, upper)
    _press(book)
