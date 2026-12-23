using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using Site = ExploreLayout.Point;

// Geometry is measured from the courtyards, with the street frontage towards -Z.
// Recess the glazing, cap every slab and wrap the side returns so the walk around
// each building is as legible as its front view.
internal sealed partial class ExploreFaculties
{
    const float Level = .973f, Base = .027f;
    const string White = "fbefd6", Edge = "d5a374", Shade = "a07867", Glazing = "275769";
    const string Lintel = "386776", Rail = "82aca4", Brick = "c16544", Ivory = "f1e2cb";
    readonly ExplorePress b;
    readonly Site site;
    readonly float w, d, front;
    int Key => site.id;

    ExploreFaculties(ExplorePress page, Site point)
    {
        b = page;
        site = point;
        w = point.width;
        d = point.depth;
        front = -d / 2;
    }

    internal static void Make(ExplorePress batch, Site point) => new ExploreFaculties(batch, point).Compose();

    void Compose()
    {
        switch (site.form)
        {
            case "languages": case "arts": case "global": case "eastasia": Letters(); break;
            case "signal": case "computing": case "labs": case "conference": Science(); break;
            case "food": case "environment": Process(); break;
            case "business": case "economy": case "union": West(); break;
            case "network": Digital(); break;
            default: Teaching(); break;
        }
    }

    void Wing(float x, float z, float width, float depth, int floors, string wall,
              string accent, float ground = Base, int fins = 0, bool rail = false)
    {
        float roof = ground + Level * floors;
        float centre = ground + Level * floors / 2;
        b.Box(x, centre, z, width - .04f, roof - ground, depth - .04f, wall);
        b.Box(x, ground + .089f, z, width + .064f, .168f, depth + .055f, Shade);
        b.Box(x, roof - .055f, z, width + .19f, .127f, depth + .205f, Edge);
        b.Box(x, roof + .039f, z, width + .24f, .102f, depth + .247f, White);
        b.Box(x, roof + .092f, z, width - .21f, .02f, depth - .21f, "95ada2");
        // The parapet is a double fold with raised ends.
        for (int side = -1; side <= 1; side += 2)
        {
            float ex = x + side * width * .5f, ez = z + side * depth * .5f;
            b.Box(ex, roof + .14f, z, .11f, .172f, depth + .112f, White);
            b.Box(x, roof + .136f, ez, width, .154f, .089f, wall);
            b.Box(x, roof + .221f, ez, width, .019f, .093f, Cream);
            b.Box(ex - side * .16f, centre, z - depth * .5f, .174f, roof - ground, .15f, accent);
        }
        for (int i = 0; i < floors; ++i)
        {
            var h = ground + i * Level;
            b.Box(x, h + .08f, z, width + .064f, .1f, depth + .09f, i % 2 == 0 ? wall : Ivory);
            Row(x, h, z - depth * .5f, width, i, false, false, fins, accent, rail);
            Row(x, h, z + depth * .5f, width, i, false, true, 0, accent, false);
            Row(x - width * .5f, h, z, depth, i, true, true, 0, accent, false);
            Row(x + width * .5f, h, z, depth, i, true, false, 0, accent, false);
        }
        if (width > 3.7f) Airwell(x, roof, z, width, depth, accent);
    }

    void Row(float x, float floor, float z, float span, int level, bool side, bool back,
             int fins, string trim, bool rail)
    {
        float direction = back ? 1 : -1;
        void Strip(float centre, float y, float inset, float width, float height, float depth, string hex, bool lit = false)
        {
            float a = x + (side ? -direction * inset : centre);
            float c = z + (side ? centre : direction * inset);
            float u = side ? depth : width, v = side ? width : depth;
            // Stop the low balcony rails, windows and mullions at both jambs.
            // Long paper strips are split here so a rail cannot cross a door.
            float low = a - u * .5f, high = a + u * .5f;
            void Segment(float left, float right)
            {
                if (right - left <= .001f) return;
                float mid = (left + right) * .5f;
                if (lit) b.Glow(mid, floor + y, c, right - left, height, v, hex);
                else b.Box(mid, floor + y, c, right - left, height, v, hex);
            }
            if (!side && !back && z < front + .72f && floor + y - height * .5f < 1.76f)
            {
                float door = site.form == "arts" ? .27f : site.form == "network" ? .05f : 0;
                Segment(low, Min(high, door - 1.573f));
                Segment(Max(low, door + 1.573f), high);
            }
            else Segment(low, high);
        }
        int cells = Max(1, RoundToInt((span - .39f) / (side ? 1.18f : fins > 1 ? .8f : 1.05f)));
        float step = (span - .51f) / cells;
        if (step <= .14f) return;
        float pane = step - Min(step * .2f, fins > 0 ? .173f : .083f);
        for (int j = 0; j < cells; j++)
        {
            int rhythm = j * 17 + Key * 11 + level * 7 + (back ? 5 : 0) + (side ? 3 : 0);
            float t = (j + .5f - cells * .5f) * step;
            bool open = rhythm % 9 < (rail ? 4 : 3);
            Strip(t, .578f, .007f, pane + .046f, .606f, .051f, "846f64");
            Strip(t, .573f, .039f, pane, .528f, .022f, rhythm % 3 == 0 ? "396d7b" : Glazing, open);
            Strip(t + (j % 2 == 0 ? .081f : -.072f), .567f, .059f, .026f, .533f, .034f, "8ba7ac");
            if (rhythm % 4 == 1) Strip(t, .754f, .057f, pane - .039f, .109f, .024f, "86aeb0");
            if (fins > 0 && j % fins == 0)
                Strip(t - step * .5f, .504f, .091f, .108f, 1.014f, .25f, trim);
        }
        Strip(0, .23f, .051f, span - .34f, .064f, .144f, Ivory);
        if (!rail) return;
        Strip(0, .131f, .17f, span - .19f, .079f, .365f, White);
        Strip(0, .244f, .301f, span - .28f, .132f, .038f, trim);
        Strip(0, .433f, .309f, span - .239f, .036f, .061f, Lintel);
        for (int i = 0; i <= cells; ++i)
            Strip((i - cells / 2f) * step, .327f, .307f, .031f, .255f, .043f, Lintel);
    }

    void Airwell(float x, float y, float z, float width, float depth, string trim)
    {
        float side = Key % 2 == 0 ? 1 : -1;
        float at = x + width * .254f * side;
        b.Box(at, y + .314f, z, 1.09f, .446f, Min(depth - .37f, 1.35f), Ivory);
        b.Box(at, y + .567f, z, 1.24f, .084f, Min(depth - .2f, 1.51f), trim);
        for (int i = 0; i < 5; i++)
            b.Box(at - .38f + .19f * i, y + .617f, z, .036f, .032f, .9f, White);
        int vents = Clamp(FloorToInt(width * .5f), 2, 5);
        for (int i = 0; i < vents; i++)
        {
            float left = x - side * (.18f + .544f * i);
            b.Box(left, y + .217f, z + .13f, .419f, .231f, .66f, "d8d4ba");
            b.Box(left, y + .347f, z + .13f, .319f, .032f, .53f, "6d8a89");
            b.Box(left, y + .364f, z + .13f, .04f, .04f, .56f, Ivory);
        }
        b.Box(x, y + .166f, z - depth * .324f, width * .8f, .072f, .081f, "d0baa5");
    }

    void Porch(float x, float z, float span, string trim, string title = null)
    {
        // Keep the jambs within the printed wall. Only 1.4 units separate
        // the language schools and the art studio across their shared lane.
        // The return on the folded paper is shallow here, with a deeper brim above.
        bool lane = site.form is "languages" or "arts" or "global";
        float relief = lane ? .18f : .37f;
        float brim = lane ? .39f : .5f;
        float width = Min(2.64f, span * .81f);
        b.Box(x, .882f, z - .05f * relief, width + .16f, 1.73f, .246f * relief, Lintel);
        b.Box(x, 1.543f, z - .204f * relief, width - .09f, .122f, .064f * relief, "698b8d");
        for (int j = -1; j <= 1; j += 2)
        {
            float step = width * .25f;
            float post = x + j * (width * .5f + .145f);
            b.Glow(x + j * step, .785f, z - .21f * relief, step * 1.822f, 1.299f, .084f * relief, "619398");
            b.Box(x + j * .085f, .735f, z - .264f * relief, .034f, .395f, .025f, Gold);
            b.Box(post, .921f, z - .203f * relief, .16f, 1.81f, .461f * relief, Ivory);
            b.Box(post, .24f, z - .218f * relief, .207f, .44f, .51f * relief, trim);
            b.Glow(post, 1.34f, z - .445f * relief, .115f, .19f, .035f, "ffce72");
            b.Beam(V(post, 1.511f, z - .324f * relief), V(post, 1.75f, z - brim * .84f), .053f, .043f, Edge);
        }
        b.Box(x, 1.771f, z - brim * .42f, span + .11f, .13f, brim * 1.09f, Edge);
        b.Box(x, 1.854f, z - brim * .41f, span + .18f, .085f, brim * 1.16f, trim);
        b.Box(x, 1.913f, z - brim * .47f, span - .22f, .03f, brim * .884f, Ivory);
        b.Box(x, .049f, z - .364f, span + .087f, .049f, .69f, "dbc6a7");
        b.Box(x, .081f, z - .371f, width * .83f, .016f, .537f, "bc5038");
        if (title != string.Empty) b.Sign(title ?? site.sign, V(x, 1.995f, z - brim - .02f), span, .538f);
    }

    void Drum(float x, float z, float radius, float high, string trim, bool glass)
    {
        const int cuts = 16;
        void Shell(float height, float size, float r, string hex, bool windows)
        {
            float length = 2 * r * Tan(PI / cuts) + .009f;
            for (int i = 0; i < cuts; ++i)
            {
                float t = i * 2 * PI / cuts;
                var ax = x - Sin(t) * r;
                var az = z - Cos(t) * r;
                if (windows && i % 5 == 2)
                    b.Glow(ax, height, az, length, size, .045f, hex, t * Rad2Deg);
                else b.Box(ax, height, az, length, size, .045f, hex, t * Rad2Deg);
            }
        }
        Shell(Base + high * .5f, high, radius, glass ? "397788" : Ivory, glass);
        for (int i = 0; i < cuts; i += 2)
        {
            float t = i * 2 * PI / cuts;
            b.Box(x - Sin(t) * (radius + .027f), Base + high * .5f, z - Cos(t) * (radius + .027f),
                glass ? .046f : .13f, high, .062f, glass ? Rail : trim, t * Rad2Deg);
        }
        for (float level = .13f; level < high; level += Level)
            Shell(level, .111f, radius + .071f, trim, false);
        Shell(high, .186f, radius + .12f, White, false);
        ExploreStreets.Disc(b, V(x, 0, z), high + .089f, radius + .16f, radius + .16f, trim, cuts);
        ExploreStreets.Disc(b, V(x, 0, z), high + .115f, radius * .69f, radius * .69f, "58959a", cuts);
    }
}
