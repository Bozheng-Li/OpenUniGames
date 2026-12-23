"""Assemble the six independent sports inserts and their world-space place cards."""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass

from playing_courts import skate_court, sky_tennis
from playing_entries import exercise_row, garage_one, gate_four
from playing_pitch import first_pitch
from playing_stock import HERE


@dataclass(frozen=True, slots=True)
class Place:
    key: str
    label: str
    centre: tuple[float, float]
    front: tuple[float, float]
    width: float
    depth: float
    build: Callable[[], None]


import json as _json
from pathlib import Path as _LabelPath

_labels = _json.loads(_LabelPath(__file__).with_suffix(".zh.json").read_text(encoding="utf-8"))

PLACES = (
    Place("FirstPitch", _labels["label_1"], (-78.5, 37.5), (-74.91, 46.26), 21.0, 15.0, first_pitch),
    Place("SkyTennis", _labels["label_2"], (-94.15, 60.7), (-94.15, 52.43), 4.5, 14.6, sky_tennis),
    Place("SkateCourt", _labels["label_3"], (-94.15, 37.5), (-94.15, 44.96), 4.5, 13.0, skate_court),
    Place("GateFour", _labels["label_4"], (-66.3, 99.3), (-66.3, 97.34), 7.6, 2.0, gate_four),
    Place("GarageOne", _labels["label_5"], (-24.725, 88.5), (-24.725, 84.82), 4.35, 5.7, garage_one),
    Place("ExerciseRow", _labels["label_6"], (-85.1, 96.825), (-85.1, 94.87), 7.8, 2.85, exercise_row),
)


def make() -> None:
    sites = []
    origins = {}
    for site in PLACES:
        site.build()
        origins[site.key] = site.centre
        sites.append(
            {
                "id": site.key,
                "label": site.label,
                "centre": site.centre,
                "front": site.front,
                "width": site.width,
                "depth": site.depth,
            }
        )
    (HERE / "playing.json").write_text(
        json.dumps({"origins": origins, "places": sites}, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
    )
