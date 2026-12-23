using System;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;
using Object = UnityEngine.Object;

interface ITandemTableau
{
    Vector3 FireTarget { get; }
    Vector3 WaterTarget { get; }
    void Frame(TandemScene s);
}

internal sealed class TandemArt : IDisposable
{
    readonly ExploreWalkerPaper stock = new();
    readonly Transform root;
    readonly Campus campus;
    readonly TandemBook book;
    readonly PaperArc sparks, rain;
    readonly Transform cord;
    StoryFigure fire, water;
    ITandemTableau scene;
    int current = -1;

    public TandemArt(Transform parent, Campus campus)
    {
        this.campus = campus;
        book = TandemBook.Read();
        root = Group(parent, title: "Fold-out theatre");
        sparks = new PaperArc(stock, root, false);
        rain = new PaperArc(stock, root, true);
        stock.Sleeve(Gold, Core, V(), V(0, 1), .037f, .037f, 1, 6);
        for (int k = 0; k < 8; k++)
        {
            float start = .125f * k;
            stock.Sleeve(k % 2 == 0 ? Red : Teal, Lemon, V(0, start), V(0, start + .045f), .05f, .05f, 1, 6);
        }
        cord = stock.Print(root, "Rescue ribbon", glow: .39f);
    }

    void Open(TandemScene s)
    {
        current = s.chapter;
        var stage = new StagePage(stock, root, book, s.chapter);
        scene = s.chapter switch
        {
            0 => new GatePaper(stock, root, stage),
            1 => new InkLeviathan(stock, root, stage, campus),
            2 => new AutumnGuardian(stock, root, stage),
            3 => new SunBeetle(stock, root, stage),
            _ => throw new ArgumentOutOfRangeException(nameof(s.chapter))
        };
    }

    void Cast(ref StoryFigure figure, int skin, bool bowl, int outfit)
    {
        if (figure != null && figure.skin == skin && figure.outfit == outfit) return;
        figure?.Dispose();
        figure = new StoryFigure(root, campus, skin, bowl, outfit);
    }

    static float Scorch(TandemScene s, int kind) => kind == 1 ? 1 - s.rescue : 0;
    static float Soak(TandemScene s, int kind) => kind == 2 || s.chapter == 1 && kind == 3 ? 1 - s.rescue : 0;
    static Vector3 Supported(TandemScene s, Vector3 point, int kind) => s.chapter == 1 && kind == 3
        ? point + V(0, (-.431f + .071f * Sin(s.time * 3.2f)) * (1 - s.rescue)) : point;

    public void Draw(TandemScene s)
    {
        if (current < 0) Open(s);
        if (s.chapter != current) throw new InvalidOperationException("Open a new stage when the page turns.");
        Cast(ref fire, s.fireSkin, false, s.fireGear);
        Cast(ref water, s.waterSkin, true, s.waterGear);
        fire.Pose(Supported(s, s.fire, s.fireHurt), s.fireDir, s.fireWalk, s.fireAir, s.firing || s.firePress ? 1 : 0,
            Scorch(s, s.fireHurt), Soak(s, s.fireHurt), s.rescuing);
        water.Pose(Supported(s, s.water, s.waterHurt), s.waterDir, s.waterWalk, s.waterAir, s.pouring || s.waterPress ? 1 : 0,
            Scorch(s, s.waterHurt), Soak(s, s.waterHurt), s.rescuing);
        scene.Frame(s);
        Show(cord, s.rescuing);
        if (s.rescuing)
        {
            Vector3 d = water.Tip - fire.Tip;
            cord.localPosition = fire.Tip;
            cord.localRotation = Quaternion.FromToRotation(Vector3.up, d);
            cord.localScale = V(1, d.magnitude, 1);
        }
        Vector3 warm = scene.FireTarget, cool = scene.WaterTarget;
        bool drying = s.rescuing && s.waterHurt == 2;
        bool dousing = s.rescuing && s.fireHurt == 1;
        if (drying) warm = s.water + V(0, .7f);
        else if ((s.fire - s.fireGoal).sqrMagnitude > book.radius * book.radius)
            warm = fire.Tip + V(0, .89f);
        if (dousing) cool = s.fire + V(0, .7f);
        else if ((s.water - s.waterGoal).sqrMagnitude > book.radius * book.radius)
            cool = water.Tip + V(0, .44f, .29f);
        sparks.Draw(s.time, fire.Tip, warm, s.firing || drying);
        rain.Draw(s.time, water.Tip, cool, s.pouring || dousing);
    }

    public void Dispose()
    {
        fire?.Dispose();
        water?.Dispose();
        stock.Dispose();
        if (root) Object.Destroy(root.gameObject);
    }
}

internal sealed class PaperArc
{
    readonly bool ink;
    readonly Transform cloud;
    readonly Transform[] flakes;

    internal PaperArc(ExploreWalkerPaper p, Transform parent, bool ink)
    {
        this.ink = ink;
        cloud = Group(parent, title: ink ? "Drops from the bowl" : "Warm flecks");
        flakes = new Transform[ink ? 13 : 19];
        for (int i = 0; i < flakes.Length; i++)
        {
            if (ink) StoryFigure.Drop(p, .117f);
            else
                p.Blade(V(0, -.107f), V(0, .128f), V(.077f), V(0, 0, -.072f),
                    i % 2 == 0 ? Gold : Orange, i % 3 == 0 ? Lemon : Ember);
            flakes[i] = p.Print(cloud, ink ? "Ink" : "Spark", glow: ink ? 0 : i % 2 == 0 ? .8f : .21f);
        }
    }

    internal void Draw(float time, Vector3 a, Vector3 b, bool active)
    {
        Show(cloud, active);
        if (!active) return;
        for (int i = 0; i < flakes.Length; i++)
        {
            float u = Repeat(time * (ink ? 1.49f : 1.06f) + i / (float)flakes.Length, 1);
            float phase = i * 2.391f + time * 3;
            float lift = 4 * u * (1 - u), drift = (ink ? .137f : .26f) * lift;
            var flake = flakes[i];
            flake.localPosition = Vector3.Lerp(a, b, u) +
                V(drift * Cos(phase), lift * ((ink ? .97f : .56f) + .17f * Sin(phase)), drift * Sin(phase));
            flake.localEulerAngles = V(ink ? u * 135 - 36 : phase * 40, 7 * Sin(phase), 44 * Sin(phase));
            flake.localScale = Vector3.one * (.61f + .44f * Sin(i * 2.4f) + .33f * lift);
        }
    }
}
