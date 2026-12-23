"""Forty bars in four. A loose bicycle rhythm, paper wings and the open sunflower."""

from __future__ import annotations

from harmony import A7, A9, B7, C6, C9, C_D, C_E, D7, D_F, E7, E9, E_D, G6, G9, G_B, G_F, B, F
from performance import Music, Passage
from resonators import BASS, BRUSH, CELLO, CHIME, DRUM, GUITAR, KEYS, MARIMBA, PIPE, REC, SHAKE, SHORT, TAP, VIOLA

CHANGES = (
    C6,
    D7,
    G_B,
    E9,
    A9,
    D7,
    G6,
    G_F,
    C9,
    D_F,
    B,
    E7,
    A9,
    C_D,
    G_B,
    G_F,
    C9,
    B7,
    E9,
    E_D,
    C_E,
    F,
    A9,
    D7,
    G9,
    B7,
    E9,
    A7,
    C9,
    D7,
    G6,
    G_F,
    C6,
    D7,
    B,
    E9,
    A9,
    D7,
    G9,
    G_F,
)

# The right hand sounds before the downbeat on alternating bars.
PUSH = ((1.043, 0.887, 1.412), (3.103, 1.03, 1.142), (6.018, 0.912, 0.933))
SKIP = ((0.02, 0.908, 0.78), (2.939, 1.03, 1.343), (5.119, 0.827, 0.884), (7.03, 0.919, 0.922))
REST = ((1.074, 0.89, 2.39), (4.945, 1.017, 1.672))
TURN = ((0.019, 0.881, 1.752), (3.834, 0.902, 0.723), (6.873, 0.791, 0.714))
FLOAT = ((1.031, 0.959, 4.327),)
FIGURES = (
    PUSH,
    SKIP,
    PUSH,
    REST,
    PUSH,
    TURN,
    REST,
    SKIP,
    REST,
    PUSH,
    SKIP,
    TURN,
    PUSH,
    SKIP,
    REST,
    TURN,
    FLOAT,
    FLOAT,
    REST,
    FLOAT,
    FLOAT,
    FLOAT,
    REST,
    TURN,
    PUSH,
    SKIP,
    TURN,
    PUSH,
    SKIP,
    PUSH,
    REST,
    SKIP,
    REST,
    PUSH,
    REST,
    TURN,
    REST,
    PUSH,
    FLOAT,
    REST,
)


def _rhythm(song: Music) -> None:
    for i, (h, hand) in enumerate(zip(CHANGES, FIGURES, strict=True)):
        beat = i * 8
        light = i in (0, 6, 7, 14, 15, 22, 23, 32, 34, 36, 37, 38, 39)
        quiet = 16 <= i < 22
        speed = 0.756 if quiet else 0.873 if light else 1.038 if 24 <= i < 32 else 1.0
        song.note(BASS, h.root, beat + 0.014, 4.347 if quiet else 2.653, 0.457 * speed)
        if not quiet and i not in (6, 39):
            song.note(BASS, h.low, beat + (3.941 if i % 3 else 4.883), 1.978, 0.326 * speed)
            if i in (1, 5, 9, 11, 14, 23, 27, 30, 33, 35):
                song.note(BASS, h.root, beat + 6.992, 0.593, 0.281)
        for j, (where, force, length) in enumerate(hand):
            roll = 0.011 if j % 2 else 0.018
            source = GUITAR if quiet else SHORT
            keys = h.keys[2:5] if j % 2 == 0 else [h.keys[1], h.keys[3], h.keys[4]]
            if not quiet and i % 2:
                keys.reverse()
            song.chord(source, " ".join(keys), beat + where, length, 0.266 * speed * force, roll=roll, pan=0.329)
        if quiet or i in (38, 39):
            continue
        for j in (0, 2, 4, 6):
            emphasis = 0.917 if j in (0, 4) else 0.692
            song.note(SHAKE, "F#4", beat + j + 1.031, 0.32, 0.403 * speed * emphasis, pan=-0.364)
        if i % 2 or not light:
            song.note(TAP, "G4" if i % 2 else "E4", beat + 2.046, 0.25, 0.278 * speed, pan=-0.177)
        if not light and i % 4 != 3:
            song.note(TAP, "D5", beat + 5.957, 0.25, 0.193 * speed, pan=-0.103)
            song.note(SHAKE, "D4", beat + 7.538, 0.32, 0.213 * speed, pan=0.361)
        if i not in (0, 7, 15, 23, 31, 37):
            song.note(DRUM, "D2", beat, 0.543, 0.498 * speed)
            song.note(DRUM, "A2", beat + (4.056 if i % 2 else 3.217), 0.388, 0.285 * speed)
        if i in (2, 5, 6, 10, 14, 24, 27, 28, 29, 32, 36):
            song.note(BRUSH, "D4", beat + 5.317, 1.461, 0.278, pan=0.267)
    for i in (7, 15, 23, 31, 39):
        t = 8 * i
        song.note(BRUSH, "D4", t + 4.167, 2.102, 0.358, pan=-0.31)
        song.note(BRUSH, "D4", t + 5.903, 1.521, 0.262, pan=0.344)
    for i in (7, 15, 23, 31):
        for p, key, energy in ((5.52, "D4", 0.177), (6.092, "G4", 0.219), (7.041, "B4", 0.284)):
            song.note(TAP, key, i * 8 + p, 0.412, energy, pan=0.233)


def _plaza(song: Music) -> None:
    song.mark(0, "A yellow bicycle comes around the corner")
    song.line(
        MARIMBA,
        0,
        "- E4. G4 A4:1.5 -:.5 D5!:1.5 B4:1.5 | A4:2 - F#4 E4. D4. - D4 | "
        "G4:2 B4 D5:2 B4. A4. - | G4:3 - D4 E4 G4. -",
        (0.695, 0.592),
        gate=0.796,
        pan=-0.119,
    )
    song.line(
        MARIMBA,
        4,
        "- A4 B4 C5:1.5 B4:.5 A4 E4:2 | F#4. A4. - D5:2 C5 B4 A4 | G4:2 E4. - D4:2 -:2 | -:2 B3. D4 E4:2 -:2",
        (0.663, 0.527),
        gate=0.882,
        pan=-0.119,
    )
    song.gesture(0, "D5@5:1.97", CHIME, 0.301)
    song.gesture(1, "A3@1.76:2 C4@2.87 A3@4.02", KEYS, 0.362)
    song.gesture(3, "D5@.951:2 B4@2.12:1.71 G4@3.338:2", GUITAR, 0.387, pan=0.103)
    song.gesture(5, "C4@.139:2 F#4@2.257:2 A4@5.03", KEYS, 0.318)
    song.line(KEYS, 6, "B4:3 A4 G4 A4 B4 D5 | G5:2 E5 D5:2 B4 -:2", (0.388, 0.502), pan=0.083)
    song.mark(8, "Paper wings and a blank stamp")
    song.line(
        GUITAR,
        8,
        "- G4 B4 D5! E5:2 D5 B4 | A4:2 - D4 F#4 A4 B4 A4 | D5:1.5 B4:.5 F#4 A4:2 -:2 B4 | G#4:2 B4 E5:2 D5 B4 G#4",
        (0.562, 0.604),
        pan=-0.153,
        gate=0.893,
    )
    song.line(
        GUITAR,
        12,
        "A4:2 C5 E5:2 - E5 F#5 | G5:2 E5 D5:2 C5 B4 A4 | B4:3 -:2 A4 G4 E4 | G4:4 -:4",
        (0.553, 0.479),
        pan=-0.153,
        gate=0.843,
    )
    song.line(
        PIPE,
        8,
        "E4:3 -:2 G4:2 - | F#4:4 -:4 | -:2 D4:2 - F#4 A4:2 | B4:3 -:5",
        (0.317, 0.367),
        pan=0.189,
        legato=True,
    )
    song.gesture(12, "E4@3:1.46 A4@4.75:1.13 C5@5.643", MARIMBA, 0.417)
    song.gesture(13, "D4@2.531 G4@4.063:2", MARIMBA, 0.329)
    song.gesture(14, "D5@2.783 B4@3.617 A4@4.461", MARIMBA, 0.413)
    song.gesture(15, "G4@2.846 B4@3.772 D5@4.712 E5@5.822:1.97", MARIMBA, 0.482)


def _flowers(song: Music) -> None:
    song.mark(16, "Inside the tallest row of flowers")
    song.line(
        PIPE,
        16,
        "E5:3 D5 B4:2 A4 G4 | F#4:3 - D#4:2 E4 F#4 | G4:2 B4 D5:2 G5 E5:2 | B4:4 -:4",
        (0.562, 0.504),
        pan=0.169,
        legato=True,
    )
    song.line(
        CELLO,
        16,
        "G3:3 E3:2 -:3 | D#3:4 F#3:3 - | E3:3 B3:3 G3:2 | D3:3 G3:4 -",
        (0.319, 0.371),
        gate=0.967,
        legato=True,
        pan=-0.137,
    )
    song.line(
        KEYS,
        16,
        "-:2 E4 G4 A4:2 G4 D4 | B3:3 -:5 | E4 B3 G3 -:2 D4:2 - | - D4 B3 G3 E3:3 -",
        (0.329, 0.461),
        gate=0.949,
        pan=-0.177,
    )
    song.line(
        KEYS,
        20,
        "C4:2 E4 G4:2 D5 C5 B4 | A4:2 G4 C5 A4:2 E4:2 | - G4 A4 B4 C5:2 E5:2 | F#5:3 E5 D5:2 -:2",
        (0.507, 0.565),
        pan=-0.164,
    )
    song.line(
        VIOLA,
        20,
        "G3:4 -:2 C4 D4 | E4:4 C4:3 - | A3:3 C4:2 E4:2 - | D4:3 C4:2 -:3",
        (0.294, 0.357),
        pan=0.291,
        legato=True,
    )
    song.gesture(21, "C5@4.857 E5@5.979 G5@7.06", CHIME, 0.364)
    song.gesture(22, "E4@1.786 B4@3.477:2 A4@5.462:2", MARIMBA, 0.418)
    song.gesture(23, "A4@5.568:1.64 B4@6.953:1.08", PIPE, 0.44)
    song.mark(24, "A paper sun unfolds")
    song.line(
        PIPE,
        24,
        "D5!:2 B4 A4:2 G4:2 B4 | D#5:2 F#5 B4:2 A4 F#4:2 | G4:2 B4 D5 E5:2 D5 B4 | C#5:2 E5 A4:3 -:2",
        (0.611, 0.661),
        pan=0.181,
        legato=True,
        gate=0.851,
    )
    song.line(
        PIPE,
        28,
        "- G4 B4 D5! E5:2 G5:2 | F#5:2 E5 D5:2 C5 A4:2 | B4:3 D5 E5 D5 B4 G4 | A4:2 G4 E4:2 -:3",
        (0.578, 0.511),
        pan=0.181,
        legato=True,
        gate=0.877,
    )
    song.line(
        MARIMBA,
        24,
        "- E4 G4 A4 D5:2 B4:2 | F#4:1.5 D#4:.5 B3:2 -:2 B3 D#4 | E4:3 B3 - E4 G4:2 | - A4 B4 C#5 E5:2 D5 C#5",
        (0.44, 0.474),
        gate=0.729,
        pan=-0.21,
    )
    song.gesture(28, "B3@.34 E4@1.485 G4@2.52 B4@4.959:2", KEYS, 0.391, pan=-0.214)
    song.gesture(29, "F#4@.264:2 C4@2.914 D4@4.12 A4@5.028 D5@6.071:2", KEYS, 0.371)
    song.chord(CHIME, "G4 B4 D5 G5", 30 * 8 + 0.96, 2.94, 0.347, roll=0.041)
    song.line(MARIMBA, 30, "-:2 D4 B3 E4:2 D4 B3 | G4:2 - D4. E4. G4. A4:2", (0.367, 0.583), gate=0.791)


def _return(song: Music) -> None:
    song.mark(32, "The long shadows of the bicycle rack")
    song.line(
        KEYS,
        32,
        "- E4. G4 A4:1.5 -:.5 D5:2 B4 | A4:2 G4 F#4:2 E4 C4 D4 | F#4:2 A4 B4 D5:2 B4 A4 | G4:3 -:2 B4 D5:2",
        (0.581, 0.505),
        pan=-0.054,
    )
    song.line(
        MARIMBA,
        36,
        "E5!:2 C5 B4 A4 G4 E4 G4 | F#4 A4 - D5:2 C5 B4 A4 | G4:3 -:2 D4 G4. - | E4:3 -:5",
        (0.681, 0.468),
        pan=-0.151,
    )
    song.gesture(33, "D5@.582:2 A4@2.747 F#4@4.134", CHIME, 0.282)
    song.gesture(35, "B3@2.857:2 E4@4.332 G4@5.279 A4@6.256", GUITAR, 0.361, pan=0.094)
    song.gesture(37, "A3@1.777:2 C4@3.075 F#4@4.059", GUITAR, 0.401, pan=0.121)
    song.gesture(38, "D5@2.275:2 A4@3.781 B4@5.183 G4@6.688", CHIME, 0.373)
    song.gesture(39, "B3@1.736 D4@2.873 E4@3.918 G4@5.973:1.93", GUITAR, 0.379, pan=0.079)


def summer() -> Music:
    song = Music(
        Passage("Summer", 8, 40, 96.0, 4217, True, REC["song_lufs"], swing=0.098, breathe=0.014),
        (
            1.0,
            0.998,
            0.99,
            1.014,
            0.971,
            0.983,
            1.004,
            1.034,
            0.981,
            0.976,
            0.971,
            0.99,
            0.956,
            0.96,
            0.991,
            1.054,
            1.073,
            1.051,
            1.035,
            1.057,
            1.031,
            1.023,
            1.004,
            1.069,
            0.963,
            0.958,
            0.951,
            0.986,
            0.943,
            0.954,
            0.971,
            1.012,
            0.989,
            0.986,
            1.0,
            1.013,
            0.992,
            0.993,
            1.051,
            1.059,
        ),
    )
    _rhythm(song)
    _plaza(song)
    _flowers(song)
    _return(song)
    return song
