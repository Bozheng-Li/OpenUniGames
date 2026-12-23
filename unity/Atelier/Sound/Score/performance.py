"""Meter-aware playing, score transcription and reproducible phrasing."""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from functools import lru_cache
from math import cos, pi, sin

import numpy as np

from resonators import HOME, RATE, REC, Voice

STEPS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
Expression = float | tuple[float, float]


@lru_cache(maxsize=256)
def pitch(name: str) -> int:
    result = re.fullmatch(r"([A-G])([b#]?)([0-8])", name)
    if result is None:
        raise ValueError(f"Expected a pitch such as F#4, got {name!r}")
    degree, accidental, octave = result.groups()
    return 12 * (1 + int(octave)) + STEPS[degree] + {"#": 1, "b": -1, "": 0}[accidental]


@dataclass(frozen=True, slots=True)
class Part:
    at: float
    key: int
    gate: float
    dynamics: float
    pan: float
    voice: Voice
    seed: int
    previous: float
    position: float


@dataclass(frozen=True, slots=True)
class Section:
    first: int
    name: str


@dataclass(frozen=True, slots=True)
class Passage:
    name: str
    grid: int
    bars: int
    seconds: float
    seed: int
    loop: bool
    target: float
    tail: float = 0.0
    onset: float = 0.0
    swing: float = 0.0
    breathe: float = 0.027

    @property
    def frames(self) -> int:
        return round((self.onset + self.seconds + self.tail) * RATE)


class Music:
    """Use eighth notes as units, except for one-shot cues (one unit = one second)."""

    def __init__(self, passage: Passage, shaping: tuple[float, ...] = ()) -> None:
        self.piece = passage
        self.rng = np.random.default_rng(REC["seed"] + passage.seed)
        self.parts: list[Part] = []
        self.sections: list[Section] = []
        self.grid = passage.grid
        self.bars = passage.bars
        self.length = passage.grid * passage.bars
        weights = []
        if shaping and len(shaping) != passage.bars:
            raise ValueError("One duration weight is required for every bar")
        for i in range(passage.bars):
            base = shaping[i] if shaping else 1
            breath = passage.breathe * (0.53 * sin(2 * pi * i / 8 + 0.132) + 0.47 * sin(2 * pi * i / 5 + 0.9))
            weights.append(base + breath)
        total = sum(weights)
        self.starts = np.cumsum([0] + [x * passage.seconds / total for x in weights], dtype=np.float64)
        self.starts[-1] = passage.seconds
        if not np.all(np.diff(self.starts) > 0):
            raise ValueError("Non-positive bar duration")

    def mark(self, bar: int, label: str) -> None:
        if not 0 <= bar < self.bars:
            raise ValueError("Section must start within the cue")
        self.sections.append(Section(bar, label))

    def time(self, tick: float) -> float:
        cycles, local = divmod(tick, self.length)
        i, beat = divmod(local, self.grid)
        i = int(i)
        seconds = self.starts[i + 1] - self.starts[i]
        swing = self.piece.swing * (1 - cos(pi * beat)) * 0.5
        micro = self.piece.breathe * 0.481 * sin(2 * pi * beat / self.grid)
        return float(
            self.piece.onset
            + cycles * self.piece.seconds
            + self.starts[i]
            + seconds * (beat + swing + micro) / self.grid
        )

    def note(
        self,
        voice: Voice,
        key: str | int,
        tick: float,
        hold: float,
        v: float,
        *,
        pan: float | None = None,
        delay: float = 0.0,
        spread: float = 0.007,
        link: float = 0.0,
    ) -> None:
        num = pitch(key) if isinstance(key, str) else key
        if not 24 <= num <= 96 or hold <= 0 or not 0 < v <= 1.35:
            raise ValueError((key, tick, hold, v))
        onset = self.time(tick) + delay - voice.lead
        duration = self.time(tick + hold) - self.time(tick)
        if spread:
            onset += np.clip(self.rng.normal(0, spread), -spread * 2, spread * 2)
        if not self.piece.loop:
            onset = max(0.0006, onset)
            if onset + duration > self.piece.frames / RATE:
                raise ValueError(f"Not enough tail at {tick}")
        if not -self.grid < tick < self.length:
            raise ValueError(f"Outside score at {tick}")
        stereo = voice.pan if pan is None else pan
        stereo += self.rng.normal(0, 0.019)
        dynamics = v * self.rng.uniform(0.954, 1.038)
        self.parts.append(
            Part(
                float(onset),
                num,
                duration,
                dynamics,
                float(np.clip(stereo, -0.82, 0.82)),
                voice,
                int(self.rng.integers(1, 2**31)),
                link,
                tick,
            )
        )

    def chord(
        self,
        voice: Voice,
        keys: str,
        tick: float,
        hold: float,
        v: float,
        *,
        roll: float = 0.018,
        pan: float | None = None,
        delay: float = 0.0,
    ) -> None:
        pitches = keys.split()
        base = voice.pan if pan is None else pan
        for i, key in enumerate(pitches):
            timing = roll * i + self.rng.normal(0, 0.0019)
            weight = 0.915 + 0.092 * (i + 1 == len(pitches))
            self.note(
                voice,
                key,
                tick,
                hold,
                v * weight,
                pan=base + (pitch(key) - 59) * 0.0071,
                delay=delay + timing,
                spread=0.0027,
            )

    def line(
        self,
        voice: Voice,
        bar: int,
        source: str,
        v: Expression,
        *,
        pan: float | None = None,
        gate: float = 0.887,
        legato: bool = False,
        delay: float = 0.0,
        transpose: int = 0,
        weight: float = 0.071,
    ) -> None:
        """A space is an eighth, :N changes length, ! accents, . shortens, ^ ties."""
        entries = source.strip().split("|")
        before = None
        for index, entry in enumerate(entries):
            beat = 0.0
            for tok in entry.split():
                spelling, _, duration = tok.partition(":")
                units = float(duration or 1)
                name = spelling.strip("!.^")
                if name == "-":
                    before = None
                    beat += units
                    continue
                key = pitch(name) + transpose
                ahead = (bar + index) * self.grid + beat
                progress = (index + beat / self.grid) / len(entries)
                vol = v[0] + (v[1] - v[0]) * progress if isinstance(v, tuple) else v
                dynamic = 1 + weight * sin(progress * pi) + (0.053 if beat == 0 else 0)
                duration_scale = 1.019 if "^" in spelling else 0.474 if "." in spelling else gate
                previous = before - key if legato and before is not None and abs(before - key) <= 6 else 0
                self.note(
                    voice,
                    key,
                    ahead,
                    units * duration_scale,
                    vol * dynamic * (1.105 if "!" in spelling else 1.0),
                    pan=pan,
                    delay=delay,
                    spread=0.009,
                    link=previous,
                )
                before = None if "." in spelling else key
                beat += units
            if abs(beat - self.grid) > 1.0e-5:
                raise ValueError(f"{self.piece.name}: {entry!r} at bar {bar + index + 1} has {beat}/{self.grid}")

    def gesture(
        self, bar: int, snippet: str, voice: Voice, v: float, *, pan: float | None = None, gate: float = 0.77
    ) -> None:
        """Free ornaments described by note@offset:length within a bar."""
        for token in snippet.split():
            name, _, start = token.partition("@")
            position, _, length = start.partition(":")
            self.note(voice, name, bar * self.grid + float(position), float(length or 1) * gate, v, pan=pan)

    def export(self) -> None:
        folder = HOME / "Notation"
        folder.mkdir(exist_ok=True)
        with (folder / f"{self.piece.name}.csv").open("w", encoding="utf8", newline="") as file:
            rows = csv.writer(file)
            rows.writerow(
                ["bar", "eighth", "sample", "seconds", "gate", "part", "key", "force", "pan", "tie", "seed"]
            )
            for part in sorted(self.parts, key=lambda p: p.at):
                tick = part.position % self.length
                sample = round(part.at * RATE) % self.piece.frames
                rows.writerow(
                    [
                        int(tick // self.grid) + 1,
                        round(tick % self.grid, 5),
                        sample,
                        round(sample / RATE, 6),
                        round(part.gate, 6),
                        part.voice.label,
                        part.key,
                        round(part.dynamics, 4),
                        round(part.pan, 4),
                        part.previous,
                        part.seed,
                    ]
                )
