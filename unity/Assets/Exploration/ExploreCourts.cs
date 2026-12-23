using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Fold-out furniture and inlaid court markings for the west and north sports grounds.</summary>
internal static partial class ExploreCourts
{
    const string White = "FFFBE9", Edge = "DEC5A3", Rim = "BC8655", Pine = "70A37C";
    const string Steel = "396578", Shadow = "274858", Mist = "BAD7C9";
    const float Board = .034f, Paint = .042f;
    static readonly int[] Ends = { -1, 1 };

    internal static void Make(ExplorePress b, ExploreLayout.Point site)
    {
        switch (site.form)
        {
            case "track": Track(b, site); break;
            case "basket": South(b, site); break;
            case "northcourts": North(b, site); break;
            case "pool": Pool(b, site); break;
            default: throw new System.ArgumentException($"Unexpected sports ground {site.form}.");
        }
    }

    // The top sheets share a plane. Boundaries and markings sit on separate, very thin layers.
    static void Sheet(ExplorePress b, float x, float z, float width, float depth, string colour, float y)
    {
        float l = x - width * .5f, r = l + width, s = z - depth * .5f, n = s + depth;
        b.Panel(new(l, y, s), new(l, y, n), new(r, y, n), new(r, y, s), colour);
    }

    static void Border(ExplorePress b, float x, float z, float width, float depth, float rule)
    {
        foreach (int side in Ends)
        {
            Sheet(b, x + side * width * .5f, z, rule, depth - rule, White, Paint);
            Sheet(b, x, z + side * depth * .5f, width + rule, rule, White, Paint);
        }
    }

    static Vector3 Polar(float x, float z, float r, float a, float y)
        => new(x + r * Cos(a), y, z + r * Sin(a));

    static void Sweep(ExplorePress b, float x, float z, float inner, float outer,
                      float start, float end, int facets, string colour, float y = Paint)
    {
        Vector3 a = Polar(x, z, outer, start, y);
        Vector3 d = Polar(x, z, inner, start, y);
        for (int i = 1; i <= facets; ++i)
        {
            float angle = Lerp(start, end, (float)i / facets);
            Vector3 next = Polar(x, z, outer, angle, y);
            if (inner <= 0)
                b.Tri(a, d, next, colour);
            else
            {
                Vector3 c = Polar(x, z, inner, angle, y);
                b.Panel(a, d, c, next, colour);
                d = c;
            }
            a = next;
        }
    }

    static void Guide(ExplorePress b, string label, float x, float z, float span)
    {
        var p = b.Prop(new Vector3(x, Board, z), 0);
        foreach (int side in Ends)
        {
            float leg = span * .36f * side;
            p.Box(leg, .28f, 0, .058f, .56f, .06f, Steel);
            p.Box(leg, .04f, 0, .108f, .08f, .128f, Edge);
        }
        p.Sign(label, new(0, .59f, 0), span, .32f);
    }

    static void Bleacher(ExplorePress b, float x, float z, float span)
    {
        var p = b.Prop(new(x, Board, z), Sign(x) * 90);
        p.Root.name = ExplorePopups.ShortMount;
        foreach (int side in Ends)
        {
            float end = side * span * .38f;
            p.Box(end, .021f, 0, .084f, .042f, .27f, Edge);
            p.Box(end, .126f, 0, .061f, .204f, .085f, Steel);
            p.Box(end, .19f, 0, .064f, .038f, .257f, Shadow);
            p.Beam(new(end, .137f, .075f), new(end, .438f, .135f), .041f, .039f, Steel);
        }
        for (int i = -1; i <= 1; ++i)
            p.Box(0, .222f, .084f * i, span, .034f, .077f, i == 0 ? Rim : Paper.Tan);
        p.Box(0, .332f, .084f, span, .074f, .033f, Rim);
        p.Box(0, .421f, .106f, span, .079f, .034f, Paper.Tan);
        p.Box(0, .464f, .106f, span, .012f, .039f, Edge);
    }

    static void Floodlight(ExplorePress b, float x, float z, float span = 1)
    {
        // Lie along the touchline so both the penalty arcs and the outer lane stay clear.
        var p = b.Prop(new(x, Board, z), Atan2(Sign(x) * .051f, -Sign(z)) * Rad2Deg);
        p.Root.name = ExplorePopups.ShortMount;
        p.Root.localScale = new Vector3(span, 1, 1);
        p.Box(0, .06f, 0, .21f, .12f, .21f, Edge);
        p.Box(0, .23f, 0, .132f, .22f, .132f, Steel);
        p.Box(0, .34f, 0, .141f, .038f, .141f, White);
        p.Box(0, .965f, 0, .068f, 1.24f, .068f, Steel);
        p.Beam(new(0, 1.43f, 0), new(0, 1.91f, .227f), .074f, .068f, Steel);
        p.Beam(new(0, 1.31f, 0), new(0, 1.674f, .276f), .035f, .044f, Shadow);
        p.Box(0, 1.805f, .225f, .647f, .327f, .083f, Steel);
        p.Box(0, 1.981f, .259f, .69f, .032f, .18f, Edge);
        for (int vent = -1; vent <= 1; ++vent)
            p.Box(0, 1.805f + vent * .092f, .178f, .511f, .032f, .034f, Mist);
        for (int i = -1; i <= 1; ++i)
        foreach (int row in Ends)
            p.Glow(i * .204f, 1.805f + row * .074f, .276f, .173f, .114f, .028f, "FFE5A1");
    }
}
