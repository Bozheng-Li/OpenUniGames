"""A 40-bar promenade in three, with a tucked-away minor return."""

from __future__ import annotations

from harmony import (
    A7,
    A9,
    A_C,
    A_D,
    B7,
    B_D,
    C6,
    C9,
    D7,
    D_F,
    E7,
    E9,
    E_D,
    G6,
    G9,
    G_B,
    G_F,
    B,
    C,
    Cm,
    Dsus,
    E,
    Fh,
)
from performance import Music, Passage
from resonators import (
    BASS,
    BRUSH,
    CELLO,
    CHIME,
    GUITAR,
    KEYS,
    MARIMBA,
    MUSIC_BOX,
    PIPE,
    REC,
    REED,
    SHAKE,
    SHORT,
    TAP,
    TASTO,
    VIOLA,
)

HARMONY = (
    E9,
    D_F,
    G6,
    B_D,
    C,
    G_B,
    A9,
    B7,
    E,
    C6,
    A9,
    D_F,
    G6,
    G_F,
    C9,
    B7,
    A9,
    E7,
    A_C,
    D7,
    G9,
    G_F,
    C6,
    Dsus,
    G6,
    G_B,
    D_F,
    E9,
    C9,
    A7,
    A_D,
    D7,
    C6,
    B,
    E9,
    E_D,
    Cm,
    G_B,
    Fh,
    B7,
)


def _pavement(song: Music) -> None:
    for i, h in enumerate(HARMONY):
        t = 6 * i
        a, b, c, d, e, f = h.keys
        if i < 8 or i >= 32:
            song.note(KEYS, a, t, 3.841, 0.371, pan=-0.086)
            if i not in (3, 7, 35, 39):
                song.note(KEYS, b, t + 1.086, 2.423, 0.268, pan=-0.111)
            if i in (1, 2, 4, 6, 32, 33, 36, 38):
                song.chord(KEYS, f"{c} {d}", t + 2.019, 1.989, 0.277, pan=0.121, roll=0.032)
                song.note(GUITAR, e, t + 4.107, 1.837, 0.308, pan=0.274)
            else:
                song.chord(GUITAR, f"{c} {e}", t + 2.043, 3.367, 0.284, roll=0.061)
            if i in (0, 2, 5, 32, 34, 37):
                song.note(GUITAR, d, t + 5.047, 1.261, 0.257)
        elif i < 16:
            song.note(BASS, a, t + 0.02, 3.01, 0.374)
            song.chord(GUITAR, f"{b} {d} {e}", t + 2.081, 1.134, 0.254, roll=0.023)
            if i != 15:
                song.chord(GUITAR, f"{e} {c}", t + 4.123, 1.279, 0.267, roll=0.014)
            if i in (8, 11, 13, 14):
                song.note(SHORT, b, t + 5.062, 0.603, 0.213, pan=0.115)
        elif i < 24:
            song.note(BASS, a, t, 2.673, 0.407)
            song.note(KEYS, b, t + 0.049, 2.033, 0.316, pan=-0.263)
            song.chord(KEYS, f"{c} {d} {e}", t + 2.039, 1.282, 0.251, pan=-0.184)
            if i in (16, 18, 21, 22):
                song.chord(KEYS, f"{d} {e}", t + 3.981, 1.331, 0.247, pan=-0.17, roll=0.024)
            else:
                song.note(SHORT, c, t + 4.021, 0.73, 0.307, pan=0.291)
                song.note(SHORT, b, t + 5.119, 0.69, 0.273, pan=0.291)
        else:
            song.note(BASS, a, t, 3.404, 0.397)
            song.note(GUITAR, b, t + 1.074, 1.888, 0.293)
            song.chord(GUITAR, f"{c} {e}", t + 2.03, 1.379, 0.259, roll=0.017)
            song.note(GUITAR, f if i % 2 else d, t + 3.116, 1.94, 0.323, pan=0.172)
            song.chord(GUITAR, f"{d} {c}", t + 4.056, 1.351, 0.246)
            if i not in (27, 31):
                song.note(BASS, b, t + 4.923, 0.639, 0.198)
        if i in (2, 6, 8, 11, 13, 15, 17, 19, 21, 23, 26, 29, 31, 34, 37):
            song.note(BRUSH, "G4", t + (0.763 if i % 2 else 3.681), 1.317, 0.289, pan=0.413 if i % 2 else -0.458)
        if 15 < i < 31:
            if i % 2:
                song.note(TAP, "B3", t + 2.069, 0.261, 0.183, pan=0.151)
                song.note(TAP, "F#4", t + 4.876, 0.263, 0.222, pan=0.172)
            else:
                song.note(TAP, "E4", t + 0.016, 0.413, 0.201, pan=-0.217)
            for j in (2.056, 4.077):
                song.note(SHAKE, "B3", t + j, 0.262, 0.254, pan=0.401)
    song.gesture(23, "F#3@3.64 A3@4.89", KEYS, 0.372, pan=-0.147)


def _first_turn(song: Music) -> None:
    song.mark(0, "A leaf lands on the lane")
    song.line(
        TASTO,
        0,
        "E3 G3 A3 D4!:2 B3 | A3:3 F#3:2 E3 | G3:2 B3 D4:2 B3 | A3:3 -:3",
        (0.509, 0.442),
        pan=0.077,
        legato=True,
        gate=0.892,
    )
    song.line(
        TASTO,
        4,
        "- E3 G3 B3:2 C4 | D4:2 B3 G3:2 D3 | E3:2 A3 C4:2 B3 | F#3:3 -:3",
        (0.487, 0.432),
        pan=0.077,
        legato=True,
        gate=0.894,
    )
    song.gesture(0, "B4@4.26:2", MUSIC_BOX, 0.406, pan=-0.306)
    song.gesture(1, "A4@.12:2 F#4@2.237:1.18 D4@3.547:2", MUSIC_BOX, 0.369, pan=-0.257)
    song.gesture(3, "D5@1.084 B4@2.449 A4@3.31 F#4@4.442", MUSIC_BOX, 0.383, pan=-0.214)
    song.gesture(5, "G4@1.091:1.49 B4@2.928 D5@4.378", MUSIC_BOX, 0.323, pan=-0.134)
    song.gesture(6, "A4@.396 B4@1.172 E5@3.014", MUSIC_BOX, 0.312)
    song.gesture(7, "F#4@.52 B3@2.274 D#4@3.61:2", MUSIC_BOX, 0.368)
    song.mark(8, "A letter blows under the rail")
    song.line(
        KEYS,
        7,
        "-:4 B3 D#4 | E4:2 G4 A4 D5 B4 | A4:2 G4 E4:3 | - E4 G4 A4 B4 C5 | D5:2 A4 F#4:2 D4",
        (0.532, 0.579),
        gate=0.914,
        pan=-0.061,
    )
    song.line(
        KEYS,
        12,
        "B4:3 D5:2 E5 | G5:2 E5 D5:2 B4 | G4:2 E4 G4 A4 B4 | B4:4 -:2",
        (0.546, 0.472),
        gate=0.916,
        pan=-0.061,
    )
    song.line(
        VIOLA, 8, "G3:4 -:2 | G3:2 A3 C4:2 B3 | C4:3 -:3 | A3:2 D4:2 -:2", (0.354, 0.321), pan=0.192, legato=True
    )
    song.line(
        REED,
        12,
        "G4:2 -:2 B3 D4 | F4:3 E4 D4:2 | C4:2 B3 A3 G3:2 | F#3:2 -:4",
        (0.315, 0.409),
        pan=0.201,
        legato=True,
    )
    song.gesture(13, "B3@1.113 G3@3.237 D4@4.458", MARIMBA, 0.293, pan=0.221)
    song.gesture(15, "D#5@3.669:2 B4@4.927", CHIME, 0.341)


def _second_turn(song: Music) -> None:
    song.mark(16, "Over the veins of the fan")
    song.line(
        REED,
        16,
        "- E4 A4 C5:2 B4 | G#4:2 E4 D4:2 E4 | A4:2 G4 E4 A4 C5 | B4:2 A4 F#4:2 -",
        (0.552, 0.637),
        legato=True,
        gate=0.891,
        pan=0.109,
    )
    song.line(
        REED,
        20,
        "D4 G4 A4 B4:2 D5 | E5:2 D5 B4:2 G4 | A4:3 E4 G4 A4 | C5:2 A4 F#4:2 -",
        (0.642, 0.521),
        legato=True,
        gate=0.843,
        pan=0.109,
    )
    song.line(
        MARIMBA,
        16,
        "-:3 E4 B3 A3 | - G#3 B3 E4:2 - | -:2 C4:2 E4 A4 | F#4:3 -:3",
        (0.334, 0.381),
        pan=-0.377,
        gate=0.703,
    )
    song.line(
        CELLO, 20, "B3:3 G3:3 | D3:2 F3 A3:2 B3 | C4:3 G3:2 E3 | D3:4 -:2", (0.319, 0.37), pan=-0.119, legato=True
    )
    song.gesture(22, "C5@2.022 G4@3.39 E4@4.382", MUSIC_BOX, 0.399)
    song.gesture(23, "D5@2.218 A4@3.128 F#4@4.171 D4@5.184", MUSIC_BOX, 0.421)
    song.mark(24, "The treetops turn over")
    song.line(
        PIPE,
        24,
        "- E4 G4 A4 D5!:2 | B4:2 D5 E5:2 D5 | F#5:2 D5 A4:2 F#4 | G4:4 -:2",
        (0.564, 0.588),
        pan=0.064,
        legato=True,
        gate=0.87,
    )
    song.line(
        PIPE,
        28,
        "E4 G4 B4 D5:2 E5 | C#5:2 B4 A4:2 E4 | G4:2 A4 C5:2 B4 | A4:2 F#4 -:3",
        (0.554, 0.417),
        pan=0.064,
        legato=True,
        gate=0.917,
    )
    song.line(
        KEYS, 24, "B3:3 D4:2 - | G4:3 B3:3 | A3:4 D4:2 | B3 E4 G4 A4 B4 D5", (0.357, 0.497), pan=-0.253, gate=0.937
    )
    song.line(
        VIOLA, 28, "G3:3 -:2 G3 | A3:4 C#4:2 | E4:2 D4 C4:3 | F#3:3 -:3", (0.286, 0.347), pan=-0.209, legato=True
    )
    song.gesture(30, "A4@.223 C5@.956 E5@2.371", MUSIC_BOX, 0.314, pan=0.223)
    song.gesture(31, "D5@2.162 A4@3.227 F#4@4.379 D4@5.196", GUITAR, 0.473, pan=0.111)
    song.mark(32, "A warm square of light on the pavement")
    song.line(
        GUITAR,
        32,
        "C4 E4 G4 A4:2 G4 | F#4:2 D4 B3:3 | E4:2 G4 A4 D5 B4 | G4:3 -:2 E4",
        (0.511, 0.472),
        pan=0.12,
        gate=0.932,
    )
    song.line(
        KEYS,
        36,
        "Eb4:2 G4 C5:2 D5 | B4:2 A4 G4 E4 D4 | A3 C4 E4 F#4:2 E4 | D#4:2 B3 -:3",
        (0.496, 0.417),
        pan=-0.023,
        gate=0.957,
    )
    song.line(
        CELLO, 32, "E3:2 C4 B3:2 A3 | D3:3 F#3:2 - | G3:3 E3:3 | D3:4 -:2", (0.298, 0.378), pan=-0.227, legato=True
    )
    song.gesture(34, "B4@1.792 E5@2.938", CHIME, 0.283, pan=-0.297)
    song.gesture(35, "D5@1.057 B4@2.157 A4@3.218 G4@4.097", MUSIC_BOX, 0.383, pan=0.181)
    song.gesture(38, "A4@3.41:1.81 C5@4.669", MUSIC_BOX, 0.327, pan=0.217)
    song.gesture(39, "B4@.262:2 F#4@2.682:2 D#4@4.469:2", MUSIC_BOX, 0.322, pan=0.272)


def autumn() -> Music:
    song = Music(
        Passage("Autumn", 6, 40, 100.0, 922, True, REC["song_lufs"], breathe=0.031),
        (
            1.012,
            0.974,
            0.992,
            1.054,
            1.015,
            0.991,
            0.987,
            1.092,
            0.989,
            0.974,
            1.002,
            0.986,
            0.983,
            0.967,
            0.983,
            1.064,
            0.967,
            0.947,
            0.958,
            0.983,
            0.941,
            0.963,
            0.992,
            1.042,
            0.984,
            0.954,
            0.959,
            0.988,
            0.948,
            0.943,
            0.994,
            1.098,
            0.987,
            0.988,
            1.014,
            1.039,
            1.083,
            1.014,
            1.022,
            1.093,
        ),
    )
    _pavement(song)
    _first_turn(song)
    _second_turn(song)
    return song
