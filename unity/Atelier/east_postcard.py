"""A five-register paper panorama for the ending letter and the eleven chapter bookmarks."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from craft import Book, Part
from east_post_cutouts import east_gate, flight, halls, pyramid
from east_post_lakes import ink_lake, moon_bay, pigeon, promenade
from east_post_seasons import blossom, clock, ginkgo, sunflowers
from east_post_towers import crescent, innovation, library, teaching


@dataclass(frozen=True, slots=True)
class Cut:
    """A stand-alone silhouette. Draw with cut.draw(book.part(cut.name, cut.at))."""

    name: str
    layer: int
    x: float
    draw: Callable[[Part], None]

    @property
    def at(self) -> tuple[float, float, float]:
        return self.x, 0, DEPTH[self.layer]


DEPTH = (-0.203, -0.643, -1.041, -1.438, -1.814)
CUTS = (
    Cut("FieldHouse", 0, -6.043, halls),
    Cut("TeachingB", 0, -3.476, teaching),
    Cut("Assembly", 0, 0, crescent),
    Cut("Innovation", 0, 3.466, innovation),
    Cut("Library", 0, 6.041, library),
    Cut("Blossom", 1, -4.719, blossom),
    Cut("PigeonCourt", 1, -2.695, pigeon),
    Cut("GlassPyramid", 1, 1.466, pyramid),
    Cut("GinkgoWalk", 1, 4.913, ginkgo),
    Cut("FlowerClock", 2, -5.987, clock),
    Cut("SunField", 2, -3.964, sunflowers),
    Cut("FlightGate", 2, 0, flight),
    Cut("EastGate", 2, 6.042, east_gate),
    Cut("InkLake", 3, -2.661, ink_lake),
    Cut("MoonBay", 3, 2.661, moon_bay),
    Cut("Promenade", 4, 0, promenade),
)


def make() -> None:
    book = Book("LetterCity")
    for cut in CUTS:
        cut.draw(book.part(cut.name, cut.at))
    book.save()
