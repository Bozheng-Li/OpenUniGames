"""Knife cuts, scores and layered stocks for the Xiasha miniature workshop.

All authoring dimensions use right, up and north. Blender stores right, north and up.
Meshes are closed solids, except explicitly printed lines, water skins and thin blades.
"""
from __future__ import annotations

from collections.abc import Iterable, Sequence
from functools import lru_cache
import json
from math import atan2, cos, pi, radians, sin, sqrt, tau
from pathlib import Path

import bpy
from mathutils import Matrix, Vector
import numpy as np

from press import export, HERE, SWAP

ATLAS = json.loads((HERE.parent/"Assets"/"Resources"/"CampusAtlas.json").read_text())
CREAM, INK, RED, NAVY, GOLD = "fffbed", "392536", "e53c2a", "173451", "ffd246"
CORE, CUT, SHADOW, KRAFT, PALE, LEAF = "e4b881", "fff2ce", "81452e", "bd7447", "fff1d2", "619557"
TEAL, MINT, GLASS, ROSE, SUN = "247d82", "a2dcbe", "599cb2", "ff8995", "ffad36"
SEASONS = ("ffdfd9","ffec89","ffbc6f","c2eff9")
P = tuple[float,float,float]
ZERO = (0,0,0)
X, Y, Z = Vector((1,0,0)), Vector((0,1,0)), Vector((0,0,1))


def site(i: int) -> Vector:
    return point(ATLAS["site"][i]["origin"])


def point(v: dict[str, float]) -> Vector:
    return Vector((v["x"],v["y"],v["z"]))


@lru_cache(maxsize=1024)
def rgb(color: str) -> tuple[int,...]:
    color = color.lstrip("#")
    return tuple(bytes.fromhex(color))+(255,)


def tint(color: str, amount: float, to: str = CREAM) -> str:
    return "".join(f"{int(max(0,min(255,a+(b-a)*amount))):02x}" for a,b in zip(rgb(color)[:3],rgb(to)[:3]))


def arc(center: P, radius: float, count: int, start: float=0, end: float=360, depth: float|None=None) -> list[Vector]:
    x,y,z=center
    if depth is None:
        depth=radius
    return [Vector((x+radius*cos(a),y,z+depth*sin(a))) for a in (radians(start+(end-start)*i/count) for i in range(count+1))]


def bezier(a: P,b: P,c: P,d: P,n: int=12) -> list[Vector]:
    return [Vector(a)*(1-t)**3+Vector(b)*3*(1-t)**2*t+Vector(c)*3*(1-t)*t*t+Vector(d)*t**3 for t in (i/n for i in range(n+1))]


def turn(x: float=0,y: float=0,z: float=0) -> Matrix:
    return Matrix.Rotation(radians(y),4,"Y") @ Matrix.Rotation(radians(x),4,"X") @ Matrix.Rotation(radians(z),4,"Z")


def _stock(name: str) -> bpy.types.Material:
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m=bpy.data.materials.new(name)
    m["stock"]=name
    m.diffuse_color=(.85,.72,.49,1)
    tree=m.node_tree
    bs=next(n for n in tree.nodes if n.type=="BSDF_PRINCIPLED")
    colors=tree.nodes.new("ShaderNodeVertexColor")
    colors.layer_name="Pigment"
    colors.location=(-520,260)
    tree.links.new(colors.outputs["Color"],bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value=.91
    if name in ("Cellophane","Frost","Ripple","Tracing"):
        bs.inputs["Alpha"].default_value=.46 if name=="Cellophane" else .72
    return m


class Part:
    """An independently pivoted cut with editable Blender faces.

    With a Book open, use part = book.part("Page") and part.slab((0,0,0),(1,.05,1),CREAM).
    """
    def __init__(self, *, name: str, parent: Part|None, at: P, rot: P, scale: P, role: str="", extents: Sequence[float]=(0,0,0,0)) -> None:
        self.name=name
        self.parent=parent
        self.matrix=Matrix.Translation(at) @ turn(*rot) @ Matrix.Diagonal((*scale,1))
        self.vertices: list[tuple[float,float,float]]=[]
        self.faces: list[list[int]]=[]
        self.shades: list[tuple[int,...]]=[]
        self.grades: list[str]=[]
        self.lookup: dict[tuple[float,...],int]={}
        self.frame=Matrix.Identity(4)
        self.obj: bpy.types.Object|None=None
        self.link: Part|None=None
        self.role=role
        self.extents=extents

    def local(self, at: P=ZERO, rot: P=ZERO, scale: P=(1,1,1)) -> None:
        self.frame=Matrix.Translation(at) @ turn(*rot) @ Matrix.Diagonal((*scale,1))

    def _vertex(self, p: Vector|P) -> int:
        x,y,z=self.frame @ Vector(p)
        key=round(x,6),round(z,6),round(y,6)
        index=self.lookup.get(key)
        if index is None:
            index=len(self.vertices)
            self.lookup[key]=index
            self.vertices.append((x,z,y))
        return index

    def face(self, points: Iterable[P|Vector], color: str, stock: str="Card") -> None:
        ids=list(dict.fromkeys(self._vertex(p) for p in points))
        if len(ids)<3:
            return
        if self.frame.to_3x3().determinant()>0:
            ids.reverse()
        self.faces.append(ids)
        self.shades.append(rgb(color))
        self.grades.append(stock)

    def panel(self, outline: Sequence[P|Vector], delta: P|Vector, color: str, stock: str="Card",
              edge: str|None=None, back: str|None=None, edge_stock: str|None=None) -> None:
        front=[Vector(v) for v in outline]
        d=Vector(delta)
        normal=sum(((a-front[0]).cross(b-front[0]) for a,b in zip(front[1:],front[2:])), Vector())
        if normal.dot(d)>0:
            front.reverse()
        rear=[v+d for v in front]
        self.face(front,color,stock)
        self.face(reversed(rear),back or color,stock)
        for i,p in enumerate(front):
            j=(i+1)%len(front)
            self.face([p,rear[i],rear[j],front[j]],edge or color,edge_stock or stock)

    def cut(self, outline: Sequence[tuple[float,float]], z: float, thickness: float, color: str, stock: str="Card",
            edge: str|None=None, back: str|None=None) -> None:
        self.panel([(x,y,z) for x,y in outline],(0,0,thickness),color,stock,edge,back)

    def flat(self, outline: Sequence[tuple[float,float]], y: float, thickness: float, color: str, stock: str="Card",
             edge: str|None=None, back: str|None=None) -> None:
        self.panel([(x,y,z) for x,z in outline],(0,-thickness,0),color,stock,edge,back)

    def slab(self, center: P, size: P, color: str, stock: str="Card", edge: str|None=None, back: str|None=None) -> None:
        x,y,z=center
        a,h,b=size[0]/2,size[1],size[2]/2
        self.flat([(x-a,z-b),(x+a,z-b),(x+a,z+b),(x-a,z+b)],y+h/2,h,color,stock,edge,back)

    def beam(self, start: P|Vector, end: P|Vector, width: float, color: str, stock: str="Card",
             depth: float|None=None, normal: Vector=Z) -> None:
        a,b=Vector(start),Vector(end)
        axis=(b-a).normalized()
        if axis.length_squared<.01:
            return
        t=axis.cross(normal)
        if t.length_squared < .0001:
            t=axis.cross(Y if abs(axis.y)<.98 else X)
        t.normalize()
        v=axis.cross(t)*((depth if depth else width)/2)
        t*=width/2
        self.panel([a-t-v,a-t+v,a+t+v,a+t-v],b-a,color,stock)

    def stroke(self, path: Sequence[P|Vector], width: float, color: str, stock: str="Card",
               depth: float|None=None, normal: Vector=Z) -> None:
        for a,b in zip(path,path[1:]):
            self.beam(a,b,width,color,stock,depth,normal)

    def rod(self, a: P|Vector, b: P|Vector, radius: float, color: str, stock: str="Card",
            n: int=8, top: float|None=None) -> None:
        a,b=Vector(a),Vector(b)
        axis=(b-a).normalized()
        u=axis.cross(Z if abs(axis.z)<.92 else X).normalized()
        v=axis.cross(u)
        dirs=[u*cos(tau*k/n)+v*sin(tau*k/n) for k in range(n)]
        root=[a+d*radius for d in dirs]
        head=[b+d*(top if top is not None else radius) for d in dirs]
        self.face(reversed(root),color,stock)
        if top!=0:
            self.face(head,color,stock)
        for k in range(n):
            self.face([root[k-1],root[k],head[k],head[k-1]],color,stock)

    def disc(self, center: P, radius: float, thickness: float, color: str, stock: str="Card",
             n: int=28, depth: float|None=None, edge: str|None=None) -> None:
        self.panel(arc(center,radius,n,depth=depth)[:-1],(0,-thickness,0),color,stock,edge)

    def oval(self, center: P, width: float, height: float, thickness: float, color: str, stock: str="Card",
             n: int=20, edge: str|None=None) -> None:
        x,y,z=center
        self.cut([(x+cos(a*tau/n)*width,y+sin(a*tau/n)*height) for a in range(n)],z,thickness,color,stock,edge)

    def band(self, a: Sequence[P|Vector], b: Sequence[P|Vector], delta: P, color: str, stock: str="Card",
             edge: str|None=None, back: str|None=None) -> None:
        """A continuous swept paper strip without duplicated internal cuts."""
        top=[(Vector(x),Vector(y)) for x,y in zip(a,b,strict=True)]
        d=Vector(delta)
        outside=edge or color
        if (top[0][1]-top[0][0]).cross(top[1][0]-top[0][0]).dot(d)>0:
            top=[(y,x) for x,y in top]
        for (p,q),(r,s) in zip(top,top[1:]):
            self.face([p,q,s,r],color,stock)
            self.face([p+d,r+d,s+d,q+d],back or color,stock)
            self.face([p,r,r+d,p+d],outside,stock)
            self.face([q,q+d,s+d,s],outside,stock)
        if (top[0][0]-top[-1][0]).length>.0001:
            p,q=top[0]
            self.face([p,p+d,q+d,q],outside,stock)
            r,s=top[-1]
            self.face([r,s,s+d,r+d],outside,stock)

    def ring(self, at: P, r: float, width: float, h: float, color: str, stock: str="Card",
             n: int=48, start: float=0, end: float=360, ratio: float=1, edge: str|None=None) -> None:
        self.band(arc(at,r,n,start,end,r*ratio),arc(at,r-width,n,start,end,r*ratio-width),(0,-h,0),color,stock,edge)

    def blade(self, base: P|Vector, tip: P|Vector, half: Vector|P, ridge: P|Vector, color: str,
              stock: str="Origami", vein: bool=False, fold: str|None=None) -> None:
        a,b,w,r=map(Vector,(base,tip,half,ridge))
        axis=b-a
        mid=a+axis*.54+r
        for sign,pigment in ((1,color),(-1,fold or tint(color,.12,SHADOW))):
            side=[a,a+axis*.27+w*sign*.78+r*.04,a+axis*.59+w*sign+r*.12,a+axis*.86+w*sign*.61+r*.28,b]
            for p,q in zip(side,side[1:]):
                self.face([p,q,mid] if sign>0 else [q,p,mid],pigment,stock)
        if vein:
            self.stroke([a,mid,b],max(.005,w.length*.042),tint(color,.42),stock)

    def finish(self, collection: bpy.types.Collection) -> None:
        if self.link:
            data=self.link.obj.data
        elif self.faces:
            data=self._mesh()
        else:
            data=None
        obj=bpy.data.objects.new(self.name,data)
        obj.parent=self.parent.obj if self.parent else None
        obj.matrix_local=SWAP @ self.matrix @ SWAP
        collection.objects.link(obj)
        if not data:
            obj.empty_display_type="CUBE" if self.role else "PLAIN_AXES"
            obj.empty_display_size=.16 if not self.role else .22
        if self.role:
            obj["role"]=self.role
            obj["extents"]=list(map(float,self.extents))
        self.obj=obj

    def _mesh(self) -> bpy.types.Mesh:
        data=bpy.data.meshes.new(self.name)
        data.from_pydata(self.vertices,[],self.faces)
        data.update()
        grades=list(dict.fromkeys(self.grades))
        for name in grades:
            data.materials.append(_stock(name))
        indices=np.array([grades.index(g) for g in self.grades],dtype=np.int32)
        data.polygons.foreach_set("material_index",indices)
        colors=data.color_attributes.new(name="Pigment",type="BYTE_COLOR",domain="CORNER")
        counts=np.fromiter(map(len,self.faces),dtype=np.int32)
        colors.data.foreach_set("color_srgb", (np.repeat(np.array(self.shades,dtype=np.float32),counts,axis=0)/255).ravel())
        # Project each planar part onto its most stable local pair of axes, in physical units.
        layer=data.uv_layers.new(name="Grain")
        loops=np.empty(len(data.loops),dtype=np.int32)
        data.loops.foreach_get("vertex_index",loops)
        positions=np.asarray(self.vertices,dtype=np.float32)[loops]
        normals=np.empty((len(self.faces),3),dtype=np.float32)
        data.polygons.foreach_get("normal",normals.ravel())
        axis=np.repeat(np.abs(normals).argmax(axis=1),counts)
        uv=np.stack([np.where(axis==0,positions[:,1],positions[:,0]),np.where(axis==2,positions[:,1],positions[:,2])],axis=1)
        layer.uv.foreach_set("vector",uv.ravel())
        data.update()
        return data


class Book:
    """Source document containing independently editable mesh parts and hinges.

    Create a Book("Page"), add paper parts and call save from Blender's Python console.
    """
    part_type = Part

    def __init__(self,name: str) -> None:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.name=name
        self.parts: list[Part]=[]
        self.names:set[str]=set()
        self.blocks=0

    def part(self, name: str, at: P=ZERO, rot: P=ZERO, parent: Part|None=None, scale: P=(1,1,1),
             role: str="", extents: Sequence[float]=(0,0,0,0)) -> Part:
        if name in self.names or len(name)>58:
            raise ValueError(f"Non-unique or long pivot {name!r}")
        self.names.add(name)
        p=self.part_type(name=name,at=at,rot=rot,scale=scale,parent=parent,role=role,extents=extents)
        self.parts.append(p)
        return p

    def link(self,source: Part,name: str,at: P,rot: P=ZERO,parent: Part|None=None,scale: P=(1,1,1)) -> Part:
        p=self.part(name,at,rot,parent,scale)
        p.link=source
        return p

    def block(self, at: P, width: float, depth: float, height: float=2.3, yaw: float=0,
              role: str="Wall", parent: Part|None=None, rise: float=0) -> Part:
        self.blocks+=1
        return self.part(f"{role}_{self.blocks:04}",at,(0,yaw,0),parent,role=role,extents=(width,height,depth,rise))

    def save(self) -> None:
        scene=bpy.context.scene
        scene.name=self.name
        scene.unit_settings.system="METRIC"
        art=bpy.data.collections.new("Cut paper")
        marks=bpy.data.collections.new("Walkways and clearances")
        scene.collection.children.link(art)
        scene.collection.children.link(marks)
        for part in self.parts:
            part.finish(marks if part.role else art)
        marks.hide_render=True
        for window in bpy.context.screen.areas:
            if window.type=="VIEW_3D":
                view=window.spaces.active
                view.shading.color_type="VERTEX"
                view.shading.show_cavity=True
                view.shading.cavity_type="BOTH"
                view.overlay.show_extras=False
                view.region_3d.view_distance=18 if self.name!="Grounds" else 100
        bpy.context.preferences.filepaths.save_version=0
        model=HERE/"Models"/(self.name+".blend")
        model.parent.mkdir(exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(model),compress=True)
        export(HERE/"Exports"/(self.name+".folio"))
