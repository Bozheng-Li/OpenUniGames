"""Small physical primitives for paper, little impacts and rolling friction.

Times passed to a take are in milliseconds. Internal buffers are mono and
oversampled. Each layer has an independent deterministic stream.
"""

from __future__ import annotations

import tomllib
from functools import lru_cache
from math import exp, pi, tau
from pathlib import Path
from zlib import crc32

import numpy as np
from numpy.typing import NDArray
from scipy import signal

ROOT = Path(__file__).resolve().parent
SETTINGS = tomllib.loads((ROOT / "foley.toml").read_text(encoding="utf8"))
STUDIO = SETTINGS["studio"]
LEVEL = SETTINGS["level"]
RATE = int(STUDIO["rate"])
OVER = int(STUDIO["oversample"])
FS = RATE * OVER
Wave = NDArray[np.float64]
if RATE != 44100 or OVER < 2:
    raise ValueError("The delivery requires 44.1 kHz and oversampling")


def count(ms: float) -> int:
    return round(ms * FS / 1000.0)


def ramp(value: Wave) -> Wave:
    v = np.clip(value, 0.0, 1.0)
    return v * v * (3.0 - 2.0 * v)


def rms(x: Wave) -> float:
    return float(np.sqrt(np.mean(x * x, dtype=np.float64)))


def db(amplitude: float) -> float:
    return float(20.0 * np.log10(max(amplitude, 1.0e-10)))


def gain(d: float) -> float:
    return 10.0 ** (d / 20.0)


@lru_cache(maxsize=256)
def _filter(lo: int, hi: int, order: int) -> Wave:
    if lo == 0:
        return signal.butter(order, hi, fs=FS, output="sos")
    return signal.butter(order, (lo, hi), btype="bandpass", fs=FS, output="sos")


def tone(x: Wave, lo: float, hi: float, order: int = 2, *, periodic: bool = False) -> Wave:
    taps = _filter(round(lo), round(hi), order)
    raw = np.r_[x, x] if periodic else x
    return signal.sosfilt(taps, raw)[-len(x) :]


def unit(x: Wave) -> Wave:
    return x / max(1.0e-8, rms(x))


def shaped_noise(
    rng: np.random.Generator, n: int, lo: float, hi: float, order: int = 2, *, wrap: bool = False
) -> Wave:
    """Use a noisy prehistory so that the first contact has full spectrum."""
    lead = 0 if wrap else count(min(43, 8000 / hi + 2))
    noise = rng.standard_normal(n + lead)
    return unit(tone(noise, lo, hi, order, periodic=wrap)[lead:])


def close(t: Wave, end_ms: float) -> Wave:
    return 1.0 - ramp((t - t[-1] + end_ms) / end_ms)


def insert(bus: Wave, start: int, x: Wave, loop: bool) -> None:
    if loop:
        while len(x):
            start %= len(bus)
            number = min(len(x), len(bus) - start)
            bus[start : start + number] += x[:number]
            x = x[number:]
            start = 0
        return
    first = max(0, -start)
    last = min(len(x), len(bus) - start)
    if first < last:
        bus[start + first : start + last] += x[first:last]


@lru_cache(maxsize=256)
def times(ms: float) -> Wave:
    return np.arange(max(8, count(ms)), dtype=np.float64) * (1000.0 / FS)


def uneven(rng: np.random.Generator, t: Wave, spacing: float) -> Wave:
    x = np.arange(0, t[-1] + spacing * 2, spacing)
    return np.interp(t, x, rng.uniform(-1.0, 1.0, len(x)))


class Layer:
    """Contact, material and room remain separately editable before printing."""

    def __init__(self, label: str, n: int, seed: int, loop: bool):
        self.name = label
        self.audio = np.zeros(n, dtype=np.float64)
        self.seed = seed
        self.rng = np.random.default_rng(seed)
        self.loop = loop

    def add(self, at: float, x: Wave) -> None:
        insert(self.audio, count(at), x, self.loop)

    def pulse(
        self,
        at: float,
        level: float,
        attack: float,
        fall: float,
        lo: float,
        hi: float,
        *,
        shape: float = 0.23,
        stop: float = 0.0,
        order: int = 2,
    ) -> None:
        """A force-limited pressure or friction burst, with uneven resistance."""
        length = stop or attack + 5.92 * fall
        t = times(length)
        y = shaped_noise(self.rng, len(t), lo, hi, order)
        envelope = ramp(t / attack) * np.exp(-np.maximum(0, t - attack) / fall)
        if shape > 0:
            envelope *= 1.0 + shape * uneven(self.rng, t, max(0.73, fall * 0.237))
        self.add(at, level * y * envelope * close(t, min(length * 0.146, 4.8)))

    def ring(
        self,
        at: float,
        hz: float,
        level: float,
        life: float,
        *,
        attack: float = 0.57,
        sweep: float = 0.0,
        bend: float = 7.0,
        phase: float | None = None,
        wobble: float = 0.0,
    ) -> None:
        """A damped flexural mode whose instantaneous frequency settles after impact."""
        t = times(attack + life * 6.51)
        path = t + sweep * bend * (1.0 - np.exp(-t / bend))
        if wobble:
            path += np.cumsum(uneven(self.rng, t, 1.73)) * (wobble * 1000.0 / FS)
        angle = self.rng.uniform(-pi, pi) if phase is None else phase
        y = np.sin(angle + tau * 0.001 * hz * path)
        y *= ramp(t / attack) * np.exp(-np.maximum(0, t - attack) / life) * close(t, min(4.7, life * 0.63))
        self.add(at, level * y)

    def modes(
        self,
        at: float,
        level: float,
        table: tuple[tuple[float, float, float], ...],
        *,
        pitch: float = 1.0,
        damping: float = 1.0,
        attack: float = 0.83,
        slip: float = 0.016,
        jitter: float = 0.032,
        flutter: float = 0.0,
    ) -> None:
        """An irregular resonant surface. Each row is Hz, amplitude, lifetime."""
        g = self.rng
        for i, (freq, weight, decay) in enumerate(table):
            hz = freq * pitch * g.uniform(1.0 - jitter, 1.0 + jitter)
            self.ring(
                at + g.uniform(0.0, 0.29),
                hz,
                level * weight * g.uniform(0.862, 1.128),
                decay * damping * g.uniform(0.864, 1.147),
                attack=attack / (1.0 + 0.058 * i),
                sweep=slip * g.uniform(0.63, 1.17),
                wobble=flutter,
            )

    def grain(
        self,
        at: float,
        span: float,
        level: float,
        n: int,
        lo: float,
        hi: float,
        *,
        decay: float = 1.43,
        bias: float = 1.0,
        mix: float = 0.51,
        near: float = 1.63,
        rough: float = 0.0,
    ) -> None:
        """A non-uniform bed of small catches. Each catch drives its own noise grain."""
        size = count(span)
        t = np.arange(size) * (1000.0 / FS)
        rng = self.rng
        offsets = np.power(rng.random(n), bias) * (size - 1)
        envelope = np.zeros(size)
        amplitudes = np.exp(rng.normal(-0.28, 0.49, n)).clip(0.118, 2.616)
        np.add.at(envelope, offsets.astype(int), amplitudes)
        pole = exp(-1000.0 / (FS * decay))
        teeth = signal.lfilter([1.0], [1.0, -pole], envelope)
        smooth = signal.lfilter([1.0 - pole**4], [1.0, -(pole**4)], teeth)
        tooth = unit(smooth)
        noise = shaped_noise(rng, size, lo, hi)
        granular = noise * ((1.0 - mix) * 0.57 + mix * tooth)
        if rough:
            granular += rough * unit(tone(envelope, lo, hi, order=1))
        edge = min(span * 0.179, near)
        self.add(at, level * granular * ramp(t / edge) * close(t, edge))

    def rasp(
        self,
        at: float,
        span: float,
        level: float,
        start: tuple[float, float],
        end: tuple[float, float],
        *,
        crest: float = 0.41,
        roughness: float = 0.57,
        speed: float = 3.0,
    ) -> None:
        """Friction shifting in colour as the edge bends or slides away."""
        t = times(span)
        position = t / span
        u = ramp((position + 0.12) / 1.116)
        a = shaped_noise(self.rng, len(t), *start)
        b = shaped_noise(self.rng, len(t), *end)
        y = a * np.sqrt(1 - u) + b * np.sqrt(u)
        envelope = ramp(position / crest) * (1 - ramp((position - crest) / (1 - crest)))
        envelope *= 1 + roughness * uneven(self.rng, t, speed)
        envelope *= 1 + 0.23 * uneven(self.rng, t, 0.72)
        self.add(at, level * y * envelope)

    def rub(self, at: float, span: float, hz: float, target: float, level: float, *, grit: float = 0.16) -> None:
        """A stick-slip chirp. Large drift prevents a fixed whistle on repeat."""
        t = times(span)
        factor = ramp(t / span)
        speed = (1.0 - factor) * hz + factor * target
        jitter = uneven(self.rng, t, 2.56)
        phase = tau * np.cumsum(speed * (1.0 + grit * jitter)) / FS
        y = np.sin(phase) + 0.276 * np.sin(phase * 2.127 + 0.68)
        y += 0.36 * shaped_noise(self.rng, len(t), 0.64 * min(hz, target), 1.43 * max(hz, target))
        envelope = ramp(t / (0.324 * span)) * close(t, 0.592 * span)
        self.add(at, level * y * envelope * (0.8 + 0.377 * jitter))

    def response(self, source: Wave, reflections: tuple[tuple[float, float], ...], cutoff: int) -> None:
        early = tone(source, 0, cutoff, periodic=self.loop)
        for delay, factor in reflections:
            self.add(delay, factor * early)


class Take:
    def __init__(self, name: str, ms: float, seed: int, *, loop: bool = False):
        self.name = name
        self.length = round(0.001 * ms * RATE)
        self.seed = STUDIO["seed"] + seed
        self.loop = loop
        self.layers: dict[str, Layer] = {}

    def layer(self, name: str) -> Layer:
        if name not in self.layers:
            seed = self.seed + crc32(name.encode("utf8"))
            self.layers[name] = Layer(name, self.length * OVER, seed, self.loop)
        return self.layers[name]

    def sum(self) -> Wave:
        return np.sum([row.audio for row in self.layers.values()], axis=0)

    def room(self, taps: tuple[tuple[float, float], ...], cutoff: int) -> None:
        dry = self.sum()
        self.layer("Reflections").response(dry, taps, cutoff)
