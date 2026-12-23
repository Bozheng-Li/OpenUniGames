using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
using static UnityEngine.Mathf;
using static Paper;

// Geometry in a common cutting frame. A turn of the paper changes the frame,
// not its parent or its other cuts. Individual facets keep hard normals.
internal readonly struct BookStock
{
    sealed class Cuts
    {
        internal readonly List<Vector3> vertices = new();
        internal readonly List<int> triangles = new();
        internal readonly List<Vector2> fibre = new();
        internal readonly List<Color32> pigments = new();
        internal readonly string name;

        internal Cuts(string name) => this.name = name;

        internal void Add(Vector3 point, Color32 dye)
        {
            vertices.Add(point);
            fibre.Add(new(point.x + point.z * .39f, point.y + point.z * .82f - point.x * .24f));
            pigments.Add(dye);
        }

        internal void Face(int i)
        {
            triangles.Add(i);
            triangles.Add(i + 1);
            triangles.Add(i + 2);
        }
    }

    readonly Cuts cuts;
    readonly Matrix4x4 axes;
    internal Matrix4x4 Frame => axes;

    internal BookStock(string name)
    {
        cuts = new(name);
        axes = Matrix4x4.identity;
    }

    BookStock(Cuts batch, Matrix4x4 transform)
    {
        cuts = batch;
        axes = transform;
    }

    internal BookStock At(float x, float y, float z, float yaw = 0, float scale = 1) =>
        Move(V(x,y,z), V(0,yaw), V(scale,scale,scale));

    internal BookStock Move(Vector3 pivot, Vector3 turn, Vector3 size) =>
        new(cuts, axes * Matrix4x4.TRS(pivot, Quaternion.Euler(turn), size));

    internal BookStock Turn(Vector3 pivot, Vector3 angle) => Move(pivot, angle, Vector3.one);

    Vector3 Local(Vector3 p) => axes.MultiplyPoint3x4(p);

    internal void Tri(Vector3 a, Vector3 b, Vector3 c, string ink)
    {
        Color32 dye = Dye(ink);
        cuts.Face(cuts.vertices.Count);
        cuts.Add(Local(a), dye);
        cuts.Add(Local(b), dye);
        cuts.Add(Local(c), dye);
    }

    internal void Face(Vector3 a, Vector3 b, Vector3 c, Vector3 d, string ink)
    {
        int i = cuts.vertices.Count;
        Tri(a,b,c,ink);
        cuts.Add(Local(d), cuts.pigments[i]);
        cuts.triangles.Add(i);
        cuts.triangles.Add(i+2);
        cuts.triangles.Add(i+3);
    }

    // The first face goes on the outside of the book, the final four are its cut core.
    internal void Panel(Vector3 a, Vector3 b, Vector3 c, Vector3 d, Vector3 under, string ink, string edge)
    {
        Face(a,b,c,d,ink);
        Face(d+under,c+under,b+under,a+under,ink);
        Face(a,a+under,b+under,b,edge);
        Face(b,b+under,c+under,c,edge);
        Face(c,c+under,d+under,d,edge);
        Face(d,d+under,a+under,a,edge);
    }

    internal void Box(float x, float y, float z, float w, float h, float d, string ink, string edge = null)
    {
        var a = V(x-w*.5f, y+h*.5f, z-d*.5f);
        var right = V(w);
        var back = V(0,0,d);
        Panel(a,a+back,a+back+right,a+right,V(0,-h),ink,edge ?? ink);
    }

    internal void Beam(Vector3 a, Vector3 b, float width, string ink, float endWidth = 0)
    {
        var line = b-a;
        if (line.sqrMagnitude < .00000001f) return;
        var axis = line.normalized;
        var u = Vector3.Cross(axis, Abs(axis.z) > .93f ? Vector3.up : Vector3.forward).normalized;
        var v = Vector3.Cross(axis, u);
        var r = .5f*width;
        var t = endWidth > 0 ? .5f*endWidth : r;
        var x = (u+v);
        var z = (u-v);
        Face(a-r*x,a+r*z,a+r*x,a-r*z,ink);
        Face(b-t*z,b+t*x,b+t*z,b-t*x,ink);
        Face(a-r*x, b-t*x, b+t*z, a+r*z,ink);
        Face(a+r*z, b+t*z, b+t*x, a+r*x,ink);
        Face(a+r*x, b+t*x, b-t*z, a-r*z,ink);
        Face(a-r*z, b-t*z, b-t*x, a-r*x,ink);
    }

    internal void Wheel(Vector3 center,float radius,float rim,float depth,string ink,int segments=16)
    {
        Vector3 Outer(float a) => V(Cos(a), Sin(a));
        var previous = Outer(0);
        for (int i=1; i<=segments; ++i)
        {
            var next = Outer(i*(PI*2/segments));
            Panel(center + next * radius, center + previous * radius, center + previous * (radius-rim),
                  center + next * (radius-rim), V(0,0,depth), ink,ink);
            previous = next;
        }
    }

    internal void Disc(Vector3 center, float rx, float ry, float depth, string ink, string edge = null, int segments=14)
    {
        Vector3 Edge(float a) => center + V(Cos(a)*rx, Sin(a)*ry);
        var under = V(0,0,depth);
        var last = Edge(0);
        for (int j=1;j<=segments;j++)
        {
            var next = Edge(j*(PI*2/segments));
            Tri(center,next,last,ink);
            Face(next,next+under,last+under,last,edge ?? ink);
            Tri(center+under,last+under,next+under,ink);
            last=next;
        }
    }

    internal void FlatDisc(Vector3 center, float rx, float rz, float depth,string ink, string edge = null, int segments=14) =>
        Turn(center,V(90)).Disc(Vector3.zero,rx,rz,depth,ink,edge,segments);

    internal Transform Print(Transform parent, string stock = "Card")
    {
        if (cuts.vertices.Count==0) throw new InvalidOperationException("Missing paper geometry for " + cuts.name);
        var mesh = new Mesh {
            name = "Cut/" + cuts.name,
            indexFormat = cuts.vertices.Count > 65534 ? IndexFormat.UInt32 : IndexFormat.UInt16
        };
        mesh.SetVertices(cuts.vertices);
        mesh.SetColors(cuts.pigments);
        mesh.SetUVs(0,cuts.fibre);
        mesh.SetTriangles(cuts.triangles,0);
        mesh.RecalculateNormals();
        var sheet=Group(parent);
        sheet.gameObject.AddComponent<MeshFilter>().sharedMesh=mesh;
        sheet.gameObject.AddComponent<MeshRenderer>().sharedMaterial=Resources.Load<Material>("Stocks/"+stock);
        sheet.name=cuts.name;
        return sheet;
    }
}
