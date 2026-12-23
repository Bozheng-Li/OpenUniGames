using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;

internal sealed class GatePaper : ITandemTableau
{
    const int Panels = 5;
    const float Width = .611f;
    readonly Transform[,] leaves = new Transform[2, Panels];
    readonly MeshRenderer[,] fibres = new MeshRenderer[2, Panels];
    readonly Transform[] beads = new Transform[13], brown = new Transform[8];
    readonly Transform[] tags = new Transform[2];
    readonly StagePage stage;
    readonly Transform score;
    public Vector3 FireTarget => stage.Centre + V(-1.24f, 1.35f, -.21f);
    public Vector3 WaterTarget => stage.Centre + V(1.43f, 1.91f, -.21f);

    public GatePaper(ExploreWalkerPaper p, Transform root, StagePage stage)
    {
        this.stage = stage;
        Vector3 centre = stage.Centre;
        float span = Width * Panels;
        for (int i = 0; i < 2; ++i)
        {
            int s = i == 0 ? -1 : 1;
            Vector3 post = centre + V((span + .143f) * s);
            p.Sleeve(Umber, Brown, post, post + V(0, 3.4f), .168f, .131f, 1, 8);
            for (int j = 0; j < 5; ++j)
                p.Sleeve(j == 2 ? Red : Ochre, Gold, post + V(0, 2.993f + j * .092f), post + V(0, 3.038f + j * .092f), .19f, .196f);
            p.Sleeve(Core, Kraft, post, post + V(0, .293f), .314f, .224f);
            p.Blade(post + V(0, 3.18f), post + V(.977f * s, 3.698f, .27f), V(.08f * s, .23f), V(0, .03f, -.31f), Cream, Red);
            p.Print(root, "Pressed side post");
            for (int j = 0; j < Panels; ++j)
            {
                float w = -s * Width, nominal = 3.12f;
                float h = nominal - j * .092f;
                float baseY = .126f + .071f * Sin(j * 4 + i);
                p.Panel(j % 2 == 0 ? "f9deb2" : "ffeece", Core, V(0, 0, .082f), V(0, baseY),
                    V(0, h), V(w, h - .092f), V(w, .126f + .071f * Sin((j + 1) * 4 + i)));
                p.Fold("aad6c6", V(0, .463f, -.006f), V(0, .7f + .121f * Cos(j), -.006f),
                    V(w, .7f + .121f * Cos(j + 1), -.006f), V(w, .463f, -.006f));
                p.Fold("79afac", V(0, .351f, -.013f), V(0, .539f, -.013f), V(w, .539f, -.013f), V(w, .351f, -.013f));
                p.Fold(Blue, V(0, h - .24f, -.012f), V(0, h - .18f, -.012f),
                    V(w, h - .272f, -.012f), V(w, h - .332f, -.012f));
                Vector3 a = V(0, 2.27f - j * .201f, -.016f);
                Vector3 b = a + V(w, -.201f);
                p.Fold(i == 0 ? Red : Teal, a, b, b + V(0, -.209f), a + V(0, -.191f));
                p.Fold(i == 0 ? Orange : Pool, a + V(0, -.213f), b + V(0, -.227f), b + V(0, -.387f));
                p.Sleeve(Gold, Lemon, V(w * .51f, h - .102f, -.061f), V(w * .51f, h - .102f, -.023f), .053f, .053f, 1, 7);
                var hinge = p.Print(root, "Damp accordion", stock: "Washi");
                leaves[i, j] = hinge;
                fibres[i, j] = hinge.GetComponent<MeshRenderer>();
            }
            p.Panel(i == 0 ? Red : Teal, Core, V(0, 0, .051f), V(-.195f, .318f), V(.195f, .318f),
                V(.195f, -.219f), V(0, -.331f), V(-.195f, -.219f));
            p.Oval(Gold, 0, .212f, -.014f, .051f, .051f);
            p.Blade(V(0, -.188f, -.031f), V(0, .123f, -.031f), V(.118f), V(0, 0, -.043f), Lemon, Cream);
            tags[i] = p.Print(leaves[i, Panels - 1], "Pull tab", V(-s * Width * .574f, 1.392f, -.061f));
        }
        for (int i = 0; i < beads.Length; ++i)
        {
            StoryFigure.Drop(p, .057f + .024f * Cos(i));
            beads[i] = p.Print(leaves[i % 2, i % Panels], "Damp bead");
        }
        for (int i = 0; i < brown.Length; ++i)
        {
            p.Panel("935228", Ink, V(0, 0, .034f), V(), V(-.278f, .064f, -.066f),
                V(-.221f, .187f, -.093f), V(.032f, .177f));
            StoryFigure.Flame(p, .218f, V(-.197f, .121f, -.122f));
            brown[i] = p.Print(leaves[0, 3], "Curling singe", V(.138f, .233f + i * .241f, -.087f));
        }
        for (int i = 0; i < 14; ++i)
        {
            float t = i * .362f;
            p.Plank(Cream, Kraft, V(0, .025f, t), .228f + .087f * Sin(i), .224f, .028f);
            p.Plank(Gold, Kraft, V(0, .032f, t), .091f, .131f, .011f);
        }
        score = p.Print(root, "Golden path", centre, "Gold");
    }

    public void Frame(TandemScene s)
    {
        float rise = SmoothStep(0, 1, s.time / stage.book.entryTime);
        float dampness = s.beat == 0 ? s.progress : s.beat == 1 ? 1 - s.progress : 0;
        float opening = s.beat == 2 ? SmoothStep(0, 1, s.progress) : 0;
        for (int i = 0; i < 2; ++i)
        {
            float side = i == 0 ? -1 : 1;
            Vector3 at = stage.Centre + V(side * Width * Panels);
            for (int j = 0; j < Panels; ++j)
            {
                float damp = SmoothStep(0, 1, dampness * 2 - .187f * (i == 0 ? Panels - j : j));
                float flap = 2.291f + damp * 6 * Sin(s.time * 3 - j);
                float fold = Lerp(flap, 81f, opening) * (j % 2 == 0 ? -side : side);
                var leaf = leaves[i, j];
                leaf.localPosition = at;
                leaf.localRotation = Quaternion.Euler(0, fold, 0) * Quaternion.Euler(88 * (1 - rise), 0, side * damp * 1.813f);
                at += leaf.localRotation * V(-side * Width);
                Tint(fibres[i, j], Color.Lerp(Color.white, Dye("73a59f"), damp));
            }
            tags[i].localEulerAngles = V(0, 0, side * (2.4f * Sin(s.time * 4) + 27 * Sin(opening * PI)));
        }
        for (int i = 0; i < beads.Length; ++i)
        {
            float life = Repeat(i * .433f + s.time * .558f, 1);
            Show(beads[i], dampness > .019f);
            beads[i].localScale = Vector3.one * dampness;
            beads[i].localPosition = V((i % 2 == 0 ? 1 : -1) * (.28f + .12f * Sin(i)), 2.41f - life * life * 2.33f, -.116f);
        }
        for (int i = 0; i < brown.Length; ++i)
        {
            Show(brown[i], s.danger * brown.Length > i);
            brown[i].localEulerAngles = V(0, -42 * s.danger + 4 * Sin(s.time * 12));
        }
        Show(score, opening > .1f);
        score.localScale = V(1, 1, Max(.001f, opening));
    }
}
