using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;

internal sealed class SunBeetle : ITandemTableau
{
    const string Cocoa = "68372e", Seed = "ac6336", Sunshine = "ffed55", Honey = "f99d24";
    readonly StagePage stage;
    readonly Transform disc, giant, beetle, eyes, packet, seal;
    readonly Transform[] rows = new Transform[4], shields = new Transform[2], wings = new Transform[2],
        whiskers = new Transform[2], legs = new Transform[6], tape = new Transform[7],
        roots = new Transform[3], flaps = new Transform[4];
    readonly Vector3 flower, threshold;
    readonly MeshRenderer brittle;
    public Vector3 WaterTarget { get; private set; }
    public Vector3 FireTarget { get; private set; }

    static void Petals(ExploreWalkerPaper p, Vector3 centre, float size, int seed, bool hero)
    {
        int count = hero ? 17 : 13;
        for (int layer = 0; layer < 2; ++layer)
        for (int j = 0; j < count; ++j)
        {
            float a = Tau * (j + .48f * layer) / count + 1.997f * seed;
            Vector3 up = V(Cos(a), Sin(a)), across = V(-up.y, up.x);
            Vector3 core = centre + up * (.239f * size);
            Vector3 peak = centre + size * (up * (1.01f - layer * .11f + .037f * Sin(j + seed)) +
                V(0, 0, .071f * Sin(seed + j) - .132f * layer));
            p.Blade(core, peak, across * (.163f * size), V(0, 0, -.129f * size),
                layer == 1 ? Sunshine : Gold, layer == 1 ? Gold : Honey);
        }
        p.Seal(Honey, Kraft, centre + V(0, 0, -.147f * size), .548f * size, .548f * size, size * .294f);
        p.Seal(Cocoa, Umber, centre + V(0, 0, -.189f * size), .456f * size, .456f * size, size * .071f);
        int n = hero ? 68 : 17;
        for (int j = 0; j < n; ++j)
        {
            float t = 2.39996f * j;
            Vector3 offset = V(Cos(t), Sin(t)) * (.416f * size * Sqrt(j / (float)n));
            Vector3 q = centre + offset - V(0, 0, .194f * size);
            p.Blade(q - V(0, .038f * size), q + V(0, .042f * size), V(.034f * size),
                V(0, 0, -.033f * size), j % 3 == 0 ? Honey : Seed, Umber);
        }
    }

    internal SunBeetle(ExploreWalkerPaper p, Transform root, StagePage stage)
    {
        this.stage = stage;
        for (int row = 0; row < rows.Length; ++row)
        {
            float sign = row % 2 == 0 ? -1 : 1;
            bool side = row < 2;
            for (int j = 0; j < 7; ++j)
            {
                Vector3 at = side ? V(.326f * Cos(j), 0, 1.45f * j) : V(j * sign * .992f, 0, .771f * (j % 2));
                float height = (side ? 1.66f : 2.514f) + .421f * Sin(j * 3.43f + row);
                Vector3 top = at + V(.107f * Sin(j), height, .071f);
                p.Sleeve(Fern, Leaf, at, top, .061f, .04f, 1, 6);
                for (int k = 0; k < 3; ++k)
                {
                    Vector3 basePoint = at + V(0, height * (.158f + .192f * k));
                    p.Blade(basePoint, basePoint + V(k % 2 == 0 ? .598f : -.596f, .331f, -.243f),
                        V(.042f, .229f), V(0, 0, -.191f), Lime, Leaf, true);
                }
                Petals(p, top, .568f + .147f * Cos(j + row), row * 7 + j, false);
            }
            rows[row] = p.Print(root, "Sunflower bank", side ? V(7.213f * sign, .102f, -3.152f) : V(.683f * sign, 0, 5.987f));
        }
        flower = stage.Centre + V(0, 0, 1.053f);
        p.Sleeve(Fern, Leaf, V(), V(0, 2.28f), .181f, .115f, 1, 7);
        for (int s = -1; s <= 1; s += 2)
            p.Blade(V(0, .416f), V(1.88f * s, 1.197f, .241f), V(.173f * s, -.542f), V(0, 0, -.233f), Lime, Leaf, true);
        giant = p.Print(root, "Guarded stalk", flower);
        Petals(p, V(), 1.893f, 3, true);
        disc = p.Print(giant, "Seed head", V(0, 2.437f));
        beetle = Group(root, title: "Envelope beetle");
        p.Seal("322543", "c07052", V(0, -.037f, -.169f), 1.114f, .921f, .51f);
        p.Seal("944326", Ochre, V(0, -.069f, -.196f), .952f, .823f, .116f);
        for (int j = 0; j < 4; ++j)
        {
            float y = .108f - j * .211f;
            p.Rod(Orange, V(-.694f + j * .064f, y, -.237f), V(.694f - j * .064f, y, -.237f), .068f);
        }
        p.Print(beetle, "Crimped abdomen");
        for (int i = 0; i < legs.Length; i++)
        {
            int side = i % 2 == 0 ? -1 : 1;
            float y = (i / 2 - 1) * .211f;
            var joint = V(side * .611f, y * 1.83f, .048f);
            var foot = joint + V(side * .303f, -.274f, -.113f);
            p.Sleeve(Ink, Umber, V(), joint, .097f, .064f, 1, 6);
            p.Sleeve(Cocoa, Ink, joint, foot, .074f, .033f, 1, 6);
            p.Oval(Honey, foot.x, foot.y, foot.z - .041f, .089f, .061f);
            legs[i] = p.Print(beetle, "Paper knee", V(side * .71f, y));
        }
        for (int i = 0; i < 2; ++i)
        {
            int s = i * 2 - 1;
            p.Blade(V(), V(s * 1.947f, .567f, .448f), V(.121f * s, -.473f), V(0, 0, -.218f), Foam, Lemon, true);
            p.Blade(V(), V(s * 1.497f, -.337f, .413f), V(.064f * s, .357f), V(0, 0, -.167f), Cream, Gold, true);
            wings[i] = p.Print(beetle, "Thin paper wing", V(s * .534f, .17f, .229f), "Cellophane");
            Vector3 pivot = V(.414f * s, -.487f, -.364f);
            var border = new[] { V(), V(.617f * s, .063f), V(1.027f * s, -.329f, .059f),
                V(s * 1.093f, -.871f, .116f), V(.819f * s, -1.264f), V(.349f * s, -1.44f), V(.035f * s, -1.395f) };
            for (int j = 0; j < border.Length; ++j)
            {
                Vector3 a = border[j], b = border[(j + 1) % border.Length];
                p.Panel(j % 2 == 0 ? "ce4533" : "ef6431", "8d372b", V(0, 0, .091f), pivot, a, b);
                p.Rod(Honey, a, b, .021f);
            }
            p.Oval(Ink, .419f * s, -.413f, -.393f, .166f, .169f);
            p.Oval(Cream, .398f * s, -.382f, -.41f, .061f, .057f);
            p.Oval(Ink, .661f * s, -.841f, -.323f, .109f, .127f);
            p.Oval(Ink, .282f * s, -1.052f, -.289f, .114f, .103f);
            shields[i] = p.Print(beetle, "Spotted wing case", V(.023f * s, .546f, -.251f));
            p.Rod(Ink, V(), V(.376f * s, .424f), .036f);
            p.Seal(Gold, Ochre, V(.366f * s, .41f, -.056f), .101f, .117f, .114f, 9);
            whiskers[i] = p.Print(beetle, "Curled antenna", V(.319f * s, .848f, -.394f));
        }
        p.Seal(Ink, Umber, V(0, .659f, -.524f), .783f, .465f, .343f, 18);
        p.Blade(V(0, .316f, -.591f), V(0, .511f, -.612f), V(.19f), V(0, 0, -.083f), Cream, Gold);
        p.Print(beetle, "Paper beetle hood");
        for (int s = -1; s <= 1; s += 2)
        {
            p.Oval(Core, .326f * s, 0, 0, .181f, .202f);
            p.Eye(V(.311f * s, 0, -.017f), .146f);
        }
        eyes = p.Print(beetle, "Startled eyes", V(0, .661f, -.561f));
        threshold = stage.Point(1, false) + V(.611f, .112f, 1.272f);
        p.Plank(Kraft, Umber, V(), .766f, 2.013f, .132f);
        for (int i = 0; i < 8; i++) p.Plank(Core, Honey, V(0, .041f, -.811f + i * .232f), .611f, .207f, .058f);
        brittle = p.Print(root, "Escape strip", threshold).GetComponent<MeshRenderer>();
        for (int i = 0; i < tape.Length; i++)
        {
            StoryFigure.Flame(p, .461f + .113f * Sin(i));
            tape[i] = p.Print(root, "Sealing flame", threshold + V(.126f * Sin(2 * i), .06f, -.713f + i * .251f), glow: .5f);
        }
        for (int i = 0; i < roots.Length; i++)
        {
            p.PoolRing(i == 0 ? Pool : Marine, V(), 1.224f, .594f, .083f);
            roots[i] = p.Print(root, "Watered root", flower + V(0, .034f + i * .004f));
        }
        packet = Group(root, title: "Folded collection envelope");
        p.Panel(Core, Honey, V(0, 0, .043f), V(-1.527f, -.982f), V(-1.527f, .982f), V(1.527f, .982f), V(1.527f, -.982f));
        p.Print(packet, "Envelope back");
        for (int j = 0; j < 4; ++j)
        {
            int sign = j % 2 == 0 ? -1 : 1;
            if (j < 2)
            {
                p.Panel("efb97c", Kraft, V(0, 0, .037f), V(0, -.98f), V(0, .98f), V(1.608f * sign));
                flaps[j] = p.Print(packet, "Envelope side", V(sign * 1.523f, 0, -.069f));
            }
            else
            {
                p.Panel(j == 2 ? "f9db9e" : Cream, Honey, V(0, 0, .057f), V(-1.526f), V(1.526f), V(0, sign * 1.361f));
                flaps[j] = p.Print(packet, "Closing flap", V(0, sign * .979f, j == 2 ? -.132f : -.182f));
            }
        }
        p.Seal(Red, Umber, V(), .283f, .29f, .053f, 12);
        p.Ginkgo(V(0, -.132f, -.03f), Quaternion.identity, .291f, Lemon, Gold);
        seal = p.Print(packet, "Wax seal", V(0, -.127f, -.237f));
    }

    public void Frame(TandemScene s)
    {
        float t = s.time;
        float appear = SmoothStep(0, 1, t / stage.book.entryTime);
        float outOfFlower = s.beat == 0 ? s.progress : 1;
        float close = s.beat == 2 ? SmoothStep(0, 1, s.progress) : 0;
        float charge = SmoothStep(0, 1, InverseLerp(stage.book.alarmAt, 1, s.danger));
        for (int j = 0; j < rows.Length; ++j)
            rows[j].localEulerAngles = V(3 * Cos(t * 1.6f + j), 0, 3 * Sin(1.711f * t + j));
        giant.localEulerAngles = V(2 + 6 * s.exit, 0, 2 * Sin(t * 2));
        disc.localEulerAngles = V(16 + 13 * outOfFlower, 0, 21 * Sin(t * .61f) + 161 * s.exit);
        Vector3 at = s.beast + V(0, 1.622f + .168f * Sin(t * 4), -.221f);
        Vector3 inside = flower + V(0, 2.228f, -.673f);
        beetle.localPosition = Vector3.Lerp(inside, at, outOfFlower) + V(0, .37f * charge, -1.81f * charge);
        beetle.localEulerAngles = V(13 + 19 * charge, 12 * Sin(t * 2.7f), 6 * Sin(3.781f * t));
        beetle.localScale = Vector3.one * (.56f + outOfFlower * .44f) * (1 - .78f * close) * (.36f + appear * .64f);
        Show(beetle, close < .824f);
        eyes.localScale = V(1, Clamp(Abs(Repeat(t, 2.923f) - 1.41f) * 11, .057f, 1), 1);
        for (int j = 0; j < legs.Length; ++j)
            legs[j].localEulerAngles = V(0, 18 * Cos(t * 6 + j), 21 * Sin(t * 9 + j));
        for (int i = 0; i < 2; ++i)
        {
            float side = i * 2 - 1;
            shields[i].localEulerAngles = V(0, side * (12 + 14 * outOfFlower), side * (6 + 21 * outOfFlower + 4 * Cos(6.891f * t)));
            wings[i].localEulerAngles = V(0, side * (11 + 47 * Sin(t * 20.6f)), side * 9);
            whiskers[i].localEulerAngles = V(0, 17 * Sin(t * 4), side * 19 * Cos(t * 3 + i));
        }
        float scorch = s.beat == 0 ? 0 : s.beat == 1 ? s.progress : 1;
        Tint(brittle, Color.Lerp(Color.white, Dye("73311e"), scorch));
        for (int i = 0; i < tape.Length; ++i)
        {
            Show(tape[i], s.beat == 1 && s.firing && .126f * i < scorch + .098f);
            tape[i].localEulerAngles = V(0, 17 * Sin(t * 7 + i), 11 * Sin(t * 13 + i));
        }
        for (int i = 0; i < roots.Length; ++i)
        {
            float life = Repeat(t * .793f + i / (float)roots.Length, 1);
            roots[i].localScale = Vector3.one * (.41f + 1.17f * life);
            Show(roots[i], s.shield && s.beat == 1);
        }
        Show(packet, close > .012f);
        packet.localPosition = at + V(0, 3.711f * s.exit, .346f + 6.635f * s.exit - .651f * close);
        packet.localEulerAngles = V(19, -14 * s.exit, s.exit * 26);
        for (int i = 0; i < flaps.Length; ++i)
        {
            float fold = SmoothStep(0, 179, InverseLerp(.1f * i, .698f + .1f * i, close));
            float side = i % 2 == 0 ? -1 : 1;
            flaps[i].localEulerAngles = i < 2 ? V(0, side * fold) : V(-side * fold);
        }
        Show(seal, close > .951f);
        FireTarget = threshold + V(0, .32f);
        WaterTarget = s.beat == 1 ? flower + V(0, .16f) : inside;
    }
}
