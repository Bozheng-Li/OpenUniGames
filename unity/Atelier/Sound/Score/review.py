"""Print two review reels from the audited masters. Neither is a game asset."""

from __future__ import annotations

import json

import numpy as np
from scipy.io import wavfile

from audit import DELIVERY, check, read, write
from console import measure
from resonators import HOME, RATE, Wave, level, rise

FOLDER = HOME / "Review"
CUES = {item["id"]: item for item in json.loads((HOME / "pack.json").read_text("utf8"))["clips"]}


def take(name: str) -> Wave:
    item = CUES[name]
    return read(HOME / item["file"], item["frames"])


def write_reel(name: str, y: Wave, index: list[dict]) -> None:
    result = measure(y)
    check(result["dbtp"] < -1.0, f"Reel {name} exceeds monitor headroom")
    wavfile.write(FOLDER / f"{name}.wav", RATE, np.rint(y * 32767).astype("<i2"))
    write(FOLDER / f"{name}.json", {"source": "Offline mix", "cues": index, **result})


def joins() -> None:
    pieces = []
    index = []
    span = 3 * RATE
    edge = round(0.129 * RATE)
    ramp = rise(np.linspace(0, 1, edge))[:, None]
    for i, name in enumerate(("Theme", "Spring", "Summer", "Autumn", "Winter")):
        x = take(name)
        excerpt = np.concatenate((x[-span:], x[:span]))
        excerpt[:edge] *= ramp
        excerpt[-edge:] *= ramp[::-1]
        pieces.append(excerpt)
        index.append({"id": name, "join": i * 6 + 3})
    write_reel("Joins", np.concatenate(pieces), index)


def desk() -> None:
    """A quick route with one stamp per season at the proposed linear gain ratios."""
    pieces = (
        ("Theme", 0.0, 0.0),
        ("Spring", 5.5, 29.86),
        ("Summer", 16.0, 16.46),
        ("Autumn", 26.0, 39.73),
        ("Winter", 36.0, 0.0),
        ("Finale", 46.0, 0.0),
    )
    events = (("StampSpring", 10.73), ("StampSummer", 25.827), ("StampAutumn", 32.746), ("StampWinter", 42.337))
    index = []
    total = round((pieces[-1][1] + CUES["Finale"]["duration"]) * RATE)
    mix = np.zeros((total, 2))
    for n, (name, start, offset) in enumerate(pieces):
        a = round(start * RATE)
        length = DELIVERY["ending_crossfade"] if name == "Finale" else DELIVERY["crossfade"]
        b = round((start + length) * RATE)
        z = total if n == len(pieces) - 1 else round((pieces[n + 1][1] + DELIVERY["crossfade"]) * RATE)
        x = take(name)
        if n:
            angle = np.linspace(0, np.pi * 0.5, b - a)[:, None]
            mix[a:b] *= np.cos(angle)
            mix[b:] = 0
            f = round(offset * RATE)
            mix[a:z] += x[f : f + z - a] * CUES[name]["gain"] * np.r_[np.sin(angle[:, 0]), np.ones(z - b)][:, None]
        else:
            mix[a:z] += x[: z - a] * CUES[name]["gain"]
        index.append({"id": name, "start": start, "source": offset})
    for name, start in events:
        sample = take(name)
        a = round(start * RATE)
        b = a + len(sample)
        t = np.arange(len(sample)) / RATE
        duck = rise(t / 0.065) * (1 - rise((t - 0.447) / 0.742))
        mix[a:b] *= (1.0 + (level(DELIVERY["stamp_duck_db"]) - 1.0) * duck)[:, None]
        mix[a:b] += sample * CUES[name]["gain"]
        index.append({"id": name, "start": start})
    monitor = 5.5
    index.append({"monitorDb": monitor})
    write_reel("Desk", mix * level(monitor), index)


if __name__ == "__main__":
    joins()
    desk()
