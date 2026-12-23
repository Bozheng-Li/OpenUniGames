using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ExploreFaculties
{
    void Walkway(float x, float z, float length, float y, float yaw, string accent)
    {
        var facing = Quaternion.Euler(0, yaw, 0);
        var middle = V(x, y, z);
        void Run(float height, float side, float deep, float wide, string ink)
        {
            var v = middle + facing * V(0, height, side);
            b.Box(v.x, v.y, v.z, length, deep, wide, ink, yaw);
        }
        Run(0, 0, .11f, .79f, Shade);
        Run(.067f, 0, .064f, .86f, Ivory);
        Run(.83f, 0, .074f, .91f, accent);
        Run(.88f, 0, .04f, .95f, White);
        for (int side = -1; side <= 1; side += 2)
        {
            Run(.2f, side * .36f, .203f, .07f, White);
            Run(.38f, side * .36f, .046f, .038f, accent);
            int count = CeilToInt(length / .71f);
            for (int i = 0; i <= count; ++i)
            {
                var v = middle + facing * V((i / (float)count - .5f) * length, .43f, side * .36f);
                b.Box(v.x, v.y, v.z, .049f, .73f, .046f, accent, yaw);
            }
        }
    }

    void Bridge(float x, float z, float length, string trim)
    {
        for (int i = 0; i < 2; i++) Walkway(x, z, length, 2.21f + i * Level, 90, trim);
    }

    void Teaching()
    {
        const float pilotis = 1.34f;
        bool a = site.form == "teachingA", c = site.form == "teachingC";
        bool dBlock = site.form == "teachingD", e = site.form == "teachingE";
        bool curved = a || e;
        string accent = a ? "568279" : c ? "966347" : dBlock ? "98483a" : e ? "32778a" : "484f69";
        float side = c || dBlock ? -1 : 1;
        float half = w * .5f;
        float body = w - (curved ? 1.1f : .65f);
        float centre = -side * (w - body) / 2;
        var screen = d * .76f;
        Wing(centre, 0, body, d - .54f, 5, dBlock ? "ead7c0" : "eddcbf", accent, pilotis, e ? 2 : 0, true);
        b.Box(centre, .678f, .26f, body - .22f, 1.33f, screen - .41f, "4c6262");
        b.Box(centre, 1.316f, 0, body + .13f, .147f, d, White);
        b.Box(centre, .087f, 0, body + .15f, .11f, d + .08f, "e8c29d");
        int piers = RoundToInt(body / 1.23f);
        for (int i = 0; i <= piers; i++)
        {
            var x = centre + (body - .31f) * (i / (float)piers - .5f);
            var z = front + .185f;
            b.Box(x, .68f, z, .19f, 1.33f, .3f, Ivory);
            b.Box(x, .18f, z, .249f, .31f, .38f, accent);
            b.Box(x, 1.174f, z, .266f, .181f, .381f, "d7a26e");
            b.Box(x, .68f, -z, .191f, 1.34f, .308f, White);
        }
        float stair = side * (half - .68f);
        if (curved)
        {
            Drum(stair, .04f, .75f, 6.43f, accent, true);
            for (int i = 0; i < 6; ++i)
                b.Box(stair, .44f + i * Level, front + .21f, .89f, .078f, .62f, "e2be84");
        }
        else
        {
            b.Box(stair, 3.39f, .04f, 1.39f, 6.74f, d + .16f, "e2cba9");
            b.Box(stair, 6.822f, .04f, 1.64f, .17f, d + .39f, White);
            for (int j = 0; j < 3; ++j)
                b.Box(stair + (j - 1) * .31f, 3.51f, front - .071f, .171f, 5.68f, .094f,
                      j == 1 ? accent : "44616a");
            for (int j = 1; j < 7; ++j)
                b.Box(stair, j * Level + .32f, front - .118f, 1.385f, .091f, .146f, Ivory);
        }
        // A perforated end wall and large letter face the main approach.
        float spine = -side * (half - .605f);
        b.Box(spine, 3.81f, front + .012f, 1.01f, 5.13f, .228f, accent);
        for (int i = 0; i < 5; i++)
        {
            b.Box(spine, 1.76f + i * Level, front - .127f, .731f, .59f, .091f, "d8b887");
            b.Box(spine, 1.76f + i * Level, front - .194f, .545f, .49f, .141f, "244a5c");
        }
        b.Sign(site.name[..1], V(stair, 4.81f, front - .349f), 1.04f, 1.16f);
        if (dBlock)
        {
            Wing(half - .49f, -.05f, 1.12f, d + .04f, 4, Ivory, accent, pilotis);
            Walkway(-.5f, front - .235f, 3, 4.41f, 0, Brick);
        }
        if (c)
        {
            Bridge(-3.44f, -2.64f, 2.54f, Lintel);
            b.Box(.57f, 6.586f, -.62f, 3.62f, .098f, .45f, White);
        }
        if (a) Bridge(-3.01f, 4.12f, 5.62f, Lintel);
        if (e) Walkway(-2.56f, .08f, 4.19f, 6.39f, 0, "387e86");
        if (!curved && !dBlock && !c)
        {
            b.Box(0, 6.518f, .71f, w - 1.48f, .23f, .287f, accent);
            for (int i = -3; i <= 3; i++)
                b.Box(i * 1.13f, 6.4f, .71f, .099f, .51f, .15f, White);
        }
        Porch(0, front, Clamp(.36f * site.sign.Length + 1.39f, 3.07f, w - 2.2f), accent);
    }

    void Letters()
    {
        bool art = site.form == "arts", eastern = site.form == "eastasia";
        bool abroad = site.form == "global";
        string trim = eastern ? "527965" : art ? "ad4a32" : abroad ? "196978" : "a36d4a";
        if (eastern)
        {
            Wing(0, .318f, w, d - .67f, 3, "edded1", trim, Base, 2);
            for (int s = -1; s <= 1; s += 2)
            {
                b.Box(s * 1.846f, 1.565f, front + .502f, .756f, 3.09f, 1.048f, White);
                b.Box(s * 1.846f, 3.132f, front + .502f, .861f, .124f, 1.09f, trim);
                b.Box(s * 1.846f, 1.671f, front - .034f, .194f, 2.478f, .073f, Glazing);
            }
            Porch(0, front + .238f, 3.86f, trim);
            return;
        }
        Wing(0, 0, w - .069f, d - .212f, 5, art ? "f4dec7" : "eee0ce", trim, Base, art ? 0 : 1);
        if (art)
        {
            Drum(-2.404f, front + .578f, .611f, 4.16f, Brick, true);
            for (int wing = -1; wing <= 1; wing += 2) Bridge(wing * 3.01f, -1.93f, 2.14f, trim);
            // North-light studio roof with white saw-toothed edges.
            for (int i = 0; i < 5; i++)
            {
                float x = -3.414f + i * 1.428f;
                b.Panel(V(x, 5.101f, -.906f), V(x, 5.105f, .919f),
                        V(x + .94f, 5.567f, .919f), V(x + .94f, 5.567f, -.906f), "6a8c90");
                b.Tri(V(x, 5.101f, -.906f), V(x + .94f, 5.567f, -.906f), V(x + .94f, 5.105f, -.906f), White);
                b.Glow(x + .94f, 5.33f, .002f, .044f, .46f, 1.838f, "4b9da1");
            }
        }
        else if (!abroad)
        {
            Drum(w * .5f - .382f, front + .59f, .461f, 5.142f, "faf3dd", true);
            Walkway(-1.12f, .017f, 2.21f, 4.98f, 90, "d1b690");
        }
        else
        {
            for (int i = 0; i < 4; i++)
                b.Box(-1.134f + i * .3f, 3.264f, front + .02f, .09f, 3.26f, .331f, White);
        }
        Porch(art ? .27f : 0, front + .026f, Min(3.68f, w - .23f), trim);
    }

    void Science()
    {
        bool signal = site.form == "signal", labs = site.form == "labs";
        if (site.form == "conference")
        {
            Wing(0, .45f, w * .83f, d - .94f, 4, White, "7f684e");
            Drum(-.45f, -.31f, 1.601f, 3.4f, "cb885b", false);
            Walkway(2.25f, 1.04f, 1.747f, 2.38f, 0, Lintel);
            Porch(0, front, 3.644f, "945444");
            return;
        }
        string trim = signal ? "286e79" : labs ? "9f643e" : "476687";
        Wing(0, 0, w, d - .18f, 5, "f1e6d1", trim, Base, labs ? 3 : 2, labs);
        if (signal)
        {
            Drum(-2.99f, front + .64f, .862f, 5.334f, White, true);
            Bridge(2.84f, -2.86f, 2.72f, Lintel);
            Bridge(-2.77f, -2.863f, 2.764f, Lintel);
        }
        else if (labs)
        {
            for (int i = 0; i < 3; ++i)
                b.Box(2.84f + i * .33f, 2.641f, front, .169f, 5.252f, .486f, "cfb287");
            Walkway(-.42f, front - .167f, 7.5f, 3.35f, 0, Lintel);
        }
        else
        {
            for (int i = -1; i <= 1; i += 2)
            {
                var x = i * 2.94f;
                b.Box(x, 2.601f, front, .895f, 5.175f, .46f, White);
                b.Box(x, 2.788f, front - .224f, .58f, 4.704f, .087f, trim);
                for (int j = 0; j < 6; j++) b.Box(x, .579f + j * .852f, front - .278f, .61f, .065f, .056f, White);
            }
        }
        Porch(0, front, 4.207f, trim);
    }

    void Process()
    {
        bool green = site.form == "environment";
        string trim = green ? "51775c" : "a8593c";
        float reach = green ? 2.84f : 2.24f;
        Wing(0, front + reach * .5f, w, reach, 5, green ? "e5dcbd" : "f2d5b3", trim, Base, 2, !green);
        float wing = green ? 3.28f : 2.36f;
        for (int i = -1; i <= (green ? -1 : 1); i += 2)
        {
            var x = i * (w - wing) / 2;
            Wing(x, reach / 2, wing, d - reach - .03f, 5, Ivory, trim);
            b.Box(x, 5.287f, d * .22f, 1.78f, .382f, 1.11f, trim);
            for (int j = -1; j <= 1; ++j)
            {
                b.Box(x + j * .413f, 5.643f, d * .22f, .223f, .471f, .316f, "c6c7ad");
                b.Box(x + j * .413f, 5.913f, d * .22f, .277f, .073f, .387f, White);
            }
        }
        if (!green) Walkway(0, d * .31f, w - 4.36f, 2.206f, 0, Lintel);
        for (int i = 0; i <= 6; ++i)
        {
            float x = w * .295f + .177f * i;
            b.Box(x, 2.78f, front - .251f, .096f, 4.595f, .48f, trim, green ? 23 : -20);
        }
        Porch(0, front, 4.692f, trim);
    }

    void West()
    {
        if (site.form == "business")
        {
            Wing(0, d / 2 - 1.33f, w, 2.66f, 5, "f0d6ae", Brick, Base, 2);
            Wing(-w / 2 + 1.13f, -d / 2 + 1.24f, 2.26f, 2.47f, 5, Ivory, Brick, Base, 1);
            for (int k = 0; k <= 5; ++k)
                b.Box(w * .44f - .182f * k, .82f, -.44f, .098f, 1.64f, .168f, Shade);
            Porch(0, d / 2 - 2.68f, 3.53f, "a25a3a", string.Empty);
            Walkway(.92f, front + .31f, 5.579f, 2.39f, 0, Brick);
            // The bridge is the visible entrance. A sign on the recessed door
            // would disappear behind it from the public walk.
            b.Sign(site.sign, V(.29f, 2.576f, front - .187f), 3.762f, .596f);
            b.Box(.83f, .013f, -1.778f, 4.51f, .025f, 2.93f, "f4d9ad");
            for (int k = 0; k < 5; ++k)
                b.Box(.83f, .028f, -3.086f + k * .556f, 4.49f, .005f, .021f, "ca9862");
            b.Box(.12f, .031f, -1.975f, 2.083f, .009f, 2.532f, "eed1a3");
        }
        else if (site.form == "economy")
        {
            Wing(0, .339f, w - .392f, d - .85f, 5, "f1ddbd", "a4653c", Base, 3);
            for (int i = 0; i <= 8; ++i)
            {
                float x = -3.16f + i * .786f, z = front + Abs(x) * .162f;
                // Leave the entrance clear below the faceted upper bays.
                bool door = Abs(x) < 1.63f;
                float baseY = door ? 1.865f : .267f;
                b.Box(x, (5.113f + baseY) * .5f, z, .714f, 5.113f - baseY, .48f, "c8a071", -Sign(x) * 12);
                b.Box(x, (5.085f + baseY) * .5f, z - .301f, .524f, 5.085f - baseY, .162f, Glazing, -Sign(x) * 12);
                for (int k = door ? 2 : 1; k <= 5; ++k)
                    b.Box(x, k * Level + .26f, z - .344f, .839f, .144f, .334f, White, -Sign(x) * 12);
            }
            Porch(0, front, 3.46f, "966442");
        }
        else
        {
            Wing(-.49f, .95f, w - 1.35f, d - 2.31f, 4, "f0debf", "32716e", Base, 2, true);
            Wing(-1.49f, -1.518f, w - 3.64f, 2.23f, 2, "ddb38c", Brick);
            Drum(1.36f, -.78f, 1.624f, 2.664f, "e08753", true);
            Walkway(.07f, -.94f, 3.64f, 2.787f, 0, "cfa77e");
            Porch(0, front, 3.95f, "b66135");
        }
    }

    void Digital()
    {
        Wing(.24f, 0, w - .48f, d, 5, "f1dbc0", "387483", Base, 1);
        Drum(-.87f, -.83f, 1.074f, 5.59f, Ivory, true);
        Porch(.05f, front, 3.68f, Lintel);
    }
}
