"""Night at the library. A slow chiming reply from each side of the road."""

from __future__ import annotations

from performance import Music, Passage
from resonators import BRUSH, CHIME, CLOTH, GUITAR, MUSIC_BOX, PIPE, REC, TASTO, TINE, VIOLA


def _left_hand(song: Music) -> None:
    # Offbeat hand crossings below the upper staff. In the centre eight the
    # tone bars take the lower part so the cello can emerge between registers.
    first = (
        "G2@0:6 D3@1.037:5 B3@3.02:3.9 A3@5.926:1.7",
        "E2@0:6 B2@.942:4.9 G3@2.174:4 B3@4.182:3.42",
        "C3@0:6 G3@1.071:5.7 B3@2.017:4.54 E4@5.79:1.7",
        "B2@0:6 F#3@1.842:4.5 A3@3.111:3.5 D4@4.121:3",
        "A2@0:7 E3@.97:5 G3@2.039:4 C4@3.091:3 E3@6.073:2",
        "B2@0:6 D3@1.117:5 G3@2.071:3.4 D4@3.136:3.88",
        "C3@0:6 G3@1.13:5 A3@3.139:3.5 B3@4.827:2.04",
        "D2@0:6 A2@1.062:6.7 G3@2.11:2 C4@3.108:2 F#3@4.222:3 A3@5.131:2",
    )
    for bar, notes in enumerate(first):
        song.gesture(
            bar,
            notes,
            CLOTH,
            (0.331, 0.299, 0.306, 0.294, 0.307, 0.287, 0.322, 0.294)[bar],
            pan=-0.164,
            gate=0.941,
        )

    inner = (
        ("E2 B2 G3", "F#4@2.271:2.22 D4@5.243:1.97"),
        ("F#2 C3 A3", "E4@2.074:3.43 C4@4.131:2.92"),
        ("G2 D3 B3", "D4@1.923:2.14 B3@5.089:2.713"),
        ("B2 D3 G3", "D4@1.986:1.803 B3@3.153:2.321 D4@6.01:2.031"),
        ("C3 G3 B3", "E4@3.229:3.57"),
        ("C3 G3 A3", "Eb4@1.908:3.22 D4@4.147:2.67"),
        ("D2 G3 B3", "A3@2.795:3.46 D4@5.087:2"),
        ("D2 A2 C4", "G3@.794:3.118 F#3@4.162:3 E4@5.198:2"),
    )
    for bar, (chord, notes) in enumerate(inner, 8):
        song.chord(TINE, chord, 8 * bar, 5.691, 0.309, roll=0.108 if bar % 2 else 0.079, pan=-0.11)
        song.gesture(bar, notes, CLOTH, 0.262, pan=0.254, gate=0.941)

    last = (
        "G2@0:6 D3@1.022:5 B3@2.089:3.424 D4@3.17:3.1 B3@5.097:2.09",
        "F#2@0:6 A2@1.029:5 D3@2.131:3.672 A3@4.07:3 E4@5.123:2",
        "E2@0:6 B2@.953:5 G3@2.111:4 B3@3.131:3 D4@4.109:3 G3@6.023:2",
        "D2@0:6 B2@1.037:4.3 G3@2.058:3.84 B3@3.103:4.117 D4@4.94:2 A3@6.139:1.83",
        "C3@0:6 G3@1.052:5 E4@2.111:3.721 D4@5.074:2.023",
        "B2@0:7 G3@1.387:4.171 B3@3.154:3.01",
        "A2@0:6 E3@1.166:5 G3@2.192:4 C4@3.041:3 D4@4.091:2",
        "D2@0:7 A2@1.111:5 G3@2.276:2.43 F#3@4.091:3.9 A3@5.167:3",
    )
    for bar, notes in enumerate(last, 16):
        song.gesture(
            bar,
            notes,
            CLOTH,
            (0.356, 0.307, 0.338, 0.314, 0.326, 0.311, 0.302, 0.291)[bar - 16],
            pan=-0.124,
            gate=0.93,
        )


def _windows(song: Music) -> None:
    song.mark(0, "Frost on the letter slot")
    song.line(
        TINE,
        0,
        "- E4 G4 A4:2 D5:3 | B4:2 A4 G4:2 E4 D4:2 | -:2 E4 G4 B4:2 D5 E5 | F#5:2 D5:2 B4:2 -:2",
        (0.462, 0.447),
        gate=0.921,
        pan=0.061,
    )
    song.gesture(1, "E5@5.827:2 B4@6.878:2", MUSIC_BOX, 0.231, pan=-0.218)
    song.gesture(3, "F#4@4.336:2 A4@5.34 B4@6.319:2", MUSIC_BOX, 0.318, pan=-0.192)
    song.line(TASTO, 2, "E3:4 G3:3 - | F#3:3 D3:2 -:3", (0.247, 0.202), pan=-0.233, legato=True)
    song.line(
        MUSIC_BOX,
        4,
        "C5:2 B4 A4:2 G4 E4:2 | G4:2 E4 D4:3 -:2 | - E4 G4 A4:2 E5 D5:2 | C5:2 A4:3 -:3",
        (0.469, 0.421),
        pan=0.117,
        gate=0.913,
    )
    song.line(
        TINE,
        4,
        "A3:4 E4:3 - | G3:2 B3:2 D4:2 E4 G4 | B3:4 C4:3 - | A3:4 D4 F#4 A4:2",
        (0.275, 0.362),
        pan=-0.058,
        gate=0.951,
    )
    song.gesture(6, "E5@5.072:2 D5@6.04:2", CHIME, 0.267, pan=-0.316)
    song.note(BRUSH, "A4", 61.473, 1.171, 0.199, pan=-0.318)


def _stair(song: Music) -> None:
    song.mark(8, "Snow steps below a reading lamp")
    song.line(
        TASTO,
        8,
        "E3:3 G3 A3:2 B3:2 | A3:2 C4 E4:2 C4 A3:2 | G3:3 B3 D4:2 E4:2 | D4:4 -:4",
        (0.354, 0.432),
        pan=0.013,
        gate=0.938,
        legato=True,
    )
    song.line(
        MUSIC_BOX,
        8,
        "-:3 B4 F#5:2 D5:2 | -:3 C5 E5:2 A4:2 | B4:2 -:3 G4 A4 B4 | D5:3 B4:2 A4 G4 D4",
        (0.309, 0.419),
        pan=0.184,
        gate=0.827,
    )
    song.gesture(10, "D5@.018:3", CHIME, 0.238, pan=-0.334)
    song.gesture(11, "G4@5.917:1.57 B4@6.954:1.37", GUITAR, 0.257)
    song.line(
        TASTO,
        12,
        "C4:3 E4 D4:3 C4 | G3:3 Eb3 C3:3 - | D3:3 G3 B3:2 A3:2 | G3:3 F#3:3 -:2",
        (0.396, 0.301),
        pan=0.013,
        gate=0.923,
        legato=True,
    )
    song.line(
        CLOTH,
        12,
        "E4:2 G4 B4 D5:3 E5 | Eb5:3 D5 C5:2 G4:2 | B4:2 A4 G4:2 E4 D4:2 | A4:3 - F#4 E4 D4:2",
        (0.427, 0.396),
        pan=0.112,
        gate=0.944,
    )
    song.line(
        VIOLA,
        12,
        "-:3 G3:4 - | Eb4:3 D4:2 C4:2 - | B3:5 -:3 | A3:4 -:4",
        (0.177, 0.204),
        pan=-0.279,
        gate=0.936,
        legato=True,
    )
    song.gesture(12, "B4@3.223:2 E5@6.903:2", CHIME, 0.234, pan=-0.37)
    song.gesture(15, "D5@1.037:2 A4@2.192:2 F#4@4.163:2", MUSIC_BOX, 0.279, pan=-0.284)
    song.note(BRUSH, "A4", 124.299, 1.26, 0.174, pan=0.367)


def _road(song: Music) -> None:
    song.mark(16, "Two shadows take the long way back")
    song.line(
        PIPE,
        16,
        "- E4 G4 A4 D5:3 B4 | A4:3 F#4:2 E4 D4:2 | G4:2 B4 D5 E5:2 F#5 E5 | D5:4 B4:2 -:2",
        (0.418, 0.391),
        pan=0.029,
        gate=0.919,
        legato=True,
    )
    song.line(
        TINE,
        16,
        "B3:3 G4:2 A4 G4 E4 | D4:3 A3 D4:3 - | B3:3 D4 E4:3 - | G4:3 - B4 A4 G4 E4",
        (0.271, 0.362),
        pan=0.173,
        gate=0.932,
    )
    song.line(
        TASTO,
        17,
        "-:2 D3:5 - | G3:4 E3:4 | B3:3 G3:3 -:2 | C4:4 B3 A3 G3:2 | D3:4 -:4",
        (0.237, 0.212),
        pan=-0.209,
        gate=0.947,
        legato=True,
    )
    song.gesture(18, "F#5@5.944:2 E5@6.928:2", CHIME, 0.217, pan=0.334)
    song.line(
        TINE,
        20,
        "E4:2 G4 A4:2 D5 B4 G4 | D5:3 B4 A4:2 -:2 | E4:3 G4 A4:3 - | G4:3 F#4 D4:3 -",
        (0.416, 0.329),
        pan=0.092,
        gate=0.934,
    )
    song.gesture(20, "E5@.148:2 D5@1.159:2 B4@2.237:2", MUSIC_BOX, 0.351, pan=-0.163)
    song.gesture(21, "D5@4.394:2 B4@5.391:2 G4@6.524:2", MUSIC_BOX, 0.354, pan=-0.161)
    song.gesture(22, "E5@.118:3 B4@3.267:2 G4@5.166:2", CHIME, 0.292, pan=0.229)
    song.gesture(23, "A4@4.087:2 D5@6.019:3", MUSIC_BOX, 0.27, pan=0.181)


def winter() -> Music:
    song = Music(
        Passage("Winter", 8, 24, 96.0, 1219, True, REC["night_lufs"], breathe=0.03),
        (
            1.063,
            0.975,
            0.984,
            1.052,
            1.037,
            0.998,
            0.987,
            1.097,
            0.959,
            0.982,
            0.945,
            0.991,
            0.974,
            1.067,
            0.997,
            1.099,
            0.955,
            0.979,
            0.947,
            0.991,
            1.028,
            1.034,
            1.066,
            1.119,
        ),
    )
    _left_hand(song)
    _windows(song)
    _stair(song)
    _road(song)
    return song
