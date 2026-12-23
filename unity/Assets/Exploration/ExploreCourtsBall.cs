using UnityEngine;
using static UnityEngine.Mathf;

internal static partial class ExploreCourts
{
    static void South(ExplorePress b, ExploreLayout.Point site)
    {
        // A narrow expansion joint and the parking stencil mark the roof deck of the garage.
        b.Box(0, Board - .018f, 0, site.width, .036f, site.depth, Edge);
        Sheet(b, 0, 0, site.width - .083f, site.depth - .083f, "AD513C", .035f);
        Sheet(b, 0, 0, .049f, 7.71f, "803F33", .036f);
        foreach (int side in Ends)
        {
            Basketball(b, side * 1.76f, 1.49f, 2.834f, 3.14f, "549C71", "DC6043");
            Bleacher(b, side * 3.61f, 0, 1.16f);
            foreach (int end in Ends) Floodlight(b, 3.59f * side, 2.13f * end, .82f);
        }
        Sheet(b, -3.24f, 3.376f, .698f, .698f, Steel, .037f);
        Sheet(b, -3.361f, 3.376f, .081f, .511f, White, Paint);
        Sheet(b, -3.234f, 3.591f, .233f, .081f, White, Paint);
        Sheet(b, -3.234f, 3.361f, .233f, .081f, White, Paint);
        Sheet(b, -3.122f, 3.476f, .081f, .233f, White, Paint);
        for (int i = 0; i < 7; ++i)
            b.Box(-2.712f + i * .143f, .039f, 3.56f, .065f, .007f, .296f, Paper.Gold, 23);
        Guide(b, site.sign, -2.97f, -3.59f, 1.55f);
    }

    static void North(ExplorePress b, ExploreLayout.Point site)
    {
        b.Box(0, Board - .013f, 0, site.width, .026f, site.depth, "558676");
        Sheet(b, 0, 0, 12.85f, 6.452f, "78A880", .035f);
        Basketball(b, -4.67f, 1.262f, 2.347f, 2.61f, "398887", "D96542");
        Basketball(b, -1.61f, 1.262f, 2.347f, 2.61f, "398887", "D96542");
        Tennis(b, 1.61f);
        Tennis(b, 4.67f);
        foreach (int side in Ends)
        {
            Bleacher(b, side * 6.26f, 0, 1.16f);
            foreach (int end in Ends) Floodlight(b, side * 6.27f, end * 1.7f, .535f);
        }
        Guide(b, site.sign, -3.14f, -3.04f, 1.55f);
    }

    static void Basketball(ExplorePress b, float x, float w, float length, float pole, string floor, string key)
    {
        const float line = .024f;
        Sheet(b, x, 0, 2 * w + .166f, 2 * length + .166f, floor, .037f);
        Border(b, x, 0, 2 * w, 2 * length, line);
        Sheet(b, x, 0, 2 * w, line, White, Paint);
        float circle = .243f * w;
        Sweep(b, x, 0, 0, circle, 0, 2 * PI, 28, key, .039f);
        Sweep(b, x, 0, circle - line, circle, 0, 2 * PI, 28, White);
        foreach (int end in Ends)
        {
            float baseZ = end * length, zone = .412f * length, stripe = baseZ - end * zone;
            float edge = w * .331f, mid = (baseZ + stripe) * .5f, arc = .887f * w;
            Sheet(b, x, mid, edge * 2, zone, key, .039f);
            Sheet(b, x, stripe, edge * 2, line, White, Paint);
            float aim = -end * PI * .5f, basket = baseZ - end * .237f;
            Sweep(b, x, stripe, circle - line, circle, aim - PI * .5f, aim + PI * .5f, 18, White);
            for (int dash = 0; dash < 6; ++dash)
            {
                float a = aim + PI * .5f + dash * PI / 6;
                Sweep(b, x, stripe, circle - line, circle, a, a + PI / 10, 3, White);
            }
            Sweep(b, x, basket, arc - line, arc, aim - PI * .5f, aim + PI * .5f, 34, White);
            Sweep(b, x, basket, .217f, .235f, aim - PI * .5f, aim + PI * .5f, 14, White);
            foreach (int side in Ends)
            {
                Sheet(b, x + edge * side, mid, line, zone, White, Paint);
                Sheet(b, x + (arc - line * .5f) * side, (baseZ + basket) * .5f, line, .237f, White, Paint);
                for (int mark = 1; mark <= 3; ++mark)
                    Sheet(b, x + (edge + .046f) * side, baseZ - end * zone * mark * .217f,
                          .081f, line, White, Paint);
            }
            Hoop(b.Prop(new(x, Board, pole * end), end < 0 ? 180 : 0), pole - length);
        }
    }

    static void Hoop(ExplorePress p, float offset)
    {
        p.Root.name = ExplorePopups.ShortMount;
        const float ring = .986f;
        float z = -offset - .113f;
        p.Box(0, .079f, 0, .343f, .158f, .371f, Shadow);
        p.Box(0, .158f, 0, .324f, .035f, .347f, Paper.Teal);
        p.Box(0, .435f, .05f, .143f, .553f, .147f, Steel);
        p.Box(0, .394f, -.037f, .124f, .395f, .057f, "338A94");
        foreach (int side in Ends)
        {
            float a = side * .046f;
            p.Beam(new(a, .56f, .05f), new(a, 1.044f, z), .054f, .054f, Steel);
            p.Beam(new(a, .699f, .05f), new(a, 1.003f, z * .554f), .038f, .039f, Paper.Teal);
            p.Beam(new(a, .986f, z * .59f), new(side * .246f, 1.185f, z), .039f, .038f, Edge);
        }
        p.Box(0, 1.139f, z, .716f, .44f, .061f, White);
        p.Box(0, 1.139f, z - .033f, .648f, .371f, .014f, "94C8BE");
        p.Box(0, 1.092f, z - .046f, .283f, .218f, .015f, White);
        p.Box(0, 1.092f, z - .055f, .225f, .167f, .011f, "94C8BE");
        p.Box(0, ring, z - .076f, .118f, .052f, .094f, Paper.Red);
        float centre = z - .212f;
        const int stitches = 12;
        const float step = 2 * PI / stitches;
        for (int i = 0; i < stitches; ++i)
        {
            float a = i * step;
            Vector3 rim = Polar(0, centre, .114f, a, ring);
            p.Beam(rim, Polar(0, centre, .114f, a + step, ring), .024f, .024f, Paper.Red);
            foreach (int side in Ends)
                p.Beam(rim, Polar(0, centre, .067f, a + step * side, ring - .143f), .009f, .009f, White);
        }
    }

    static void Tennis(ExplorePress b, float x)
    {
        const float z = .28f, line = .022f;
        Sheet(b, x, 0, 2.746f, 5.79f, "498494", .037f);
        Sheet(b, x, z, 2.155f, 4.64f, "35768B", .039f);
        Border(b, x, z, 2.155f, 4.64f, line);
        foreach (int end in Ends)
        {
            Sheet(b, x + end * .841f, z, line, 4.64f, White, Paint);
            Sheet(b, x, z + end * 1.224f, 1.682f, line, White, Paint);
            Sheet(b, x, z + end * 2.277f, line, .087f, White, Paint);
        }
        Sheet(b, x, z, line, 2.448f, White, Paint);

        var p = b.Prop(new(x, Board, z));
        const float span = 1.237f;
        foreach (int side in Ends)
        {
            p.Box(side * span, .204f, 0, .053f, .408f, .062f, Steel);
            p.Box(side * span, .409f, 0, .064f, .032f, .073f, White);
            for (int i = 0; i < 5; ++i)
            {
                float h = .048f + .073f * i;
                float thread = i == 4 ? .031f : .013f;
                p.Beam(new(0, h, 0), new(side * span, h + .047f, 0), thread, .017f, i == 4 ? White : Shadow);
            }
        }
        for (int i = -13; i <= 13; ++i)
        {
            float t = i / 14f, drop = Abs(t) * .047f;
            p.Box(span * t, .194f + drop, 0, i == 0 ? .033f : .011f, .295f, .014f, i == 0 ? White : Shadow);
        }
    }
}
