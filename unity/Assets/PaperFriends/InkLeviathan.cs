using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;
using Object = UnityEngine.Object;

// A spiralled scroll around a black, reed-antlered lake creature. The scroll
// rolls around its true axis and the articulated tail pulls the paper waves.
internal sealed class InkLeviathan : ITandemTableau
{
    const string Deep = "26335e", Violet = "585784", Aqua = "5fe3df", Tide = "2780a1";
    readonly StagePage stage;
    readonly Transform body, mask, eyes, spine, mark, jaw, lantern, lampGlow, wall;
    readonly Transform[] flippers = new Transform[2], whiskers = new Transform[2], horns = new Transform[2];
    readonly Transform[] tail = new Transform[6], wake = new Transform[5], spray = new Transform[22];
    readonly Transform[] family = new Transform[5], rings = new Transform[5], reeds = new Transform[9];
    readonly Transform[] reflections = new Transform[3];
    readonly Transform skiff, navigationLight, bowWave;
    readonly MeshRenderer paperSkin, light;
    readonly Vector3 wick, curtain;
    float lastFrame, ballast;
    public Vector3 WaterTarget { get; private set; }
    public Vector3 FireTarget { get; private set; }

    public InkLeviathan(ExploreWalkerPaper p, Transform root, StagePage stage, Campus campus)
    {
        this.stage = stage;
        body = Group(root, title: "Ink Lake • wet scroll");
        p.Sleeve(Deep, Violet, V(0, -.149f), V(0, .64f), 1.528f, 1.913f, .66f, 23);
        p.Sleeve(Deep, Tide, V(0, .64f), V(0, 1.93f), 1.913f, 1.286f, .66f, 23);
        p.Sleeve(Deep, Violet, V(0, 1.93f), V(0, 2.38f), 1.286f, .398f, .66f, 23);
        for (int i = 0; i < 17; ++i)
        {
            float a = 2.91f * (i / 16f - .5f);
            Vector3 n = V(Sin(a), 0, -.71f * Cos(a));
            Vector3 w = V(Cos(a), 0, Sin(a));
            p.Blade(n * 1.82f + V(0, .859f), n * 2.032f + V(0, .112f + .14f * Cos(i)),
                w * .313f, n * .2f, i % 2 == 0 ? Tide : Deep, "4cadb4");
        }
        paperSkin = p.Print(body, "Sodden ribs").GetComponent<MeshRenderer>();
        mask = Group(body, 0, 1.34f, -.841f, "Ink-drop face");
        p.Seal(Tide, Aqua, V(0, 0, -.181f), 1.538f, .998f, .412f, 22);
        p.Seal("54bebd", "3b7294", V(0, .004f, -.216f), 1.381f, .892f, .043f);
        p.Seal(Deep, Foam, V(0, .027f, -.269f), 1.219f, .718f, .059f, 21);
        for (int s = -1; s <= 1; s += 2)
        {
            p.Blade(V(.197f * s, .427f, -.299f), V(1.352f * s, .749f, -.178f),
                V(0, .183f), V(0, -.027f, -.165f), Aqua, Tide);
            for (int j = 0; j < 3; ++j)
            {
                float a = .93f + .139f * j;
                p.Oval("c7ebe3", a * s, -.301f + .086f * j, -.272f, .041f, .061f);
            }
        }
        p.Print(mask, "Layered wet mask");
        for (int s = -1; s <= 1; s += 2)
        {
            Vector3 a = V(.563f * s);
            p.Seal("b9fbe0", "78cfdf", a, .302f, .327f, .053f, 15);
            p.Blade(a + V(0, -.137f, -.013f), a + V(.098f * s, .411f, -.041f), V(.191f), V(0, 0, -.069f), Ink, Blue);
            p.Oval("171937", .563f * s, -.042f, -.094f, .208f, .237f);
            p.Oval(Cream, .563f * s - .072f, .033f, -.103f, .075f, .077f);
            p.Oval(Pool, .563f * s + .081f, -.139f, -.108f, .031f, .041f, 9);
        }
        eyes = p.Print(mask, "Two ink blots", V(0, .072f, -.319f), glow: .15f);
        p.Seal("823c4b", Core, V(), .319f, .144f, .08f, 16);
        p.Oval("2c294b", 0, 0, -.009f, .228f, .107f);
        p.Oval(Pool, 0, -.057f, -.018f, .128f, .038f);
        jaw = p.Print(mask, "Ink spout", V(0, -.354f, -.349f));
        for (int i = 0; i < 2; i++)
        {
            int s = 2 * i - 1;
            for (int j = 0; j < 5; ++j)
            {
                Vector3 n = V((.738f + .217f * j) * s, .92f - j * .248f, .07f * j);
                p.Blade(V(), n, V(.069f * s, .265f), V(0, 0, -.217f), j % 2 == 0 ? Pool : Tide, Deep, true);
            }
            flippers[i] = p.Print(body, "Wet fan", V(s * 1.132f, .589f, -.31f));
            p.Blade(V(), V(1.464f * s, .525f, .159f), V(.073f * s, -.198f), V(0, 0, -.214f), Aqua, Tide);
            p.Blade(V(.614f * s, .238f), V(1.886f * s, .186f, -.227f), V(0, .15f), V(0, 0, -.106f), Pool, Blue);
            p.Blade(V(), V(1.441f * s, .542f, .27f), V(.071f * s, -.266f), V(0, 0, .11f), Blue, Aqua);
            whiskers[i] = p.Print(mask, "Translucent cheek fin", V(s * .942f, -.293f, -.361f), "Cellophane");
            for (int j = 0; j < 4; ++j)
            {
                Vector3 point = V(s * (.101f + .203f * j), .941f + .361f * Sin(j * 1.94f), -.061f * j);
                p.Sleeve(Lime, Fern, V(), point, .057f, .031f, 1, 6);
                p.Blade(point * .2f, point + V(s * .351f, .013f), V(.133f, -.106f), V(0, 0, -.161f), Fern, Pool);
                if (j % 2 == 1) p.Sleeve(Kraft, Gold, point * .918f, point * 1.23f, .085f, .07f);
            }
            horns[i] = p.Print(mask, "Reed crown", V(s * 1.121f, .558f, .329f));
        }
        p.Sleeve(Violet, Deep, V(-1.71f), V(1.71f), .472f, .472f, 1, 24);
        Vector3 Roll(float angle, float x, float shift)
        {
            float r = .079f + .0237f * angle + shift;
            return V(x, Sin(angle) * r, Cos(angle) * r);
        }
        for (int j = 0; j < 56; ++j)
        {
            float a = j * .34f, b = a + .344f;
            for (int s = -1; s <= 1; s += 2)
            {
                float x = s * 1.736f;
                p.Fold(Core, Roll(a, x, 0), Roll(b, x, 0), Roll(b, x, .064f), Roll(a, x, .064f));
            }
            if (j >= 38)
                p.Fold(j % 7 == 0 ? Foam : j % 2 == 0 ? "548dad" : "396b9e",
                    Roll(a, -1.733f, .053f), Roll(a, 1.733f, .053f),
                    Roll(b, 1.733f, .053f), Roll(b, -1.733f, .053f));
        }
        for (int s = -1; s <= 1; s += 2)
            p.Sleeve(Aqua, Tide, V(1.397f * s), V(1.501f * s), .581f, .581f, 1, 23);
        spine = p.Print(body, "Rolled spine", V(0, 2.338f, .113f));
        p.Seal(Orange, Kraft, V(0, 0, .032f), .482f, .482f, .102f, 8);
        for (int s = -1; s <= 1; s += 2)
            p.Blade(V(0, -.181f, -.083f), V(.541f * s, .241f), V(.08f * s, -.161f), V(0, 0, -.162f), Lemon, Gold);
        mark = p.Print(body, "Back crease", V(0, 2.38f, -.558f), "Gold", .36f);
        for (int i = 0; i < tail.Length; ++i)
        {
            float r = .551f - .06f * i;
            p.Sleeve(Tide, Violet, V(), V(.723f), r, r - .06f, 1, 12);
            p.Blade(V(), V(.546f, r + .614f), V(.274f), V(0, 0, -.169f), Aqua, Pool);
            if (i == tail.Length - 1)
                for (int s = -1; s <= 1; s += 2)
                    p.Blade(V(.224f), V(1.218f, .443f * s), V(.098f, .392f), V(0, 0, -.243f), Pool, Deep, true);
            tail[i] = p.Print(body, "Scored tail");
        }
        for (int i = 0; i < wake.Length; ++i)
        {
            for (int j = 0; j < 18; ++j)
            {
                float a = j * Tau / 18, b = a + .296f;
                Vector3 x = V(2.21f * Cos(a), 0, 1.78f * Sin(a)), y = V(2.21f * Cos(b), 0, 1.78f * Sin(b));
                Vector3 peak = .528f * (x + y) + V(0, .218f + .111f * Sin(i + 4 * j));
                p.Fold(j % 2 == 0 ? Aqua : Foam, x, peak, y);
                p.Fold(Tide, x * .941f, y * .941f, peak);
            }
            wake[i] = p.Print(root, "Folded swell", stock: "Cellophane");
        }
        for (int i = 0; i < spray.Length; ++i)
        {
            StoryFigure.Drop(p, .162f + .048f * Sin(i * 3.1f));
            spray[i] = p.Print(root, "Spray");
        }
        for (int i = 0; i < family.Length; ++i)
        {
            family[i] = Object.Instantiate(campus.swans[i], root, false);
            p.PoolRing(Foam, V(), .831f, .37f, .043f, .212f, 5.812f);
            rings[i] = p.Print(root, "Swan wake", stock: "Cellophane");
        }

        wick = stage.Point(0, false) + V(-1.319f, 1.594f, 1.55f);
        p.Sleeve(Umber, Brown, wick - V(0, 1.562f), wick + V(0, .738f), .094f, .058f, 1, 8);
        p.Sleeve(Red, Ember, wick - V(0, .416f), wick + V(0, .287f), .426f, .447f, 1, 12);
        for (int s = -1; s <= 1; s += 2)
        {
            Vector3 at = wick + V(0, s * .382f - .054f);
            p.Sleeve(Core, Gold, at, at + V(0, .067f), .486f, .465f, 1, 12);
        }
        p.Sleeve(Red, Brown, wick + V(0, .384f), wick + V(0, .653f), .662f, .129f, 1, 7);
        lantern = p.Print(root, "Shore lantern");
        light = lantern.GetComponent<MeshRenderer>();
        p.Sleeve(Lemon, Gold, wick - V(0, .312f), wick + V(0, .213f), .463f, .463f, 1, 12);
        p.PoolRing(Lemon, wick - V(0, 1.737f), .911f, .344f, .075f);
        lampGlow = p.Print(root, "Lit window", glow: 1);
        for (int i = 0; i < reflections.Length; i++)
        {
            p.PoolRing(Lemon, V(), 1, .593f, .067f, .461f + i * 2.11f, 2.33f, 16);
            p.PoolRing(Gold, V(), .973f, .557f, .041f, 3.33f + i * 2.11f, 2.16f, 16);
            reflections[i] = p.Print(root, "Lamplight on the lake",
                V(wick.x, StagePage.Water + .051f + i * .004f, wick.z), "Cellophane", .49f);
        }
        curtain = stage.Point(1, true) + V(-.641f, 0, .346f);
        wall = Group(root, title: "Water curtain");
        for (int i = 0; i < reeds.Length; ++i)
        {
            float x = (i - 4) * .351f;
            float height = 1.641f + .471f * Cos(x * 1.98f);
            p.Panel(i % 2 == 0 ? Pool : Foam, Aqua, V(0, 0, .068f), V(-.191f), V(.191f), V(.232f, height), V(-.169f, height + .21f));
            p.Blade(V(-.123f, height - .161f), V(.086f, height + .369f), V(.121f), V(0, 0, -.053f), Foam, Aqua);
            reeds[i] = p.Print(wall, "Water pleat", V(x, 0, x * .423f), "Cellophane");
        }
        wall.localPosition = curtain;

        // Only the miniature is posed. The original double-oared skiff, including
        // its mesh buffers and the host's saved fold angles, stays untouched.
        skiff = Object.Instantiate(campus.boat, root, false);
        skiff.name = "Lantern ferry";
        skiff.gameObject.SetActive(true);
        skiff.localScale = Vector3.one * .43f;
        foreach (var filter in skiff.GetComponentsInChildren<MeshFilter>(true))
            if (filter.sharedMesh && filter.sharedMesh.name.StartsWith("Bellows "))
                filter.gameObject.SetActive(false);
        for (int i = -1; i <= 1; i += 2)
        {
            var bow = skiff.Find("Bow" + i);
            bow.localEulerAngles = V(0, 0, i * 36);
            skiff.Find("Gunwale" + i).localEulerAngles = V(-i * 64);
            skiff.Find("Oar" + i).gameObject.SetActive(false);
            skiff.Find("SkiffWake" + i).gameObject.SetActive(false);
            for (int j = -1; j <= 1; j += 2)
            {
                var side = skiff.Find("Gunwale" + j);
                Vector3 a = V(i * 1.38f, .02f, j * .48f);
                Vector3 b = bow.localPosition + bow.localRotation * V(i * 1.058f);
                Vector3 c = side.localPosition + side.localRotation * V(i * 1.633f, 0, j * .541f);
                p.Panel(Cream, Core, V(0, -.021f), a, b, c);
            }
        }
        p.Sleeve(Brown, Umber, V(), V(0, .661f), .114f, .078f);
        p.Print(skiff, "Folded prow");
        p.Sleeve(Orange, Gold, V(0, .558f), V(0, 1.101f), .367f, .296f, 1, 8);
        p.Sleeve(Lemon, Core, V(0, 1.101f), V(0, 1.335f), .34f, .069f, 1, 8);
        navigationLight = p.Print(skiff, "Beacon", glow: .94f);
        p.PoolRing(Foam, V(), 1.197f, .436f, .055f);
        p.PoolRing(Aqua, V(0, -.013f), 1.358f, .546f, .038f);
        bowWave = p.Print(root, "Lifting ripple", stock: "Cellophane");
    }

    public void Frame(TandemScene s)
    {
        float t = s.time;
        float entrance = SmoothStep(0, 1, t / stage.book.entryTime);
        float dive = s.beat == 2 ? SmoothStep(0, 1, s.beatTime / stage.book.warm) * (1 - s.primed) : 0;
        float sink = 4.45f * (1 - entrance + SmoothStep(0, 1, s.exit)) + 2.493f * dive;
        float surge = s.beat == 1 ? s.danger : 0;
        body.localPosition = s.beast + V(0, -.129f - sink + .122f * Sin(2.88f * t), -.26f * surge);
        body.localRotation = Quaternion.Euler(4 * Sin(t * 2.4f) - 13 * surge, -13 + 11 * Sin(t * 1.193f), 4 * Cos(t * 2.47f));
        Show(body, s.exit < 1);
        mask.localEulerAngles = V(8 - 7 * surge, 9 * Sin(t * 1.711f), 2 * Cos(t * 2.11f));
        eyes.localScale = V(1, Clamp(Abs(Repeat(t, 4.1f) - 1.742f) * 9, .056f, 1), 1);
        spine.localEulerAngles = V(23 * Sin(t * 1.23f) + 182 * dive, 0, 0);
        jaw.localScale = V(1 + surge, 1 + 2 * surge, 1);
        float dry = s.beat == 2 ? s.progress : s.beat > 2 ? 1 : 0;
        Show(mark, dry > .033f);
        mark.localScale = Vector3.one * SmoothStep(.2f, 1.16f, dry);
        mark.localEulerAngles = V(9, 0, 7 * Sin(t * 3.19f));
        Tint(paperSkin, Color.Lerp(Dye("74b6c2"), Color.white, dry));
        for (int i = 0; i < 2; ++i)
        {
            int side = i * 2 - 1;
            float angle = Sin(t * 4 + i);
            flippers[i].localEulerAngles = V(0, -side * 7, side * (21 * angle - 23 * dive));
            whiskers[i].localEulerAngles = V(0, 16 * Cos(t * 3), side * 13 * angle);
            horns[i].localEulerAngles = V(12 * angle, 6, side * (5 + 6 * angle));
        }
        Vector3 end = V(1.285f, .461f, .35f);
        for (int i = 0; i < tail.Length; ++i)
        {
            var joint = tail[i];
            joint.localPosition = end;
            joint.localEulerAngles = V(0, 44 * Sin(t * 3.59f - i * .67f), 21 * Sin(t * 3.59f - i * .64f) + i * 3);
            end += joint.localRotation * V(.689f);
        }
        for (int i = 0; i < wake.Length; ++i)
        {
            float phase = Repeat(t * .572f + i / (float)wake.Length, 1);
            float amp = (1 - phase) * (1.027f + 1.18f * surge) * (1 - s.exit);
            var ring = wake[i];
            ring.localPosition = s.beast + V(0, StagePage.Water + .037f + i * .003f);
            ring.localScale = V(.894f + 1.633f * phase, .151f + amp, .668f + 1.067f * phase);
            Show(ring, amp > .107f);
        }
        bool shield = s.shield && s.beat == 1;
        Show(wall, shield);
        for (int i = 0; i < reeds.Length; ++i)
        {
            reeds[i].localEulerAngles = V(0, (i % 2 == 0 ? -1 : 1) * 29, 3 * Sin(t * 5 + i));
            reeds[i].localScale = V(1, 1 + .09f * Sin(t * 7 + i), 1);
        }
        Vector3 nozzle = body.localPosition + body.localRotation * V(0, .982f, -1.378f);
        Vector3 splash = shield ? curtain + V(0, 1.38f) : s.fire + V(0, .611f);
        float pulse = SmoothStep(0, 1, surge / stage.book.sprayAt);
        for (int i = 0; i < spray.Length; ++i)
        {
            float u = Repeat(t * 1.343f + i * .481f, 1);
            Show(spray[i], surge > .024f && u < pulse);
            Vector3 drop = Vector3.Lerp(nozzle, splash, u) +
                V(Sin(i * 2.291f) * .45f * u, 4 * u * (1 - u) * (.981f + .38f * Cos(i)), .2f * Cos(i));
            if (shield && u > .795f) drop += V(.71f * Sin(i), .722f, .488f) * InverseLerp(.795f, 1, u);
            spray[i].localPosition = drop;
            spray[i].localEulerAngles = V(28 + 103 * u, 0, 49 * Sin(t + i));
        }
        float lit = s.beat == 0 ? s.primed : 1;
        Tint(light, Color.Lerp(Dye("7b718e"), Color.white, lit));
        Show(lampGlow, lit > .154f);
        for (int i = 0; i < reflections.Length; ++i)
        {
            float life = Repeat(i / 3f + t * .53f, 1);
            Show(reflections[i], lit > .154f && life < .947f);
            reflections[i].localScale = Vector3.one * (.592f + life * (1 + .39f * lit));
        }
        FireTarget = s.beat == 0 ? wick : body.localPosition + V(0, 2.31f, -.46f);
        bool filling = s.pouring && (s.water - s.waterGoal).sqrMagnitude <= stage.book.radius * stage.book.radius;
        if (t < lastFrame) ballast = 0;
        ballast = MoveTowards(ballast, filling ? 1 : 0, (t - Min(t, lastFrame)) / stage.book.wetDelay);
        lastFrame = t;
        float floating = s.beat == 0 ? Lerp(s.progress, 1, .43f * ballast) : 1;
        float lift = .247f * floating;
        float swell = .09f * Sin(t * 3.17f) * floating;
        skiff.localPosition = V(.937f - .948f * floating, StagePage.Water - .088f + lift + swell,
            .367f + .392f * floating + .087f * Cos(1.84f * t));
        skiff.localRotation = Quaternion.Euler(5 * Cos(t * 2.19f), -16 + 14 * Sin(t), 3 * Sin(2 * t));
        Show(navigationLight, lit > .528f);
        bowWave.localPosition = skiff.localPosition - V(0, lift * .55f + swell * .47f - .047f);
        bowWave.localScale = Vector3.one * (.887f + .257f * floating + swell);
        WaterTarget = s.beat switch
        {
            0 => skiff.localPosition + V(.63f, 0),
            1 => curtain + V(0, 1.08f),
            _ => body.localPosition + V(1.584f, .434f, -.161f)
        };
        for (int i = 0; i < family.Length; ++i)
        {
            float reveal = SmoothStep(0, 1, InverseLerp(.37f, 1, s.exit));
            Show(family[i], reveal > .001f);
            Show(rings[i], reveal > .001f);
            float side = i == 0 || i == 2 ? -1 : 1;
            float arrival = (1 - reveal) * 5.43f;
            float drift = .75f * Sin(.83f * t + i);
            float x = i < 2 ? side * (2.55f + arrival) + drift : (i - 3) * (1.104f + arrival) + .221f * drift;
            Vector3 q = V(x, StagePage.Water, (i < 2 ? 3.34f : 2.11f) + .179f * Cos(t + i));
            family[i].localPosition = q + V(0, .033f * Sin(3 * t + i));
            family[i].localRotation = Quaternion.Euler(4 * Sin(t * 1.91f + i), side < 0 ? 14 : 161, 2 * Cos(t + i));
            rings[i].localPosition = q + V(0, .031f);
            rings[i].localScale = Vector3.one * ((i < 2 ? 1.1f : .681f) + .093f * drift);
        }
    }
}
