"""Details shared by the model dies and pocket map, in campus coordinates."""
from __future__ import annotations

from campus_folds import Terrace

PADDIES = ((96, -23.85, 18, 5), (101, -29.5, 14, 3), (101, -38.5, 18, 5))
STEPS = 12
# Local -Z points towards the water.
LANDINGS = {"NorthLanding": 0, "WestLanding": -90, "SouthLanding": 180, "EastLanding": 0}


def landscape(data, pixel, line, floor) -> None:
    for x, z, w, d in PADDIES:
        for i in range(w):
            u = x-w/2+i+.5
            line([pixel(u, z-d/2+.45), pixel(u, z+d/2-.45)], .9, ("#c4b047", "#e8c35c")[i%2])
    fold = Terrace(**data["terraces"][0])
    for s in data["sites"]:
        if s["id"] in LANDINGS:
            deck = dict(s, angle=LANDINGS[s["id"]], w=4.2, d=2.5)
            floor(deck, "#cb7845", outline="#6e5045")
            floor(deck, "#f4cc72", inset=.44)
        if s["id"]=="BookSteps":
            x, w = s["x"], s["w"]/2
            for j in range(STEPS):
                z = fold.z+fold.d*.5-fold.run*(j+.5)/STEPS
                pts = [pixel(x-w, z), pixel(x+w, z)]
                line(pts, fold.run/STEPS, "#fffbed")
                line(pts, .139, "#ad8459")


def rooftop(s, draw, pixel, density, disk, floor) -> None:
    form, x, z = s["form"], s["x"], s["z"]
    if form in ("lab", "teaching", "workshop"):
        floor(dict(s, w=s["w"]*.456, d=s["d"]*.426), "#518997", outline="#fffbed")
    elif form=="library":
        for r, ink in ((12.26, "#fffbed"), (11.7, "#296378"), (10.6, "#499caa"),
                       (5.38, "#fffbed"), (4.86, "#264963")):
            disk(pixel(x, z), density*r, ink)
    elif s["id"]=="JieyangGate":
        draw.ellipse([pixel(x-6.16, z+1.93), pixel(x+6.16, z-1.93)], "#ffebbf", "#fffbed", width=3)
