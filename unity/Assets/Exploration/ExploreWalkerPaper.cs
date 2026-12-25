using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

// One mesh per moving joint. Separate vertices at each crease keep the folds crisp.
internal sealed class ExploreWalkerPaper : IDisposable
{
    readonly List<Vector3> points = new();
    readonly List<Vector2> fibre = new();
    readonly List<Color32> pigment = new();
    readonly List<int> indices = new();
    readonly List<Mesh> sheets = new();
    readonly Material card = Resources.Load<Material>("Stocks/Card");
    readonly MaterialPropertyBlock print = new();

    internal void Fold(string ink, params Vector3[] corners)
    {
        int first = points.Count;
        Color32 colour = Dye(ink);
        for (int i = 0; i < corners.Length; ++i)
        {
            var p = corners[i];
            points.Add(p);
            pigment.Add(colour);
            fibre.Add(new Vector2(p.x + p.z * .43f, p.y + p.z * .67f));
            if (i < 2) continue;
            indices.Add(first);
            indices.Add(first + i - 1);
            indices.Add(first + i);
        }
    }

    internal void Oval(string ink, float x, float y, float z, float width, float height, int n = 16)
    {
        var rim = new Vector3[n];
        for (int i = 0; i < n; i++)
        {
            float angle = i * PI * 2 / n;
            rim[i] = V(x + Sin(angle) * width, y + Cos(angle) * height, z);
        }
        Fold(ink, rim);
    }

    // A closed folded sleeve between elliptical cross sections. Hand grips, lantern ribs
    // and the coat use the same construction at different scales.
    internal void Sleeve(string ink, string alternate, Vector3 bottom, Vector3 top,
        float startRadius, float endRadius, float depth = 1, int sides = 10)
    {
        var axis = Quaternion.FromToRotation(Vector3.up, top - bottom);
        var low = new Vector3[sides];
        var high = new Vector3[sides];
        for (int i = 0; i < sides; ++i)
        {
            float angle = (i + .5f) * 2 * PI / sides;
            var radial = axis * V(Sin(angle), 0, -Cos(angle) * depth);
            low[i] = bottom + radial * startRadius;
            high[i] = top + radial * endRadius;
        }
        for (int i = 0; i < sides; ++i)
        {
            int j = (i + 1) % sides;
            Fold(i % 2 == 0 ? alternate : ink, low[i], high[i], high[j], low[j]);
        }
        Fold(ink, low);
        Array.Reverse(high);
        Fold(ink, high);
    }

    internal void Rod(string ink, Vector3 begin, Vector3 end, float radius) =>
        Sleeve(ink, ink, begin, end, radius, radius, 1, 6);

    PaperModel master;
    internal void BindMaster(PaperModel source)=>master=source;
    internal Mesh Editable(Transform joint)
    {
        var filter=joint.GetComponent<MeshFilter>();
        if(sheets.Contains(filter.sharedMesh))return filter.sharedMesh;
        var mesh=UnityEngine.Object.Instantiate(filter.sharedMesh);
        sheets.Add(mesh);
        filter.sharedMesh=mesh;
        return mesh;
    }
    internal Transform Bind(Transform parent, string name, Vector3 pivot = default, float glow = 0)
    {
        Mesh mesh;
        if(master && master.Find(name,out var cut))
        {
            mesh=cut.GetComponent<MeshFilter>().sharedMesh;
            if(!mesh || mesh.subMeshCount!=1)throw new InvalidOperationException("Expected one card stock on "+name);
        }
        else
        {
            mesh=new Mesh { name=name };
            mesh.SetVertices(points);
            mesh.SetColors(pigment);
            mesh.SetUVs(0,fibre);
            mesh.SetTriangles(indices,0);
            mesh.RecalculateNormals();
            sheets.Add(mesh);
        }
        points.Clear();
        pigment.Clear();
        fibre.Clear();
        indices.Clear();
        var joint = Group(parent, title: name);
        joint.localPosition = pivot;
        joint.gameObject.AddComponent<MeshFilter>().sharedMesh = mesh;
        var renderer = joint.gameObject.AddComponent<MeshRenderer>();
        renderer.sharedMaterial = card;
        print.SetFloat("_Mask", 0);
        print.SetFloat("_Glow", glow);
        renderer.SetPropertyBlock(print);
        return joint;
    }

    public void Dispose()
    {
        foreach (var sheet in sheets) UnityEngine.Object.Destroy(sheet);
    }
}
