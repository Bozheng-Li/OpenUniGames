using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;

// Ground, quay and stage furniture share the host's dimensions. A low plank
// in the deck remains a seam in the paper rather than a second collision plane.
internal sealed class StagePage
{
    internal const float Water = -.18f;
    internal readonly TandemBook book;
    internal readonly TandemBook.Chapter page;
    internal Vector3 Centre => V(page.monster.x, 0, page.monster.y);
    readonly ExploreWalkerPaper p;
    readonly Transform root;

    internal StagePage(ExploreWalkerPaper p, Transform root, TandemBook book, int chapter)
    {
        this.p = p;
        this.root = root;
        this.book = book;
        page = book.chapters[chapter];
        if (chapter == 1) Quay();
        else Courtyard(chapter);
    }

    internal Vector3 Point(int beat, bool water)
    {
        Vector2 mark = water ? page.beats[beat].right : page.beats[beat].left;
        return V(mark.x, 0, mark.y);
    }

    void Courtyard(int chapter)
    {
        string rim = chapter == 0 ? "99c6ad" : chapter == 2 ? "e6a441" : "91b858";
        string baseInk = chapter == 0 ? "efcda2" : chapter == 2 ? "d99255" : "bf8846";
        string[] tiles = chapter switch
        {
            0 => new[] { "fae8c4", "fcecc8", "f9e4be" },
            2 => new[] { "ebbc7a", "f5cb8e", "eaba79" },
            _ => new[] { "ffda94", "f4cc84", "efc587" }
        };
        float half = book.bounds.x, start = book.back, end = book.bounds.y;
        p.Plank("d39561", Umber, V(0, -.64f, 4), 29, 22, .22f);
        p.Plank(Cream, Kraft, V(0, -.49f, 4), 28.7f, 21.8f, .15f);
        p.Plank(rim, Core, V(0, -.249f, 4), 28.35f, 21.42f, .251f);
        p.Plank(baseInk, Core, V(0, -.021f, 1.25f), 2 * (half + 1.37f), 12.25f, .251f);
        p.Plank(tiles[0], Core, V(0, -.049f, 9.74f), 8.41f, 7.31f, .209f);
        for (int row = 0; row < 11; row++)
        {
            float z = start - .323f + row * 1.092f;
            for (int col = 0; col < 8; col++)
            {
                float x = (col - 3.5f) * 1.802f;
                p.Plank(tiles[(row * 2 + col) % 3], "d8ae71", V(x, 0, z), 1.786f, 1.069f, .019f);
                if ((row + col) % 5 == 0)
                    p.Fold(Core, V(x - .859f, .004f, z + .492f), V(x + .11f, .004f, z + .492f),
                        V(x - .832f, .004f, z + .468f));
            }
        }
        for (int s = -1; s <= 1; s += 2)
        {
            float x = s * (half + .25f);
            p.Plank(Core, Core, V(x, .006f, (end + start) / 2), .114f, end - start + 1, .008f);
            for (int i = 0; i < 17; ++i)
                p.Plank(Umber, Umber, V(x, .009f, start + i * .38f), .049f, .202f, .004f);
            p.Plank(rim, Kraft, V(s * (half + 1.792f), .113f, 2.74f), 2.489f, 14.9f, .418f);
            p.Plank(Core, Kraft, V(s * (half + .676f), .145f, 2.74f), .209f, 14.9f, .081f);
            for (int i = 0; i < 9; ++i)
            {
                Vector3 a = V(s * (half + 1.004f + .27f * Sin(i)), .114f, -4.22f + i * 1.466f);
                for (int j = 0; j < 6; ++j)
                {
                    float b = j * 2.39f + i;
                    Vector3 v = V(Cos(b), 0, Sin(b));
                    p.Blade(a, a + v * .47f + V(0, .496f + .26f * Cos(i + j)), Vector3.Cross(Vector3.up, v) * .111f,
                        V(0, .149f), chapter == 2 ? Gold : Lime, chapter == 2 ? Ochre : Leaf);
                }
            }
        }
        for (int i = 0; i < 24; i++)
            p.Plank(Kraft, Kraft, V(-5.72f + i * .492f, .011f, start - .126f), .218f, .041f, .01f);
        p.Print(root, "Stitched court");
    }

    void Quay()
    {
        p.Plank("203858", "162f46", V(0, Water - .292f, 1), 34, 27, .37f);
        for (int r = 0; r < 4; ++r)
        {
            var points = new Vector3[60];
            for (int i = 0; i < points.Length; ++i)
            {
                float a = i * Tau / points.Length;
                points[i] = V((15.3f - 1.4f * r) * Cos(a) + .211f * Sin(a * 7), Water - .21f + .044f * r,
                    2 + (10.32f - .838f * r) * Sin(a) + .34f * Cos(6 * a));
            }
            p.Panel(r switch { 0 => "25365a", 1 => "347196", 2 => "245178", _ => "1b3b62" },
                "75baa9", V(0, -.059f), points);
        }
        p.Print(root, "Deckled ink banks");
        // The campus mirror camera stays at the real lake. Layer the theatre's
        // own rippled ink over its paper basin without borrowing that reflection.
        p.Fold("23658d", V(-17, Water, -12), V(-17, Water, 14), V(17, Water, 14), V(17, Water, -12));
        var lake = p.Print(root, "Vellum lake", default, "Ripple").GetComponent<MeshRenderer>();
        var surface = new MaterialPropertyBlock();
        lake.GetPropertyBlock(surface);
        surface.SetFloat("_InkDepth", 0);
        surface.SetFloat("_Brass", .08f);
        surface.SetFloat("_Opacity", .51f);
        lake.SetPropertyBlock(surface);
        for (int i = 0; i < 119; i++)
        {
            float a = (i + .72f) * 2.39996f;
            Vector3 q = V(12.4f * Cos(a) * Sqrt(i / 119f), Water + .017f, 2 + 8.3f * Sin(a) * Sqrt(i / 119f));
            p.Fold(i % 3 == 0 ? Pool : Foam, q, q + V(.52f + .28f * Cos(i), .012f, -.121f), q + V(-.39f, 0, -.054f));
            if (i % 2 == 0)
                p.PoolRing("92e1e4", q, .67f, .234f, .046f, .18f * i, 2.37f, 12);
        }
        p.Print(root, "Lake glints", default, "Cellophane");
        float inner = book.pier.x, z = book.pier.y, end = book.bounds.y + .22f;
        float outer = book.bounds.x + .26f, start = book.back - .21f;
        void Walkway(float x0, float x1, float z0, float z1, int count)
        {
            float home = (x0 + x1) * .5f, width = x1 - x0, step = (z1 - z0) / count;
            p.Plank("904a2e", Umber, V(home, -.066f, (z0 + z1) * .5f), width, z1 - z0, .212f);
            for (int i = 0; i < count; ++i)
            {
                float at = z0 + (i + .5f) * step;
                p.Plank(i % 2 == 0 ? "d89a53" : "efb970", "884938", V(home, 0, at), width, step - .022f, .071f);
                for (int s = 0; s < 2; ++s)
                {
                    Vector3 tack = V(s == 0 ? x0 + .119f : x1 - .119f, .001f, at);
                    p.Sleeve(Blue, Umber, tack, tack + V(0, .018f), .047f, .039f, 1, 7);
                }
                float x = home + width * .25f * Sin(at * 4.31f);
                p.Fold(Core, V(x, .004f, at - .119f), V(x + .911f, .004f, at - .115f), V(x + .61f, .004f, at - .095f));
            }
        }
        Walkway(-outer, outer, start, z, 9);
        Walkway(-outer, -inner, z, end, 11);
        Walkway(inner, outer, z, end, 11);
        for (int s = -1; s <= 1; s += 2)
        {
            for (int i = 0; i < 5; ++i)
            {
                Vector3 at = V((i == 4 ? inner : outer) * s, -.29f, i == 4 ? end : Lerp(start, end, i / 3f));
                p.Sleeve("995230", "c88143", at, at + V(0, .928f), .146f, .137f, 1, 9);
                p.Sleeve(Core, Gold, at + V(0, .89f), at + V(0, .963f), .154f, .15f);
                for (int j = 0; j < 3; ++j)
                    p.Sleeve(Gold, Core, at + V(0, .577f + j * .071f), at + V(0, .622f + j * .071f), .156f, .158f, 1, 9);
            }
            for (int i = 0; i < 11; ++i)
            {
                Vector3 at = V((7.108f + .76f * Cos(i * 2.41f)) * s, Water + .029f, -3.835f + i * 1.17f);
                p.PoolRing(Pool, at, .68f, .489f, .045f, .1f, 5.46f, 17);
                for (int j = 0; j < 4; j++)
                {
                    Vector3 peak = at + V(Cos(j * 2 + i) * .38f, .96f + .47f * Sin(i * 3.1f + j), Sin(j + i) * .28f);
                    p.Blade(at, peak, V(.078f, 0, .03f), V(0, 0, -.034f), "7db370", Fern);
                    if (j % 3 == 0) p.Sleeve(Ochre, Kraft, peak, peak + V(0, .269f), .058f, .041f, 1, 6);
                }
            }
        }
        p.Print(root, "Double pier and bulrushes");
    }
}
