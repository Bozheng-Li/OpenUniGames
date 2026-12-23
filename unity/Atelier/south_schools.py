"""Save the eight independent south-campus Blender masters and press their folios.

From the Foldbook project directory run
blender -b --factory-startup --python-exit-code 1 -P Atelier/make.py -- south_schools
"""

from __future__ import annotations

import json
from pathlib import Path

from mathutils import Vector

from south_east import computing, electronics, environment, food
from south_west import design, foreign_languages, international, oriental

MANIFEST = Path(__file__).resolve().with_name("south_sites.json")


def make() -> None:
    """Refuse to print a building whose cut hinges or access points have drifted."""
    sites = json.loads(MANIFEST.read_text(encoding="utf8"))
    factories = (foreign_languages, international, design, oriental, computing, electronics, food, environment)
    for site, create in zip(sites, factories, strict=True):
        book = create()
        if book.name != site["id"] or len(site["features"]) < 3:
            raise ValueError(f"Missing site record for {book.name}")
        if (site["floors"] == 5) != ("UpperFold" in book.names):
            raise ValueError(f"Incorrect hinge count on {book.name}")
        for key, tag in (("Entrance", "door"), ("Sign", "sign")):
            p = next(part for part in book.parts if part.name == key)
            transform = p.matrix
            while p.parent:
                p = p.parent
                transform = p.matrix @ transform
            if (transform.translation - Vector(site[tag])).length > 0.001:
                raise ValueError(f"{key} changed on {book.name}. Update the measured site placement.")
        book.save()
