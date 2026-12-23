"""PocketDistricts. Each named cut on the press sheet is a detachable map entry."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import east_album_arch as arch
import east_album_garden as garden
import east_album_halls as halls
import east_album_north as north
import east_album_south as south
import east_album_sport as sport
import east_album_teaching as teaching
import east_album_welcome as welcome
import east_album_west as west
from craft import ATLAS, Book, Part
from east_album_stock import DENIM, TURQUOISE, fit_sheet
from east_post_stock import BRICK, FLAME, JADE, MANGO, NAVY, RED, WINE


@dataclass(frozen=True, slots=True)
class Pocket:
    """One upright print with no child object. Use the local origin as a horizontal fold."""

    identifier: str
    draw: Callable[[Part], None]
    rake: float
    rise: float
    spine: str
    depth: float = 0.421


PAGES = (
    Pocket("ForeignLanguages", south.languages, -0.311, 0.258, RED),
    Pocket("International", south.international, -0.367, 0.304, DENIM),
    Pocket("Design", south.design, 0.313, 0.319, FLAME),
    Pocket("Oriental", south.oriental, -0.298, 0.299, WINE),
    Pocket("Computing", south.computing, -0.344, 0.311, TURQUOISE),
    Pocket("Electronics", south.electronics, 0.351, 0.312, NAVY),
    Pocket("Food", south.food, 0.307, 0.292, MANGO),
    Pocket("Environment", south.environment, -0.373, 0.312, JADE),
    Pocket("TeachingA", teaching.teaching_a, 0.337, 0.277, TURQUOISE),
    Pocket("TeachingC", teaching.teaching_c, 0.373, 0.314, BRICK),
    Pocket("TeachingD", teaching.teaching_d, 0.462, 0.341, JADE),
    Pocket("TeachingE", teaching.teaching_e, -0.381, 0.281, BRICK),
    Pocket("TeachingF", teaching.teaching_f, 0.477, 0.343, WINE),
    Pocket("Digital", halls.digital, 0.278, 0.314, DENIM),
    Pocket("Humanities", halls.humanities, 0.493, 0.316, BRICK),
    Pocket("Conference", halls.conference, 0.317, 0.407, NAVY),
    Pocket("NorthGate", welcome.north_gate, -0.221, 0.374, BRICK),
    Pocket("Qingfeng", welcome.qingfeng, -0.358, 0.381, FLAME),
    Pocket("Xingyun", welcome.xingyun, 0.331, 0.363, NAVY),
    Pocket("Clinic", north.clinic, 0.312, 0.333, JADE),
    Pocket("Activities", north.activities, 0.276, 0.317, WINE),
    Pocket("Jinsha", north.jinsha, -0.214, 0.394, BRICK, 0.375),
    Pocket("Qianjiang", north.qianjiang, 0.371, 0.423, NAVY, 0.375),
    Pocket("Economy", west.economy, 0.362, 0.332, TURQUOISE),
    Pocket("Business", west.business, 0.332, 0.309, BRICK),
    Pocket("Swimming", sport.swimming, 0.316, 0.379, DENIM),
    Pocket("FieldTwo", sport.field_two, 0.083, 0.826, BRICK, 0.263),
    Pocket("SouthSports", sport.south_sports, 0.196, 0.811, FLAME, 0.352),
    Pocket("NorthSports", sport.north_sports, 0.187, 0.874, JADE, 0.319),
    Pocket("MoonBay", garden.moon_bay, -0.144, 0.591, TURQUOISE, 0.369),
    Pocket("YouthSquare", garden.youth_square, 0.077, 0.701, BRICK, 0.284),
    Pocket("Chulan", arch.chulan, -0.141, 0.473, JADE, 0.388),
    Pocket("EastGate", arch.east_gate, 0.249, 0.259, WINE, 0.522),
)


def make() -> None:
    book = Book("PocketDistricts")
    assert [place["id"] for place in ATLAS["places"]] == [cut.identifier for cut in PAGES]
    for i, item in enumerate(PAGES):
        x, y = (i % 6 - 2.5) * 3.78, (2 - i // 6) * 3.722 - 1.41
        page = book.part(item.identifier, (x, y, 0))
        item.draw(page)
        fit_sheet(page, item.rake, item.rise, item.depth, item.spine)
    book.save()
