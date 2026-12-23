using UnityEngine;
using static UnityEngine.Mathf;

internal static partial class ExploreCourts
{
    const string Plaster = "EEDBBD", Limestone = "D5B58E", Reveal = "AA866B";
    const string PoolBlue = "538EAA", SeaGlass = "8DC4C6", Slate = "315F7C";
    const float Cornice = 2.927f, Roof = 3.045f;

    static void Pool(ExplorePress b, ExploreLayout.Point site)
    {
        b.Box(0, .076f, 0, site.width, .128f, site.depth, Limestone);
        b.Box(0, .14f, 0, site.width - .036f, .04f, site.depth - .024f, White);
        // West hall, sheltered entrance and the wider pool glazing to the east.
        b.Box(-3.37f, 1.534f, .085f, 5.016f, 2.774f, 6.83f, Plaster);
        b.Box(3.609f, 1.534f, .085f, 4.542f, 2.774f, 6.83f, Plaster);
        b.Box(.238f, 1.534f, .299f, 2.206f, 2.774f, 6.402f, Limestone);
        foreach (int side in Ends) Gallery(b, side);
        SouthGlass(b, -3.37f, 4.556f, 8);
        SouthGlass(b, 3.609f, 4.082f, 7);
        RearGlass(b);
        Vestibule(b, site.sign);

        b.Box(0, Cornice, .014f, 11.833f, .118f, 7.114f, Reveal);
        b.Box(0, 2.989f, .014f, 11.892f, .048f, 7.224f, White);
        b.Box(0, 3.024f, .014f, 11.734f, .042f, 7.018f, Plaster);
        foreach (int side in Ends)
        {
            b.Box(5.844f * side, 3.083f, 0, .073f, .096f, 7.054f, Edge);
            b.Box(0, 3.083f, 3.482f * side, 11.627f, .096f, .075f, Edge);
        }
        // The campus plans show two short west lights, and a single long, narrow east vault.
        Vault(b, -3.103f, -2.178f, 5.245f, 2.319f, .426f, 4);
        Vault(b, -3.371f, 1.384f, 4.712f, 3.93f, .568f, 6);
        Vault(b, 4.093f, .415f, 3.072f, 4.874f, .846f, 8);
        Clerestory(b);
        for (int unit = 0; unit < 3; ++unit)
        {
            float x = 2.63f + unit * .991f;
            b.Box(x, 3.145f, -2.695f, .783f, .202f, .524f, Limestone);
            b.Box(x, 3.253f, -2.695f, .824f, .033f, .559f, White);
            for (int louvre = -2; louvre <= 2; ++louvre)
                b.Box(x, 3.276f, -2.695f + louvre * .09f, .688f, .025f, .049f, Steel);
        }
    }

    static void Gallery(ExplorePress b, int side)
    {
        for (int level = 0; level < 3; ++level)
        {
            float y = .667f + .854f * level;
            b.Box(side * 5.89f, y, .08f, .038f, .667f, 6.418f, Reveal);
            for (int bay = 0; bay < 9; ++bay)
            {
                float z = .08f + (bay - 4) * .706f;
                string dye = (bay + level) % 3 == 1 ? Slate : PoolBlue;
                b.Glow(5.915f * side, y - .012f, z, .027f, .543f, .604f, dye);
                b.Box(5.935f * side, y + .109f, z, .019f, .033f, .607f, Mist);
                b.Box(5.929f * side, y, z + .343f, .037f, .654f, .057f, White);
            }
            b.Box(5.917f * side, y - .351f, .08f, .132f, .088f, 6.609f, Edge);
            b.Box(5.948f * side, y - .293f, .08f, .105f, .044f, 6.618f, White);
        }
        for (int post = -1; post <= 1; ++post)
            b.Box(5.972f * side, 1.517f, .423f + post * 2.118f, .111f, 2.69f, .104f, Plaster);
        foreach (int end in Ends)
            b.Box(side * 5.816f, 1.53f, .075f + 3.373f * end, .236f, 2.743f, .302f, Edge);
    }

    // Faceted curtain walls bow gently out from the two front elevations.
    static void SouthGlass(ExplorePress b, float x, float width, int bays)
    {
        float Depth(float t) => -3.404f - .159f * (1 - t * t);
        b.Box(x, 1.528f, -3.346f, width + .055f, 2.411f, .054f, Slate);
        for (int i = 0; i < bays; ++i)
        {
            float t = 2f * i / bays - 1, u = t + 2f / bays;
            float a = x + width * t * .5f, c = x + width * u * .5f;
            float front = Depth(t), back = Depth(u);
            float mid = (a + c) * .5f, z = (front + back) * .5f;
            float yaw = -Atan2(back - front, c - a) * Rad2Deg;
            float span = Vector2.Distance(new(a, front), new(c, back));
            for (int row = 0; row < 3; ++row)
            {
                float y = .761f + row * .769f;
                string ink = (i + row) % 4 == 0 ? SeaGlass : row == 0 ? Slate : PoolBlue;
                b.Glow(mid, y, z, span, .727f, .054f, ink, yaw);
                b.Box(mid, y + .151f, z - .039f, span, .031f, .034f, Steel, yaw);
                b.Box(mid, y + .388f, z - .029f, span, .078f, .112f, White, yaw);
            }
            b.Box(mid, .282f, z + .059f, span, .257f, .242f, Edge, yaw);
            b.Box(mid, .412f, z - .016f, span, .041f, .167f, White, yaw);
            b.Box(a, 1.555f, front - .039f, .054f, 2.342f, .09f, Steel);
        }
        foreach (int end in Ends)
        {
            float jamb = x + end * width * .5f;
            b.Box(jamb, 1.524f, -3.414f, .208f, 2.726f, .289f, White);
            b.Box(jamb, .373f, -3.433f, .249f, .429f, .326f, Edge);
            b.Beam(new(jamb, .441f, -3.519f), new(jamb - end * .333f, 2.69f, -3.601f),
                   .083f, .074f, Plaster);
        }
        b.Box(x, 2.809f, -3.442f, width + .341f, .139f, .398f, Limestone);
        b.Box(x, 2.867f, -3.53f, width + .362f, .039f, .271f, White);
    }

    static void RearGlass(ExplorePress b)
    {
        for (int level = 0; level < 3; ++level)
        {
            float y = .645f + level * .877f;
            b.Box(0, y + .362f, 3.539f, 11.64f, .122f, .111f, Edge);
            for (int i = -7; i <= 7; ++i)
            {
                if (level == 0 && Abs(i) < 2) continue;
                float x = i * .754f;
                b.Box(x, y, 3.526f, .66f, .606f, .072f, Reveal);
                b.Glow(x, y, 3.57f, .586f, .52f, .024f, (i + level) % 3 == 0 ? SeaGlass : Slate);
                b.Box(x, y, 3.602f, .034f, .527f, .043f, White);
            }
        }
        b.Box(0, .592f, 3.536f, 1.928f, .936f, .102f, Steel);
        for (int pane = 0; pane < 4; ++pane)
            b.Glow((pane - 1.5f) * .461f, .644f, 3.594f, .411f, .707f, .033f, PoolBlue);
        b.Box(0, 1.151f, 3.59f, 2.164f, .084f, .271f, White);
    }

    static void Vestibule(ExplorePress b, string label)
    {
        const float x = .238f;
        for (int i = 0; i < 3; ++i)
        {
            float d = .731f - .162f * i;
            b.Box(x, .194f + .056f * i, -2.899f - d * .5f, 2.176f, .063f, d, i == 1 ? Plaster : White);
        }
        b.Box(x, 1.597f, -2.93f, 2.187f, 2.544f, .086f, Shadow);
        for (int i = 0; i < 4; ++i)
        {
            float a = x + (i - 1.5f) * .492f;
            b.Glow(a, .827f, -3, .438f, .934f, .074f, i is 1 or 2 ? PoolBlue : Slate);
            b.Glow(a, 2.171f, -3, .438f, 1.319f, .074f, SeaGlass);
            b.Box(a, 2.278f, -3.054f, .493f, .046f, .056f, Steel);
        }
        foreach (int side in Ends)
        {
            float post = x + side * .976f;
            b.Box(x + side * .081f, .821f, -3.079f, .034f, .268f, .049f, Paper.Gold);
            b.Box(post, 1.494f, -3.337f, .139f, 2.693f, .166f, White);
            b.Box(post, .349f, -3.337f, .214f, .38f, .218f, Limestone);
            b.Beam(new(post, 1.456f, -3.598f), new(post, 2.486f, -3.091f), .043f, .044f, Steel);
            b.Glow(post, 1.023f, -3.434f, .098f, .227f, .062f, "FFD590");
        }
        b.Box(x, 1.363f, -3.283f, 2.321f, .113f, .837f, Steel);
        b.Box(x, 1.449f, -3.283f, 2.378f, .071f, .864f, White);
        b.Sign(label, new(x, 1.548f, -3.736f), 2.476f, .342f);
    }

    static void Vault(ExplorePress b, float x, float z, float width, float depth, float rise, int bays)
    {
        const int facets = 10;
        const float low = Roof + .077f;
        Vector3 Rail(int i, float distance)
        {
            float t = 2f * i / facets - 1;
            return new(x + t * width * .5f, low + rise * (1 - t * t), z + depth * distance);
        }
        b.Box(x, Roof + .047f, z, width + .065f, .1f, depth + .066f, Steel);
        for (int i = 0; i < facets; ++i)
        {
            Vector3 a = Rail(i, -.5f), c = Rail(i + 1, -.5f);
            Vector3 backA = Rail(i, .5f), backC = Rail(i + 1, .5f);
            string shade = i is 3 or 4 ? PoolBlue : i % 2 == 0 ? "3D688A" : "477795";
            b.Panel(a, backA, backC, c, shade);
            b.Panel(a, c, new(c.x, Roof, c.z), new(a.x, Roof, a.z), Steel);
            b.Panel(backC, backA, new(backA.x, Roof, backA.z), new(backC.x, Roof, backC.z), Slate);
            for (int rib = 0; rib <= bays; ++rib)
            {
                float t = (float)rib / bays - .5f;
                b.Beam(Rail(i, t), Rail(i + 1, t), .042f, .043f, rib == 0 || rib == bays ? White : Mist);
            }
        }
        for (int i = 0; i <= facets; ++i)
            b.Beam(Rail(i, -.5f), Rail(i, .5f), .028f, .032f, i is 0 or facets ? White : Steel);
    }

    // Only the sheltered spine rises a fourth storey. A tall glass slot meets its front face.
    static void Clerestory(ExplorePress b)
    {
        const float x = .364f;
        b.Box(x, 3.421f, .89f, 1.898f, .812f, 4.278f, Plaster);
        b.Box(x, 3.857f, .89f, 2.014f, .095f, 4.397f, Limestone);
        b.Box(x, 3.922f, .89f, 2.038f, .066f, 4.413f, White);
        b.Box(x, 3.967f, .89f, 1.838f, .034f, 4.216f, Edge);
        foreach (int side in Ends)
        {
            for (int i = 0; i < 6; ++i)
                b.Glow(x + side * .953f, 3.496f, -.843f + i * .691f, .043f, .451f, .604f, Slate);
            b.Box(x + side * .99f, 3.257f, .89f, .102f, .068f, 4.218f, White);
        }
        b.Box(x, 3.581f, -1.568f, 1.427f, 1.094f, .691f, Slate);
        b.Box(x, 4.143f, -1.568f, 1.571f, .091f, .757f, White);
        b.Box(x, 4.206f, -1.568f, 1.432f, .047f, .617f, PoolBlue);
        for (int i = -2; i <= 2; ++i)
        {
            float pane = x + i * .272f;
            b.Glow(pane, 3.598f, -1.924f, .217f, .949f, .057f, SeaGlass);
            b.Beam(new(pane, 3.088f, -3.366f), new(pane, 3.461f, -1.947f), .257f, .052f, PoolBlue);
        }
        foreach (int side in Ends)
            b.Beam(new(x + side * .704f, 3.123f, -3.377f), new(x + side * .704f, 3.503f, -1.951f),
                   .066f, .059f, White);
    }
}
