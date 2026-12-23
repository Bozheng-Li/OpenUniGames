using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

// Each moving crease owns one mesh. A cut edge is a separate strip of exposed paper.
internal static class CutStock
{
    internal const string Core = "ffe5ad", Kraft = "c88b51", Umber = "753f35";
    internal const string Pool = "42cfd4", Foam = "dbffea", Marine = "126181";
    internal const string Lemon = "ffec7c", Fern = "267364", Lime = "b2da68";
    internal const string Ember = "f47929", Ochre = "d58123";
    internal const float Tau = 2 * PI;
    internal static float Edge => CampusScale.Read.depth;

    static readonly MaterialPropertyBlock tint = new();
    static readonly int Colour = Shader.PropertyToID("_Color");

    internal static void Tint(MeshRenderer surface, Color ink)
    {
        surface.GetPropertyBlock(tint);
        tint.SetColor(Colour, ink);
        surface.SetPropertyBlock(tint);
    }

    internal static void Show(Transform sheet, bool active)
    {
        if (sheet.gameObject.activeSelf != active) sheet.gameObject.SetActive(active);
    }

    internal static Transform Print(this ExploreWalkerPaper p, Transform parent, string name,
        Vector3 pivot = default, string stock = "Card", float glow = 0)
    {
        var joint = p.Bind(parent, name, pivot, glow);
        if (stock != "Card")
        {
            Material material = Resources.Load<Material>("Stocks/" + stock);
            if (!material) throw new System.InvalidOperationException("Missing paper stock " + stock);
            joint.GetComponent<MeshRenderer>().sharedMaterial = material;
        }
        return joint;
    }

    internal static void Panel(this ExploreWalkerPaper p, string dye, string edge,
        Vector3 thickness, params Vector3[] corners)
    {
        p.Fold(dye, corners);
        Vector3[] back = new Vector3[corners.Length];
        for (int i = 0; i < corners.Length; ++i)
        {
            int j = (i + 1) % corners.Length;
            back[i] = corners[i] + thickness;
            p.Fold(edge, corners[i], back[i], corners[j] + thickness, corners[j]);
        }
        System.Array.Reverse(back);
        p.Fold(dye, back);
    }

    // All measurements are taken from the visible face, including the deck height.
    internal static void Plank(this ExploreWalkerPaper p, string dye, string edge, Vector3 top,
        float width, float depth, float thick)
    {
        Vector3 a = V(width / 2), b = V(0, 0, depth / 2);
        p.Panel(dye, edge, V(0, -thick), top - a - b, top - a + b, top + a + b, top + a - b);
    }

    internal static void Seal(this ExploreWalkerPaper p, string dye, string edge, Vector3 front,
        float rx, float ry, float thick, int sides = 24)
    {
        var corners = new Vector3[sides];
        for (int i = 0; i < sides; i++)
        {
            float angle = i * Tau / sides;
            corners[i] = front + V(Sin(angle) * rx, Cos(angle) * ry);
        }
        p.Panel(dye, edge, V(0, 0, thick), corners);
    }

    internal static void PoolRing(this ExploreWalkerPaper p, string dye, Vector3 centre,
        float radiusX, float radiusZ, float width, float start = 0, float range = Tau, int sides = 28)
    {
        Vector3 At(int i, float inset)
        {
            float a = start + i * range / sides;
            return centre + V((radiusX - inset) * Cos(a), 0, (radiusZ - inset) * Sin(a));
        }
        for (int i = 0; i < sides; ++i)
            p.Fold(dye, At(i, 0), At(i, width), At(i + 1, width), At(i + 1, 0));
    }

    // Folded blade with a raised midrib. Width is the half-width vector in the leaf plane.
    internal static void Blade(this ExploreWalkerPaper p, Vector3 a, Vector3 b, Vector3 width,
        Vector3 crest, string lit, string shadow, bool inked = false)
    {
        Vector3 middle = Vector3.Lerp(a, b, .44f), ridge = middle + crest;
        p.Fold(lit, a, middle + width, ridge);
        p.Fold(lit, b, ridge, middle + width);
        p.Fold(shadow, a, ridge, middle - width);
        p.Fold(shadow, b, middle - width, ridge);
        if (inked)
        {
            float r = (b - a).magnitude * .012f;
            p.Rod(Core, a, ridge, r);
            p.Rod(Core, ridge, b, r);
        }
    }

    // A notched ginkgo fan with alternating valleys. The stem at the local origin is its pivot.
    internal static void Ginkgo(this ExploreWalkerPaper p, Vector3 origin, Quaternion rotation,
        float r, string front, string shade, bool veined = true)
    {
        Vector3 stem = origin + rotation * V(0, .19f * r);
        p.Rod(Ochre, origin, stem, .022f * r);
        Vector3 Tip(int i)
        {
            float angle = i * .198f;
            float length = r * (i == 0 ? .635f : i % 2 == 0 ? .84f : .81f);
            return stem + rotation * V(Sin(angle) * length, Cos(angle) * length, (i % 2 == 0 ? -.06f : .048f) * r);
        }
        for (int i = -6; i < 6; i++)
        {
            Vector3 a = Tip(i), b = Tip(i + 1);
            p.Fold(i % 2 == 0 ? front : shade, stem, a, b);
            Vector3 depth = rotation * V(0, 0, r * .027f);
            p.Fold(Core, a, a + depth, b + depth, b);
            p.Fold(shade, stem, b + depth, a + depth);
            if (veined && i % 2 == 0)
                p.Fold(Lemon, stem, Vector3.Lerp(a, stem, .17f), Vector3.Lerp(a, b, .085f));
        }
    }

    internal static void Eye(this ExploreWalkerPaper p, Vector3 at, float r)
    {
        p.Oval(Ink, at.x, at.y, at.z, .79f * r, r, 14);
        p.Oval(Cream, at.x - .23f * r, at.y + .31f * r, at.z - .005f, .26f * r, .31f * r, 9);
    }

    internal static Transform Shade(this ExploreWalkerPaper p, Transform parent, float rx, float rz)
    {
        p.Oval("622f2d", 0, 0, 0, rx, rz, 22);
        var shadow = p.Print(parent, "Contact shadow", V(.061f, .015f, -.037f), "Cellophane");
        shadow.localEulerAngles = V(90);
        shadow.GetComponent<MeshRenderer>().shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
        return shadow;
    }
}
