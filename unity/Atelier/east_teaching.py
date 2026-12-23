"""Bind the eight separately editable east-campus documents."""

from __future__ import annotations

from east_binding import PLOTS
from east_conference import conference
from east_digital import digital
from east_evening import evening
from east_faculty import faculty
from east_humanities import humanities
from east_law import law
from east_public import public
from east_river import river

_BUILDERS = {
    "TeachingA": river,
    "TeachingC": evening,
    "TeachingD": public,
    "TeachingE": faculty,
    "TeachingF": law,
    "Digital": digital,
    "Humanities": humanities,
    "Conference": conference,
}


def make() -> None:
    """Print all eight books without assigning a builder by the position of a JSON entry."""
    titles = {survey.title for survey in PLOTS}
    if titles != _BUILDERS.keys() or len(titles) != len(PLOTS):
        raise ValueError("Each east-bank maker needs exactly one survey")
    for survey in PLOTS:
        _BUILDERS[survey.title](survey)
