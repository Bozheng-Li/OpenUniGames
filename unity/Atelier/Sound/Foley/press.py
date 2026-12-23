"""Oversampled mono printing, measured over the in-game gait or action period."""

from __future__ import annotations

import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from functools import partial
from math import ceil

import numpy as np
from scipy import ndimage, signal

from contact import FS, LEVEL, OVER, RATE, STUDIO, Take, Wave, db, gain, ramp, rms
from ground import GROUNDS, step
from moves import MOVES
from pads import WALK


@dataclass(frozen=True, slots=True)
class Cue:
    name: str
    title: str
    build: Callable[[], Take]
    target: float
    volume: float
    period: float
    material: str = ""
    variant: int = 0
    gesture: str = ""


def library() -> dict[str, Cue]:
    cues = {}
    for name, ground in GROUNDS.items():
        for n, paw in enumerate(WALK, 1):
            label = name + str(n)
            cues[label] = Cue(
                label,
                ground.label,
                partial(step, name, n),
                LEVEL["step_lufs"] + ground.gain + paw.db,
                LEVEL["step_gain"],
                STUDIO["step_period"],
                name,
                n,
                paw.label,
            )
    for name, move in MOVES.items():
        key = name.lower()
        cues[name] = Cue(name, move.label, move.build, LEVEL[f"{key}_lufs"], LEVEL[f"{key}_gain"], move.period)
    return cues


CUES = library()


def meter(signal_in: Wave) -> dict:
    x = np.ascontiguousarray(signal_in, dtype="<f4")
    args = [
        "ffmpeg",
        "-nostdin",
        "-hide_banner",
        "-nostats",
        "-v",
        "info",
        "-threads",
        "1",
        "-f",
        "f32le",
        "-ar",
        str(RATE),
        "-ac",
        "1",
        "-i",
        "pipe:0",
        "-af",
        "ebur128=peak=true:framelog=verbose",
        "-f",
        "null",
        "-",
    ]
    output = subprocess.run(args, input=x.tobytes(), capture_output=True, check=True)
    summary = output.stderr.decode("utf8").split("Summary:")[-1]
    result = {}
    for prefix, k in (("I", "lufs"), ("Peak", "dbtp")):
        token = re.search(rf"\b{prefix}:\s+([-\d.]+) ", summary)
        if token is None:
            raise ValueError(summary)
        result[k] = float(token.group(1))
    return result


def train(cue: Cue, y: Wave) -> Wave:
    """Check twelve steps or at least 3.4 seconds of the repeated action."""
    step_frames = round(cue.period * RATE)
    if len(y) > step_frames:
        raise ValueError(f"{cue.name} overlaps its replay period")
    copies = STUDIO["step_count"] if cue.variant else max(3, ceil(3.4 / cue.period))
    return np.tile(np.pad(y, (0, step_frames - len(y))), copies)


def decimate(take: Take) -> Wave:
    high = signal.butter(2, STUDIO["highpass"], btype="highpass", fs=FS, output="sos")
    low = signal.butter(3, STUDIO["lowpass"], fs=FS, output="sos")
    raw = take.sum()
    feed = np.r_[raw, raw] if take.loop else raw
    direct = signal.sosfilt(np.vstack((high, low)), feed)[-len(raw) :]
    dry = signal.resample_poly(
        direct, 1, OVER, window=("kaiser", 8.4), padtype="wrap" if take.loop else "constant"
    )
    if not take.loop:
        head = round(0.00094 * RATE)
        tail = min(round(0.032 * RATE), len(dry) // 5)
        dry[:head] *= ramp(np.linspace(0.0, 1.0, head))
        dry[-tail:] *= ramp(np.linspace(1.0, 0.0, tail))
    return dry


def avoid_peaks(cue: Cue, take: Take, dry: Wave) -> tuple[Wave, dict]:
    """Lower only tightly localised peaks with a continuous gain envelope."""
    rider = np.ones_like(dry)
    y = dry.copy()
    mode = "wrap" if take.loop else "nearest"
    ceiling = STUDIO["peak_ceiling_dbtp"] - 0.18
    source = meter(train(cue, y))
    now = source
    for _ in range(7):
        excess = now["dbtp"] + cue.target - now["lufs"] - ceiling
        if excess < 0.04:
            break
        maximum = ndimage.maximum_filter1d(abs(y), size=55, mode=mode)
        threshold = float(maximum.max()) * gain(-min(4.21, excess + 0.613))
        curve = np.minimum(1.0, threshold / np.maximum(maximum, 1.0e-10)) ** 0.911
        rider *= ndimage.gaussian_filter1d(curve, sigma=8.8, mode=mode)
        # Riding a single pressure crest can inject a subsonic offset. Keep
        # the raw waveform and high-pass only the change made by the fader.
        residual = dry * (rider - 1.0)
        if take.loop:
            residual = np.r_[residual, residual]
        correction_filter = signal.butter(1, 24.0, fs=RATE, btype="highpass", output="sos")
        difference = signal.sosfilt(correction_filter, residual)[-len(dry) :]
        if not take.loop:
            tail = round(0.016 * RATE)
            difference[-tail:] *= ramp(np.linspace(1.0, 0.0, tail))
        y = dry + difference
        now = meter(train(cue, y))
    correction = min(cue.target - now["lufs"], ceiling - now["dbtp"])
    return y * gain(correction), {
        "untrimmedMeter": source,
        "lowestGainDb": round(db(float(np.min(rider))), 3),
        "meanReductionDb": round(db(rms(y) / rms(dry)), 3),
        "finalTrimDb": round(correction, 3),
    }


def rotate(y: Wave) -> tuple[Wave, int]:
    radius = round(0.005 * RATE)
    edge = np.r_[y[-radius - 1 :], y[: radius + 1]]
    cost = abs(edge[1:]) + 0.721 * abs(np.diff(edge))
    shift = int(np.argmin(cost) - radius)
    return np.roll(y, -shift), shift


def master(cue: Cue) -> tuple[np.ndarray, dict]:
    take = cue.build()
    dry = decimate(take)
    if len(dry) != take.length or not np.isfinite(dry).all() or rms(dry) < 1.0e-7:
        raise ValueError(f"Invalid take {cue.name}")
    y, settings = avoid_peaks(cue, take, dry)
    shift = 0
    if take.loop:
        y, shift = rotate(y)
    rng = np.random.default_rng(take.seed + 12716)
    code = y * 32767.0 + rng.random(len(y)) - rng.random(len(y))
    if max(abs(code)) > 32766.0:
        raise ValueError(f"Not enough headroom in {cue.name}")
    pcm = np.rint(code).astype("<i2")
    if not take.loop:
        pcm[:8] = 0
        pcm[-8:] = 0
    data = {
        "id": cue.name,
        "seed": take.seed,
        "loop": take.loop,
        "offsetSamples": shift,
        "sourceLayers": [
            {"id": k, "seed": v.seed, "rmsDb": round(db(rms(v.audio)), 4)} for k, v in take.layers.items()
        ],
        **settings,
    }
    return pcm, data
