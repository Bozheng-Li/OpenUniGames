using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using Site = ExploreLayout.Point;

internal sealed partial class ExploreStreets
{
    const string Sand = "edcc9d", SandLight = "ffefce", Chestnut = "a35438";
    const string Eaves = "395665", Jade = "599993", WaterGlass = "315568";

    static void Common(ExplorePress b, Site site)
    {
        switch (site.form)
        {
            case "northgate": case "eastgate": Gate(b, site); break;
            case "forum": Forum(b, site); break;
            case "garden": Pavilion(b); break;
            case "moon": Shore(b); break;
        }
    }

    static void Gate(ExplorePress b, Site site)
    {
        bool north = site.form == "northgate";
        if (!north) b.Root.localRotation = Quaternion.Euler(0, 90, 0);
        float w = north ? 2.05f : 1.76f;
        float d = north ? 1.85f : 2.2f;
        float inset = north ? 3.56f : 3.58f;
        foreach (float s in new[] { -1, 1 })
        {
            float x = s * inset;
            b.Box(x, .19f, 0, w, .37f, d, Chestnut);
            b.Box(x, .46f, 0, w - .024f, .43f, d - .02f, Sand);
            b.Box(x, .67f, 0, w + .035f, .096f, d + .03f, SandLight);
            b.Box(x, 1.025f, 0, w - .121f, .65f, d - .15f, WaterGlass);
            foreach (float r in new[] { -1, 1 })
            {
                b.Glow(x, 1.01f, r * (d * .5f - .071f), w - .37f, .49f, .032f, "5a8f9c");
                b.Glow(x + r * (w * .5f - .06f), 1.03f, 0, .024f, .53f, d - .42f, "3d7889");
                for (int bay = -2; bay <= 2; bay++)
                {
                    float mullion = Abs(bay) == 2 ? .162f : .038f;
                    b.Box(x + bay * (w - .167f) / 4, 1.09f, r * (d - .168f) / 2, mullion, .9f, .17f, SandLight);
                    if (Abs(bay) < 2)
                        b.Box(x + r * (w - .125f) / 2, 1.07f, bay * d * .203f, .07f, .78f, .047f, SandLight);
                }
            }
            b.Box(x, 1.48f, 0, w + .075f, .26f, d + .1f, SandLight);
            b.Box(x, 1.65f, 0, w + .334f, .157f, d + .355f, north ? Chestnut : Eaves);
            b.Box(x, 1.745f, 0, w + .254f, .066f, d + .277f, Sand);
            b.Box(x, 1.816f, 0, w + .192f, .096f, d + .235f, north ? "c67a4c" : Jade);
            float column = s * (inset - w * .5f + .18f);
            for (int i = 0; i < 8; i++)
                b.Box(column, 1.105f, 0, .44f, 2.167f, .357f, SandLight, 22.5f * i);
            b.Box(column, .14f, 0, .516f, .276f, .509f, Chestnut);
            b.Box(column, 2.089f, 0, .628f, .221f, .73f, Sand);
            b.Box(column, 2.273f, 0, .875f, .181f, 1.044f, SandLight);
        }

        Vector3 Join(float u) => V(3.17f * u, north ? 2.923f - .612f * u * u : 2.438f, 0);
        int pieces = north ? 18 : 12;
        for (int i = 0; i < pieces; i++)
        {
            var a = Join(i * 2f / pieces - 1);
            var c = Join((i + 1) * 2f / pieces - 1);
            b.Beam(a, c, .368f, 1.075f, SandLight);
            b.Beam(a + V(0, .241f), c + V(0, .241f), .133f, 1.247f, north ? Chestnut : Eaves);
            b.Beam(a + V(0, .344f), c + V(0, .344f), .056f, 1.298f, Sand);
            b.Box(a.x, a.y - .232f, 0, .112f, .104f, 1.123f, north ? Chestnut : Jade);
        }
        b.Sign(site.sign, Join(0) + V(0, -.106f, -.643f), north ? 2.766f : 1.8f, .634f);
    }

    static void Forum(ExplorePress b, Site site)
    {
        var centre = V(0, 0, -.04f);
        Disc(b, centre, .0208f, 3.226f, 2.74f, "bc704e", 48);
        Disc(b, centre, .022f, 3.141f, 2.649f, "ecd099", 48);
        Disc(b, centre, .023f, 2.412f, 2.071f, "a96748", 48);
        Disc(b, centre, .024f, 2.355f, 2.016f, "eab576", 48);
        for (int i = 0; i < 16; i++)
        {
            float a = i * PI / 8;
            var step = V(Sin(a) * 2.29f, .025f, Cos(a) * 1.98f);
            var wing = V(.25f * Cos(a), 0, -.22f * Sin(a));
            b.Tri(centre + V(0, .025f), centre + step - wing, centre + step + wing, i % 2 == 0 ? Sand : SandLight);
        }
        Disc(b, centre, .026f, .92f, .811f, Chestnut, 24);
        Disc(b, centre, .027f, .834f, .762f, SandLight, 24);
        const float span = 1.63f, z = 1.21f;
        foreach (float s in new[] { -1, 1 })
        {
            for (int i = 0; i < 10; i++)
            {
                float x = span * s;
                b.Box(x, .118f + i * .181f, z, .728f, .182f, .688f, i % 2 == 0 ? Chestnut : "b3653d");
                b.Box(x, .194f + i * .181f, z, .739f, .014f, .701f, Sand);
                b.Box(x + (i % 2 == 0 ? .11f : -.091f), .113f + i * .181f, z - .347f, .011f, .166f, .015f, Sand);
            }
            b.Box(span * s, .112f, z, .89f, .192f, .91f, "814d38");
            b.Box(span * s, 1.871f, z, .888f, .125f, .845f, SandLight);
        }
        Vector3 Arch(float i, float depth = 0) => V(Cos(i * PI / 22) * span, 1.96f + Sin(i * PI / 22) * 1.17f, z + depth);
        for (int j = 0; j < 22; j++)
        {
            var a = Arch(j);
            var c = Arch(j + 1.015f);
            b.Beam(a, c, .738f, .686f, j % 2 == 0 ? "b75f39" : "a95234");
            b.Beam(a, Arch(j + .047f), .737f, .703f, Sand);
            b.Beam(a + V(0, .307f), c + V(0, .307f), .14f, .844f, SandLight);
            b.Beam(a + V(0, .395f), c + V(0, .395f), .097f, .945f, Chestnut);
        }
        b.Sign(site.sign, V(0, 3.039f, z - .47f), 2.014f, .581f);
    }

    static void Pavilion(ExplorePress b)
    {
        foreach (float x in new[] { -.91f, .91f })
        foreach (float z in new[] { -.78f, .78f })
        {
            b.Box(x, 1.056f, z, .141f, 2.077f, .14f, "91442e");
            b.Box(x, .185f, z, .198f, .319f, .196f, SandLight);
            for (int i = 0; i < 3; ++i)
                b.Box(x, 1.691f + .125f * i, z, .24f + i * .191f, .088f, .348f + .125f * i, i == 1 ? Eaves : Sand);
            b.Beam(V(x, 1.315f, z), V(x / 2, 1.867f, z), .077f, .11f, Chestnut);
        }
        foreach (float s in new[] { -1, 1 })
        {
            b.Box(0, 1.971f, s * .78f, 2.365f, .23f, .211f, "894025");
            b.Box(.91f * s, 1.972f, 0, .21f, .232f, 2.178f, Chestnut);
        }
        for (int k = 0; k < 2; k++)
        {
            float radius = k == 0 ? 1.42f : .881f;
            float low = 2.092f + k * .464f;
            Vector3 Tip(float n, float scale) =>
                V(Cos(n * PI / 4) * scale * radius, low + (n % 2 == 0 ? 0 : .207f), Sin(n * PI / 4) * radius * scale * .87f);
            for (int i = 0; i < 8; i++)
            {
                var a = Tip(i, i % 2 == 0 ? 1 : 1.49f);
                var c = Tip(i + 1, i % 2 == 0 ? 1.49f : 1);
                var p = V(0, low + .789f);
                b.Tri(p, c, a, i % 2 == 0 ? Eaves : "4f736f");
                b.Beam(a, c, .066f, .098f, Jade);
                b.Beam(a, p, .055f, .077f, Sand);
            }
        }
        b.Box(0, 3.365f, 0, .147f, .256f, .149f, Gold, 45);
        for (int j = 0; j < 24; j++)
        {
            Vector3 Rim(float n) => V(Cos(n * PI / 12) * .834f, .89f + Sin(n * PI / 12) * .832f, .773f);
            b.Beam(Rim(j), Rim(j + 1.07f), .078f, .081f, SandLight);
        }
        for (int k = 0; k < 6; k++) Reeds(b, -1.25f - .26f * k, .75f - .148f * k, k);
        for (int k = 0; k < 5; k++) Reeds(b, 2.1f - .199f * k, -.965f + .112f * k, k + 4);
    }

    static void Shore(ExplorePress b)
    {
        for (int k = 0; k < 7; k++) Reeds(b, -2.24f + .221f * k, .32f + Sin(k * .8f) * .194f, k);
        for (int k = 0; k < 4; k++) Reeds(b, 1.62f + .28f * k, .23f - .23f * k, k);
    }

    static void Reeds(ExplorePress b, float x, float z, int n)
    {
        var stem = b.Prop(V(x, .048f, z), -37 + 14 * n);
        for (int i = 0; i < 5; i++)
        {
            float y = .436f + Sin(3.4f * i + n) * .207f;
            var a = V(.038f * (i - 2));
            var c = V(.119f * (i - 2), y, .08f * Cos(n + 5 * i));
            var hub = Vector3.Lerp(a, c, .57f) + V(0, .089f);
            stem.Tri(a, hub - V(.056f), c, i % 2 == 0 ? "899e48" : "497b59");
            stem.Tri(a, c, hub + V(.039f), i % 2 == 0 ? "a4b346" : "719143");
            if (i != 2 && i != n % 5) continue;
            stem.Beam(a, c + V(0, .172f), .015f, .017f, "7a8b3f");
            stem.Beam(c + V(0, .076f), c + V(.031f, .275f), .052f, .049f, "ca8248");
        }
    }
}
