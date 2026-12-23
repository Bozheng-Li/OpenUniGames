using UnityEngine;
using static UnityEngine.Mathf;

internal sealed partial class ExploreMapSheet
{
    // Use the flat projection of the actual collectable, including its cut edge.
    internal static Texture2D[] Cuts()
    {
        const int side = 96;
        var sheets = ExploreFindCuts.Sheets();
        var icons = new Texture2D[sheets.Length];
        var paper = new Color32[side * side];
        for (int i = 0; i < sheets.Length; ++i)
        {
            var mesh = sheets[i];
            var icon = new Texture2D(side, side, TextureFormat.RGBA32, true)
            {
                name = mesh.name, wrapMode = TextureWrapMode.Clamp
            };
            var vertices = mesh.vertices;
            var indices = mesh.triangles;
            var colors = mesh.colors32;
            var bounds = mesh.bounds;
            float ratio = (side - 6) / Max(bounds.size.x, bounds.size.y);
            Vector2 Point(int v) => (Vector2)(vertices[v] - bounds.center) * ratio + Vector2.one * (side / 2);
            System.Array.Clear(paper, 0, paper.Length);
            for (int j = 0; j < indices.Length; j += 3)
            {
                var a = Point(indices[j]);
                var b = Point(indices[j + 1]);
                var c = Point(indices[j + 2]);
                static float Area(Vector2 u, Vector2 v) => u.x * v.y - u.y * v.x;
                float cross = Area(b - a, c - a);
                if (Abs(cross) < .0001f) continue;
                int x0 = Max(0, FloorToInt(Min(a.x, b.x, c.x)));
                int x1 = Min(side - 1, CeilToInt(Max(a.x, b.x, c.x)));
                int y0 = Max(0, FloorToInt(Min(a.y, b.y, c.y)));
                int y1 = Min(side - 1, CeilToInt(Max(a.y, b.y, c.y)));
                for (int y = y0; y <= y1; ++y)
                for (int x = x0; x <= x1; ++x)
                {
                    var d = new Vector2(x + .5f, y + .5f) - a;
                    float v = Area(d, c - a) / cross;
                    float w = Area(b - a, d) / cross;
                    if (v < 0 || w < 0 || v + w > 1.0001f) continue;
                    paper[x + side * y] = (1 - v - w) * (Color)colors[indices[j]] +
                        v * (Color)colors[indices[j + 1]] + w * (Color)colors[indices[j + 2]];
                }
            }
            icon.SetPixels32(paper);
            icon.Apply(true, true);
            icons[i] = icon;
            UnityEngine.Object.Destroy(mesh);
        }
        return icons;
    }
}
