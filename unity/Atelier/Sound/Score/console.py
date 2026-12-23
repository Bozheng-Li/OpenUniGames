"""Stereo soundstage, seamless tail routing, reversible gain and PCM printing."""

from __future__ import annotations

import json
import re
import subprocess
from dataclasses import asdict
from math import ceil, cos, pi, sin

import numpy as np
from scipy import ndimage, signal
from scipy.io import wavfile

from performance import Music, Part
from resonators import HOME, RATE, REC, Stroke, Wave, air, level, rise, seconds


def measure(stereo: Wave) -> dict[str, float]:
    """Read the integrated loudness, LRA and oversampled peak of rendered samples."""
    raw = np.asarray(stereo, dtype="<f4", order="C")
    command = [
        "ffmpeg",
        "-nostdin",
        "-hide_banner",
        "-nostats",
        "-v",
        "info",
        "-f",
        "f32le",
        "-ar",
        str(RATE),
        "-ac",
        "2",
        "-i",
        "pipe:0",
        "-af",
        "ebur128=peak=true:framelog=verbose",
        "-f",
        "null",
        "-",
    ]
    result = subprocess.run(command, input=raw.tobytes(), capture_output=True, check=True)
    summary = result.stderr.decode("utf8").split("Summary:")[-1]
    values = {}
    for label, field in (("I", "lufs"), ("LRA", "lra"), ("Peak", "dbtp")):
        found = re.search(rf"\b{label}:\s+([-\d.]+) ", summary)
        if not found:
            raise ValueError(summary)
        values[field] = float(found.group(1))
    return values


def put(bus: Wave, pos: int, source: Wave, gain: float, loop: bool) -> None:
    left = len(bus)
    if loop:
        while len(source):
            pos %= left
            n = min(len(source), left - pos)
            bus[pos : pos + n] += source[:n] * gain
            source = source[n:]
            pos = 0
    elif pos < left:
        n = min(left - pos, len(source))
        bus[pos : pos + n] += source[:n] * gain


def note_signal(part: Part) -> Wave:
    rng = np.random.default_rng(part.seed)
    key = part.key + rng.normal(0, 0.012)
    s = Stroke(key, part.gate, part.dynamics, rng, part.previous)
    mono = part.voice.play(s)
    magnitude = level(part.voice.db) * part.dynamics**1.328
    n = min(len(mono) // 2, round(0.00156 * RATE))
    mono[:n] *= rise(np.linspace(0, 1, n))
    n = min(len(mono) // 2, round(0.023 * RATE))
    mono[-n:] *= rise(np.linspace(1, 0, n))
    return mono * magnitude


def _room_seed(channel: int) -> Wave:
    """Independent early reflections with shorter high-frequency tails."""
    t = seconds(REC["room_seconds"])
    rng = np.random.default_rng(REC["seed"] + 421 + channel)
    g = rise((t - 0.017) / 0.063) * (1 - rise((t - t[-1] + 0.18) / 0.18))
    result = np.zeros_like(t)
    for low, high, rt, gain in (
        (140, 498, 2.17, 0.146),
        (439, 1941, 1.857, 0.571),
        (1741, 4941, 1.449, 0.39),
        (4388, 10570, 0.889, 0.216),
    ):
        late = air(rng, len(t), low, high) * np.exp(-6.90776 * t / rt) * g
        result += gain * late / np.linalg.norm(late)
    for k, (a, b, gain) in enumerate(
        (
            (0.00931, 0.01354, 0.247),
            (0.01758, 0.02173, -0.194),
            (0.02536, 0.03217, 0.183),
            (0.04706, 0.04127, 0.169),
            (0.06413, 0.05741, -0.152),
            (0.07314, 0.07821, 0.107),
            (0.0836, 0.09841, 0.092),
            (0.13142, 0.11641, -0.082),
        )
    ):
        i = round((b if channel else a) * RATE)
        span = 121 + k * 21
        kernel = signal.firwin(span, 7103 - 528 * k, fs=RATE)
        result[i : i + len(kernel)] += kernel * gain
    return result


def _space(dry: Wave, wet: Wave, loop: bool) -> Wave:
    for k in range(2):
        impulse = _room_seed(k)
        feed = wet[k] + wet[1 - k] * 0.389
        reflections = signal.oaconvolve(feed, impulse, mode="full")
        put(dry[k], 0, reflections, 1.107, loop)
    return dry


def _gain_rider(sound: Wave, loop: bool) -> None:
    """A quiet fader riding broad phrases. No sample-level waveshaping or clipping."""
    step = 882
    segments = ceil(sound.shape[1] / step)
    ring = np.pad(sound, ((0, 0), (0, segments * step - sound.shape[1])), mode="wrap" if loop else "edge")
    values = ring.reshape(2, segments, step)
    rms = np.sqrt(np.mean(values**2, axis=(0, 2)))
    mode = "wrap" if loop else "nearest"
    mean = ndimage.gaussian_filter1d(rms, 6.7, mode=mode)
    pivot = np.maximum(np.percentile(mean, 52), 0.0001)
    g = (1 + np.square(mean / (pivot * 1.57))) ** -0.147
    peaks = np.max(np.abs(values), axis=(0, 2))
    crest = ndimage.maximum_filter1d(peaks, 5, mode=mode)
    g *= np.minimum(1.0, (pivot * 5.39 / np.maximum(crest, 0.00001)) ** 0.341)
    g = ndimage.gaussian_filter1d(g, 2.73, mode=mode)
    centers = np.arange(segments) * step + 0.5 * step
    curve = np.interp(np.arange(sound.shape[1]), centers, g, period=sound.shape[1] if loop else None)
    sound *= curve


def _master(stereo: Wave, loop: bool) -> Wave:
    profile = np.vstack(
        (
            signal.butter(2, REC["high_pass"], fs=RATE, btype="highpass", output="sos"),
            signal.butter(3, REC["low_pass"], fs=RATE, btype="lowpass", output="sos"),
        )
    )
    preroll = min(RATE, stereo.shape[1])
    for channel in stereo:
        buffer = np.r_[channel[-preroll:], channel] if loop else channel
        filtered = signal.sosfilt(profile, buffer)
        channel[:] = filtered[-len(channel) :]
    _gain_rider(stereo, loop)
    if not loop:
        count = min(int(0.628 * RATE), stereo.shape[1] // 5)
        stereo[:, -count:] *= rise(np.linspace(1, 0, count))
    return np.ascontiguousarray(stereo.T)


def render(score: Music) -> Wave:
    length = score.piece.frames
    loop = score.piece.loop
    dry = np.zeros((2, length))
    wet = np.zeros_like(dry)
    for part in sorted(score.parts, key=lambda item: item.at):
        if not loop and part.at >= length / RATE:
            raise ValueError(part)
        y = note_signal(part)
        start = round(part.at * RATE)
        angle = (1 + part.pan) * pi / 4
        for ch, gain in enumerate((cos(angle), sin(angle))):
            lag = max(0, round((1 - 2 * ch) * part.pan * 0.000431 * RATE))
            put(dry[ch], start + lag, y, gain, loop)
            put(wet[ch], start, y, gain * part.voice.send, loop)
    return _master(_space(dry, wet, loop), loop)


def _zero_cross(signal: Wave) -> int:
    """Pick a quiet, low-slope entry within five milliseconds of the downbeat."""
    n = round(0.005 * RATE)
    q = np.concatenate((signal[-n - 1 :], signal[: n + 1]))
    score = np.max(np.abs(q[1:]), axis=1) + 0.369 * np.max(np.abs(np.diff(q, axis=0)), axis=1)
    return int(np.argmin(score) - n)


def mix(score: Music, draft: bool = False) -> dict:
    p = score.piece
    out = HOME / ("Drafts" if draft else "Audio")
    out.mkdir(exist_ok=True)
    if not score.parts:
        raise ValueError("Empty score")
    print("Mix", p.name, len(score.parts), "voices", flush=True)
    track = render(score)
    if not np.isfinite(track).all():
        raise ValueError("Bad samples")
    shift = _zero_cross(track) if p.loop else 0
    if shift:
        track = np.roll(track, -shift, axis=0)
    source = measure(track)
    trim = min(p.target - source["lufs"], REC["peak_ceiling_dbtp"] - 0.12 - source["dbtp"])
    track *= level(trim)
    rng = np.random.default_rng(p.seed + REC["seed"] + int(61 * RATE))
    pcm = track * 32767 + rng.random(track.shape) - rng.random(track.shape)
    if np.max(np.abs(pcm)) > 32766:
        raise ValueError("Not enough headroom")
    samples = np.rint(pcm).astype("<i2")
    if not p.loop:
        samples[0:8] = 0
        samples[-8:] = 0
    dest = out / f"{p.name}.wav"
    wavfile.write(dest, RATE, samples)
    actual = measure(samples.astype(float) / 32768)
    print("Printed", p.name, actual, "trim", round(trim, 2), "offset", shift, flush=True)
    data = {
        **asdict(p),
        "frames": p.frames,
        "events": len(score.parts),
        "barStarts": np.round(score.starts + p.onset, 6).tolist(),
        "sections": [
            {"bar": s.first + 1, "name": s.name, "at": round(score.time(s.first * p.grid), 6)}
            for s in score.sections
        ],
        "offsetSamples": shift,
        "trimDb": round(trim, 3),
        **actual,
    }
    if not draft:
        score.export()
        (HOME / "Notation" / f"{p.name}.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf8")
    return data
