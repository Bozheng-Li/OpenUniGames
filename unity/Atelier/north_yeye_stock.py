"""Palette, sheet construction and pivots shared by both editions of Yeye."""
from __future__ import annotations

from dataclasses import dataclass
from math import ceil, floor

import bmesh

from craft import Book, Part, P, Vector, Z, ZERO, tint

INK = "392536"
BLUE = "173451"
NAVY = "0f2c4a"
LAPIS = "285372"
MILK = "fffbed"
CREAM = "fff2ce"
PARCHMENT = "f7c887"
EDGE = "e6a568"
CARAMEL = "bb7042"
RED = "dc4336"
MINT = "9fddd3"
GOLD = "fac953"
ROSE = "f68a91"
CARD = .0889
CELL = .0875
PLEAT = .144
PLAN = tuple[float, float]


@dataclass(frozen=True, slots=True)
class Edition:
    name: str
    fur: str
    low: str
    shade: str
    light: str
    blush: str
    muzzle: str
    inner: str

    @property
    def green(self) -> bool:
        return self.name == "Teal"


SUN = Edition("Orange", "ffad36", "df732b", "bd5f2c", "ffc653", "f87649", "ffdda2", ROSE)
LAKE = Edition("Teal", "398e91", "24626d", "18445e", "59acac", "fa8c69", "fce7b9", "f6a68a")


class Cat:
    """All hinges are direct children of an unscaled, ground-level card."""

    def __init__(self, book: Book, ink: Edition, x: float) -> None:
        self.book = book
        self.ink = ink
        self.root = book.part(ink.name, (x, 0, 0))

    def part(self, title: str, at: P | Vector = ZERO, *, side: int = 0, rot: P = ZERO) -> Part:
        suffix = "L" if side > 0 else "R" if side < 0 else ""
        return self.book.part(self.root.name+"_"+title+suffix, at, rot, parent=self.root)


def cut(p: Part, silhouette: list[PLAN], z: float, height: float, ink: str,
        *, side: int = 1, edge: str = EDGE, rear: str | None = None) -> None:
    p.cut([(side*x, y) for x, y in silhouette], z, height, ink, "Card", edge, rear or ink)


def mark(p: Part, x: float, y: float, z: float, rx: float, ry: float, ink: str,
         *, depth: float = .0018, n: int = 12, edge: str | None = None) -> None:
    p.oval((x, y, z), rx, ry, depth, ink, n=n, edge=edge or ink)


def line(p: Part, path: list[PLAN], z: float, width: float, ink: str,
         *, side: int = 1, depth: float = .0018) -> None:
    pts = [Vector((side*x, y, z-depth*.5)) for x, y in path]
    normals = [(b-a).normalized().cross(Z) for a, b in zip(pts, pts[1:])]
    edges = [normals[0]]
    for first, last in zip(normals, normals[1:]):
        # Join adjacent strokes at a mitre, giving both sides a continuous face.
        edges.append((first+last)/max(.1, 1+first.dot(last)))
    edges.append(normals[-1])
    a = [q-w*width*.5 for q, w in zip(pts, edges, strict=True)]
    b = [q+w*width*.5 for q, w in zip(pts, edges, strict=True)]
    p.band(a, b, (0, 0, depth), ink)


def pin(p: Part, x: float, y: float, z: float, r: float, *, rear: bool = False) -> None:
    side = 1 if rear else -1
    mark(p, x, y, z, r, r, CARAMEL, depth=.002)
    mark(p, x, y, z+side*.0016, .79*r, .79*r, GOLD, depth=.002, edge=PARCHMENT)
    mark(p, x-r*.15, y+r*.163, z+side*.0031, .366*r, .366*r, MILK, n=8)


def corner(p: Part, x: float, y: float, z: float, radius: float, ink: str) -> None:
    """A diamond-fold highlight found on the little page corners."""
    cut(p, [(x-radius, y), (x, y+radius), (x+radius, y), (x, y-radius)],
        z, .0016, ink, edge=tint(ink, .25))
    cut(p, [(x-radius, y), (x, y+radius), (x, y-radius)], z-.0009, .0013, MILK)


def score(p: Part, spacing: float = CELL) -> None:
    """Subdivide existing faces along both in-plane axes for soft paper deformation.

    Pigment remains per face. The cut planes also split edge walls, keeping the
    warm paper core stitched to the painted faces when a corner rolls up.
    """
    if not p.faces:
        return
    mesh = bmesh.new()
    verts = [mesh.verts.new(v) for v in p.vertices]
    colors = p.shades
    for i, face in enumerate(p.faces):
        f = mesh.faces.new([verts[v] for v in face])
        f.material_index = i
    # The source is stored in Blender's X, Z, Y order.
    for axis in (0, 2):
        lo = min(v.co[axis] for v in verts)
        hi = max(v.co[axis] for v in verts)
        if hi-lo < spacing:
            continue
        # Avoid running a physical cut exactly along the bevel of a small detail.
        offset = .00621 if axis == 0 else .00261
        for n in range(floor((lo-offset)/spacing)+1, ceil((hi-offset)/spacing)):
            basis = Vector((0, 0, 0))
            basis[axis] = 1
            bmesh.ops.bisect_plane(mesh, geom=[*mesh.verts, *mesh.edges, *mesh.faces],
                                   dist=.000014, plane_co=basis*(offset+n*spacing),
                                   plane_no=basis, clear_outer=False, clear_inner=False)
    mesh.verts.index_update()
    p.vertices = [tuple(v.co) for v in mesh.verts]
    p.faces = [[v.index for v in f.verts] for f in mesh.faces]
    p.shades = [colors[f.material_index] for f in mesh.faces]
    p.grades = ["Card"]*len(p.faces)
    p.lookup.clear()
    mesh.free()
