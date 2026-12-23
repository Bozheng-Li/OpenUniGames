"""Four mutations of the opening figure after the physical contact of a seal."""

from __future__ import annotations

from performance import Music, Passage
from resonators import BRUSH, CHIME, DRUM, GUITAR, KEYS, MARIMBA, REC, SEAL, SHAKE, SHORT, TAP


def _stamp(name: str, key: str, tail: float, seed: int) -> Music:
    song = Music(Passage(name, 2, 1, 2.0, seed, False, REC["stamp_lufs"], tail=tail, breathe=0))
    song.mark(0, "Seal and reply")
    song.note(SEAL, key, 0.012, 0.137, 0.665, spread=0.001)
    song.note(BRUSH, "E5", 0.023, 0.266, 0.533, pan=0.01, spread=0.001)
    return song


def flower() -> Music:
    song = _stamp("StampSpring", "F#3", 0.184, 103)
    song.note(TAP, "D4", 0.042, 0.084, 0.372, pan=0.031)
    for key, time, energy, side in (
        ("E4", 0.086, 0.544, -0.27),
        ("G4", 0.212, 0.578, -0.131),
        ("A4", 0.342, 0.617, 0.031),
        ("D5", 0.523, 0.716, 0.179),
        ("B4", 0.716, 0.498, 0.318),
    ):
        song.note(MARIMBA, key, time, 0.341, energy, pan=side, spread=0.002)
    song.chord(CHIME, "G4 B4 D5", 0.542, 0.584, 0.441, roll=0.045)
    song.note(CHIME, "G5", 0.798, 0.51, 0.514, pan=-0.183)
    return song


def sun() -> Music:
    song = _stamp("StampSummer", "G3", 0.061, 257)
    song.note(DRUM, "C2", 0.023, 0.162, 0.408)
    song.note(SHAKE, "E4", 0.196, 0.106, 0.484)
    song.note(SHAKE, "E4", 0.424, 0.113, 0.357)
    song.chord(SHORT, "G3 D4 E4", 0.083, 0.167, 0.474, roll=0.012)
    song.chord(SHORT, "A3 D4 G4", 0.271, 0.137, 0.431, roll=0.009)
    for j, (key, at) in enumerate((("G4", 0.116), ("A4", 0.242), ("D5", 0.359), ("E5", 0.528), ("D5", 0.677))):
        song.note(MARIMBA, key, at, 0.318, 0.467 + 0.041 * j, pan=0.193 - 0.106 * j, spread=0.002)
    song.chord(GUITAR, "D4 A4 B4 G5", 0.671, 0.569, 0.402, roll=0.023)
    song.note(CHIME, "B5", 0.543, 0.527, 0.425, pan=0.264)
    return song


def leaf() -> Music:
    song = _stamp("StampAutumn", "E3", 0.329, 352)
    song.note(BRUSH, "B4", 0.243, 0.524, 0.604, pan=-0.271)
    song.chord(GUITAR, "E3 B3 G4", 0.074, 0.447, 0.407, roll=0.027)
    for key, at, v in (
        ("D5", 0.134, 0.574),
        ("B4", 0.243, 0.533),
        ("A4", 0.451, 0.464),
        ("G4", 0.557, 0.549),
        ("E4", 0.762, 0.536),
    ):
        song.note(KEYS, key, at, 0.357, v, pan=0.293 - 0.659 * at, spread=0.004)
    song.chord(MARIMBA, "E4 B4", 0.751, 0.334, 0.433, roll=0.068)
    song.note(CHIME, "G5", 0.786, 0.527, 0.474)
    return song


def snow() -> Music:
    song = _stamp("StampWinter", "D3", 0.741, 489)
    song.chord(KEYS, "D3 G3 B3 E4", 0.131, 0.951, 0.331, roll=0.037)
    song.chord(CHIME, "E4 G4 A4 D5", 0.107, 0.591, 0.541, roll=0.147)
    song.note(KEYS, "B4", 0.811, 0.669, 0.454, pan=-0.054)
    song.note(CHIME, "G5", 0.874, 0.753, 0.475, pan=0.2)
    song.note(CHIME, "D6", 1.034, 0.579, 0.291, pan=0.31)
    song.note(BRUSH, "A4", 0.643, 0.316, 0.229, pan=-0.241)
    return song
