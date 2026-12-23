"""Four paw gestures and the pressure inside the folded paper shell."""

from __future__ import annotations

from dataclasses import dataclass

from contact import Take

PAPER_SHELL = (
    (214.0, 0.176, 10.21),
    (347.0, 0.221, 8.17),
    (513.0, 0.46, 9.73),
    (788.0, 0.372, 7.56),
    (1217.0, 0.219, 4.73),
    (1521.0, 0.143, 3.61),
    (1984.0, 0.097, 2.96),
)

EDGE = (
    (553.0, 0.183, 5.43),
    (814.0, 0.437, 4.31),
    (1280.0, 0.532, 3.87),
    (1860.0, 0.314, 3.62),
    (2397.0, 0.239, 2.16),
    (3191.0, 0.184, 1.39),
)


@dataclass(slots=True, frozen=True)
class Paw:
    label: str
    toe: float
    wrist: float
    release: float
    attack: float
    weight: float
    slide: float
    tilt: float
    drag: float
    db: float

    @property
    def first(self) -> float:
        return min(self.toe, self.wrist)


# Toe, wrist, release, articulation, weight, tangential force, bend, scuff length, gain.
WALK = (
    Paw("Open pad", 28.1, 5.7, 104.2, 1.93, 1.11, 0.83, 0.973, 39.2, 0.28),
    Paw("Toe leads", 6.3, 40.8, 97.1, 2.14, 0.82, 1.029, 1.13, 26.7, -0.53),
    Paw("Quick catch", 19.3, 3.86, 72.6, 1.43, 1.18, 0.746, 1.031, 32.8, 0.74),
    Paw("Sliding edge", 13.1, 56.2, 124.9, 3.11, 0.91, 1.238, 0.921, 54.6, -0.49),
)


def touch(take: Take, p: Paw, weight: float, skin: float, *, ground: float = 1.0) -> None:
    """The cat's own timbre. The softer ground extends the pressure envelope."""
    pad = take.layer("Paw")
    g = pad.rng
    wrist = p.wrist + g.uniform(-1.11, 1.07)
    toe = p.toe + g.uniform(-0.917, 0.93)
    force = p.weight * weight
    width = p.attack * ground
    body = 0.77 / p.tilt
    pad.ring(
        wrist,
        151 * p.tilt * g.uniform(0.91, 1.07),
        0.243 * force,
        12.36 * body * ground,
        attack=width * 1.67,
        sweep=0.473,
        bend=6.82,
        phase=0.32,
        wobble=0.023,
    )
    pad.pulse(wrist, 0.12 * force, width, 13.39 * body * ground, 72, 281, shape=0.38)
    pad.pulse(wrist + 0.57, 0.064 * force, width * 0.81, 7.18 * ground, 277, 740, shape=0.21)
    pad.pulse(toe, 0.064 * weight, width * 0.68, 8.37 * ground, 197, 598, shape=0.34)
    pad.pulse(toe + 3.241, 0.021 * weight, width * 0.36, 5.11 * ground, 583, 1845)
    pad.ring(toe, 261 * p.tilt, 0.095 * weight, 8.1 * ground, attack=width, sweep=0.276, phase=-1.77)
    # A small amount of the folded paw reaches the listener on every surface.
    paper = take.layer("FoldedPaw")
    paper.modes(
        wrist,
        0.092 * skin,
        PAPER_SHELL,
        pitch=p.tilt,
        damping=paper.rng.uniform(0.872, 1.146),
        attack=width * 0.524,
        slip=0.087,
        jitter=0.064,
        flutter=0.041,
    )
    paper.modes(
        toe, 0.071 * skin, EDGE, pitch=p.tilt * 1.053, damping=0.89, attack=0.614, slip=0.067, jitter=0.089
    )
    paper.grain(toe + 0.4, 14.47, 0.022 * skin, 11, 683, 3175, decay=0.89, bias=1.53, mix=0.926, rough=0.163)
    paper.rasp(
        p.release - 6.12, p.drag * 0.82, 0.0143 * skin * p.slide, (1170, 2983), (583, 1450), roughness=0.615
    )
    paper.pulse(p.release + 0.19 * p.drag, 0.014 * skin, 1.114, 5.73, 465, 1111)
