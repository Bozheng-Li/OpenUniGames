"""Cut a street as one piece, including tight inside turns and narrow inlays.

Cached outlines are part of the editable source. Changing a road requires
Shapely 2.1+ in the Blender Python environment, or set FOLDBOOK_DIECUT to
an external module directory. No runtime dependency in the Unity project.
"""
from __future__ import annotations

import gzip
from hashlib import sha256
import json
import os
from pathlib import Path
import sys

from craft import Part, Vector


class RoadPress:
    def __init__(self):
        self.file = Path(__file__).with_name("road_contours.json.gz")
        self.previous = json.loads(gzip.decompress(self.file.read_bytes())) if self.file.exists() else {}
        self.drawings = {}

    def start(self, points: list[Vector]) -> Lane:
        return Lane(self, [(round(p.x, 5), round(p.z, 5)) for p in points])

    def save(self) -> None:
        if self.previous != self.drawings:
            source = json.dumps(self.drawings, sort_keys=True, separators=(",", ":")).encode()
            self.file.write_bytes(gzip.compress(source, compresslevel=6, mtime=0))


class Lane:
    def __init__(self, press: RoadPress, points: list[tuple[float, float]]):
        self.press = press
        self.points = points
        self.key = sha256(json.dumps(points).encode()).hexdigest()
        self.centreline = None
        self.widths = {}

    def _area(self, radius: float):
        if self.centreline is None:
            modules = os.getenv("FOLDBOOK_DIECUT")
            if modules and modules not in sys.path:
                sys.path.insert(0, modules)
            import shapely
            self.centreline = shapely.LineString(self.points).simplify(.009)
        if radius not in self.widths:
            shape = self.centreline.buffer(radius, cap_style="flat", join_style="round", quad_segs=8)
            self.widths[radius] = shape
        return self.widths[radius]

    def _cut(self, outer: float, inner: float) -> list:
        key = f"{self.key}:{outer:.5f}:{inner:.5f}"
        if key in self.press.previous:
            result = self.press.previous[key]
        else:
            shape = self._area(outer)
            import shapely
            if inner:
                shape = shape.difference(self._area(inner))
            shape = shapely.set_precision(shape, .0002)
            # Do not close a median or bridge opening with triangles from a convex hull.
            rim = shapely.orient_polygons(shape, exterior_cw=True)
            loops = [list(r.coords)[:-1] for poly in shapely.get_parts(rim)
                     for r in (poly.exterior, *poly.interiors)]
            triangles = shapely.orient_polygons(shapely.constrained_delaunay_triangles(rim), exterior_cw=True)
            if abs(triangles.area - rim.area) > .00005:
                raise ValueError(f"Lost surface area at {self.points[0]}")
            faces = [list(t.exterior.coords)[:3] for t in triangles.geoms]
            result = [loops, faces]
        self.press.drawings[key] = result
        return result

    def cut(self, part: Part, outer: float, inner: float, level: float, depth: float,
            colour: str, paper: str, edge: str | None = None) -> None:
        contours, faces = self._cut(outer, inner)
        bottom = level - depth
        for tri in faces:
            part.face(((x, level, z) for x, z in tri), colour, paper)
            part.face(((x, bottom, z) for x, z in reversed(tri)), colour, paper)
        for loop in contours:
            for j, (x, z) in enumerate(loop):
                a, b = loop[j - 1]
                part.face([(a, level, b), (a, bottom, b), (x, bottom, z), (x, level, z)], edge or colour, paper)

    def clear(self, at: Vector, width: float, margin: float) -> bool:
        """Omit a transverse seam if another bend crosses its end."""
        for (x, z), (a, b) in zip(self.points, self.points[1:]):
            dx, dz = a-x, b-z
            t = min(1., max(0., ((at.x-x)*dx + (at.z-z)*dz)/max(.000001, dx*dx + dz*dz)))
            if (at.x-x-t*dx)**2 + (at.z-z-t*dz)**2 < (width-margin)**2:
                return False
        return True


die = RoadPress()
