using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
using static UnityEngine.Mathf;

// One batch per fold or building. Each cut gets its own normal, with a common
// paper grain across the front, edges and back. Stock assets remain read-only.
internal sealed class ExplorePress
{
    internal readonly Transform Root;
    internal ExploreSection Section;
    readonly ExploreStreets streets;
    readonly List<Vector3> mesh = new();
    readonly List<Vector2> grain = new();
    readonly List<Color32> dye = new();
    readonly List<int> solid = new(), light = new();
    readonly List<ExplorePress> movable = new();
    readonly Dictionary<string, Color32> inks = new();
    bool window;
    int finishTint = -1;

    internal ExplorePress(ExploreStreets streets, Transform root)
    {
        this.streets = streets;
        Root = root;
    }

    internal ExplorePress Prop(Vector3 position, float yaw = 0, int tint = -1)
    {
        var fold = Paper.Group(Root, position.x, position.y, position.z, "Fold at foot");
        fold.localRotation = Quaternion.Euler(0, yaw, 0);
        var child = new ExplorePress(streets, fold) { finishTint = tint };
        movable.Add(child);
        return child;
    }

    internal Renderer Finish(int tint = -1)
    {
        foreach (var prop in movable)
        {
            prop.Finish(prop.finishTint);
            streets.Hinge(prop.Root);
        }
        if (mesh.Count == 0) return null;
        var cut = new Mesh
        {
            name = Root.name,
            indexFormat = mesh.Count > 65534 ? IndexFormat.UInt32 : IndexFormat.UInt16
        };
        cut.SetVertices(mesh);
        cut.SetUVs(0, grain);
        cut.SetColors(dye);
        bool lit = light.Count != 0;
        cut.subMeshCount = lit ? 2 : 1;
        cut.SetTriangles(solid, 0, false);
        if (lit) cut.SetTriangles(light, 1, false);
        cut.RecalculateNormals();
        cut.RecalculateBounds();
        cut.UploadMeshData(true);
        Root.gameObject.AddComponent<MeshFilter>().sharedMesh = cut;
        var renderer = Root.gameObject.AddComponent<MeshRenderer>();
        renderer.sharedMaterials = lit ? Section?.Lit ?? streets.LitStock : Section?.Plain ?? streets.PlainStock;
        streets.Track(cut, renderer, tint);
        return renderer;
    }

    void Vertex(Vector3 p, Color32 ink)
    {
        mesh.Add(p);
        grain.Add(new Vector2(p.x + p.z * .51f, p.y + p.z * .79f - p.x * .28f));
        dye.Add(ink);
    }

    Color32 Pigment(string hex)
    {
        if (inks.TryGetValue(hex, out var ink)) return ink;
        return inks[hex] = Paper.Dye(hex);
    }

    internal void Tri(Vector3 a, Vector3 b, Vector3 c, string hex)
    {
        var ink = Pigment(hex);
        int i = mesh.Count;
        Vertex(a, ink);
        Vertex(b, ink);
        Vertex(c, ink);
        var triangles = window ? light : solid;
        triangles.Add(i);
        triangles.Add(i + 1);
        triangles.Add(i + 2);
    }

    internal void Panel(Vector3 a, Vector3 b, Vector3 c, Vector3 d, string hex)
    {
        Tri(a, b, c, hex);
        var triangles = window ? light : solid;
        int i = mesh.Count;
        Vertex(d, dye[i - 1]);
        triangles.Add(i - 3);
        triangles.Add(i - 1);
        triangles.Add(i);
    }

    void Slab(Vector3 p, Vector3 x, Vector3 y, Vector3 z, string hex)
    {
        var a = p - x - y;
        var b = p - x + y;
        var c = p + x + y;
        var d = p + x - y;
        Panel(a - z, b - z, c - z, d - z, hex);
        Panel(d + z, c + z, b + z, a + z, hex);
        Panel(b - z, b + z, c + z, c - z, hex);
        Panel(d - z, d + z, a + z, a - z, hex);
        Panel(a + z, b + z, b - z, a - z, hex);
        Panel(d - z, c - z, c + z, d + z, hex);
    }

    internal void Box(float x, float y, float z, float w, float h, float depth, string hex, float yaw = 0)
    {
        var turn = yaw == 0 ? Quaternion.identity : Quaternion.Euler(0, yaw, 0);
        Slab(new(x, y, z), turn * new Vector3(w * .5f, 0, 0), new Vector3(0, h * .5f, 0),
             turn * new Vector3(0, 0, depth * .5f), hex);
    }

    internal void Glow(float x, float y, float z, float w, float h, float depth, string hex, float yaw = 0)
    {
        window = true;
        Box(x, y, z, w, h, depth, hex, yaw);
        window = false;
    }

    internal void Beam(Vector3 a, Vector3 b, float width, float depth, string hex)
    {
        var up = (b - a) * .5f;
        if (up.sqrMagnitude < .00000001f) return;
        var axis = up.normalized;
        var x = Vector3.Cross(axis, Abs(axis.z) > .99f ? Vector3.right : Vector3.forward).normalized;
        var z = Vector3.Cross(x, axis);
        Slab((a + b) * .5f, x * (width * .5f), up, z * (depth * .5f), hex);
    }

    internal void Sign(string label, Vector3 position, float width, float height, float yaw = 0)
    {
        var tilt = Quaternion.Euler(15, yaw, 0);
        var x = tilt * Vector3.right;
        var y = tilt * Vector3.up;
        var back = tilt * Vector3.forward;
        var half = width * .5f;
        Slab(position + back * .033f, x * (half + .039f), y * (height * .5f + .03f), back * .032f, "d8a262");
        Slab(position, x * half, y * (height * .5f), back * .02f, "194852");
        Slab(position - back * .026f - x * (half - .064f), x * .027f, y * (height * .43f), back * .009f, Paper.Gold);
        var at = position - back * .033f + x * .043f;
        var ink = Paper.Label(Root, label, at.x, at.y, at.z, Min(height * .72f, (width - .19f) / Max(1, label.Length)), Paper.Cream);
        ink.localRotation = tilt;
        streets.Print(ink, Section != null);
    }
}
