"""Paper cat moves. All air, folds and contacts are generated inside the take."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from math import tau

import numpy as np

from contact import STUDIO, Layer, Take, shaped_noise, tone, unit
from pads import EDGE, PAPER_SHELL, Paw, touch


def hinge(layer: Layer, at: float, width: float, amplitude: float, up: bool, pitch: float) -> None:
    """The outer edge lags the main fold, then a narrow ridge flexes in sympathy."""
    head = (375.0 * pitch, 1128.0 * pitch)
    tail = (1297.0 * pitch, 3964.0 * pitch)
    layer.rasp(
        at,
        width,
        amplitude * 0.049,
        head if up else tail,
        tail if up else head,
        crest=0.378 if up else 0.247,
        roughness=0.736,
        speed=2.179,
    )
    layer.grain(
        at + width * 0.237,
        width * 0.527,
        0.019 * amplitude,
        round(5 + 0.327 * width),
        762.0 * pitch,
        2741.0 * pitch,
        decay=0.831,
        bias=1.34 if up else 0.67,
        mix=0.871,
        rough=0.134,
    )
    layer.modes(
        at + width * 0.327,
        0.053 * amplitude,
        PAPER_SHELL,
        pitch=pitch,
        damping=0.876,
        attack=1.221,
        slip=-0.153 if up else 0.128,
        jitter=0.089,
        flutter=0.081,
    )
    layer.modes(
        at + width * 0.631,
        0.047 * amplitude,
        EDGE,
        pitch=1.13 * pitch,
        damping=1.143,
        attack=0.571,
        slip=0.191,
        jitter=0.131,
        flutter=0.087,
    )
    layer.pulse(at + width * 0.639, 0.018 * amplitude, 0.388, 3.63, 1423, 5171, shape=0.577)


def jump() -> Take:
    """Paws compress, then sweep back. The body clears the ground before the apex."""
    take = Take("Jump", 419.0, 1267)
    p = Paw("Push off", 4.46, 32.81, 62.14, 3.1, 0.913, 1.29, 1.107, 43.47, 0.0)
    touch(take, p, 0.697, 0.763, ground=1.163)
    push = take.layer("PushOff")
    push.pulse(3.8, 0.063, 21.11, 14.67, 173, 643, shape=0.29)
    push.grain(24.43, 34.31, 0.023, 24, 619, 1924, bias=0.716, near=2.641)
    push.ring(35.24, 189.0, 0.144, 18.4, attack=3.16, sweep=-0.379, bend=11.483, wobble=0.081)
    push.ring(48.31, 346.0, 0.074, 13.17, attack=2.71, sweep=-0.277, bend=12.217, wobble=0.091)
    air = take.layer("Air")
    air.rasp(18.36, 186.44, 0.081, (84, 326), (379, 1008), crest=0.371, speed=9.648, roughness=0.378)
    air.rasp(52.31, 217.13, 0.047, (253, 571), (913, 1936), crest=0.32, speed=7.33, roughness=0.433)
    air.rasp(105.78, 217.12, 0.033, (433, 1267), (1017, 2876), crest=0.413, speed=4.36)
    air.pulse(77.36, 0.041, 28.64, 74.173, 119, 416, shape=0.297)
    # The lifting body acts as a broad, lossy resonator. Avoid a fixed pitch cue.
    air.rub(53.77, 137.13, 251.0, 526.0, 0.058, grit=0.149)
    air.rub(126.48, 112.43, 481.0, 694.0, 0.039, grit=0.182)
    fold = take.layer("Spine")
    hinge(fold, 48.7, 53.23, 0.971, True, 0.806)
    hinge(fold, 101.31, 64.8, 0.636, True, 1.103)
    hinge(fold, 176.36, 77.71, 0.517, False, 1.18)
    hinge(fold, 269.81, 63.03, 0.297, False, 1.187)
    fold.rasp(183.34, 183.47, 0.013, (613, 1724), (431, 953), crest=0.217, speed=5.619)
    take.room(((9.371, 0.107), (22.173, -0.076), (37.33, 0.048)), 3177)
    return take


def land() -> Take:
    """A staggered front pair, the hind paws and the tail settling behind them."""
    take = Take("Land", 413.0, 1311)
    touch(take, Paw("Forepaws", 6.3, 16.43, 89.76, 2.047, 1.156, 0.67, 0.931, 41.16, 0.0), 0.911, 0.883)
    touch(take, Paw("Back paws", 61.61, 83.12, 149.47, 2.91, 0.878, 0.86, 1.147, 38.2, 0.0), 0.709, 0.776)
    floor = take.layer("BodyWeight")
    floor.pulse(7.1, 0.132, 6.91, 24.21, 79, 317, shape=0.349)
    floor.ring(8.14, 107.7, 0.312, 31.48, attack=6.79, sweep=0.417, bend=13.73, wobble=0.086)
    floor.ring(13.33, 217.31, 0.136, 19.43, attack=5.27, sweep=0.173, bend=17.19, wobble=0.091)
    floor.pulse(17.13, 0.096, 5.713, 24.53, 274, 827, shape=0.397)
    floor.pulse(69.41, 0.111, 6.861, 27.47, 77, 307, shape=0.393)
    floor.ring(74.31, 127.13, 0.183, 19.611, attack=4.81, sweep=0.314, bend=9.77, wobble=0.066)
    floor.pulse(103.48, 0.051, 7.7, 26.31, 146, 586, shape=0.51)
    mail = take.layer("Tail")
    hinge(mail, 4.1, 39.81, 1.376, False, 1.017)
    hinge(mail, 49.21, 63.7, 0.937, False, 0.871)
    hinge(mail, 113.11, 72.8, 0.583, True, 0.937)
    hinge(mail, 216.41, 63.1, 0.493, False, 0.791)
    mail.rasp(94.47, 176.4, 0.038, (539, 1114), (164, 679), speed=6.173, crest=0.184)
    mail.rasp(221.13, 113.91, 0.019, (1057, 2157), (397, 1148), speed=4.863)
    take.room(((5.441, 0.107), (14.117, -0.096), (32.87, 0.069), (57.176, -0.042)), 2914)
    return take


def ruffle() -> Take:
    """The shoulders start the shake. Ears and loose tail follow with short delays."""
    take = Take("Ruffle", 698.0, 1441)
    sheet = take.layer("BodySheet")
    tips = take.layer("Ears")
    tail = take.layer("LooseCorner")
    air = take.layer("Air")
    for i, (at, width, force) in enumerate(
        (
            (3.4, 93.8, 0.496),
            (85.2, 81.63, 0.867),
            (131.1, 56.43, 0.678),
            (205.7, 113.57, 1.033),
            (291.9, 71.31, 0.711),
            (331.4, 93.71, 0.556),
            (446.8, 99.17, 0.421),
            (546.47, 86.16, 0.213),
        )
    ):
        up = i % 2 == 0
        strength = force * (1.031 if up else 0.923)
        pitch = 0.911 + sheet.rng.uniform(-0.143, 0.123)
        hinge(sheet, at, width, strength, up, pitch)
        sheet.modes(
            at + width * 0.31,
            0.086 * force,
            PAPER_SHELL,
            pitch=0.781 * pitch,
            damping=1.717,
            attack=1.366,
            slip=0.136 if up else -0.089,
            jitter=0.091,
            flutter=0.137,
        )
        tips.grain(at + width * 0.38, width * 0.39, 0.014 * force, 12, 1613, 5647, mix=0.873, rough=0.186)
        tips.modes(
            at + width * 0.59,
            0.058 * strength,
            EDGE,
            pitch=pitch * 1.29,
            damping=1.017,
            attack=0.531,
            jitter=0.117,
            flutter=0.104,
        )
        tail.rasp(
            at + width * 0.63, width * 0.94, 0.027 * force, (1614, 3841), (468, 1394), crest=0.271, roughness=0.761
        )
        tail.pulse(at + width * 0.691, force * 0.019, 1.147, 9.133, 474, 1256, shape=0.61)
        air.pulse(at + 3.19, 0.024 * force, width * 0.377, width * 0.37, 167, 487, shape=0.316)
    air.rasp(7.7, 517.11, 0.02, (174, 531), (328, 766), crest=0.361, speed=9.947, roughness=0.717)
    wrinkles = take.layer("Creases")
    for when, span, force in (
        (13.73, 156.17, 0.817),
        (184.46, 183.14, 1.0),
        (379.6, 127.66, 0.613),
        (533.1, 113.3, 0.341),
    ):
        wrinkles.rasp(when, span, 0.027 * force, (579.0, 1820.0), (423.0, 967.0), roughness=0.683, speed=3.719)
        wrinkles.grain(
            when + span * 0.113,
            span * 0.641,
            0.016 * force,
            22,
            1341.0,
            4447.0,
            decay=0.732,
            mix=0.874,
            rough=0.123,
        )
        for j in range(6):
            at = when + wrinkles.rng.uniform(3.0, span * 0.863)
            pitch = wrinkles.rng.uniform(0.746, 1.221)
            wrinkles.modes(
                at,
                0.031 * force,
                EDGE,
                pitch=pitch,
                damping=1.263,
                attack=0.314,
                slip=-0.071,
                jitter=0.143,
                flutter=0.119,
            )
            wrinkles.pulse(at + 1.44, 0.014 * force, 0.217, 2.29, 1617, 4338)
    tail.rasp(401.3, 212.1, 0.0115, (1061.0, 2238.0), (372.0, 974.0), crest=0.157, roughness=0.687, speed=3.167)
    take.room(((7.133, 0.107), (11.713, -0.058), (27.837, 0.058)), 3549)
    return take


def bed(layer: Layer, lo: float, hi: float, level: float, primary: float, rotation: float, phase: float) -> None:
    """Circular, filtered friction with a slow wobble and unequal edges."""
    length = len(layer.audio)
    t = np.arange(length) / length
    pressure = 1.0 + 0.113 * np.sin(tau * t * 2 + phase) + primary * np.sin(tau * 5 * t + rotation)
    pressure += 0.13 * np.cos(tau * t * 13 - 1.11) + 0.034 * np.sin(tau * 17 * t + 0.87)
    drift = unit(tone(layer.rng.standard_normal(length), 7, 63, periodic=True))
    speed = pressure * np.maximum(0.187, 1 + drift * 0.283)
    noise = shaped_noise(layer.rng, length, lo, hi, wrap=True)
    layer.audio += noise * speed * level


def roll() -> Take:
    """Five rotations. Excitations, scrape tails and filter states cross the splice."""
    take = Take("Roll", STUDIO["roll_period"] * 1000.0, 1539, loop=True)
    rumble = take.layer("Rumble")
    tread = take.layer("RollingPaper")
    spins = take.layer("Spine")
    tips = take.layer("LooseEdge")
    bed(rumble, 97, 209, 0.023, 0.341, -0.274, 0.313)
    bed(rumble, 186, 439, 0.019, 0.396, 0.617, -0.491)
    bed(tread, 383, 1114, 0.015, 0.469, 0.173, 2.176)
    bed(tread, 1160, 2623, 0.005, 0.47, 0.627, -1.173)
    # A circumference of approximately 2.18 m at 6.8 m/s.
    for j, (at, force, pitch) in enumerate(
        (
            (68.7, 0.893, 0.943),
            (388.3, 1.062, 0.963),
            (702.9, 0.857, 1.13),
            (1024.6, 0.971, 1.067),
            (1348.1, 0.927, 1.019),
        )
    ):
        rumble.pulse(at - 4.21, 0.046 * force, 7.7, 22.47, 109, 391, shape=0.391)
        rumble.ring(at, 153 * pitch, 0.071 * force, 14.7, attack=3.17, sweep=0.343, bend=9.17, wobble=0.103)
        rumble.pulse(at + 119.3, 0.023 * force, 17.67, 21.33, 141, 413)
        spins.modes(
            at + 3.63,
            0.087 * force,
            PAPER_SHELL,
            pitch=0.894 * pitch,
            damping=1.471,
            attack=1.717,
            slip=0.071,
            flutter=0.077,
        )
        hinge(spins, at - 18.53, 54.16, 0.452 * force, j % 2 == 0, pitch)
        spins.ring(at + 16.8, 283.0 * pitch, 0.046, 17.13, attack=2.84, sweep=-0.217, bend=6.938, wobble=0.117)
        spins.pulse(at + 12.11, 0.041 * force, 0.961, 9.11, 293, 717)
        tread.rasp(at - 69.4, 113.77, 0.026 * force, (356, 767), (783, 1973), crest=0.471, speed=3.477)
        tread.grain(at + 8.73, 83.4, 0.012 * force, 31, 547, 1733, decay=1.341, bias=1.69, mix=0.814)
        for k in range(3):
            when = at + 102.61 + tread.rng.uniform(-27.0, 43.0) + k * 79.17
            strength = (0.632, 0.531, 0.781)[k] * force * tips.rng.uniform(0.69, 1.21)
            tips.rasp(when, 75.43, 0.031 * strength, (1337, 3463), (381, 1641), crest=0.313)
            tips.grain(when + 16.3, 44.87, 0.016 * strength, 21, 893, 2677, decay=0.863, bias=1.421, mix=0.841)
            tips.modes(
                when + 14.87,
                0.037 * strength,
                EDGE,
                pitch=0.874 * pitch,
                damping=1.317,
                attack=0.61,
                slip=-0.094,
                jitter=0.157,
                flutter=0.112,
            )
    fibre = take.layer("RollingFibres")
    for n in range(23):
        t = n * 1600.0 / 23.0 + fibre.rng.uniform(-21.1, 21.1)
        span = fibre.rng.uniform(37.6, 133.1)
        strength = fibre.rng.uniform(0.367, 1.041)
        fibre.rasp(t, span, 0.022 * strength, (372, 1013), (1291, 2714), crest=0.342, speed=2.917)
        fibre.grain(
            t + span * 0.31, span * 0.71, 0.011 * strength, 11, 1357, 4741, decay=0.76, mix=0.816, rough=0.143
        )
    take.room(((6.713, 0.091), (19.171, -0.081), (29.117, 0.043)), 2247)
    return take


@dataclass(slots=True, frozen=True)
class Motion:
    label: str
    build: Callable[[], Take]
    period: float


import json as _json
from pathlib import Path as _LabelPath

_labels = _json.loads(_LabelPath(__file__).with_suffix(".zh.json").read_text(encoding="utf-8"))

MOVES = {
    "Jump": Motion(_labels["label_1"], jump, STUDIO["jump_duration"]),
    "Land": Motion(_labels["label_2"], land, STUDIO["jump_duration"]),
    "Ruffle": Motion(_labels["label_3"], ruffle, 0.897),
    "Roll": Motion(_labels["label_4"], roll, STUDIO["roll_period"]),
}
