"""Original modal instruments for the Foldbook score.

A strike excites independently damped modes. No external music, samples or
instrument banks enter the synthesizer. Times are in seconds, gains in amplitude.
"""

from __future__ import annotations

import tomllib
from collections.abc import Callable
from dataclasses import dataclass
from functools import lru_cache
from math import cos, exp, pi, sin, sqrt, tau
from pathlib import Path

import numpy as np
from numpy.typing import NDArray
from scipy import signal

HOME = Path(__file__).resolve().parent
CONFIG = tomllib.loads((HOME / "studio.toml").read_text(encoding="utf8"))
REC = CONFIG["recording"]
RATE = int(REC["rate"])
A440 = float(REC["tuning"])
if RATE != 44_100 or not 430 < A440 < 450 or CONFIG["delivery"]["format"] != "pcm_s16le":
    raise ValueError("Check the delivery format, sample rate and tuning")

Wave = NDArray[np.float64]
Generator = np.random.Generator


def level(db: float) -> float:
    return 10 ** (db / 20)


def seconds(length: float) -> Wave:
    return np.arange(round(length * RATE), dtype=np.float64) / RATE


def rise(x: Wave) -> Wave:
    z = np.clip(x, 0, 1)
    return z * z * (3 - 2 * z)


@lru_cache(maxsize=256)
def band(lo: int, hi: int, order: int = 2) -> Wave:
    if lo == 0:
        return signal.butter(order, hi, fs=RATE, output="sos")
    return signal.butter(order, (lo, hi), "bandpass", fs=RATE, output="sos")


def air(rng: Generator, n: int, lo: int, hi: int) -> Wave:
    y = signal.sosfilt(band(lo, hi), rng.standard_normal(n))
    return y * sqrt(RATE / (2.103 * (hi - lo)))


def friction(t: Wave, rng: Generator, lo: int, hi: int, rate: float) -> Wave:
    """Band-limited grains, with a different distribution of slip times per note."""
    noise = air(rng, t.size, lo, hi)
    events = np.zeros_like(t)
    count = max(1, int(rate * t[-1]))
    np.add.at(events, rng.integers(0, t.size, count), rng.uniform(0.34, 1.0, count))
    uneven = signal.lfilter([1], [1, -exp(-1 / (RATE * 0.0022))], events)
    return noise * (0.39 + 0.53 * uneven)


def vary(t: Wave, rng: Generator, hz: float) -> Wave:
    rate = int(RATE / hz)
    times = np.arange(0, t.size + 2 * rate, rate)
    return np.interp(t, times / RATE, rng.uniform(-1.0, 1.0, times.size))


@dataclass(frozen=True, slots=True)
class Stroke:
    key: float
    duration: float
    touch: float
    rng: Generator
    slur: float = 0.0

    @property
    def frequency(self) -> float:
        return A440 * 2 ** ((self.key - 69) / 12)


Player = Callable[[Stroke], Wave]


@dataclass(frozen=True, slots=True)
class Voice:
    play: Player
    pan: float
    send: float
    db: float
    lead: float = 0.0

    @property
    def label(self) -> str:
        return self.play.__name__


def mode(target: Wave, f: float, amp: float, fall: float, phase: float = 0.0) -> None:
    """Free response of one tuned mode, truncated once 78 dB below its start."""
    if f > REC["low_pass"] or abs(amp) < 0.00006:
        return
    n = min(len(target), max(32, round(RATE * fall * 9)))
    a = tau * f / RATE
    g = exp(-1 / (RATE * fall))
    b = 2 * g * cos(a)
    c = g * g
    start = amp * sin(phase)
    second = amp * g * sin(a + phase)
    # Directly initialize the two states of an unforced resonator.
    y, _ = signal.lfilter([1.0], [1.0, -b, c], silence(n), zi=[start, second - b * start])
    target[:n] += y


@lru_cache(maxsize=1)
def _zeroes() -> Wave:
    return np.zeros(RATE * 16)


def silence(n: int) -> Wave:
    return _zeroes()[:n] if n <= RATE * 16 else np.zeros(n)


def _noise(t: Wave, rng: Generator, lo: int, hi: int, depth: float, at: float = 0.0) -> tuple[slice, Wave]:
    head = max(0, round(at * RATE))
    end = min(len(t), head + int(7 * depth * RATE))
    loc = slice(head, end)
    tau = t[loc] - head / RATE
    shape = rise(tau / 0.0023) * np.exp(-tau / depth)
    return loc, air(rng, end - head, lo, hi) * shape


def transient(
    y: Wave, t: Wave, rng: Generator, weight: float, lo: int, hi: int, depth: float, at: float = 0.0
) -> None:
    indices, noise = _noise(t, rng, lo, hi, depth, at)
    y[indices] += weight * noise


def _damper(t: Wave, hold: float, release: float) -> Wave:
    tail = np.maximum(t - hold, 0)
    return np.exp(-tail / release) * (1 - rise((t - t[-1] + 0.022) / 0.022))


def felt(stroke: Stroke) -> Wave:
    """Felt hammer, stretched unisons, front duplex and a cloth damper."""
    rng, v = stroke.rng, stroke.touch
    f = stroke.frequency
    t = seconds(stroke.duration + 0.871)
    y = np.zeros_like(t)
    f *= 1 + rng.normal(0, 0.00032) + 0.000017 * (stroke.key - 61)
    stretch = 0.000089 + 0.00000037 * (stroke.key - 57) ** 2
    detune = rng.uniform(0.00131, 0.00204)
    decay = np.clip(1.614 * (265 / f) ** 0.489, 0.59, 2.85)
    hammer = 0.111 + 0.016 * sin(stroke.key * 1.613) + rng.uniform(-0.012, 0.012)
    phase = rng.uniform(-0.17, 0.17)
    for n in range(1, 20):
        hz = f * n * sqrt((1 + stretch * n * n) / (1 + stretch))
        if hz > 10_800:
            break
        # The hammer's contact width and position suppress different upper modes.
        shape = sin(pi * n * hammer) / sin(pi * hammer)
        softness = 1 / (1 + (hz / (1490 + 1660 * v)) ** 1.96)
        amp = 0.298 * shape * softness / n**1.32
        if n == 1:
            amp *= 1.307
        phase_n = phase * n + rng.normal(0, 0.433)
        fall = decay / (1 + 0.203 * (n - 1) ** 1.17) * rng.uniform(0.901, 1.112)
        mode(y, hz, amp * 0.581, fall, phase_n)
        if n < 12:
            mode(y, hz * (1 + detune), amp * 0.379, fall * 0.729, phase_n + 0.096 * n)
        if n < 8:
            mode(y, hz * (1 - detune * 0.719), amp * 0.312, fall * 0.379, phase_n - 0.077 * n)
        hardness = (0.353 + v) ** 1.7
        attack = 0.044 * hardness / (1 + (hz / 4140) ** 2) * sin(n * 1.43)
        mode(y, hz * (1 + 0.0047 / n), attack, 0.044 + 0.016 / n, rng.uniform(-1.23, 1.21))
        if n in (1, 2, 4):
            mode(y, hz * 0.99883, amp * 0.082, fall * 1.36, phase_n - 0.531)
    body = 0.082 * (0.65 + v)
    mode(y, 126 + rng.uniform(-6, 5), body, 0.048, -0.4)
    mode(y, 387 + rng.uniform(-11, 4), body * 0.417, 0.038)
    pedal = 0.058 + 0.11 * min(1.0, stroke.duration) + max(0.0, stroke.key - 54) * 0.002
    y *= rise(t / (0.008 + (0.94 - v) * 0.007)) * _damper(t, stroke.duration + pedal, 0.146)
    transient(y, t, rng, 0.049 * (v + 0.4), 330, 3570, 0.018)
    transient(y, t, rng, 0.017 * v, 2760, 6800, 0.013)
    transient(y, t, rng, 0.024, 95, 511, 0.042)
    transient(y, t, rng, 0.009, 130, 691, 0.022, stroke.duration)
    return y


def _string(s: Stroke, *, bowed_bass: bool = False, mute: bool = False) -> Wave:
    f = s.frequency
    v, rng = s.touch, s.rng
    bass = bowed_bass
    release = 0.083 if bass else 0.051 if mute else 0.116
    t = seconds(s.duration + release * 6.98)
    y = np.zeros_like(t)
    contact = rng.uniform(0.185, 0.287) if bass else rng.uniform(0.19, 0.292)
    life = (0.792 if bass else 0.212 if mute else 0.913) * (172 / f) ** 0.33
    stretch = 0.000048 if not bass else 0.000156
    phase = rng.uniform(-0.34, 0.33)
    for n in range(1, 18):
        freq = f * n * sqrt(1 + stretch * (n * n - 1))
        if freq > 8320:
            break
        amp = 0.457 * sin(n * pi * contact) / (sin(pi * contact) * n**1.29)
        amp *= 1 / (1 + (freq / (1540 + v * 2700)) ** 1.93)
        if bass and n == 2:
            amp *= 1.27
        if mute:
            amp *= 1.24 if n > 1 else 0.851
        fall = life / (1 + 0.263 * (n - 1) ** 1.233)
        mode(y, freq, amp, fall, n * phase + rng.uniform(-0.34, 0.36))
        if not bass and n >= 3:
            mode(y, freq * 1.0017, 0.083 * sin(n * 0.778) / (1 + (freq / 3500) ** 2), 0.067, n * phase)
        if n <= 6:
            mode(y, freq * (1 + rng.uniform(0.0012, 0.0023)), 0.227 * amp, fall * 0.462, phase * n + 0.277)
    # Short glide in the first few milliseconds after release from the fingertip.
    count = min(t.size, round(RATE * 0.093))
    q = t[:count]
    envelope = np.exp(-q / 0.016) * (1 - rise((q - 0.067) / 0.025))
    y[:count] += 0.082 * envelope * np.sin(tau * (f * q + 0.044 * (1 - envelope)))
    y *= rise(t / (0.0041 if bass else 0.0028)) * _damper(t, s.duration, release)
    mode(y, 104 if not bass else 88, 0.062, 0.031, 0.08)
    mode(y, 207 if not bass else 181, 0.053, 0.022, 0.08)
    transient(y, t, rng, 0.043 if bass else 0.052, 370, 1910, 0.009)
    transient(y, t, rng, 0.018 + v * 0.026, 1840, 6200, 0.0058)
    if s.duration > 0.4 and rng.random() < 0.27:
        transient(y, t, rng, 0.01, 1150, 2410, 0.014, s.duration - 0.012)
    return y


def nylon(s: Stroke) -> Wave:
    return _string(s)


def pizz(s: Stroke) -> Wave:
    return _string(s, bowed_bass=True)


def palm(s: Stroke) -> Wave:
    return _string(s, mute=True)


def rosewood(s: Stroke) -> Wave:
    """A yarn beater with uneven decay on the transverse and torsion modes."""
    rng, f = s.rng, s.frequency
    t = seconds(s.duration + 0.492)
    y = np.zeros_like(t)
    life = 0.422 * (330 / f) ** 0.37
    for i, (ratio, gain, decay) in enumerate(
        (
            (1, 0.506, 1),
            (4.017, 0.161, 0.306),
            (9.866, 0.058, 0.17),
            (2.141, 0.047, 0.083),
            (6.228, 0.037, 0.071),
            (13.081, 0.022, 0.061),
        )
    ):
        factor = 1 if not i else (0.29 + s.touch) * rng.uniform(0.814, 1.063)
        mode(y, ratio * f, gain * factor, life * decay, rng.uniform(-0.59, 0.42))
    mode(y, f * 0.9979, 0.078, life * 0.681, -0.17)
    y *= rise(t / 0.0046) * _damper(t, s.duration, 0.061)
    transient(y, t, rng, 0.084, 372, 1890, 0.008)
    transient(y, t, rng, 0.028 * s.touch, 1743, 5840, 0.0059)
    return y


def celesta(s: Stroke) -> Wave:
    """Porcelain and steel with a soft hammer and a shallow split fundamental."""
    rng, f = s.rng, s.frequency
    t = seconds(s.duration + 1.632)
    y = np.zeros_like(t)
    life = 1.086 * (615 / f) ** 0.394
    for ratio, amp, decay in (
        (1, 0.331, 1),
        (1.00251, 0.102, 0.862),
        (2.0047, 0.106, 0.414),
        (3.025, 0.043, 0.361),
        (4.118, 0.032, 0.242),
        (6.79, 0.024, 0.105),
        (9.28, 0.021, 0.078),
    ):
        mode(
            y,
            f * ratio,
            amp * (1 if ratio < 2 else 0.39 + 0.77 * s.touch),
            life * decay,
            rng.uniform(-0.318, 0.299),
        )
    y *= rise(t / 0.0063) * _damper(t, s.duration, 0.233)
    transient(y, t, rng, 0.033, 418, 2581, 0.013)
    return y


def _breath_phase(s: Stroke, t: Wave, depth: float, slip: float) -> tuple[Wave, Wave]:
    rng = s.rng
    speed = rng.uniform(4.531, 5.341)
    swaying = rise((t - 0.091) / 0.353)
    shape = vary(t, rng, 3.371)
    vibrato = np.sin(tau * t * speed + rng.uniform(0, tau) + 0.421 * shape)
    bend = rng.uniform(-slip, -slip * 0.38) * np.exp(-t / 0.047)
    if s.slur:
        bend += s.slur * 9.8 * np.exp(-t / 0.018)
    cents = bend + swaying * vibrato * depth * (0.964 + 0.205 * shape)
    cents += vary(t, rng, 17.11) * 1.989 + shape * 2.36 + rng.normal(0, 1.131)
    phase = tau * s.frequency * np.cumsum(1 + cents * 0.000577623) / RATE
    return phase, vibrato * swaying


def flute(s: Stroke) -> Wave:
    """Air ribbon, soft tongue, delayed pitch vibrato and different active harmonics."""
    rng = s.rng
    t = seconds(s.duration + 0.373)
    phase, swirl = _breath_phase(s, t, 6.511, 18)
    register = np.clip((s.key - 62) / 17, 0, 1)
    angle = s.touch * (1 - 0.45 * register)
    two = 0.107 + 0.119 * angle
    three = 0.048 + 0.038 * angle
    phase += 0.0029 * air(rng, len(t), 170, 3010)
    y = 0.31 * np.sin(phase)
    y += two * np.sin(2 * phase + 0.61) * (0.78 + 0.096 * swirl)
    y += three * np.sin(3 * phase - 1.689)
    y += 0.019 * np.sin(4 * phase - 0.316)
    y += 0.011 * np.sin(5 * phase + 1.201)
    y *= 1 + 0.07 * swirl + 0.069 * vary(t, rng, 4.631) + 0.11 * rise(t / 0.187)
    breath = air(rng, len(t), 895, 4050)
    breath += 0.342 * air(rng, len(t), 500, 1783)
    y += breath * (0.0081 + 0.005 * angle)
    attack = min(s.duration * 0.56, 0.051 if s.slur else rng.uniform(0.072, 0.119))
    y *= rise(t / attack) * (1 - rise((t - s.duration) / 0.172))
    transient(y, t, rng, 0.011 if s.slur else 0.022, 1170, 5000, 0.043)
    return y


def _bow(s: Stroke, *, cello: bool, tasto: bool = False) -> Wave:
    rng = s.rng
    t = seconds(s.duration + 0.669)
    color = (
        1.0,
        0.69,
        0.51,
        0.377,
        0.296,
        0.242,
        0.191,
        0.17,
        0.131,
        0.143,
        0.093,
        0.089,
        0.079,
        0.063,
        0.052,
        0.047,
        0.041,
        0.037,
        0.035,
    )
    phase, swirl = _breath_phase(s, t, rng.uniform(6.561, 10.33), 12)
    touch = (0.072 + 0.461 * s.touch) if tasto else (0.17 + 0.81 * s.touch)
    contact = rng.uniform(0.147, 0.216) if tasto else rng.uniform(0.067, 0.116)
    y = np.zeros_like(t)
    body = (181, 342, 584, 1080, 2290) if cello else (315, 486, 957, 1570, 2790)
    # The two low formants vary a little between the chamber instruments.
    resonances = [f * rng.uniform(0.941, 1.08) for f in body]
    roll = vary(t, rng, 3.061)
    for n, weight in enumerate(color, 1):
        hz = n * s.frequency
        if hz > 7120:
            break
        ring = sum(exp(-(((hz - f) / (f * 0.186)) ** 2)) for f in resonances)
        wood = (0.8 + ring * 0.42) * (0.66 + 0.371 * abs(sin(n * pi * contact)))
        treble = 1 / (1 + (hz / ((2428 if cello else 3013) * (0.861 + 0.43 * touch))) ** 2.73)
        a = weight * wood * treble * (1 if n < 2 else 0.525 + 0.657 * touch)
        if tasto:
            a *= 1.138 / (1 + (hz / 1170) ** 1.87)
        harmonic = n * phase + n * 0.0116 * roll + sin(n * 2.349) * 1.23
        y += a * np.sin(harmonic)
        if n <= 7:
            deviation = (1 if n % 2 else -1) * 0.001985
            y += a * 0.253 * np.sin(harmonic + tau * deviation * hz * t + 1.163)
    y *= 0.277 * (0.94 + swirl * 0.049 + roll * 0.027 + 0.031 * vary(t, rng, 13.104))
    bow = 0.0152 * air(rng, len(t), 491, 3670)
    bow += 0.0064 * friction(t, rng, 2410, 6830, 811)
    y += (0.683 if tasto else 1.0) * (0.82 + 0.17 * roll) * bow
    attack = min(0.59 * s.duration, rng.uniform(0.135, 0.217) if not s.slur else 0.099)
    envelope = rise(t / attack) * (1 - rise((t - s.duration) / min(0.51, s.duration * 0.379 + 0.137)))
    dynamics = 0.859 + 0.236 * np.sin(pi * np.clip(t / max(0.08, s.duration), 0, 1))
    y *= envelope * dynamics
    transient(y, t, rng, 0.0076 if s.slur else 0.016, 206, 1543, 0.07)
    return y


def cello(s: Stroke) -> Wave:
    return _bow(s, cello=True)


def sul_tasto(s: Stroke) -> Wave:
    """A muted cello bowed further from the bridge for the quieter close-ups."""
    return _bow(s, cello=True, tasto=True)


def viola(s: Stroke) -> Wave:
    return _bow(s, cello=False)


def paper(s: Stroke) -> Wave:
    """A thumb crossing a folded leaf with short, irregular catches of the edge."""
    t = seconds(s.duration + 0.092)
    rng = s.rng
    friction_band = int(2220 + s.touch * 2801)
    rough = 0.079 * friction(t, rng, 653, friction_band, 173)
    rough += 0.017 * friction(t, rng, 3902, 7681, 124)
    a = s.duration * 0.253
    y = rough * rise(t / a) * (1 - rise((t - a) / (s.duration * 0.807)))
    for pos, k in ((0.113, 0.127), (0.257, 0.177), (0.649, 0.164), (0.803, 0.121)):
        transient(y, t, rng, 0.239 * k, 723, 4900, 0.0049, s.duration * pos)
    return y


def fleck(s: Stroke) -> Wave:
    """Brush against a stitched paper pocket."""
    t = seconds(0.166)
    rng = s.rng
    y = 0.051 * friction(t, rng, 2051, 8111, 638)
    y += 0.063 * air(rng, len(t), 1070, 3800)
    return y * rise(t / 0.011) * np.exp(-t / 0.025)


def block(s: Stroke) -> Wave:
    t = seconds(0.199)
    f = s.frequency
    y = np.zeros_like(t)
    mode(y, f, 0.262, 0.029)
    mode(y, f * 1.575, 0.17, 0.019)
    mode(y, f * 2.813, 0.091, 0.013)
    mode(y, f * 4.117, 0.032, 0.006)
    transient(y, t, s.rng, 0.104, 310, 3610, 0.008)
    return y


def frame(s: Stroke) -> Wave:
    t = seconds(0.651)
    f = s.frequency
    phase = tau * f * (t + 0.021 * (1 - np.exp(-t / 0.024)))
    y = 0.424 * np.sin(phase) * np.exp(-t / 0.113)
    y += 0.231 * np.sin(phase * 1.43 + 0.08) * np.exp(-t / 0.069)
    y += 0.084 * np.sin(phase * 2.37 + 0.37) * np.exp(-t / 0.053)
    transient(y, t, s.rng, 0.055, 188, 1731, 0.011)
    transient(y, t, s.rng, 0.027, 817, 2227, 0.007)
    return y


def seal(s: Stroke) -> Wave:
    """Two contact patches from the rubber stamp and a small spring-back."""
    t = seconds(0.445)
    y = np.zeros_like(t)
    f = s.frequency
    for ratio, amp, life in (
        (0.8, 0.326, 0.044),
        (1.02, 0.218, 0.053),
        (1.886, 0.183, 0.027),
        (2.768, 0.099, 0.022),
        (5.713, 0.092, 0.021),
        (8.41, 0.031, 0.008),
    ):
        mode(y, ratio * f, amp, life)
    transient(y, t, s.rng, 0.206, 174, 1600, 0.011, 0.009)
    transient(y, t, s.rng, 0.138, 1129, 4041, 0.009, 0.017)
    transient(y, t, s.rng, 0.083, 337, 1557, 0.022, 0.042)
    transient(y, t, s.rng, 0.037, 485, 2382, 0.011, 0.103)
    return y


KEYS = Voice(felt, -0.121, 0.256, -0.34, 0.005)
GUITAR = Voice(nylon, 0.279, 0.225, -1.13, 0.003)
BASS = Voice(pizz, -0.081, 0.133, -1.74, 0.004)
SHORT = Voice(palm, 0.251, 0.209, -0.31, 0.002)
MARIMBA = Voice(rosewood, -0.267, 0.243, -0.95, 0.003)
CHIME = Voice(celesta, 0.218, 0.353, -3.73, 0.004)
PIPE = Voice(flute, 0.109, 0.367, -3.76, 0.039)
CELLO = Voice(cello, -0.213, 0.293, -3.12, 0.069)
TASTO = Voice(sul_tasto, 0.067, 0.364, -3.81, 0.076)
VIOLA = Voice(viola, 0.249, 0.336, -4.69, 0.073)
BRUSH = Voice(paper, 0.379, 0.186, -0.57, 0.002)
SHAKE = Voice(fleck, -0.351, 0.135, -2.7, 0.004)
TAP = Voice(block, -0.254, 0.153, -1.36)
DRUM = Voice(frame, 0.054, 0.12, -2.1)
SEAL = Voice(seal, 0, 0.11, 0.174)


def bellows(s: Stroke) -> Wave:
    """Reed pair in a wooden wind chest. One tongue speaks before the other."""
    t = seconds(s.duration + 0.491)
    rng = s.rng
    detune = rng.uniform(0.0015, 0.0031)
    drift = 0.0061 * vary(t, rng, 7.09) + 0.173 * vary(t, rng, 1.81)
    pressure = rise(t / (0.043 if s.slur else 0.081)) * (1 - rise((t - s.duration) / 0.156))
    amplitude = 0.79 + 0.183 * rise(t / 0.268) + 0.12 * vary(t, rng, 2.813)
    y = np.zeros_like(t)
    for k, r in enumerate((1, 1 + detune)):
        delay = 0.015 * k
        phase = tau * s.frequency * r * (t - 0.00008 * (1 - np.exp(-t / 0.05))) + drift
        body = np.zeros_like(t)
        for n, weight in enumerate(
            (1, 0.423, 0.37, 0.147, 0.176, 0.099, 0.087, 0.092, 0.063, 0.056, 0.034, 0.019), 1
        ):
            f = n * s.frequency
            brightness = (0.47 + s.touch * 0.92) if n >= 3 else 1.0
            resonance = 0.77 + 0.39 * exp(-(((f - 940) / 407) ** 2)) + 0.57 * exp(-(((f - 2040) / 647) ** 2))
            harmonic = weight * brightness * resonance / (1 + (f / 3490) ** 2.387)
            body += harmonic * np.sin(phase * n - 0.07 * n * n + 0.141 * k)
        y += body * (0.229 if k == 0 else 0.088) * rise((t - delay) / 0.043)
    y += 0.012 * air(rng, len(t), 513, 4102)
    y *= pressure * amplitude
    transient(y, t, rng, 0.031 if not s.slur else 0.012, 438, 2134, 0.024)
    return y


def comb(s: Stroke) -> Wave:
    """A thumb-driven music-box comb with a muted bridge and a short felt stop."""
    rng = s.rng
    t = seconds(s.duration + 0.827)
    y = np.zeros_like(t)
    f = s.frequency
    for ratio, a, lifetime in (
        (1.0, 0.326, 0.982),
        (0.9988, 0.128, 0.734),
        (2.012, 0.082, 0.231),
        (3.021, 0.032, 0.232),
        (5.99, 0.032, 0.173),
        (8.123, 0.027, 0.057),
        (12.071, 0.022, 0.032),
    ):
        mode(y, f * ratio, a, lifetime * (501 / f) ** 0.393, rng.uniform(-0.671, 0.681))
    y *= rise(t / 0.007) * _damper(t, s.duration, 0.138)
    transient(y, t, rng, 0.053, 672, 2533, 0.009)
    transient(y, t, rng, 0.023, 257, 771, 0.026)
    return y


REED = Voice(bellows, -0.143, 0.311, -3.06, 0.031)
MUSIC_BOX = Voice(comb, 0.178, 0.37, -2.47, 0.005)


def una_corda(s: Stroke) -> Wave:
    """A thin strip of cloth takes the hard edge off the bass hammers."""
    y = felt(s)
    # The cloth mostly affects the contact sound at the beginning of a stroke.
    t = np.arange(len(y)) / RATE
    edge = 0.09 + 0.091 * rise(t / 0.093)
    return edge * y + (1.0 - edge) * signal.sosfilt(band(0, 1340 + int(s.key * 4.8)), y)


def tine(s: Stroke) -> Wave:
    """Hammered electric tine, its pickup, and the small knock on key release."""
    f, rng, v = s.frequency, s.rng, s.touch
    t = seconds(s.duration + 1.923)
    y = np.zeros_like(t)
    # A tone bar is magnetically coupled to the tine. Its detuning creates
    # a slow shimmer. Keep the hard, high modes short at a low playing force.
    f *= 1 + rng.uniform(-0.00077, 0.00047)
    life = 2.037 * (306 / f) ** 0.38
    beat = rng.uniform(0.269, 0.492)
    for ratio, amp, decay in (
        (1.0, 0.439, 1.0),
        (1.0 + beat / f, 0.087, 0.794),
        (2.001, 0.138, 0.681),
        (3.005, 0.097, 0.376),
        (4.031, 0.056, 0.124),
        (5.98, 0.047, 0.293),
        (6.119, 0.067, 0.186),
        (12.87, 0.038, 0.047),
    ):
        contact = 0.27 + 0.917 * v if ratio > 1.5 else 1.0
        gain = amp * contact / (1 + (ratio * f / 3054) ** 2.437)
        mode(y, f * ratio, gain, life * decay, rng.uniform(-0.56, 0.83))
    mode(y, f * 1.003, 0.077, 0.121, rng.uniform(-0.76, -0.03))
    mode(y, 143 + rng.uniform(-9, 9), 0.051, 0.038)
    phase = tau * t * rng.uniform(3.31, 3.82) + rng.uniform(-pi, pi)
    y *= 1 + 0.058 * rise(t / 0.21) * np.sin(phase)
    y *= rise(t / (0.017 - 0.008 * v)) * _damper(t, s.duration + 0.074, 0.254)
    transient(y, t, rng, 0.047, 291, 1732, 0.016)
    transient(y, t, rng, 0.017 * v, 2714, 4751, 0.019)
    transient(y, t, rng, 0.012, 189, 649, 0.021, s.duration)
    return y


CLOTH = Voice(una_corda, -0.147, 0.316, -0.79, 0.007)
TINE = Voice(tine, 0.147, 0.391, -1.23, 0.007)
