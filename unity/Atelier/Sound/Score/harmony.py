"""Voicing book. All pitches are written explicitly to keep inner lines playable."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Chord:
    root: str
    low: str
    body: str

    @property
    def keys(self) -> list[str]:
        return [self.root, self.low, *self.body.split()]


G = Chord("G2", "D3", "B3 D4 G4 B4")
G6 = Chord("G2", "D3", "B3 E4 A4 D5")
G9 = Chord("G2", "D3", "A3 B3 D4 A4")
G_B = Chord("B2", "G3", "B3 D4 G4 A4")
G_D = Chord("D2", "G3", "B3 D4 E4 G4")
G_F = Chord("F2", "D3", "G3 B3 E4 G4")
C = Chord("C3", "G3", "B3 E4 G4 D5")
C6 = Chord("C3", "G3", "A3 D4 E4 G4")
C9 = Chord("C3", "G3", "B3 D4 E4 A4")
C_E = Chord("E2", "C3", "G3 C4 D4 G4")
C_G = Chord("G2", "C3", "G3 B3 E4 G4")
Cm = Chord("C3", "G3", "Bb3 D4 Eb4 G4")
D = Chord("D2", "A2", "F#3 A3 D4 F#4")
D7 = Chord("D2", "A2", "F#3 C4 E4 A4")
D6 = Chord("D2", "A2", "F#3 B3 D4 E4")
D_F = Chord("F#2", "D3", "A3 D4 E4 A4")
Dsus = Chord("D2", "A2", "G3 C4 E4 A4")
C_D = Chord("D2", "A2", "G3 C4 D4 E4")
D_A = Chord("A2", "D3", "F#3 A3 D4 E4")
E = Chord("E2", "B2", "G3 B3 D4 G4")
E9 = Chord("E2", "B2", "G3 B3 D4 F#4")
E_B = Chord("B2", "E3", "G3 D4 F#4 B4")
E_D = Chord("D2", "B2", "G3 B3 E4 G4")
E7 = Chord("E2", "B2", "G#3 D4 E4 B4")
A = Chord("A2", "E3", "G3 C4 E4 A4")
A9 = Chord("A2", "E3", "G3 B3 C4 E4")
A_C = Chord("C3", "A3", "C4 E4 G4 B4")
A7 = Chord("A2", "E3", "G3 C#4 E4 B4")
A_D = Chord("D2", "A2", "G3 C4 E4 A4")
B = Chord("B2", "F#3", "A3 D4 F#4 A4")
B7 = Chord("B2", "F#3", "A3 D#4 F#4 B4")
B_D = Chord("D3", "B3", "D4 F#4 A4 B4")
B_Ds = Chord("D#2", "B2", "F#3 A3 D#4 F#4")
Fh = Chord("F#2", "C3", "E3 A3 C4 E4")
Fs = Chord("F#2", "B2", "F#3 B3 D#4 F#4")
F = Chord("F2", "C3", "A3 C4 E4 G4")
