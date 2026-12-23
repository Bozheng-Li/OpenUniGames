"""The front cover and the last page."""

from __future__ import annotations

from harmony import A9, C6, C_G, D_F, E9, G6, G9, G_B, G_F, A, B, C, Dsus
from performance import Music, Passage
from resonators import (
    BASS,
    BRUSH,
    CELLO,
    CHIME,
    CLOTH,
    GUITAR,
    KEYS,
    MARIMBA,
    MUSIC_BOX,
    PIPE,
    REC,
    REED,
    SEAL,
    SHORT,
    TAP,
    TASTO,
    TINE,
    VIOLA,
)


def theme() -> Music:
    song = Music(
        Passage("Theme", 8, 8, 24.0, 701, True, REC["title_lufs"], breathe=0.021),
        (1.0, 0.982, 1.0, 1.049, 0.972, 0.958, 0.987, 1.065),
    )
    song.mark(0, "A crease on the cover")
    song.line(
        KEYS,
        0,
        "- E4 G4 A4 D5!:3 B4 | A4:2 G4:3 E4 D4:2 | - B3 D4 E4 A4:2 G4 E4 | C4:2 D4 G4 F#4:2 A4 D5",
        (0.626, 0.567),
        pan=-0.073,
        gate=0.927,
    )
    song.mark(4, "Two paws, one letter")
    song.line(
        PIPE,
        4,
        "B4:3 D5 E5:2 D5 B4 | A4 G4 E4:2 D4:2 E4 G4 | A4:3 B4 D5:2 A4 F#4 | G4:4 -:4",
        (0.668, 0.569),
        pan=0.116,
        gate=0.843,
        legato=True,
    )
    for i, ch in enumerate((G6, C, G_B, A, E9, C6, A9, G6)):
        beat = i * 8
        song.note(BASS, ch.root, beat, 4.47, 0.337)
        song.note(GUITAR, ch.low, beat + 0.02, 2.771, 0.395)
        song.chord(GUITAR, " ".join(ch.keys[2:5]), beat + 2.02, 3.87, 0.247, roll=0.033)
        if i in (3, 6):
            song.note(BASS, "D3", beat + 4, 2.362, 0.315)
            song.chord(GUITAR, "A3 C4 F#4", beat + 4.911, 2.262, 0.274, roll=0.032)
        elif i < 7:
            song.note(GUITAR, ch.keys[4], beat + 5.92, 1.421, 0.312)
        if i in (1, 2, 5, 6):
            song.note(BRUSH, "A4", beat + 3.742, 0.723, 0.28)
    song.gesture(0, "D5@4:2", CHIME, 0.333, pan=0.251)
    song.gesture(1, "B4@3.52 G4@4.51 E4@6.5", MARIMBA, 0.328)
    song.line(
        CELLO,
        2,
        "G3:6 -:2 | E3:3 - F#3:3 - | G3:5 B3:2 - | C4:3 B3 A3:3 - | C4:3 A3 F#3:3 - | G3:6 -:2",
        (0.272, 0.389),
        gate=0.936,
        legato=True,
    )
    song.line(
        KEYS,
        4,
        "-:3 G4 B4:2 G4:2 | -:2 B3 D4 E4:3 - | - C4 E4 G4 - F#4 E4 D4 | B3:3 A3 D4:2 -:2",
        (0.392, 0.304),
        pan=-0.09,
    )
    song.gesture(7, "D5@1.68:3 B4@2.66:2 G4@3.81:2 D4@6.21:2", CHIME, 0.392)
    song.gesture(7, "D4@6:1.8", MARIMBA, 0.433)
    return song


def _paper_skyline(song: Music) -> None:
    song.mark(0, "The skyline rises from the envelope")
    # One light tap for each of the two prints. The game already plays the flap.
    song.note(TAP, "G3", 1.228, 0.451, 0.43, pan=-0.323, spread=0.001)
    song.note(TAP, "D4", 2.167, 0.414, 0.398, pan=0.294, spread=0.001)
    song.line(TINE, 0, "- E4 G4 A4 D5!:3 B4 | A4:2 G4:3 E4 D4:2", (0.541, 0.446), pan=0.011, gate=0.96)
    song.gesture(0, "D5@4.013:3 B4@7.044:1.71", CHIME, 0.332, pan=-0.196)
    song.gesture(1, "D5@3.44 B4@4.593 G4@5.617 D4@6.619", MUSIC_BOX, 0.307, pan=0.204)
    song.line(MARIMBA, 2, "- E4 G4 A4 B4 C5:2 E5 | D5:2 C5 A4 F#4:2 A4 B4", (0.502, 0.591), pan=0.081, gate=0.913)
    song.line(TINE, 2, "C4:2 E4:2 G4:2 A4:2 | G4:3 - D4 F#4 E4 D4", (0.287, 0.338), pan=-0.291, gate=0.972)
    song.line(
        TASTO, 1, "-:4 D3:2 G3:2 | A3:3 E3 G3:3 - | G3:3 A3 F#3:3 -", (0.216, 0.351), pan=-0.123, legato=True
    )
    for bar, h in enumerate((C_G, G_B, A9, Dsus)):
        t = bar * 8
        song.chord(CLOTH, " ".join(h.keys[:3]), t, 5.28, 0.344, roll=0.069, pan=-0.074)
        song.note(GUITAR, h.keys[3], t + 1.916, 2.753, 0.255)
        song.note(GUITAR, h.keys[2], t + 3.203, 2.027, 0.291)
        if bar != 3:
            song.note(GUITAR, h.keys[4], t + 4.143, 2.747, 0.283)
        else:
            song.chord(CLOTH, "A2 F#3 C4", t + 4.04, 3.127, 0.292)
        if bar in (1, 3):
            song.note(BRUSH, "F#4", t + 6.786, 0.927, 0.218, pan=0.377)


def _four_corners(song: Music) -> None:
    song.mark(4, "The four stamps catch the light")
    song.line(
        CELLO,
        4,
        "E3 G3 A3 D4!:2 B3 G3:2 | A3:3 F#3 D3:2 E3 F#3 | G3:4 -:2 D3 G3 | B3:3 A3 G3:3 -",
        (0.443, 0.372),
        pan=-0.103,
        legato=True,
        gate=0.914,
    )
    song.line(
        MUSIC_BOX,
        4,
        "-:3 B4 D5:2 G4 B4 | A4:2 -:2 D5 A4 F#4 D4 | B4:2 -:6 | -:3 G4 E4 D4 -:2",
        (0.342, 0.265),
        pan=0.267,
        gate=0.937,
    )
    song.line(
        REED,
        5,
        "-:3 F#4 A4:2 D5:2 | B4:3 G4 D4:3 - | G4:3 F4 E4 D4:2 -",
        (0.229, 0.314),
        pan=0.248,
        gate=0.907,
        legato=True,
    )
    song.line(PIPE, 6, "-:4 G4 A4 B4 D5 | E5:3 D5 B4:2 A4 G4", (0.363, 0.541), pan=0.083, gate=0.952, legato=True)
    song.line(
        KEYS,
        4,
        "G3:3 B3 D4:3 - | -:2 A3 D4 F#4:3 - | G4:2 D4 A3 B3:2 D4:2 | G4:3 B3 D4:2 E4 G4",
        (0.317, 0.383),
        pan=-0.258,
        gate=0.92,
    )
    for bar, h in enumerate((E9, D_F, G9, G_F), 4):
        t = bar * 8
        song.note(BASS, h.root, t, 4.68, 0.42)
        song.note(BASS, h.low, t + 4.924, 1.429, 0.274)
        song.note(GUITAR, h.low, t + 1.137, 3.227, 0.343)
        song.chord(SHORT, " ".join(h.keys[2:5]), t + 2.088, 1.032, 0.283, roll=0.012)
        song.note(GUITAR, h.keys[4], t + 3.141, 1.398, 0.307)
        song.chord(GUITAR, f"{h.keys[2]} {h.keys[3]}", t + 4.037, 2.167, 0.261)
        song.note(GUITAR, h.keys[3], t + 6.121, 1.171, 0.267)
        if bar in (4, 7):
            song.note(TAP, "G3", t + 5.311, 0.239, 0.181)
            song.note(TAP, "D4", t + 6.292, 0.371, 0.228)
    song.gesture(7, "D5@3.264 E5@4.247 B4@6.12", CHIME, 0.342, pan=-0.19)


def _last_line(song: Music) -> None:
    song.mark(8, "The gate and the two lines in the letter")
    song.line(
        PIPE,
        8,
        "E4 G4 A4 D5:2 B4 A4 G4 | F#4 A4 B4 D5 F#5:2 E5 D5 | G5!:3 F#5 E5:2 C#5 A4 | C5:2 E5 D5 A4:2 F#4:2",
        (0.562, 0.489),
        pan=0.073,
        legato=True,
        gate=0.919,
    )
    song.line(
        VIOLA,
        8,
        "G3:2 A3 B3 C4:3 - | D4:4 F#4:3 - | G4:3 E4 C#4:3 A3 | G3:3 E4 D4:2 C4:2",
        (0.329, 0.366),
        pan=0.242,
        legato=True,
        gate=0.934,
    )
    song.line(
        TASTO,
        8,
        "C3:3 E3 G3:2 A3 B3 | B3:3 A3 F#3:3 - | E3:3 G3 A3:3 - | D3:4 A3:2 D3:2",
        (0.408, 0.366),
        pan=-0.221,
        legato=True,
        gate=0.946,
    )
    song.line(
        KEYS,
        8,
        "B3:2 E4 G4 E4:3 G4 | A4:2 F#4 D4 B3:2 D4 F#4 | B4:2 G4 B3 E4:2 G4 B4 | A4:3 G4 F#4 E4 D4:2",
        (0.411, 0.368),
        pan=-0.148,
        gate=0.927,
    )
    song.gesture(8, "E5@.048:2 D5@2.986:3 B4@5.117:2", MARIMBA, 0.347, pan=0.263)
    song.gesture(10, "G5@.063:3 E5@4.098:2", CHIME, 0.348, pan=-0.261)
    for bar, h in enumerate((C6, B, E9, Dsus), 8):
        t = bar * 8
        song.note(CLOTH, h.root, t, 4.893, 0.438, pan=-0.043)
        song.note(CLOTH, h.low, t + 0.993, 3.812, 0.352, pan=-0.056)
        song.chord(GUITAR, f"{h.keys[2]} {h.keys[3]}", t + 2.097, 1.817, 0.311)
        if bar == 10:
            song.chord(CLOTH, "A2 E3 G3", t + 4, 3.417, 0.322, roll=0.032)
            song.chord(GUITAR, "C#4 E4", t + 5.062, 2.016, 0.292)
        elif bar == 11:
            song.chord(CLOTH, "D2 A2 F#3", t + 4, 3.718, 0.316, roll=0.052)
        else:
            song.note(BASS, h.low, t + 4, 2.022, 0.337)
            song.chord(GUITAR, f"{h.keys[2]} {h.keys[4]}", t + 5.184, 2.321, 0.281, roll=0.022)
    song.mark(12, "A crease left open for another letter")
    song.line(CLOTH, 12, "E4:2 G4 A4 C5:2 Eb4:2 | D4:3 B3 G3:4", (0.474, 0.377), pan=-0.063, gate=0.992)
    song.line(TASTO, 12, "E3:4 Eb3:3 - | G3:5 -:3", (0.35, 0.228), pan=-0.176, legato=True)
    song.line(MUSIC_BOX, 12, "-:3 G4:2 Eb5:2 D5 | B4:3 G4:4 -", (0.359, 0.298), pan=0.178, gate=1.0)
    song.chord(CLOTH, "C3 G3 B3", 96, 3.367, 0.319, pan=-0.122, roll=0.043)
    song.chord(TINE, "C3 G3 Eb4", 100, 3.181, 0.304, pan=0.183, roll=0.069)
    song.chord(CLOTH, "G2 D3 B3", 104, 8.727, 0.398, pan=-0.093, roll=0.069)
    song.chord(TINE, "D4 E4 A4", 104.124, 6.147, 0.251, pan=0.174, roll=0.148)
    song.gesture(13, "E4@1.074:4 G4@2.151:4 A4@2.993:4 D5@4.125:3 B4@5.174:4", CHIME, 0.307, pan=0.124, gate=1.0)
    song.note(MUSIC_BOX, "G5", 110.081, 3.233, 0.247, pan=-0.063)


def _pawprints(song: Music) -> None:
    """Light contact under each wood block. Kept separate from the melodic takes."""
    song.note(SEAL, "E3", 1.23, 0.34, 0.218, pan=-0.316, spread=0.001)
    song.note(SEAL, "G3", 2.173, 0.29, 0.199, pan=0.262, spread=0.001)


def finale() -> Music:
    song = Music(
        Passage("Finale", 8, 14, 42.0, 1905, False, REC["finale_lufs"], onset=0.04, tail=3.96, breathe=0.026),
        (
            1.0,
            0.989,
            0.974,
            1.034,
            0.94,
            0.944,
            0.921,
            0.961,
            0.907,
            0.903,
            0.941,
            1.037,
            1.164,
            1.289,
        ),
    )
    _paper_skyline(song)
    _four_corners(song)
    _last_line(song)
    _pawprints(song)
    return song
