"""Read the actual mono files. Measure overlap, physical scale and repeat variation."""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import wave
from itertools import combinations
from pathlib import Path

import numpy as np
import scipy
from scipy import signal

from contact import LEVEL, RATE, ROOT, SETTINGS, STUDIO, Wave, db, rms
from ground import GROUNDS
from press import CUES, Cue, meter, train

LIMIT = SETTINGS["checks"]
PROOF = ROOT / "Review"


def verify(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def sound(name: str) -> Wave:
    definition = CUES[name].build()
    source = ROOT / "Audio" / f"{name}.wav"
    with wave.open(str(source), "rb") as raw:
        actual = raw.getparams()
        verify(actual[:5] == (1, 2, RATE, definition.length, "NONE"), name + " bad PCM layout")
        data = np.frombuffer(raw.readframes(actual.nframes), dtype="<i2")
    verify(len(data) == definition.length, name + " frame count")
    verify(not np.any((data == 32767) | (data == -32768)), name + " full scale")
    return data.astype(np.float64) / 32768.0


def splice(y: Wave) -> dict:
    edge = np.diff(np.r_[y[-2:], y[:2]])
    d = np.diff(y)
    s = abs(edge[1])
    turn = float(np.max(abs(np.diff(edge))))
    first = float(s / np.quantile(abs(d), 0.999))
    second = float(turn / np.quantile(abs(np.diff(d)), 0.999))
    return {
        "stepDbfs": round(db(s), 3),
        "firstOverP999": round(first, 5),
        "secondOverP999": round(second, 5),
        "rmsDelta40msDb": round(db(rms(y[:1764]) / rms(y[-1764:])), 4),
    }


def describe(x: Wave) -> dict:
    window = signal.windows.tukey(len(x), alpha=0.023)
    spectrum = np.abs(np.fft.rfft(x * window)) ** 2
    frequencies = np.fft.rfftfreq(len(x), 1 / RATE)
    spectrum /= np.sum(spectrum)
    energy = np.cumsum(x * x)
    points = np.searchsorted(energy, energy[-1] * np.array([0.05, 0.5, 0.95]))
    active = np.flatnonzero(abs(x) > 0.008)
    bands = ((0, 180), (180, 500), (500, 1800), (1800, 5800), (5800, 12001), (12001, RATE / 2 + 1))
    return {
        "samplePeakDbfs": round(db(float(max(abs(x)))), 4),
        "rmsDbfs": round(db(rms(x)), 4),
        "crestDb": round(db(float(max(abs(x))) / rms(x)), 4),
        "dc": float(np.mean(x)),
        "onsetMs": round(float(active[0]) * 1000 / RATE, 3),
        "endMs": round(float(active[-1]) * 1000 / RATE, 3),
        "energyTimesMs": np.round(points * 1000 / RATE, 2).tolist(),
        "centroidHz": round(float(spectrum @ frequencies), 2),
        "bandFraction": [
            round(float(np.sum(spectrum[(frequencies >= a) & (frequencies < b)])), 6) for a, b in bands
        ],
    }


def pairings(copies: list[Wave]) -> list[dict]:
    differences = []
    for (a, x), (b, y) in combinations(enumerate(copies, 1), 2):
        q = signal.correlate(x, y, mode="full")
        lags = signal.correlation_lags(len(x), len(y))
        q = np.abs(q) / (np.linalg.norm(x) * np.linalg.norm(y))
        k = int(np.argmax(q))
        differences.append(
            {
                "takes": [a, b],
                "maxAbsoluteCorrelation": round(float(q[k]), 5),
                "lagMs": round(float(lags[k]) * 1000 / RATE, 2),
            }
        )
    return differences


def report(cue: Cue, x: Wave) -> tuple[dict, dict]:
    name = cue.name
    level = meter(train(cue, x))
    verify(level["dbtp"] <= STUDIO["peak_ceiling_dbtp"], name + " inadequate headroom")
    verify(abs(level["lufs"] - cue.target) <= LIMIT["max_lufs_error"], name + " wrong loudness")
    result = {"id": name, "fullScaleCodes": 0, "targetLufs": round(cue.target, 2), **level, **describe(x)}
    verify(abs(result["dc"]) <= LIMIT["max_dc"], name + " excess DC")
    if name == "Roll":
        join = splice(x)
        verify(abs(len(x) - RATE * STUDIO["roll_period"]) < 0.1, name + " wrong period")
        verify(max(join["firstOverP999"], join["secondOverP999"]) < LIMIT["max_seam_ratio"], name + " seam")
        result["join"] = join
    else:
        verify(not np.any(x[:8]) and not np.any(x[-8:]), name + " cut edge")
        verify(result["onsetMs"] <= LIMIT["max_onset_ms"], name + " delayed contact")
        result["last5msPeakDbfs"] = round(db(float(max(abs(x[-220:])))), 4)
        verify(result["last5msPeakDbfs"] <= LIMIT["max_tail_dbfs"], name + " short tail")
    path = ROOT / "Audio" / (name + ".wav")
    item = {
        "id": name,
        "label": cue.title,
        "file": path.relative_to(ROOT).as_posix(),
        "kind": "footstep" if cue.material else "body",
        "loop": name == "Roll",
        "frames": len(x),
        "seconds": round(len(x) / RATE, 7),
        "gain": cue.volume,
        "testPeriod": cue.period,
        "testLufs": level["lufs"],
        "dbtp": level["dbtp"],
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }
    if cue.variant:
        item.update({"material": cue.material, "variant": cue.variant, "gesture": cue.gesture})
    return result, item


def write(path: Path, content: dict) -> None:
    path.write_text(json.dumps(content, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf8")


def main() -> None:
    PROOF.mkdir(exist_ok=True)
    files = {p.stem for p in (ROOT / "Audio").glob("*.wav")}
    verify(files == set(CUES), "Missing or extra audio files")
    rows = []
    clips = []
    signals = {}
    for name, cue in CUES.items():
        samples = sound(name)
        signals[name] = samples
        data, info = report(cue, samples)
        rows.append(data)
        clips.append(info)
        print(
            name,
            data["lufs"],
            data["dbtp"],
            data["onsetMs"],
            data["centroidHz"],
            data["energyTimesMs"],
            data.get("join", data.get("last5msPeakDbfs")),
            flush=True,
        )
    groups = []
    for label in GROUNDS:
        parts = [signals[label + str(i)] for i in range(1, 5)]
        pairs = pairings(parts)
        largest = max(q["maxAbsoluteCorrelation"] for q in pairs)
        verify(largest < LIMIT["max_variant_correlation"], label + " too similar")
        duration = round(STUDIO["step_period"] * RATE)
        steps = np.concatenate(
            [np.pad(parts[i - 1], (0, duration - len(parts[i - 1]))) for i in (1, 2, 3, 4, 2, 4, 1, 3)]
        )
        mixed = meter(np.tile(steps, 2))
        groups.append({"material": label, "pairs": pairs, "mixedGait": mixed})
        print(label, "variation", largest, "mixed", mixed)
    spread = round(float(np.ptp([material["mixedGait"]["lufs"] for material in groups])), 4)
    verify(spread <= LIMIT["max_gait_spread_lu"], "Inconsistent balance between surfaces")
    version = subprocess.check_output(["ffmpeg", "-version"], text=True).splitlines()[0].split()[2]
    write(
        PROOF / "inspection.json",
        {
            "versions": {
                "python": platform.python_version(),
                "numpy": np.__version__,
                "scipy": scipy.__version__,
                "ffmpeg": version,
            },
            "limits": LIMIT,
            "gaitSpreadLu": spread,
            "bandEdgesHz": [0, 180, 500, 1800, 5800, 12001, RATE / 2],
            "energyQuantiles": [0.05, 0.5, 0.95],
            "clips": rows,
            "materials": groups,
        },
    )
    write(
        ROOT / "pack.json",
        {
            "rate": RATE,
            "format": "PCM16",
            "channels": 1,
            "stepPeriod": STUDIO["step_period"],
            "jumpDuration": STUDIO["jump_duration"],
            "settings": LEVEL,
            "clips": clips,
        },
    )


if __name__ == "__main__":
    main()
