"""Offline proofs arranged at the actual gait and jump timing."""

from __future__ import annotations

import numpy as np
from scipy.io import wavfile

from check import PROOF, sound, write
from contact import LEVEL, RATE, STUDIO, Wave, gain, ramp
from ground import GROUNDS, step
from press import CUES, decimate, meter


def save(name: str, y: Wave, cues: list, monitor_db: float) -> None:
    y = y * gain(monitor_db)
    levels = meter(y)
    if levels["dbtp"] > -0.7 or not np.isfinite(y).all():
        raise ValueError(f"{name} needs more headroom")
    path = PROOF / (name + ".wav")
    wavfile.write(path, RATE, np.rint(32767.0 * y).astype("<i2"))
    write(path.with_suffix(".json"), {"monitorDb": monitor_db, "events": cues, **levels})


def walk(samples: dict[str, Wave]) -> None:
    """Walk eight steps on each surface, jump, land, shake, then roll three turns."""
    period = round(RATE * STUDIO["step_period"])
    stride = 8 * period + round(0.32 * RATE)
    start = round(0.12 * RATE)
    length = stride * len(GROUNDS)
    result = np.zeros(length + round(7.91 * RATE))
    cues = []
    for j, name in enumerate(GROUNDS):
        a = stride * j + start
        order = (1, 2, 3, 4, 2, 4, 1, 3)
        cues.append({"material": name, "start": round(a / RATE, 5), "order": list(order)})
        for n, k in enumerate(order):
            x = samples[name + str(k)]
            at = a + n * period
            result[at : at + len(x)] = x
    for name, offset in (
        ("Jump", 0.09),
        ("Land", 0.09 + STUDIO["jump_duration"]),
        ("Ruffle", 1.644),
        ("Roll", 2.803),
    ):
        at = length + round(offset * RATE)
        x = samples[name]
        if name == "Roll":
            x = np.tile(x, 3)
            edge = round(RATE * 0.051)
            x[:edge] *= ramp(np.linspace(0.0, 1.0, edge))
            x[-edge:] *= ramp(np.linspace(1.0, 0.0, edge))
        result[at : at + len(x)] = x
        cues.append({"action": name, "start": round(at / RATE, 5)})
    save("Walk", result, cues, 0.0)


def layers() -> None:
    """Solo the paw, substrate, loose material and composite at their relative levels."""
    base = {"Paw", "FoldedPaw"}
    middle = {
        "Paper": {"Cellulose", "UnderSheets"},
        "Wood": {"Plank", "Bearer"},
        "Snow": {"PackedSnow"},
        "Lawn": {"Earth"},
        "Track": {"Rubber"},
        "Tile": {"Glaze"},
        "Leaves": {"LeafLitter"},
    }
    interval = round(0.367 * RATE)
    stride = 4 * interval + round(RATE * 0.27)
    result = np.zeros(len(GROUNDS) * stride)
    cues = []
    for j, name in enumerate(GROUNDS):
        source = step(name, 4)
        layers = source.layers
        total = decimate(source)
        factor = 0.523 / max(abs(total))
        top = set(layers) - middle[name] - base
        intro = round(0.08 * RATE) + j * stride
        for n, (role, group) in enumerate(
            (("Pad", base), ("Body", middle[name]), ("Edges", top), ("Composite", set(layers)))
        ):
            source.layers = {k: v for k, v in layers.items() if k in group}
            x = decimate(source)
            start = intro + interval * n
            cues.append({"id": source.name, "role": role, "parts": sorted(group), "start": round(start / RATE, 5)})
            result[start : start + len(x)] = x * factor
    save("Layers", result, cues, 0.0)


def route(samples: dict[str, Wave]) -> None:
    """A short crossing at the recommended relative gains. No music or game mix."""
    result = np.zeros(round(15.4 * RATE))
    cues = []

    def put(name: str, at: float, *, multiplier: float = 1.0, copies: int = 1) -> None:
        x = samples[name]
        if copies > 1:
            x = np.tile(x, copies)
            rise = round(0.053 * RATE)
            x[:rise] *= ramp(np.linspace(0.0, 1.0, rise))
            x[-rise:] *= ramp(np.linspace(1.0, 0.0, rise))
        start = round(at * RATE)
        volume = CUES[name].volume * multiplier
        result[start : start + len(x)] += x * volume
        cues.append({"id": name, "time": round(at, 4), "gain": round(volume, 4), "copies": copies})

    for i, (name, order) in enumerate((("Paper", "1234"), ("Lawn", "2143"), ("Leaves", "1324"), ("Wood", "4321"))):
        for k, n in enumerate(order):
            put(name + n, 0.19 + STUDIO["step_period"] * (4 * i + k))
    put("Jump", 4.87)
    land = 4.87 + STUDIO["jump_duration"]
    put("Land", land)
    put("Tile1", land + 0.017, multiplier=LEVEL["land_overlay_gain"] / LEVEL["step_gain"])
    for i, n in enumerate("24133421"):
        name = "Tile" if i < 4 else "Track"
        put(name + n, land + 0.303 + STUDIO["step_period"] * i)
    put("Roll", 8.308, copies=2)
    for i, n in enumerate("4312"):
        put(
            "Snow" + n, 11.73 + STUDIO["step_period"] * i, multiplier=LEVEL["night_step_gain"] / LEVEL["step_gain"]
        )
    put("Ruffle", 13.067)
    put("Paper2", 14.087)
    put("Paper4", 14.377)
    put("Paper1", 14.667)
    save("Route", result, cues, 13.1)


def main() -> None:
    clips = {name: sound(name) for name in CUES}
    walk(clips)
    layers()
    route(clips)


if __name__ == "__main__":
    main()
