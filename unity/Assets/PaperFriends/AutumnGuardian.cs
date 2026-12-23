using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;

// The leaf pile opens down a folded centre line. Each half keeps an eye and
// its own fan of branches when the players have to keep them separated.
internal sealed class AutumnGuardian : ITandemTableau
{
    const string GoldLeaf = "ffd122", Russet = "a44929", Honey = "f9a219";
    readonly StagePage stage;
    readonly Transform[] halves = new Transform[2], hands = new Transform[2], eyes = new Transform[2];
    readonly Transform[] swirl = new Transform[34], branches = new Transform[6], burn = new Transform[5];
    readonly MeshRenderer[] fans = new MeshRenderer[2];
    readonly Transform heart, prize, gleam;
    readonly MeshRenderer dryLeaf;
    public Vector3 FireTarget { get; private set; }
    public Vector3 WaterTarget { get; private set; }

    internal AutumnGuardian(ExploreWalkerPaper p, Transform root, StagePage stage)
    {
        this.stage = stage;
        for (int i = 0; i < branches.Length; ++i)
        {
            int s = i % 2 == 0 ? -1 : 1;
            Vector3 foot = V(s * (i < 4 ? 7.322f : 5.733f), .051f, i < 2 ? -.631f : i < 4 ? 3.326f : 6.617f);
            Vector3 fork = foot + V(-s * .167f, 1.557f);
            p.Sleeve("754537", "a35b35", foot, fork, .174f, .129f, 1, 8);
            p.Sleeve("8e4526", "ae6839", fork, fork + V(.031f, 2.416f), .141f, .042f, 1, 8);
            p.Print(root, "Folded trunk");
            for (int n = 0; n < 6; ++n)
            {
                float a = n * 2.41f + i;
                Vector3 q = V(1.003f * Cos(a), 1.001f + n * .25f, .833f * Sin(a));
                p.Sleeve(Umber, Brown, V(0, n * .19f), q, .071f, .036f, 1, 6);
                for (int j = 0; j < 4; ++j)
                    p.Ginkgo(q, Quaternion.Euler(29 + 12 * j, 19 * n + j * 61, 61 * Sin(a + j)),
                        .81f + .28f * Sin(i + j), n % 2 == 0 ? Lemon : GoldLeaf, j % 2 == 0 ? Honey : Orange, false);
            }
            branches[i] = p.Print(root, "Ginkgo canopy", fork);
        }
        for (int j = 0; j < 34; ++j)
        {
            Vector3 q = V(6.287f * Sin(j * 4.77f), .066f, 1.463f + 5.362f * Cos(j * 2.61f));
            p.Ginkgo(q, Quaternion.Euler(89, j * 87, 0), .173f + .074f * Sin(j * 3.77f), GoldLeaf, Ochre, false);
        }
        p.Print(root, "Fallen ginkgo trail");
        for (int i = 0; i < 2; ++i)
        {
            int side = i * 2 - 1;
            Transform half = halves[i] = Group(root, title: "Folded leaf pile");
            for (int j = 0; j < 9; ++j)
            {
                float a = j * PI / 8;
                Vector3 at = V(.397f * side, 1.321f, .071f);
                Vector3 end = at + V(side * (1.397f * Sin(a) + .21f), 1.297f * Cos(a));
                p.Blade(at, end, V(.296f * Cos(a), -.28f * Sin(a) * side), V(0, 0, -.336f),
                    j % 2 == 0 ? Russet : Umber, Ochre);
            }
            for (int row = 0; row < 3; ++row)
            for (int k = 0; k < 4; ++k)
            {
                float n = k / 3f;
                float h = .384f + .691f * row;
                var q = V((.233f + n * .951f) * side, h + .12f * Sin(k), -.069f - row * .056f - n * .052f);
                p.Ginkgo(q, Quaternion.Euler(8 + 12 * Cos(k), side * (13 + k * 4), -side * (row == 0 ? 92 - 41 * n : 36 * n)),
                    .89f + .188f * Sin(k + row), row == 0 ? Ember : k % 2 == 0 ? GoldLeaf : Orange,
                    row == 0 ? Russet : k % 2 == 0 ? Honey : Ochre);
            }
            p.Sleeve(Umber, Brown, V(side * .786f, 2.31f), V(side * 1.473f, 3.17f), .082f, .053f, 1, 6);
            p.Ginkgo(V(side * 1.281f, 2.933f), Quaternion.Euler(19, 0, -47 * side), .843f, GoldLeaf, Honey);
            p.Ginkgo(V(side * 1.269f, 2.894f), Quaternion.Euler(5, 0, 24 * side), .518f, Lemon, Orange);
            fans[i] = p.Print(half, "Layered ginkgo").GetComponent<MeshRenderer>();
            Vector3 brow = V(.591f * side, 1.965f, -.633f);
            p.Seal(Umber, Russet, brow, .541f, .472f, .147f, 14);
            p.Seal(Core, Gold, brow - V(0, 0, .043f), .399f, .362f, .063f, 16);
            p.Blade(brow + V(-side * .474f, .133f, -.056f), brow + V(side * .843f, .527f),
                V(side * .073f, -.166f), V(0, 0, -.138f), Russet, Ink);
            p.Print(half, "Bark eyelid");
            p.Eye(V(), .284f);
            p.Oval(Ember, .026f, -.16f, -.01f, .084f, .029f);
            eyes[i] = p.Print(half, "Owl eye", brow + V(-.049f * side, -.03f, -.092f));
            p.Sleeve(Umber, Kraft, V(), V(side * .873f, -.083f), .109f, .079f, 1, 6);
            for (int j = 0; j < 4; ++j)
                p.Ginkgo(V(side * (.421f + .164f * j), 0, -.059f * j),
                    Quaternion.Euler(7, 20 * side, -side * (53 + 24 * j)), .733f + .109f * Cos(j), Honey, Russet);
            hands[i] = p.Print(half, "Leaf paw", V(side * 1.32f, 1.254f, -.091f));
        }
        p.Ginkgo(V(), Quaternion.identity, 1.075f, Lemon, GoldLeaf);
        p.Blade(V(0, .151f, -.056f), V(0, .837f, -.141f), V(.093f), V(0, 0, -.071f), Red, Umber, true);
        heart = p.Print(root, "Heart leaf and main vein", stage.Centre + V(0, .549f, -.817f));
        dryLeaf = heart.GetComponent<MeshRenderer>();
        for (int j = 0; j < burn.Length; ++j)
        {
            p.Panel("643426", "b87029", V(0, 0, .032f), V(-.103f), V(-.072f, .197f), V(.06f, .193f), V(.117f));
            StoryFigure.Flame(p, .285f, V(0, .045f, -.052f));
            burn[j] = p.Print(heart, "Curling vein", V(0, .121f + .121f * j, -.269f), glow: .21f);
        }
        for (int i = 0; i < swirl.Length; ++i)
        {
            p.Ginkgo(V(), Quaternion.identity, .211f + .179f * Abs(Sin(i * 4.79f)), i % 2 == 0 ? Gold : Orange, i % 3 == 0 ? Russet : Honey);
            swirl[i] = p.Print(root, "Gust");
        }
        p.Ginkgo(V(), Quaternion.identity, .937f, Lemon, GoldLeaf);
        prize = p.Print(root, "Keepsake leaf", stock: "Gold");
        p.PoolRing(Lemon, V(), .729f, .649f, .072f);
        gleam = p.Print(root, "Gilt edge", V(0, .052f, 1), "Gold");
    }

    public void Frame(TandemScene s)
    {
        float t = s.time;
        float rise = SmoothStep(0, 1, t / stage.book.entryTime);
        float breakApart = s.beat < 2 ? 0 : s.beat == 2 ? SmoothStep(0, 1, s.beatTime / stage.book.warm) : 1;
        float collapse = s.beat < 2 ? .11f * (1 - rise) : .33f * breakApart + .66f * SmoothStep(0, 1, s.exit);
        float gust = s.shield ? .148f : .33f + .67f * s.danger;
        float scatter = Sin(PI * breakApart);
        float wet = s.beat == 0 ? s.progress : s.beat == 1 ? 1 - s.primed : 0;
        for (int i = 0; i < branches.Length; ++i)
            branches[i].localEulerAngles = V(0, 3 * Sin(1.887f * t + i), (5 + 11 * gust) * Sin(t * 1.79f + i));
        for (int i = 0; i < 2; ++i)
        {
            float side = i * 2 - 1;
            float pulse = Sin(t * 3.43f + i);
            var half = halves[i];
            half.localPosition = s.beast + V(side * (breakApart * 2.914f + .066f * pulse + .18f * scatter),
                .05f + .091f * Abs(pulse) + .28f * (1 - rise) - .982f * SmoothStep(0, 1, s.exit),
                -breakApart * .47f);
            half.localEulerAngles = V(8 + 63 * (1 - rise) + 81 * collapse + 67 * scatter,
                side * 13 * breakApart, side * (.06f + 5 * pulse + 13 * scatter));
            float blink = Clamp(Abs(Repeat(t, 3.263f) - 1.67f) * 11, .061f, 1);
            eyes[i].localScale = V(1, Max(.051f, blink * rise * (1 - s.exit)), 1);
            hands[i].localEulerAngles = V(0, 0, side * ((14 + 29 * gust) * pulse - 12));
            Tint(fans[i], Color.Lerp(Color.white, Dye("628a90"), wet));
            Show(half, s.exit < 1);
        }
        heart.localEulerAngles = V(18 + 75 * (1 - rise), 0, 4 * Sin(t * 2.716f));
        Show(heart, s.beat < 2);
        Tint(dryLeaf, Color.Lerp(Color.white, Dye("7298b0"), wet));
        for (int i = 0; i < burn.Length; ++i)
        {
            Show(burn[i], s.beat == 1 && s.progress * burn.Length > i);
            burn[i].localEulerAngles = V(0, 18 * Sin(t * 9 + i), 0);
        }
        var victim = s.fireHurt == 3 ? s.fire : s.water;
        bool caught = s.fireHurt == 3 || s.waterHurt == 3;
        for (int i = 0; i < swirl.Length; ++i)
        {
            var leaf = swirl[i];
            float a = t * 1.091f + i * 2.397f;
            float flow = Repeat(t * .367f + .373f * i, 1);
            var air = s.beast + V(4.244f * Sin(a), 1.97f + 1.233f * Cos(1.287f * a), -.7f - 2.577f * flow);
            var ground = V(5.992f * Sin(i * 2.39f), .103f, 3.672f * Cos(i * .793f));
            float settle = (s.beat == 0 ? s.progress : s.beat == 1 ? .813f : 1 - scatter);
            if (s.clear) settle = s.exit;
            float fall = Max(1 - rise, SmoothStep(0, 1, (settle - (i % 5) * .075f) * 1.44f));
            leaf.localPosition = Vector3.Lerp(air, ground, fall);
            leaf.localEulerAngles = V(Lerp(71 * Sin(a), 90, fall), 82 * Cos(a), Lerp(183 * Sin(a), i * 19, fall));
            if (!s.clear && i < 9 && (caught || !s.shield && s.danger > stage.book.alarmAt))
            {
                Vector3 cling = victim + V(.623f * Sin(i * 2.47f), .198f + .122f * i, -.267f + .203f * Cos(i * 3));
                leaf.localPosition = Vector3.Lerp(air, cling, caught ? 1 : InverseLerp(stage.book.alarmAt, 1, s.danger));
                leaf.localEulerAngles = V(19, 10, Sin(a) * 83);
            }
        }
        FireTarget = s.beat == 2 ? halves[0].localPosition + V(-.411f, .93f) : heart.localPosition + V(0, .561f, -.281f);
        WaterTarget = s.beat == 2 ? halves[1].localPosition + V(.411f, .929f) : s.beast + V(1.491f, .939f, -.273f);
        Show(prize, s.exit > .57f && !s.leafTaken);
        Show(gleam, s.exit > .57f && !s.leafTaken);
        prize.localPosition = V(0, .183f + .103f * Sin(t * 2.8f) + 2 * (1 - s.exit), 1);
        prize.localEulerAngles = V(23, 31 * Sin(t * 2), 8 * Sin(t));
        gleam.localScale = Vector3.one * (1 + .123f * Cos(t * 4));
    }
}
