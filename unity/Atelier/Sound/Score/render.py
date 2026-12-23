"""Render a cue or the entire set, serially. Run --verify for a clean reprint."""

from __future__ import annotations

import argparse
import filecmp
from collections.abc import Callable
from dataclasses import dataclass

from autumn import autumn
from bookends import finale, theme
from console import mix
from performance import Music
from postmarks import flower, leaf, snow, sun
from resonators import HOME
from spring import spring
from summer import summer
from winter import winter


@dataclass(frozen=True, slots=True)
class Cue:
    build: Callable[[], Music]
    title: str
    meter: str
    pulse: str
    bpm: int
    use: str
    gain: str
    stages: tuple[int, ...] = ()


import json as _json
from pathlib import Path as _LabelPath

_labels = _json.loads(_LabelPath(__file__).with_suffix(".zh.json").read_text(encoding="utf-8"))

LIBRARY = {
    "Theme": Cue(theme, _labels["label_1"], "4/4", "quarter", 80, "cover", "music_gain"),
    "Spring": Cue(spring, _labels["label_2"], "6/8", "dotted-quarter", 64, "stage", "music_gain", (0, 1, 2, 3)),
    "Summer": Cue(summer, _labels["label_3"], "4/4", "quarter", 100, "stage", "music_gain", (4, 5, 6)),
    "Autumn": Cue(autumn, _labels["label_4"], "3/4", "quarter", 72, "stage", "music_gain", (7, 8, 9)),
    "Winter": Cue(winter, _labels["label_5"], "4/4", "quarter", 60, "stage", "music_gain", (10, 11)),
    "Finale": Cue(finale, _labels["label_6"], "4/4", "quarter", 80, "firstCompletion", "ending_gain", (11, 12)),
    "StampSpring": Cue(flower, _labels["label_7"], "free", "seconds", 0, "gainStamp", "stamp_gain", (1, 2)),
    "StampSummer": Cue(sun, _labels["label_8"], "free", "seconds", 0, "gainStamp", "stamp_gain", (6, 7)),
    "StampAutumn": Cue(leaf, _labels["label_9"], "free", "seconds", 0, "gainStamp", "stamp_gain", (8, 9)),
    "StampWinter": Cue(snow, _labels["label_10"], "free", "seconds", 0, "gainStamp", "stamp_gain", (10, 11)),
}


def reprint(name: str, *, draft: bool = False, verify: bool = False) -> None:
    song = LIBRARY[name].build()
    if name != song.piece.name:
        raise ValueError(f"Wrong builder for {name}")
    mix(song, draft=draft or verify)
    if verify:
        source = HOME / "Audio" / f"{name}.wav"
        proof = HOME / "Drafts" / source.name
        if not filecmp.cmp(source, proof, shallow=False):
            raise ValueError(f"{proof.name} has changed against Audio")
        print("Matched", name, flush=True)


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("cues", nargs="*", metavar="CUE", help="defaults to all: " + ", ".join(LIBRARY))
    options = cli.add_mutually_exclusive_group()
    options.add_argument("--draft", action="store_true", help="print into Drafts, preserving Audio and Notation")
    options.add_argument(
        "--verify", action="store_true", help="reprint in Drafts and compare each WAV byte for byte"
    )
    args = cli.parse_args()
    unknown = set(args.cues).difference(LIBRARY)
    if unknown:
        cli.error("Unknown cues: " + ", ".join(sorted(unknown)))
    for name in args.cues or LIBRARY:
        reprint(name, draft=args.draft, verify=args.verify)


if __name__ == "__main__":
    main()
