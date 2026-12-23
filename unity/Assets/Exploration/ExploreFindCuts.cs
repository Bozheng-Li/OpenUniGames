using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

// Small slips share their cuts across the walk. A narrow printed edge keeps pale paper legible.
internal static class ExploreFindCuts
{
    internal static Mesh[] Sheets() => new[]
    {
        Cut("Petal", "f35c76", "ffbbbe", "9f3251",
            new(0,.51f), new(.21f,.88f), new(.55f,.79f), new(.71f,.51f), new(.66f,.09f),
            new(.42f,-.42f), new(0,-.93f), new(-.51f,-.28f), new(-.72f,.26f), new(-.59f,.7f), new(-.22f,.86f)),
        Cut("Sunflower husk", "422c37", "a85c31", "ffda82",
            new(0,1), new(.17f,.73f), new(.42f,.14f), new(.5f,-.42f), new(.32f,-.79f),
            new(0,-.93f), new(-.32f,-.79f), new(-.5f,-.42f), new(-.42f,.14f), new(-.17f,.73f)),
        Cut("Ginkgo", "f79c22", "ffe257", "be511a",
            new(0,.26f), new(.17f,.73f), new(.39f,.67f), new(.46f,.72f), new(.82f,.48f),
            new(.84f,.35f), new(1,.17f), new(.84f,-.11f), new(.41f,-.27f), new(.08f,-.5f),
            new(.06f,-.98f), new(-.08f,-.93f), new(-.08f,-.5f), new(-.54f,-.21f), new(-1,.1f),
            new(-.85f,.37f), new(-.68f,.4f), new(-.67f,.57f), new(-.37f,.73f), new(-.17f,.65f)),
        Cut("Paper snow", "a9e2ff", Cream, "499ebc", Rays(6, .34f)),
        Cut("Pigeon feather", "b6cbe2", Cream, "465e88",
            new(.53f,.97f), new(.55f,.55f), new(.48f,.18f), new(.11f,.01f), new(.41f,-.05f),
            new(.21f,-.28f), new(.03f,-.31f), new(.015f,-.44f), new(-.28f,-.53f), new(-.6f,-.96f),
            new(-.69f,-.89f), new(-.39f,-.44f), new(-.42f,-.2f), new(-.33f,.14f), new(-.19f,.24f),
            new(-.11f,.18f), new(-.09f,.41f), new(.13f,.66f)),
        Cut("Night star", Gold, "fff4af", Orange, Rays(5, .45f)),
        Cut("Reed blade", "197260", "cbe978", "17455a",
            new(.78f,1), new(.57f,.36f), new(.28f,-.17f), new(-.33f,-.63f),
            new(-.57f,-.98f), new(-.69f,-.97f), new(-.45f,-.31f), new(-.26f,.116f), new(.21f,.63f)),
        Bib(),
        Cut("Ribbon corner", "af2747", "ff6047", Gold,
            new(-.48f,.95f), new(.15f,.95f), new(.48f,.62f), new(.48f,-.98f),
            new(0,-.51f), new(-.48f,-.98f))
    };

    static Mesh Bib()
    {
        var tag = Cut("Race number", "ffc682", Cream, "b7272e",
            new(-.92f,.7f), new(.89f,.7f), new(.89f,-.17f), new(.45f,-.65f), new(-.92f,-.65f));
        // A printed seven, inset slightly from the torn edge.
        var mark = new Vector3[] {
            new(-.46f,.44f,-.19f), new(.34f,.44f,-.19f), new(.34f,.23f,-.19f), new(-.46f,.23f,-.19f),
            new(.12f,.23f,-.19f), new(.34f,.23f,-.19f), new(-.07f,-.48f,-.19f), new(-.31f,-.48f,-.19f)
        };
        int n = tag.vertexCount;
        var points = tag.vertices;
        var fibres = tag.uv;
        var pigment = tag.colors32;
        var indices = tag.triangles;
        System.Array.Resize(ref points, n + mark.Length);
        System.Array.Resize(ref fibres, points.Length);
        System.Array.Resize(ref pigment, points.Length);
        System.Array.Resize(ref indices, n + 12);
        for (int i = 0; i < mark.Length; ++i)
        {
            points[n+i] = mark[i];
            fibres[n+i] = mark[i];
            pigment[n+i] = Dye(Blue);
        }
        int at = n;
        foreach (int i in new[] {0,1,2, 0,2,3, 4,5,6, 4,6,7}) indices[at++] = n + i;
        tag.vertices = points;
        tag.uv = fibres;
        tag.colors32 = pigment;
        tag.triangles = indices;
        tag.RecalculateNormals();
        return tag;
    }

    static Vector2[] Rays(int points, float inset)
    {
        var outline = new Vector2[2 * points];
        for (int i = 0; i < outline.Length; ++i)
        {
            float angle = i * PI / points;
            outline[i] = new Vector2(Sin(angle), Cos(angle)) * (i % 2 == 0 ? 1 : inset);
        }
        return outline;
    }

    static Mesh Cut(string name, string shade, string light, string line, params Vector2[] edge)
    {
        int length = edge.Length * 9;
        var vertices = new Vector3[length];
        var ink = new Color32[length];
        var uv = new Vector2[length];
        var triangles = new int[length];
        Color dark = Dye(shade), bright = Dye(light), trim = Dye(line);
        int at = 0;
        void Vertex(Vector3 point, Color colour)
        {
            vertices[at] = point;
            uv[at] = point;
            ink[at] = colour;
            triangles[at] = at;
            at++;
        }

        for (int i = 0; i < edge.Length; ++i)
        {
            Vector3 a = edge[i], b = edge[(i + 1) % edge.Length];
            var tint = Color.Lerp(dark, bright, (a.x + b.x > 0 ? .64f : .06f) + .24f * (i % 2));
            Vertex(V(0, 0, -.18f), Color.Lerp(tint, bright, .37f));
            Vertex(a, tint);
            Vertex(b, tint);
            Vertex(a, trim);
            Vertex(a * 1.12f, trim);
            Vertex(b, trim);
            Vertex(b, trim);
            Vertex(a * 1.12f, trim);
            Vertex(b * 1.12f, trim);
        }
        var mesh = new Mesh { name = name, vertices = vertices, colors32 = ink, triangles = triangles, uv = uv };
        mesh.RecalculateNormals();
        return mesh;
    }
}
