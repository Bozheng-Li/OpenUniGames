"""Audit the actual printed WAV files, their score tables and a Vorbis proxy."""

from __future__ import annotations

import csv
import hashlib
import json
import platform
import subprocess
import wave
from pathlib import Path

import numpy as np
import scipy
from scipy import signal

from console import measure
from render import LIBRARY
from resonators import CONFIG, HOME, RATE, REC, Wave

DELIVERY = CONFIG["delivery"]


def check(test: bool, message: str) -> None:
    if not test:
        raise ValueError(message)


def db(value: float) -> float:
    return round(float(20 * np.log10(max(value, 1.0e-10))), 4)


def rms(x: Wave) -> float:
    return float(np.sqrt(np.mean(np.square(x), dtype=np.float64)))


def read(path: Path, frames: int) -> Wave:
    with wave.open(str(path), "rb") as f:
        valid = (2, 2, RATE, frames, "NONE")
        check(tuple(f.getparams()[:5]) == valid, f"{path.name} unexpected format or duration")
        data = np.frombuffer(f.readframes(frames), dtype="<i2")
        check(data.size == 2 * frames, f"Short read in {path.name}")
        check(not np.any((data == -32768) | (data == 32767)), f"Full-scale PCM code in {path.name}")
    return data.reshape(-1, 2).astype(np.float32) / 32768.0


def contour(y: Wave) -> dict[str, float]:
    """Compare the cross-boundary steps with ordinary steps at the same rate."""
    edge = np.concatenate((y[-2:], y[:2]))
    first = np.diff(edge, axis=0)
    slope = float(np.max(abs(first[1])))
    bend = float(np.max(abs(np.diff(first, axis=0))))
    d = np.diff(y, axis=0)
    grad = np.quantile(np.abs(d), 0.999, overwrite_input=True)
    crest = float(np.max(np.abs(d)))
    diff = np.diff(d, axis=0)
    curvature = np.quantile(np.abs(diff), 0.999, overwrite_input=True)
    span = round(RATE * 0.08)
    return {
        "stepDbfs": db(slope),
        "stepOverP999": round(float(slope / grad), 5),
        "bendDbfs": db(bend),
        "bendOverP999": round(float(bend / curvature), 5),
        "maxInteriorStepDbfs": db(crest),
        "leading80msDbfs": db(rms(y[:span])),
        "trailing80msDbfs": db(rms(y[-span:])),
    }


def tonal(y: Wave) -> dict[str, float]:
    """Measure the fold-down loss, bass and treble fractions, and 500 ms dynamics."""
    left, right = y.T
    correlation = float(np.corrcoef(left, right)[0, 1])
    power = rms(y)
    frame = RATE // 2
    chunks = y[: len(y) // frame * frame].reshape((-1, frame, 2))
    short = np.sqrt(np.mean(chunks**2, axis=(1, 2), dtype=np.float64))
    low, mid, high = np.quantile(short, [0.01, 0.50, 0.95])
    spectrum = np.zeros(2049, dtype=np.float64)
    # Four-second batches limit the size of the spectral analysis workspace.
    for channel in (left, right):
        for offset in range(0, len(y) - 4095, 4 * RATE):
            part = channel[offset : offset + 4 * RATE]
            f, energy = signal.welch(part, fs=RATE, nperseg=4096, noverlap=2048)
            spectrum += energy * len(part)
    spectrum /= np.sum(spectrum)
    return {
        "rmsDbfs": db(power),
        "samplePeakDbfs": db(float(np.max(np.abs(y)))),
        "crestDb": db(float(np.max(np.abs(y))) / power),
        "maxAbsDc": float(np.max(abs(np.mean(y, axis=0, dtype=np.float64)))),
        "stereoCorrelation": round(correlation, 5),
        "rightMinusLeftDb": db(rms(right) / rms(left)),
        "monoFoldDb": db(rms((left + right) * 0.5) / power),
        "rms500msDbfsP01": db(low),
        "rms500msDbfsP50": db(mid),
        "rms500msDbfsP95": db(high),
        "energyBelow40HzDb": db(float(np.sqrt(np.sum(spectrum[f < 40])))),
        "energyAbove6kHzDb": db(float(np.sqrt(np.sum(spectrum[f > 6000])))),
        "energyAbove12kHzDb": db(float(np.sqrt(np.sum(spectrum[f > 12000])))),
    }


def vorbis_proxy(path: Path, x: Wave, loop: bool) -> dict:
    """Exercise FFmpeg's native Vorbis encoder. Unity is a separate decoder test."""
    base = ["ffmpeg", "-nostdin", "-v", "error", "-threads", "1"]
    enc = [
        *base,
        "-i",
        str(path),
        "-c:a",
        "vorbis",
        "-strict",
        "experimental",
        "-q:a",
        str(REC["vorbis_quality"]),
        "-f",
        "ogg",
        "pipe:1",
    ]
    dec = [*base, "-i", "pipe:0", "-c:a", "pcm_f32le", "-ar", str(RATE), "-ac", "2", "-f", "f32le", "pipe:1"]
    stream = subprocess.check_output(enc)
    decoded = subprocess.check_output(dec, input=stream)
    y = np.frombuffer(decoded, dtype="<f4").reshape(-1, 2)
    check(np.isfinite(y).all(), f"{path.name} nonfinite Vorbis output")
    meter = measure(y)
    check(meter["dbtp"] < -0.5, f"{path.name} proxy overshoot")
    window = min(32768, len(y), len(x))
    cross = signal.correlate(y[:window, 0], x[:window, 0])
    lag = int(np.argmax(cross) - window + 1)
    start_x, start_y = max(0, -lag), max(0, lag)
    count = min(len(x) - start_x, len(y) - start_y)
    a = x[start_x : start_x + count]
    b = y[start_y : start_y + count]
    ratio = rms(a) / rms(a - b)
    result = {
        "kbps": round(len(stream) * 8 * RATE / len(x) / 1000, 3),
        "decodedFrames": len(y),
        "extraFrames": len(y) - len(x),
        "initialLag": lag,
        "alignedSignalToDifferenceDb": db(ratio),
        **meter,
    }
    if loop:
        result["rawJoin"] = contour(y)
        result["alignedJoin"] = contour(b)
    return result


def score_info(name: str) -> dict:
    song = LIBRARY[name].build()
    p = song.piece
    folder = HOME / "Notation"
    info = json.loads((folder / f"{name}.json").read_text(encoding="utf8"))
    check(info["name"] == p.name and info["loop"] == p.loop, name + " stale score")
    check(info["events"] == len(song.parts) and info["frames"] == p.frames, name + " stale durations")
    check(np.allclose(info["barStarts"], song.starts + p.onset, atol=1.0e-6, rtol=0), name + " stale tempo map")
    check(abs(info["offsetSamples"]) <= round(RATE * 0.005), name + " excessive rotation")
    with (folder / f"{name}.csv").open(encoding="utf8", newline="") as f:
        sheet = list(csv.DictReader(f))
    check(len(sheet) == info["events"], name + " stale event table")
    for n, (part, row) in enumerate(zip(sorted(song.parts, key=lambda item: item.at), sheet, strict=True)):
        matches = (
            int(row["sample"]) == round(part.at * RATE) % p.frames
            and int(row["key"]) == part.key
            and int(row["seed"]) == part.seed
            and float(row["gate"]) == round(part.gate, 6)
            and float(row["force"]) == round(part.dynamics, 4)
            and float(row["pan"]) == round(part.pan, 4)
            and row["part"] == part.voice.label
        )
        check(matches, f"{name} stale event {n + 1}")
    return info


def review(name: str) -> tuple[dict, dict]:
    cue = LIBRARY[name]
    score = score_info(name)
    path = HOME / "Audio" / f"{name}.wav"
    y = read(path, score["frames"])
    meter = measure(y)
    check(meter["dbtp"] <= REC["peak_ceiling_dbtp"], name + " true peak")
    check(abs(meter["lufs"] - score["target"]) <= REC["loudness_tolerance"], name + " loudness")
    check(all(score[k] == v for k, v in meter.items()), name + " stale loudness readings")
    stats = tonal(y)
    limit = REC["max_stamp_imbalance_db"] if cue.meter == "free" else REC["max_music_imbalance_db"]
    check(abs(stats["rightMinusLeftDb"]) <= limit, name + " stereo balance")
    check(stats["stereoCorrelation"] >= REC["min_stereo_correlation"], name + " mono cancellation")
    check(stats["maxAbsDc"] < REC["max_dc"], name + " DC bias")
    result = {"id": name, "fullScaleCodes": 0, **meter, **stats}
    if score["loop"]:
        edge = contour(y)
        check(max(edge["stepOverP999"], edge["bendOverP999"]) <= REC["max_seam_factor"], name + " loop boundary")
        result["join"] = edge
    else:
        check(not np.any(y[:8]) and not np.any(y[-8:]), name + " one-shot edges")
        tail = db(float(np.max(abs(y[-round(RATE * 0.04) :]))))
        check(tail <= REC["max_single_tail_dbfs"], name + " tail cut")
        result["last40msPeakDbfs"] = tail
    if REC["test_vorbis"]:
        result["vorbisProxy"] = vorbis_proxy(path, y, score["loop"])
    item = {
        "id": name,
        "title": cue.title,
        "file": path.relative_to(HOME).as_posix(),
        "use": cue.use,
        "stageRange" if cue.use == "stage" else "transition": list(cue.stages),
        "gain": DELIVERY[cue.gain],
        "pitch": 1,
        "duration": round(len(y) / RATE, 7),
        "frames": len(y),
        "loop": score["loop"],
        "meter": cue.meter,
        "pulse": cue.pulse,
        "meanBpm": cue.bpm or None,
        "bars": score["bars"] if cue.bpm else None,
        "events": score["events"],
        "score": f"Notation/{name}.json",
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        **meter,
    }
    return result, item


def write(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf8")


def main() -> None:
    log = []
    cues = []
    expected = {n + ".wav" for n in LIBRARY}
    check(expected == {f.name for f in (HOME / "Audio").glob("*.wav")}, "Unexpected or missing WAV")
    for name in LIBRARY:
        detail, info = review(name)
        log.append(detail)
        cues.append(info)
        print(name, "passed", info["lufs"], "LUFS", info["dbtp"], "dBTP", flush=True)
    app = subprocess.check_output(["ffmpeg", "-version"], text=True).splitlines()[0].split(" ")[2]
    versions = {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "ffmpeg": app,
    }
    proof = HOME / "Review"
    proof.mkdir(exist_ok=True)
    write(
        proof / "inspection.json",
        {
            "versions": versions,
            "rules": REC,
            "vorbis": "FFmpeg native encoder and decoder, sample-aligned and raw",
            "clips": log,
        },
    )
    write(
        HOME / "pack.json",
        {
            "format": "PCM16",
            "rate": RATE,
            "channels": 2,
            "settings": DELIVERY,
            "totalFrames": sum(x["frames"] for x in cues),
            "events": sum(x["events"] for x in cues),
            "clips": cues,
        },
    )


if __name__ == "__main__":
    main()
