"""Shared survey and folds for the two banks and the garden road entrance."""

from __future__ import annotations

import json
from pathlib import Path

from craft import Part, Vector, tint

HERE = Path(__file__).resolve().parent
PLAN = json.loads((HERE / "bank.json").read_text())
SIZE = json.loads((HERE.parent / "Assets" / "Resources" / "Measurements.json").read_text())

IVORY = "ffefd7"
FLAX = "e2b77f"
INK = "26455a"
MOSS = "32776d"
BRICK = "b24634"
OXIDE = "86442c"
WARM = "ffd691"
BRASS = "f6b854"


def leaf(p: Part, root: Vector, tip: Vector, half: Vector, ridge: Vector, c: str) -> None:
    """Fold both faces at the midrib. The colour break survives distant views."""
    mid = root.lerp(tip, 0.51)
    for side, color in [(1, c), (-1, tint(c, 0.20, INK))]:
        wing = mid + side * half
        for a, b in ((root, wing), (wing, tip)):
            outline = [a, b, mid + ridge]
            if side < 0:
                outline.reverse()
            p.face(outline, color, "Leaf")
