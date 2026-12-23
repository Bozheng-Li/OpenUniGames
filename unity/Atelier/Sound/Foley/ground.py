"""Responses of a printed lane, lakeside pier, snowy stair and four other surfaces."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from contact import Take
from pads import EDGE, PAPER_SHELL, WALK, Paw, touch


@dataclass(slots=True, frozen=True)
class Ground:
    label: str
    seed: int
    lengths: tuple[int, int, int, int]
    gain: float
    make: Callable[[Take, Paw, int], None]


def paper(take: Take, p: Paw, i: int) -> None:
    """A soft sheet on a stiffer stack. The top sheet lifts back as the toe leaves."""
    touch(take, p, 0.723, 1.131)
    surface = take.layer("Cellulose")
    grain = take.layer("Fibres")
    surface.pulse(p.first, 0.077, 1.038, 8.42, 281, 851)
    surface.modes(p.wrist, 0.139, PAPER_SHELL, pitch=0.731 * p.tilt, damping=1.337, attack=1.46, flutter=0.047)
    surface.modes(
        p.toe, 0.081, EDGE, pitch=0.892 * p.tilt, damping=1.146, attack=0.634, jitter=0.108, flutter=0.089
    )
    surface.pulse(p.toe + 1.3, 0.044, 1.731, 8.12, 570, 1875, shape=0.364)
    # A wrinkle travels ahead of the pad, then the fibres skid at the back.
    grain.rasp(p.first - 2.1, 24.2 + p.drag * 0.452, 0.033 * p.slide, (827, 1877), (1320, 3871), crest=0.271)
    grain.grain(p.wrist + 2.9, 34.7, 0.027, 28, 521, 2347, decay=1.213, bias=1.36, mix=0.931, rough=0.153)
    grain.grain(p.toe + 1.31, 21.94, 0.016, 13, 2621, 7038, decay=0.578, bias=2.01, mix=0.954)
    grain.rasp(p.release - 18.31, p.drag * 1.447, 0.025 * p.slide, (514, 1407), (1223, 3120), crest=0.439)
    apex = p.release + p.drag * (0.31, 0.06, 0.44, 0.21)[i]
    grain.grain(apex, 14.72, 0.018, 7, 1636, 5158, decay=1.041, bias=1.327, mix=0.862, rough=0.194)
    surface.modes(apex, 0.029, EDGE, pitch=p.tilt * 1.043, damping=1.13, jitter=0.117, flutter=0.064)
    shelf = take.layer("UnderSheets")
    shelf.rasp(p.wrist + 4.7, p.drag + 53.1, 0.033, (314, 956), (175, 643), crest=0.29, speed=4.61)
    shelf.ring(p.wrist + 7.33, 371 * p.tilt, 0.063, 18.3, attack=3.62, sweep=-0.093, wobble=0.071)
    shelf.grain(apex + 3.717, 33.4, 0.0097, 9, 898, 2787, decay=1.041, bias=2.21, mix=0.939)
    if i == 3:
        grain.pulse(apex + 19.141, 0.029, 0.714, 7.01, 622, 3191)
        grain.rasp(p.toe + 16.0, 42.33, 0.037, (810, 2988), (437, 1248))
    take.room(((7.67, 0.087), (13.11, -0.064), (29.43, 0.061)), 2567)


PLANK = (
    (108.0, 0.389, 36.77),
    (168.0, 0.593, 37.12),
    (221.0, 0.437, 29.43),
    (318.0, 0.337, 23.71),
    (484.0, 0.29, 21.31),
    (739.0, 0.191, 14.62),
    (1043.0, 0.137, 10.61),
    (2024.0, 0.084, 7.16),
)


def wood(take: Take, p: Paw, i: int) -> None:
    """A damp board supported at both ends, with the lake returning a short tap."""
    touch(take, p, 0.531, 0.593)
    board = take.layer("Plank")
    edge = take.layer("WoodGrain")
    pitch = (0.979, 1.117, 0.921, 1.064)[i]
    board.modes(
        p.wrist,
        0.244 * p.weight,
        PLANK,
        pitch=pitch,
        damping=(1.233, 0.936, 1.121, 1.173)[i],
        attack=1.126,
        slip=0.029,
        flutter=0.008,
    )
    board.modes(p.toe, 0.134, PLANK[2:], pitch=pitch * 1.029, damping=0.693, attack=0.61, jitter=0.047)
    board.pulse(p.wrist, 0.092, 1.03, 7.166, 132, 673)
    board.pulse(p.wrist + 1.461, 0.051, 1.371, 11.936, 367, 1187)
    board.pulse(p.toe, 0.063, 0.624, 5.158, 685, 2190)
    edge.pulse(p.toe + 4.76, 0.024, 1.243, 4.239, 1344, 3612)
    edge.grain(p.release - 11.82, p.drag, 0.014 * p.slide, 19, 761, 2497, mix=0.68)
    edge.pulse(p.release + 6.05, 0.019, 0.923, 6.51, 375, 1438)
    if i in (1, 3):
        # The board shifts very slightly on one bearer.
        start = p.wrist + (24.43 if i == 1 else 36.13)
        edge.rub(start, 14.31 + i * 3.1, 623 * p.tilt, 436 * p.tilt, 0.019 if i == 1 else 0.026)
        edge.pulse(start + 1.47, 0.021, 1.13, 7.71, 387, 781)
        edge.grain(start + 4.4, 22.8, 0.011, 7, 1251, 3173, decay=0.73)
    keel = take.layer("Bearer")
    keel.ring(p.wrist + 9.44, 119.6 * pitch, 0.083, 42.8, attack=4.31, sweep=0.019, wobble=0.004)
    keel.ring(p.wrist + 12.71, 263.0 * pitch, 0.063, 26.7, attack=3.719, sweep=-0.03, wobble=0.009)
    keel.pulse(p.wrist + 14.17, 0.032, 2.61, 18.8, 156, 413)
    keel.pulse(p.release - 5.3, 0.022, 6.47, 17.1, 193, 674)
    take.room(((5.287, -0.117), (21.617, 0.123), (36.147, -0.071), (54.99, 0.037)), 2890)


def snow(take: Take, p: Paw, i: int) -> None:
    """A yielding pocket of fibre. Fine packed crystals collapse progressively."""
    touch(take, p, 0.573, 0.394, ground=1.937)
    bed = take.layer("PackedSnow")
    grit = take.layer("Crystals")
    bed.pulse(p.wrist, 0.089, 8.73, 28.72, 72, 333, shape=0.31)
    bed.rasp(p.first, 123 + p.drag * 0.817, 0.061, (211, 721), (333, 981), crest=0.433, speed=6.46)
    bed.grain(
        p.first + 4.36, 60 + p.drag * 0.277, 0.044, 56, 367, 1487, decay=3.31, bias=0.931, mix=0.884, near=5.7
    )
    # Several fine squeezes rather than one noise envelope.
    widths = (34.93, 43.71, 28.11, 57.16)
    crest = (0.66, 0.47, 0.83, 0.61)[i]
    for j, at in enumerate((p.first, p.wrist + 9.61, p.toe + 29.41, p.release - 14.8)):
        w = widths[(j + i) % 4]
        tone = 1.0 + grit.rng.uniform(-0.177, 0.141)
        grit.grain(
            at,
            w,
            (0.024, 0.041, 0.037, 0.021)[j],
            round(0.593 * w),
            821 * tone,
            2763 * tone,
            decay=0.897 + j * 0.071,
            bias=0.941 + j * 0.183,
            mix=0.956,
            near=3.411,
            rough=0.07,
        )
        grit.grain(
            at + 3.63,
            w * 0.891,
            0.0115,
            round(0.789 * w),
            1852 * tone,
            5033 * tone,
            decay=0.431,
            bias=0.82 + j * 0.132,
            mix=0.937,
            near=2.671,
        )
    drag = p.release - 6.86
    grit.rasp(drag, p.drag * 1.379, 0.027 * p.slide, (838, 1576), (687, 3210), crest=crest, speed=1.588)
    if i != 2:
        at = (p.wrist + 51.12, p.wrist + 37.6, 0.0, p.wrist + 38.17)[i]
        grit.rub(at, 14.41 + i * 2.4, 973 * p.tilt, 1726 * p.tilt, 0.019 if i != 3 else 0.024, grit=0.235)
    bed.pulse(p.release + 3.8, 0.032, 11.53, 17.21, 230, 547, shape=0.377)
    crust = take.layer("SnowCrust")
    for k in range((6, 7, 4, 8)[i]):
        time = p.wrist + crust.rng.uniform(2.11, 117.64)
        f = crust.rng.uniform(357.0, 791.0)
        crust.rub(time, crust.rng.uniform(7.1, 22.54), f * 0.829, f * 1.68, 0.039, grit=0.234)
        crust.grain(time + 4.81, 16.71, 0.019, 7, 688.0, 2161.0, decay=0.68, mix=0.914, rough=0.23)
    crust.rasp(p.release + 11.31, 64.13, 0.015 * p.slide, (391, 1086), (147, 533), crest=0.287, speed=2.614)


def lawn(take: Take, p: Paw, i: int) -> None:
    """A soft turf impact with a dry, much lighter arc of blades springing back."""
    touch(take, p, 0.603, 0.429, ground=1.431)
    turf = take.layer("Earth")
    grass = take.layer("Blades")
    turf.ring(p.wrist, 121 * p.tilt, 0.159, 17.01, attack=4.71, sweep=0.371, bend=9.98, phase=0.36, wobble=0.078)
    turf.pulse(p.wrist, 0.096, 3.63, 21.41, 74, 267, shape=0.394)
    turf.pulse(p.toe, 0.084, 2.61, 11.222, 162, 541, shape=0.31)
    turf.grain(p.wrist + 8.3, 28.0 + p.drag * 0.411, 0.036, 28, 258, 832, decay=1.896, bias=1.44, mix=0.764)
    grass.rasp(
        p.first - 2.11,
        39.171 + p.drag * 0.437,
        0.023 * p.slide,
        (623, 1964),
        (1524, 3840),
        roughness=0.897,
        crest=0.338,
        speed=1.417,
    )
    grass.grain(p.toe, 48.1, 0.0163, 27, 1257, 5140, decay=0.724, bias=1.74, mix=0.819, rough=0.19)
    grass.rasp(
        p.release - 13.1,
        p.drag * 1.786,
        0.021 * p.slide,
        (682, 3131),
        (2173, 5392),
        roughness=0.791,
        crest=0.614,
        speed=2.07,
    )
    for k in range((9, 12, 7, 15)[i]):
        # Damp stalks bend much more slowly than the dry tips.
        lift = k % 3 == 0
        delay = (p.release + grass.rng.uniform(-8.0, p.drag)) if lift else (p.first + grass.rng.uniform(4.0, 67.0))
        h = grass.rng.uniform(2140, 4380)
        life = grass.rng.uniform(1.43, 4.44)
        grass.pulse(delay, grass.rng.uniform(0.0061, 0.0161), 0.86, life, h * 0.774, h * 1.56, shape=0.619)
        if k % 4 == 1:
            grass.rub(delay + 1.331, life * 2.56, h * 0.62, h * 0.62 + 793.0, 0.014, grit=0.319)
    if i in (1, 2):
        grass.pulse(p.release + 13.9, 0.026, 0.91, 3.616, 562, 1421)
        grass.pulse(p.release + 18.71, 0.014, 0.34, 1.913, 1731, 3123)
    stems = take.layer("BentStems")
    for k in range((3, 5, 2, 4)[i]):
        moment = p.release + stems.rng.uniform(0.07, p.drag * 1.51)
        f = stems.rng.uniform(691, 1273)
        stems.ring(moment, f, 0.032, 6.11, attack=1.34, sweep=-0.317, bend=4.17, wobble=0.121)
        stems.pulse(moment, 0.017, 0.37, 4.71, f * 0.8, f * 2.7)
    stems.rasp(p.release - 4.71, 79.0, 0.014, (873, 2113), (343, 1634), crest=0.171, speed=2.471)


def track(take: Take, p: Paw, i: int) -> None:
    """Yielding rubber, an uneven strip of grit, and the occasional short skid."""
    touch(take, p, 0.694, 0.534, ground=1.107)
    rubber = take.layer("Rubber")
    skid = take.layer("Shear")
    rubber.ring(p.wrist, 113 * p.tilt, 0.247, 21.63, attack=2.1, sweep=0.71, bend=8.36, phase=0.7, wobble=0.083)
    rubber.ring(p.wrist + 3.36, 253 * p.tilt, 0.103, 11.16, attack=1.74, sweep=0.392, bend=5.173, wobble=0.13)
    rubber.pulse(p.wrist, 0.135, 1.63, 11.53, 143, 436, shape=0.337)
    rubber.pulse(p.toe, 0.072, 1.21, 6.131, 418, 1060, shape=0.365)
    rubber.pulse(p.wrist + 43.31, 0.046, 4.121, 9.391, 93, 277, shape=0.416)
    rubber.grain(p.toe + 1.53, 22.6, 0.021, 34, 917, 2460, decay=0.537, bias=1.63, mix=0.725, rough=0.338)
    rubber.grain(p.wrist + 2.13, 16.1, 0.029, 21, 473, 1413, decay=0.697, bias=1.53, mix=0.663)
    skid.rasp(p.release - 27.3, p.drag * 1.186, 0.023 * p.slide, (472, 1194), (1189, 2483), crest=0.537)
    at = (p.toe + 7.23, p.release - 11.7, p.wrist + 17.3, p.release - 5.7)[i]
    if i != 2:
        h = (926.0, 1733.0, 0.0, 1298.0)[i]
        skid.rub(
            at,
            (15.3, 24.83, 0.0, 29.6)[i],
            h,
            (614.0, 1084.0, 0.0, 772.0)[i],
            (0.061, 0.073, 0.0, 0.079)[i],
            grit=0.09,
        )
        skid.pulse(at + 3.71, 0.014, 0.91, 8.53, 1092, 2247)
    if i == 3:
        skid.rub(at + 24.71, 9.83, 976.0, 711.0, 0.029, grit=0.187)
    take.room(((16.14, 0.087), (29.47, -0.061)), 2730)


CERAMIC = (
    (242.0, 0.391, 16.44),
    (386.0, 0.274, 11.27),
    (707.0, 0.35, 13.77),
    (993.0, 0.33, 12.67),
    (1471.0, 0.269, 9.141),
    (1663.0, 0.194, 7.531),
    (2598.0, 0.145, 5.11),
    (4127.0, 0.087, 3.17),
)


def tile(take: Take, p: Paw, i: int) -> None:
    """Hard glaze, a little contact at the joint and the short tail of the lobby."""
    touch(take, p, 0.714, 0.581, ground=0.8)
    glaze = take.layer("Glaze")
    pitch = (1.028, 0.988, 1.061, 0.958)[i]
    glaze.modes(p.wrist, 0.253, CERAMIC, pitch=pitch, damping=1.147, attack=0.513, jitter=0.061)
    glaze.modes(p.toe, 0.158, CERAMIC[2:], pitch=pitch * 1.024, damping=0.772, attack=0.379, jitter=0.087)
    glaze.pulse(p.wrist, 0.128, 0.574, 6.713, 174, 753)
    glaze.pulse(p.toe, 0.067, 0.326, 4.831, 511, 2594)
    glaze.pulse(p.toe + 0.51, 0.022, 0.36, 2.17, 2131, 5196)
    if i in (0, 3):
        at = p.toe + 7.7
        glaze.ring(at, 2618 * p.tilt, 0.036, 6.81, attack=0.47, wobble=0.016)
        glaze.pulse(at, 0.024, 0.44, 3.92, 834, 2563)
    if i == 1:
        glaze.rub(p.release - 4.1, 11.41, 2139.0, 1631.0, 0.019)
    glaze.rasp(p.release - 16.73, p.drag * 0.717, 0.0127 * p.slide, (681, 2397), (1416, 3130))
    take.room(
        (
            (3.737, -0.124),
            (7.931, 0.226),
            (14.337, -0.148),
            (21.117, 0.135),
            (29.461, -0.117),
            (36.791, 0.083),
            (53.041, -0.063),
        ),
        5141,
    )
    # The small corridor gets a diffuse tail, not a second direct footfall.
    room = take.layer("Corridor")
    for k in range(38):
        delay = room.rng.uniform(13.61, 112.7)
        factor = room.rng.choice((-1.0, 1.0)) * 0.083 * (1.0 - delay / 144.0) ** 1.371
        room.add(delay, factor * (glaze.audio + take.layer("Paw").audio) * room.rng.uniform(0.49, 1.15))


def brittle(take: Take, at: float, strength: float, spread: float) -> None:
    """Tear through a dry vein. Each split leaves two differently pitched tips."""
    leaf = take.layer("Veins")
    h = leaf.rng.uniform(1460.0, 2810.0) * spread
    leaf.pulse(at, 0.034 * strength, 0.186, 1.79, 0.52 * h, h * 1.516, shape=0.51)
    leaf.ring(at, h * 0.659, 0.038 * strength, 2.89, attack=0.316, sweep=0.076, wobble=0.113)
    leaf.pulse(at + 0.471, 0.024 * strength, 0.471, 2.843, h * 1.384, h * 2.316)
    leaf.grain(at + 2.34, 7.23, 0.013 * strength, 6, 1847, 5381, decay=0.647, mix=0.863, rough=0.217)


def leaves(take: Take, p: Paw, i: int) -> None:
    """Independent ginkgo leaves meet the pad, crumple, then skate apart."""
    touch(take, p, 0.623, 0.546, ground=1.113)
    leaf = take.layer("DryFans")
    dust = take.layer("LeafLitter")
    dust.pulse(p.wrist, 0.091, 2.443, 19.52, 131, 534)
    dust.grain(p.first - 1.613, 71.28, 0.038, 28, 483, 1638, decay=1.86, bias=1.24, mix=0.75)
    dust.rasp(
        p.release - 17.131, p.drag * 1.77, 0.029 * p.slide, (693, 1460), (864, 2491), crest=0.371, speed=2.331
    )
    for j, at in enumerate(
        (p.first - 2.01, p.wrist + 5.87, p.toe + 11.1, p.release - 8.3, p.release + 0.78 * p.drag)
    ):
        scale = leaf.rng.uniform(0.798, 1.217)
        span = leaf.rng.uniform(14.33, 38.4)
        amps = (0.947, 1.114, 0.913, 0.77, 0.493)
        a = amps[j]
        leaf.rasp(
            at,
            span * 1.21,
            0.028 * a,
            (1127 * scale, 3194 * scale),
            (1467, 4928),
            roughness=0.913,
            speed=0.947,
            crest=0.34,
        )
        leaf.grain(
            at + 2.36,
            span,
            0.023 * a,
            round(span * 0.44),
            1527 * scale,
            5713 * scale,
            decay=0.841,
            mix=0.967,
            rough=0.263,
            bias=0.937 + j * 0.162,
        )
        leaf.modes(
            at, 0.043 * a, EDGE, pitch=scale * 0.729, damping=1.61, attack=0.679, jitter=0.109, flutter=0.143
        )
        brittle(take, at + span * leaf.rng.uniform(0.23, 0.71), a * leaf.rng.uniform(0.651, 1.147), scale)
        if j % 2 == i % 2:
            brittle(take, at + span * 0.764, 0.717 * a, 1.097 * scale)
    if i != 2:
        # One dislodged fan slips sideways, separate from the paw's own paper.
        at = p.release + p.drag + 0.37
        leaf.rasp(at, 43.44, 0.0124 * p.slide, (1261, 3116), (541, 1932), crest=0.391)
        leaf.grain(at + 11.71, 23.47, 0.0092, 9, 1771, 5043, decay=0.783, bias=1.29, mix=0.866)


import json as _json
from pathlib import Path as _LabelPath

_labels = _json.loads(_LabelPath(__file__).with_suffix(".zh.json").read_text(encoding="utf-8"))

GROUNDS = {
    "Paper": Ground(_labels["label_1"], 100, (213, 199, 177, 249), 0.0, paper),
    "Wood": Ground(_labels["label_2"], 200, (246, 241, 216, 279), -0.16, wood),
    "Snow": Ground(_labels["label_3"], 300, (251, 237, 221, 277), -0.27, snow),
    "Lawn": Ground(_labels["label_4"], 400, (234, 216, 194, 261), -0.31, lawn),
    "Track": Ground(_labels["label_5"], 500, (208, 197, 178, 236), -0.17, track),
    "Tile": Ground(_labels["label_6"], 600, (259, 233, 214, 274), -0.43, tile),
    "Leaves": Ground(_labels["label_7"], 700, (259, 238, 212, 287), -0.24, leaves),
}


def step(name: str, variant: int) -> Take:
    surface = GROUNDS[name]
    n = variant - 1
    if n not in range(len(WALK)):
        raise ValueError("Unknown gesture")
    take = Take(name + str(variant), surface.lengths[n], surface.seed + n)
    surface.make(take, WALK[n], n)
    return take
