using UnityEngine;
using static UnityEngine.Mathf;

internal static partial class ExploreCourts
{
    const float Tangent = 3.957f, Kerb = 2.986f, Lane = .174f;
    const float Outside = Kerb + Lane * 8;
    const float GoalLine = 4.68f, TouchLine = 2.491f;
    static readonly int[] LaneDigits = { 0x06, 0x5b, 0x4f, 0x66, 0x6d, 0x7d, 0x07, 0x7f };

    static void Track(ExplorePress b, ExploreLayout.Point site)
    {
        b.Box(0, Board - .012f, 0, site.width, .024f, site.depth, Pine);
        Band(b, Outside, Outside + .149f, "377763", .035f);
        Band(b, Outside, Outside + .056f, "972D28", .036f);
        Band(b, 0, Kerb, "438157", .035f);
        for (int i = 0; i < 8; ++i)
        {
            float r = Kerb + i * Lane;
            Band(b, r, r + Lane, i % 2 == 0 ? "CE492F" : "C43E2B", .036f);
            Marks(b, i, r + Lane * .5f);
        }
        for (int i = 0; i <= 8; ++i)
        {
            float r = Kerb + i * Lane;
            float half = i is 0 or 8 ? .015f : .008f;
            Band(b, r - half, r + half, White, .039f);
        }
        Football(b);
        foreach (int side in Ends)
        {
            Goal(b.Prop(new(0, Board, side * GoalLine), side > 0 ? 0 : 180));
            foreach (int end in Ends)
            {
                float x = side * 2.536f, z = end * (GoalLine + .043f);
                var p = b.Prop(new(x, Board, z), side > 0 ? 0 : 180);
                p.Box(0, .171f, 0, .023f, .342f, .023f, White);
                p.Tri(new(0, .34f, 0), new(.191f, .286f, .026f), new(0, .212f, 0), Paper.Gold);
                Bleacher(b, 4.79f * side, 1.08f * end, 1.3f);
                Floodlight(b, 4.69f * side, 5.62f * end);
            }
        }
        Guide(b, site.sign, -3.67f, -7.88f, 2.05f);
    }

    // Construct each lane from matching tangent strips and two semicircular cutouts.
    static void Band(ExplorePress b, float inner, float outer, string colour, float y)
    {
        foreach (int side in Ends)
        {
            float z = side * Tangent;
            Sheet(b, (inner + outer) * .5f * side, 0, outer - inner, Tangent * 2, colour, y);
            float a = side > 0 ? 0 : PI;
            Sweep(b, 0, z, inner, outer, a, a + PI, 44, colour, y);
        }
    }

    static void Marks(ExplorePress b, int lane, float r)
    {
        // Small cut numerals, checker tape and offset starts all run along the western straight.
        const float finish = -1.72f;
        int glyph = LaneDigits[lane];
        for (int segment = 0; segment < 7; ++segment)
        {
            if ((glyph & (1 << segment)) == 0) continue;
            int dx = segment is 1 or 2 ? 1 : segment is 4 or 5 ? -1 : 0;
            int dz = segment switch { 0 => 2, 1 or 5 => 1, 2 or 4 => -1, 3 => -2, _ => 0 };
            Sheet(b, -r + dx * .043f, finish - .238f + dz * .047f,
                  dx == 0 ? .098f : .019f, dx == 0 ? .019f : .098f, White, Paint);
        }
        Sheet(b, -r, finish, Lane, .073f, White, Paint);
        foreach (int side in Ends)
        {
            bool dark = (lane % 2 == 0) == (side > 0);
            Sheet(b, -r, finish + .094f + side * .025f, Lane, .05f, dark ? Shadow : White, Paint);
            float angle = side * PI * .5f - (lane + 1) * .061f;
            float z = Tangent * side;
            b.Beam(Polar(0, z, r - .076f, angle, Paint), Polar(0, z, r + .076f, angle, Paint),
                   .022f, .012f, White);
        }
        float offset = finish + .57f + lane * .482f;
        Sheet(b, -r, offset, .148f, .026f, White, Paint);
        Sheet(b, -r + .058f, offset - .056f, .028f, .086f, Paper.Gold, Paint);
    }

    static void Football(ExplorePress b)
    {
        const float width = 2 * TouchLine, length = 2 * GoalLine, rule = .029f;
        const float strip = length / 14;
        for (int i = 0; i < 14; ++i)
            Sheet(b, 0, strip * (i - 6.5f), width, strip, i % 2 == 0 ? "619F55" : "589655", .037f);
        Border(b, 0, 0, width, length, rule);
        Sheet(b, 0, 0, width, rule, White, Paint);
        Sweep(b, 0, 0, .836f, .865f, 0, 2 * PI, 36, White);
        Sweep(b, 0, 0, 0, .052f, 0, 2 * PI, 12, White);
        foreach (int side in Ends)
        {
            GoalBox(b, side, 1.52f, 1.506f);
            GoalBox(b, side, .773f, .541f);
            float spot = side * (GoalLine - .99f);
            Sweep(b, 0, spot, 0, .043f, 0, 2 * PI, 12, White);
            float direction = -side * PI * .5f;
            Sweep(b, 0, spot, .82f, .849f, direction - .908f, direction + .908f, 18, White);
            foreach (int end in Ends)
            {
                float mid = Atan2(-end, -side);
                Sweep(b, side * TouchLine, end * GoalLine, .12f, .146f,
                      mid - PI * .25f, mid + PI * .25f, 7, White);
            }
        }
    }

    static void GoalBox(ExplorePress b, int side, float halfWidth, float depth)
    {
        Sheet(b, 0, side * (GoalLine - depth), 2 * halfWidth, .028f, White, Paint);
        foreach (int edge in Ends)
            Sheet(b, edge * halfWidth, side * (GoalLine - depth * .5f), .028f, depth, White, Paint);
    }

    static void Goal(ExplorePress p)
    {
        const float x = .56f, h = .65f, lip = .128f, d = .329f;
        foreach (int side in Ends)
        {
            float a = side * x;
            p.Box(a, h * .5f, 0, .043f, h, .043f, White);
            p.Box(a, h, lip * .5f, .034f, .032f, lip, Edge);
            p.Box(a, .023f, d * .5f, .031f, .033f, d, Edge);
            p.Beam(new(a, h, lip), new(a, .015f, d), .031f, .033f, Edge);
            for (int i = 1; i < 5; ++i)
            {
                float t = i * .2f, span = Lerp(d, lip, t);
                p.Box(a, h * t, span * .5f, .012f, .012f, span, Mist);
            }
        }
        p.Box(0, h, 0, 2 * x + .043f, .048f, .048f, White);
        for (int i = 0; i <= 6; ++i)
            p.Box(0, h * i / 6 + .009f, Lerp(d, lip, i / 6f), 2 * x, .012f, .012f, White);
        for (int i = -5; i <= 5; ++i)
        {
            float a = x * i / 6;
            p.Box(a, h, lip * .5f, .012f, .012f, lip, Mist);
            p.Beam(new(a, h, lip), new(a, .012f, d), .012f, .012f, Mist);
        }
    }
}
