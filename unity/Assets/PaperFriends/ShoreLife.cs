using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;

internal sealed class Mallard
{
    readonly Transform root, body, head, wing, farWing;
    internal Transform Root => root;
    readonly Transform[] feet = new Transform[2];

    internal Mallard(ExploreWalkerPaper p, Transform parent, int index)
    {
        root = Group(parent, title: "Mallard " + index);
        p.Shade(root, .278f, .113f);
        body = Group(root, 0, .274f);
        p.Seal("cbaf7d", Core, V(0, 0, -.06f), .334f, .195f, Edge * 1.3f);
        p.Oval("9c4b29", .178f, 0, -.069f, .144f, .142f);
        p.Blade(V(-.091f, 0), V(-.461f, .176f), V(-.033f, -.098f), V(0, 0, -.077f), Ink, Blue);
        p.Sleeve(Fern, Teal, V(.195f, .082f), V(.212f, .246f), .098f, .078f);
        p.Sleeve(Cream, Cream, V(.195f, .144f), V(.201f, .199f), .104f, .099f);
        p.Print(body, "Chestnut breast");
        p.Seal("146849", "72b476", V(0, 0, -.072f), .151f, .153f, .142f);
        p.Oval(Fern, .028f, .025f, -.076f, .109f, .108f);
        p.Panel(Gold, Ochre, V(0, 0, .104f), V(.106f, -.051f, -.052f),
            V(.136f, .029f, -.052f), V(.288f, -.037f, -.052f), V(.248f, -.087f, -.052f));
        for (int s = -1; s <= 1; s += 2)
        {
            p.Oval(Cream, .058f, .033f, .082f * s, .044f, .041f);
            p.Oval(Ink, .059f, .033f, .088f * s, .031f, .032f);
            p.Oval(Cream, .067f, .042f, .091f * s, .01f, .01f);
        }
        head = p.Print(body, "Glossy hood", V(.228f, .281f));
        p.Blade(V(.082f, .013f), V(-.348f, .09f), V(.017f, .131f), V(0, 0, -.079f), "806951", "988876");
        p.Blade(V(.024f, -.017f, -.073f), V(-.289f, .012f, -.064f), V(0, .062f), V(0, 0, -.023f), "5674ac", Blue);
        p.Rod(Core, V(-.24f, -.063f, -.084f), V(.022f, -.067f, -.087f), .014f);
        wing = p.Print(body, "Blue wing bar", V(0, 0, -.08f));
        farWing = Object.Instantiate(wing, body, false);
        farWing.localScale = V(1, 1, -1);
        farWing.localPosition = V(0, 0, .08f);
        for (int i = 0; i < feet.Length; i++)
        {
            p.Rod(Ember, V(0, .022f), V(0, .162f), .023f);
            p.Panel(Orange, Ember, V(0, -.02f), V(-.041f, .03f, -.041f), V(.115f, .03f, -.058f),
                V(.094f, .03f, .056f), V(-.039f, .03f, .041f));
            feet[i] = p.Print(root, "Webbed foot");
        }
        root.localScale = Vector3.one * (index == 0 ? 1.04f : .91f - .039f * index);
    }

    internal void Step(Vector3 position, float yaw, float pace, float t, float watch)
    {
        root.localPosition = position;
        root.localEulerAngles = V(0, yaw);
        body.localEulerAngles = V(6 * pace, 0, 5 * pace);
        body.localPosition = V(0, .274f + .035f * Abs(pace));
        head.localEulerAngles = V(0, 41 * watch + 7 * Sin(t * 2), -7 * pace + 11 * watch);
        wing.localEulerAngles = V(19 * watch * (1 + Sin(t * 14)), 0, 6 * pace);
        farWing.localEulerAngles = V(-19 * watch * (1 + Sin(t * 14)), 0, 6 * pace);
        for (int i = 0; i < feet.Length; ++i)
        {
            float step = pace * (i == 0 ? -1 : 1);
            feet[i].localPosition = V(.1f * step, .055f * Max(0, step), i == 0 ? -.047f : .047f);
        }
    }
}

internal sealed class PaperCarp
{
    readonly Transform root, tail, fins, wake;

    internal PaperCarp(ExploreWalkerPaper p, Transform parent, int index)
    {
        root = Group(parent, title: "Goldfish " + index);
        string colour = index % 3 == 0 ? Ember : Red;
        p.Blade(V(.218f), V(-.202f), V(0, 0, .115f), V(0, .057f), colour, Orange);
        p.Blade(V(.172f, .015f), V(-.141f, .015f), V(0, 0, .087f), V(0, .068f), Orange, colour);
        for (int s = -1; s <= 1; s += 2)
        {
            p.PoolRing(Cream, V(.117f, .049f, .04f * s), .025f, .026f, .021f, sides: 9);
            p.PoolRing(Ink, V(.117f, .054f, .04f * s), .017f, .018f, .016f, sides: 9);
        }
        p.Blade(V(.026f, .065f), V(-.183f, .064f), V(0, .043f), V(0, 0, -.021f), Cream, Gold);
        p.Print(root, "Gilt scales");
        for (int s = -1; s <= 1; s += 2)
        {
            p.Blade(V(), V(-.175f, .013f, .116f * s), V(.053f, .014f, .048f * s), V(0, .04f), colour, Gold);
            p.Blade(V(), V(-.153f, .019f, .055f * s), V(.007f, 0, .021f), V(0, .031f), Cream, Orange);
        }
        tail = p.Print(root, "Split tail", V(-.146f));
        for (int s = -1; s <= 1; s += 2)
            p.Blade(V(), V(-.084f, .032f, .162f * s), V(.043f, 0, .02f * s), V(0, .024f), Gold, colour);
        fins = p.Print(root, "Silk fins", V(.058f, .01f));
        p.PoolRing(Foam, V(), .281f, .171f, .018f, 1.76f, 2.81f, 14);
        wake = p.Print(root, "Fish wake", V(0, .039f), "Cellophane");
    }

    internal void Swim(Vector3 point, float t, float yaw, float watch)
    {
        root.localPosition = point + V(0, .011f * Sin(t * 2));
        root.localEulerAngles = V(0, yaw);
        float flick = Sin(t * 9 + watch * 3);
        tail.localEulerAngles = V(0, flick * (19 + 14 * watch));
        fins.localEulerAngles = V(8 * Sin(t * 6), -19 * flick, 0);
        wake.localScale = Vector3.one * (1.1f + .212f * flick);
    }
}
