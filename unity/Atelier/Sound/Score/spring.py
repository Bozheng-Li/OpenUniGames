"""48 bars in six. A gate opening, a glass courtyard and two oars on the ink lake."""

from __future__ import annotations

from harmony import (
    A7,
    A9,
    A_C,
    B7,
    C6,
    C9,
    C_D,
    C_E,
    C_G,
    D7,
    D_F,
    E9,
    E_B,
    E_D,
    G6,
    G9,
    G_B,
    G_D,
    B,
    C,
    Dsus,
    E,
    F,
    Fh,
)
from performance import Music, Passage
from resonators import BASS, BRUSH, CELLO, CHIME, GUITAR, KEYS, MARIMBA, PIPE, REC, SHAKE, TAP, VIOLA

CHANGES = (
    G6,
    C9,
    G_B,
    Dsus,
    E9,
    B,
    A9,
    D7,
    G9,
    D_F,
    E,
    C,
    C_E,
    A_C,
    D7,
    G6,
    E9,
    E_D,
    C,
    G_B,
    A9,
    E_B,
    Fh,
    B7,
    E9,
    G_D,
    C,
    C_E,
    F,
    C_G,
    Dsus,
    D7,
    G6,
    C6,
    G_B,
    B7,
    E9,
    A7,
    Dsus,
    D7,
    G_B,
    C,
    E9,
    E_D,
    A9,
    C_D,
    G6,
    Dsus,
)

# Tick, string, stress, how long the note is allowed to ring in eighth notes.
ROLL = (
    (0.026, 1, 0.96, 2.6),
    (1.03, 3, 0.81, 1.7),
    (2.04, 4, 0.709, 1.8),
    (3.013, 2, 1, 2.73),
    (5.073, 3, 0.761, 1.9),
)
SKIP = (
    (0.063, 1, 0.87, 2.8),
    (1.91, 3, 0.91, 1.7),
    (3.054, 4, 0.87, 1.92),
    (4.054, 3, 0.699, 1.54),
    (5.01, 2, 0.759, 1.23),
)
HOLD = ((0.042, 1, 0.957, 3.57), (1.1, 2, 0.819, 3.71), (3.067, 4, 0.864, 2.53), (3.29, 3, 0.642, 1.81))
LIFT = (
    (0.009, 1, 1.009, 2.17),
    (1.062, 2, 0.887, 2.013),
    (2.107, 3, 0.793, 1.763),
    (3.073, 4, 0.941, 1.913),
    (4.086, 5, 0.693, 1.671),
    (5.03, 3, 0.713, 1.179),
)
BANK = ((0.039, 1, 0.84, 4.68), (2.037, 3, 0.804, 3.03), (2.171, 4, 0.71, 2.76))
BREATH = ((0.03, 1, 1, 3.61), (3.081, 3, 0.759, 1.847))
LOW = ((0.059, 1, 0.837, 3.32), (1.017, 2, 0.703, 1.71), (3.02, 3, 0.783, 2.15), (4.136, 2, 0.591, 2.04))
FINGERS = (
    HOLD,
    SKIP,
    ROLL,
    BANK,
    ROLL,
    LOW,
    SKIP,
    BREATH,
    ROLL,
    LIFT,
    SKIP,
    HOLD,
    LOW,
    LIFT,
    ROLL,
    BANK,
    BREATH,
    HOLD,
    LOW,
    BANK,
    LOW,
    BREATH,
    BANK,
    BREATH,
    HOLD,
    ROLL,
    SKIP,
    LOW,
    LIFT,
    ROLL,
    BANK,
    BREATH,
    LIFT,
    SKIP,
    ROLL,
    HOLD,
    ROLL,
    SKIP,
    LIFT,
    BREATH,
    SKIP,
    HOLD,
    LOW,
    ROLL,
    BANK,
    BREATH,
    LOW,
    BREATH,
)


def _accompaniment(song: Music) -> None:
    intensity = (0.921, 1.012, 0.798, 0.966, 1.029, 0.826)
    for i, (ch, pattern) in enumerate(zip(CHANGES, FINGERS, strict=True)):
        base = i * 6
        page = i // 8
        factor = intensity[page]
        if i not in (3, 15, 19, 31, 44, 47):
            song.note(BASS, ch.root, base, 3.587 if page != 2 else 4.534, 0.368 * factor)
        elif i in (3, 19, 31):
            song.note(BASS, ch.root, base + 1.972, 2.951, 0.281 * factor)
        hand = KEYS if page in (1, 2, 4) else GUITAR
        for at, string, force, gate in pattern:
            song.note(
                hand,
                ch.keys[string],
                base + at,
                gate,
                0.361 * force * factor,
                pan=(-0.139 if hand is KEYS else 0.254) + 0.048 * (string - 3),
            )
        if i in (1, 4, 6, 8, 9, 13, 20, 24, 27, 29, 32, 35, 37, 38, 41, 43):
            song.note(BASS, ch.low, base + 3.018, 1.641, 0.266 * factor)
        if i in (3, 7, 11, 15, 20, 23, 26, 30, 31, 34, 39, 43, 45):
            song.note(BRUSH, "A4", base + 4.269, 1.143, 0.264 * factor, pan=0.394 if i % 2 else -0.424)
    for j in (9, 11, 13, 14, 27, 28, 29, 32, 33, 34, 36, 37, 38):
        beat = j * 6
        song.note(TAP, "C5" if j % 2 else "D5", beat + 2.792, 0.28, 0.192, pan=0.244)
        song.note(SHAKE, "E4", beat + 4.949, 0.451, 0.216, pan=-0.349)


def _threshold(song: Music) -> None:
    song.mark(0, "A wing moves in the cutout")
    song.line(
        KEYS, 0, "- E4 G4 A4 D5!:2 | B4:2 A4 G4:2 E4 | D4:2 B3 D4 E4 G4 | A4:3 -:2 D4", (0.576, 0.523), gate=0.966
    )
    song.line(KEYS, 4, "G4 A4 B4 D5:2 E5 | D5:2 B4 G4:3 | A4:2 G4 E4 D4 C4 | D4:3 -:3", (0.563, 0.492), gate=0.944)
    song.gesture(0, "D5@4:2", CHIME, 0.371, pan=0.253)
    song.gesture(1, "D5@2.78 B4@4.483", MARIMBA, 0.322, pan=0.121)
    song.gesture(3, "A4@2.451 G4@3.482 E4@4.337", MARIMBA, 0.368, pan=0.128)
    song.gesture(6, "G4@2.75 B4@4.271", CHIME, 0.321, pan=0.367)
    song.line(
        CELLO,
        4,
        "B3:2 G3 D3:3 | F#3:2 A3 B3:2 - | C4:3 B3 A3 G3 | F#3:3 -:3",
        (0.228, 0.321),
        legato=True,
        gate=0.939,
    )
    song.mark(8, "The four glass ridges")
    song.line(
        PIPE,
        7,
        "-:4 G4 A4 | B4!:2 D5 E5:2 D5 | A4:2 F#4 D4:2 E4 | G4:2 A4 B4:2 D5 | E5:4 -:2",
        (0.571, 0.626),
        legato=True,
        gate=0.826,
    )
    song.line(
        PIPE,
        12,
        "- G4 A4 B4 D5 E5 | G5:2 E5 D5:2 C5 | B4 A4 G4 F#4:2 D4 | G4:3 -:3",
        (0.541, 0.513),
        legato=True,
        gate=0.841,
    )
    song.line(
        MARIMBA,
        8,
        "-:3 B3 D4 G4 | -:3 F#4:2 - | - B3 E4 - G4 A4 | B4:2 - D5 E5 G5",
        (0.274, 0.365),
        pan=0.317,
        gate=0.604,
    )
    song.gesture(12, "E4@0:3 G4@3:1.7", GUITAR, 0.357)
    song.gesture(13, "C4@1 A3@3.18 E4@4.176", GUITAR, 0.329)
    song.gesture(14, "A4@2:2 D5@4:2", KEYS, 0.301)
    song.gesture(15, "D5@2:2 B4@3 A4@4 G4@5", CHIME, 0.398)


def _lake(song: Music) -> None:
    song.mark(16, "Two strokes in the same wake")
    song.line(
        CELLO,
        16,
        "E3:2 B3 D4:2 B3 | G3:3 -:2 D3 | E3:2 G3 B3:2 D4 | A3:2 G3 -:3",
        (0.476, 0.458),
        pan=-0.099,
        legato=True,
        gate=0.946,
    )
    song.line(
        CELLO,
        20,
        "A3:3 C4:2 B3 | G3:3 E3:2 F#3 | A3:2 C4 E4:2 C4 | B3:3 F#3:2 D#3",
        (0.496, 0.541),
        pan=-0.099,
        legato=True,
        gate=0.928,
    )
    song.line(
        GUITAR,
        16,
        "-:2 B4. -:2 G4 | D5:2 -:2 E4 G4 | A4:2 -:3 B4 | D5:2 B4 A4:2 G4",
        (0.348, 0.391),
        pan=0.269,
        gate=0.855,
    )
    song.gesture(20, "E5@1.1:2 D5@3.74:2 C5@5", CHIME, 0.331)
    song.gesture(21, "B4@.08:3 G4@3.13:2", CHIME, 0.29)
    song.line(VIOLA, 22, "C4:3 A3:2 C4 | D#4:3 -:3", (0.247, 0.289), legato=True)
    song.mark(24, "A swan unwinds")
    song.line(
        PIPE,
        24,
        "E4:2 G4 A4:2 B4 | D5:2 B4 A4 G4 D4 | E4:2 G4 A4 B4 E5 | D5:4 -:2",
        (0.557, 0.614),
        legato=True,
        gate=0.882,
    )
    song.line(
        PIPE,
        28,
        "- A4 C5 E5!:2 G5 | E5:2 C5 G4:2 E4 | D4:2 G4 C5:2 A4 | F#4:3 -:3",
        (0.572, 0.484),
        legato=True,
        gate=0.913,
    )
    song.line(
        KEYS, 24, "-:3 E4 B3 G3 | B3:2 - D4:2 B3 | C4:2 - G4:2 E4 | B4 A4 G4 E4:2 D4", (0.293, 0.354), gate=0.917
    )
    song.line(CELLO, 28, "A3:4 -:2 | G3:3 B3:2 C4 | A3:3 G3:3 | F#3:3 -:3", (0.331, 0.268), legato=True)
    song.gesture(31, "A4@2.354:2 D5@3.268 E5@4.177 F#5@5.143", MARIMBA, 0.381)


def _petals(song: Music) -> None:
    song.mark(32, "Paper petals on the hour")
    song.line(
        MARIMBA,
        32,
        "- E4 G4 A4 D5!:2 | B4 A4 G4 E4:2 G4 | D4 B3 D4 G4 A4 B4 | F#4:3 -:3",
        (0.648, 0.568),
        gate=0.875,
    )
    song.line(
        PIPE,
        32,
        "G5:2 -:3 D5 | E5:3 -:3 | -:4 D5 E5 | F#5:2 D#5 B4:2 A4",
        (0.387, 0.532),
        legato=True,
        pan=0.173,
        gate=0.848,
    )
    song.line(
        PIPE,
        36,
        "G4 B4 D5 E5:2 G5 | E5:2 B4 A4:2 E4 | G4 A4 C5 D5:2 A4 | B4:2 A4 F#4:2 -",
        (0.623, 0.517),
        legato=True,
        pan=0.173,
        gate=0.887,
    )
    song.line(VIOLA, 32, "B3:3 -:3 | C4:3 E4:2 - | G4:3 D4:3 | D#4:4 -:2", (0.264, 0.327), legato=True, pan=-0.243)
    song.line(CELLO, 36, "E3:3 B3:2 G3 | C#4:3 A3:2 - | G3:3 E3:3 | F#3:3 D3:2 -", (0.361, 0.308), legato=True)
    song.gesture(38, "G4@2 B4@3.12 A4@4.25", MARIMBA, 0.363)
    song.gesture(39, "D4@.04:2 A3@2.6 D4@4.11 E4@5.14", GUITAR, 0.421)
    song.mark(40, "Wind under the returning page")
    song.line(KEYS, 40, "G4:3 B4:2 D5 | E5:2 D5 G4:3 | B4:2 A4 G4 E4 B3 | D4:3 -:3", (0.542, 0.471), gate=0.921)
    song.line(KEYS, 44, "- C4 E4 G4:2 A4 | D4:3 - G4 A4 | B4:2 A4 G4:2 - | D4:3 -:3", (0.463, 0.401), gate=0.956)
    song.gesture(43, "B4@1.62 E5@2.46 D5@3.42 G4@4.31", CHIME, 0.327)
    song.gesture(45, "D5@.21:2 C5@2.22:1.67", CHIME, 0.352)
    song.gesture(46, "D5@2.273:2 B4@3.461:2 G4@4.817:2", MARIMBA, 0.389)
    song.chord(GUITAR, "A3 D4 E4", 47 * 6 + 2.961, 4.096, 0.276, roll=0.081)


def spring() -> Music:
    song = Music(
        Passage("Spring", 6, 48, 90.0, 1444, True, REC["song_lufs"], breathe=0.029),
        (
            1.029,
            1.0,
            0.982,
            1.04,
            0.953,
            0.977,
            0.987,
            1.044,
            0.971,
            0.964,
            0.992,
            1.012,
            0.974,
            0.988,
            0.992,
            1.067,
            1.063,
            1.04,
            1.047,
            1.072,
            1.008,
            1.019,
            1.014,
            1.077,
            0.99,
            0.968,
            0.983,
            1.035,
            0.972,
            0.957,
            1.038,
            1.095,
            0.949,
            0.946,
            0.965,
            1.01,
            0.936,
            0.969,
            0.958,
            1.035,
            0.984,
            1.003,
            1.022,
            1.066,
            1.012,
            1.01,
            1.017,
            1.068,
        ),
    )
    _accompaniment(song)
    _threshold(song)
    _lake(song)
    _petals(song)
    return song
