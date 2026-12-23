using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal static partial class ExploreVerges
{
    // Fold pairs use the same botanical inks as the bound pages.
    static readonly string[] Camphor = { "327563", "458A68", "66A861", "91BF64", "C3D974" };
    static readonly string[] Cypress = { "17585D", "2E7870", "438F72", "6DA762", "9CC66A" };
    static readonly string[] Autumn = { "B54D31", "DB6737", "F19B37", "FFC14D", "FFE892" };
    static readonly string[] Bloom = { "CB5362", "EE7784", "FF989F", "FFB6AF", "FFD7C9" };
    static readonly string[] Frost = { "367976", "539E95", "77BCAB", "9BD4B9", "D4EEE1" };

    static void Sapling(ExplorePress p, Vector2 at, int seed)
    {
        bool north = at.y > 62, west = at.x < -48;
        bool columnar = (west || north) && seed % 3 == 1;
        bool blossom = !north && at.y < 15 && seed % 3 != 0;
        var ink = columnar ? Cypress : blossom ? Bloom : north && seed % 2 == 0 ? Frost :
                  at.x > 45 && at.y > 36 && seed % 3 != 0 ? Autumn : Camphor;

        float h = (columnar ? 2.47f : 2.084f) + .252f * Sin(seed * 7.53f);
        float spread = h * (columnar ? .168f : .301f);
        float drift = .119f * Sin(seed * 5.916f);
        var fork = V(.31f * drift, h * .362f, .016f);
        var elbow = V(-drift, h * .624f, -.038f);
        var top = V(drift * .76f, h * .884f, .022f);

        Twig(p, Vector3.zero, fork, .124f, .081f);
        Twig(p, fork, elbow, .081f, .062f);
        Twig(p, elbow, top, .062f, .026f);
        for (int i = 0; i < 6; ++i)
        {
            float a = (seed * .34f + i) * 2.39996f;
            var radial = V(Cos(a), 0, Sin(a));
            float length = spread * (1.03f - i * .082f);
            var start = i < 3 ? fork : elbow;
            var tip = radial * length + V(0, h * (.522f + i * .062f));
            var bend = Vector3.Lerp(start, tip, .57f) - V(0, .046f);
            Twig(p, start, bend, .046f, .029f);
            Twig(p, bend, tip, .029f, .016f);
            var face = (radial * .72f + V(0, .76f, -.57f)).normalized;
            float radius = spread * (.65f + .043f * Sin(a));
            Rosette(p, tip, face, radius, ink, 1 + i % 2, seed + i);
            var bud = tip + V(0, radius * .387f) + face * .094f;
            Rosette(p, bud, (face + Vector3.up).normalized, radius * .83f, ink, 2 + i % 2, i + 1);
            Blade(p, bud, bud + radial * .372f + V(0, .082f), .087f, ink[2], ink[4]);
            if (blossom && i % 2 == 0)
                Petals(p, bud + face * .211f, .142f, Core, Bloom[4], i);
        }
        Rosette(p, top, V(.12f, .69f, -.71f).normalized, spread * .78f, ink, 2, seed);
        Rosette(p, top + V(0, .124f), V(.09f, .87f, .34f).normalized, spread * .686f, ink, 3, seed + 1);
        if (columnar)
        {
            var high = top + V(0, .128f);
            for (int i = 0; i < 5; ++i)
            {
                float a = i * 1.25664f;
                Blade(p, high, high + V(.218f * Cos(a), .279f, .218f * Sin(a)), .137f, ink[1], ink[3]);
            }
        }
        Blades(p, V(.036f, .009f), .289f, seed);
    }

    static void Twig(ExplorePress p, Vector3 a, Vector3 b, float root, float tip)
    {
        var left = Vector3.left;
        var back = Vector3.back;
        p.Panel(a + left * root, b + left * tip, b + back * tip, a + back * root, Bark);
        p.Panel(a + back * root, b + back * tip, b - left * tip, a - left * root, Heart);
        p.Panel(a - left * root, b - left * tip, b - back * tip, a - back * root, Bark);
        p.Panel(a - back * root, b - back * tip, b + left * tip, a + left * root, "7E4935");
    }

    // The scalloped perimeter rises on alternate pleats. A raised centre keeps a visible fold
    // when the canopy is viewed from the high lens or reduced to a flat page.
    static void Rosette(ExplorePress p, Vector3 at, Vector3 face, float radius, string[] ink, int tone, int seed)
    {
        const int sides = 12;
        var u = Vector3.Cross(face, Vector3.right).normalized;
        var v = Vector3.Cross(face, u) * .846f;
        var peak = at + face * (radius * .243f);
        Vector3 Edge(int i)
        {
            float t = i * (PI * 2 / sides) + seed * .37f;
            float fold = (i % 2 == 0 ? .891f : 1.025f) + .052f * Sin(i * 5.341f + seed);
            return at + (u * Cos(t) + v * Sin(t)) * (radius * fold) + face * (i % 2 * .043f);
        }
        var previous = Edge(sides - 1);
        for (int i = 0; i < sides; ++i)
        {
            var next = Edge(i);
            p.Tri(previous, next, peak, ink[tone + (i % 2)]);
            previous = next;
        }
    }

    static void Blade(ExplorePress p, Vector3 a, Vector3 b, float width, string shade, string light)
    {
        var side = Vector3.Cross(b - a, Vector3.up).normalized * width;
        var rib = Vector3.Lerp(a, b, .536f);
        var fold = rib + V(0, width * .55f, -width * .21f);
        p.Tri(a, rib - side, fold, shade);
        p.Tri(rib - side, b, fold, shade);
        p.Tri(b, rib + side, fold, light);
        p.Tri(rib + side, a, fold, light);
    }

    static void Blades(ExplorePress p, Vector3 root, float h, int seed)
    {
        for (int i = 0; i < 6; ++i)
        {
            float a = i * 1.0472f + .36f * seed;
            float r = .54f + .21f * Sin(a * 3.714f);
            var end = root + V(r * Cos(a), .68f + .279f * Cos(a * 3.419f + seed), r * Sin(a)) * h;
            Blade(p, root, end, h * .185f, Camphor[1 + i % 2], Camphor[3 + i % 2]);
        }
    }

    static void Petals(ExplorePress p, Vector3 bud, float radius, string shade, string light, int seed)
    {
        var normal = V(0, .809f, -.588f);
        var up = V(0, .588f, .809f);
        for (int i = 0; i < 5; ++i)
        {
            float a = 1.25664f * i + seed * .417f;
            var ray = Vector3.right * Cos(a) + up * Sin(a);
            var side = Vector3.Cross(normal, ray) * radius;
            var outer = bud + (ray + normal * .313f) * radius;
            var inner = bud + (ray * .676f + normal * .046f) * radius;
            p.Panel(bud, inner - side * .433f, outer - side * .258f, outer, shade);
            p.Panel(bud, outer, outer + side * .258f, inner + side * .433f, light);
        }
        var centre = bud + normal * .019f;
        for (int i = 0; i < 6; ++i)
        {
            float a = PI * i / 3, b = PI * (i + 1) / 3;
            var u = bud + (Vector3.right * Cos(a) + up * Sin(a)) * (radius * .282f);
            var v = bud + (Vector3.right * Cos(b) + up * Sin(b)) * (radius * .282f);
            p.Tri(u, v, centre, Gold);
        }
    }
}
