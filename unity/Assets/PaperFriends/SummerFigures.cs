using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;

internal sealed class LakeCat
{
    const string Fur = "ffb445", Ginger = "bd562c", Apricot = "ffdd97", Chin = "fff6dc";
    internal readonly Transform root;
    readonly Transform tummy, head, eyes, tail, bell;
    readonly Transform[] feet = new Transform[2], ears = new Transform[2], arms = new Transform[2];

    public LakeCat(ExploreWalkerPaper p, Transform parent)
    {
        root = Group(parent, title: "Tianmao • lakeside tabby");
        p.Seal(Fur, Core, V(0, 0, -.06f), .53f, .425f, Edge);
        p.Oval(Chin, 0, -.014f, -.066f, .39f, .36f, 24);
        for (int i = -1; i <= 1; i += 2)
        {
            p.Fold(Ginger, V(i * .492f, .13f, -.068f), V(i * .414f, .078f, -.068f), V(i * .522f, .062f, -.068f));
            p.Fold(Ginger, V(i * .511f, -.093f, -.068f), V(i * .408f, -.083f, -.068f), V(i * .453f, -.195f, -.068f));
        }
        tummy = p.Print(root, "Round waist", V(0, .493f));
        Vector3 prev = default;
        for (int i = 1; i <= 8; ++i)
        {
            float s = i / 8f;
            Vector3 next = V(-.404f * Sin(s * 1.78f), .583f * s * s - .07f * Sin(PI * s));
            p.Sleeve(i < 8 ? (i % 2 == 0 ? Ginger : Fur) : Chin, i % 2 == 0 ? Ginger : Apricot,
                prev, next, .082f, i == 8 ? .053f : .083f, .64f, 8);
            prev = next;
        }
        tail = p.Print(tummy, "Ringed tail", V(-.34f, -.18f, .089f));
        p.Seal(Fern, Blue, V(0, .25f, -.102f), .433f, .089f, .054f);
        p.Oval(Pool, 0, .264f, -.107f, .34f, .041f);
        p.Print(tummy, "Jade collar");
        p.Rod(Umber, V(), V(0, -.108f), .012f);
        p.Seal(Gold, Ochre, V(0, -.14f, -.023f), .097f, .102f, .044f, 10);
        p.Oval(Ink, 0, -.145f, -.03f, .019f, .022f, 7);
        p.Rod(Ink, V(0, -.143f, -.03f), V(0, -.23f, -.03f), .008f);
        p.Oval(Cream, -.042f, -.091f, -.03f, .015f, .015f);
        bell = p.Print(tummy, "Collar bell", V(0, .21f, -.131f), "Gold");
        p.Seal(Fur, Core, V(0, 0, -.047f), .549f, .391f, Edge, 26);
        p.Oval(Chin, 0, -.174f, -.053f, .394f, .195f, 24);
        p.Oval(Apricot, 0, -.109f, -.054f, .172f, .121f);
        p.Fold(Ginger, V(-.05f, .382f, -.058f), V(.05f, .382f, -.058f), V(0, .19f, -.058f));
        for (int s = -1; s <= 1; s += 2)
        {
            p.Fold(Ginger, V(.162f * s, .366f, -.059f), V(.232f * s, .345f, -.059f), V(.117f * s, .217f, -.059f));
            p.Oval("ff8766", s * .364f, -.091f, -.061f, .102f, .058f, 12);
            p.Fold(Ginger, V(.494f * s, .158f, -.058f), V(.419f * s, .072f, -.058f), V(.532f * s, .088f, -.058f));
            p.Rod(Ink, V(0, -.099f, -.072f), V(s * .051f, -.145f, -.072f), .012f);
            p.Rod(Ink, V(s * .051f, -.145f, -.072f), V(s * .102f, -.11f, -.072f), .012f);
            p.Rod(Umber, V(s * .393f, -.137f, -.068f), V(s * .61f, -.102f, -.068f), .009f);
            p.Rod(Umber, V(s * .376f, -.181f, -.068f), V(s * .579f, -.215f, -.068f), .008f);
        }
        p.Fold(Ink, V(-.053f, -.06f, -.075f), V(.053f, -.06f, -.075f), V(0, -.119f, -.075f));
        head = p.Print(tummy, "Moon cheeks", V(0, .566f, -.097f));
        for (int i = 0; i < 2; i++)
        {
            int s = i * 2 - 1;
            p.Panel(Fur, Core, V(0, 0, Edge), V(-s * .192f, .045f), V(s * .096f, .31f),
                V(s * .144f, .297f), V(s * .183f, -.126f));
            p.Fold("ff8d72", V(-s * .104f, .029f, -.008f), V(s * .108f, .234f, -.008f), V(s * .146f, -.087f, -.008f));
            ears[i] = p.Print(head, "Ear crease", V(.34f * s, .183f, -.029f));
            p.Seal(Fur, Core, V(0, -.115f), .109f, .169f, .071f, 12);
            p.Oval(Chin, 0, -.209f, -.006f, .091f, .069f);
            arms[i] = p.Print(tummy, "Mittens", V(.314f * s, .093f, -.109f));
            p.Seal(Ginger, Kraft, V(0, .12f), .112f, .12f, Edge);
            p.Seal(Chin, Core, V(0, .066f, -.016f), .135f, .068f, .084f, 12);
            feet[i] = p.Print(root, "White sock");
        }
        for (int s = -1; s <= 1; s += 2) p.Eye(V(s * .222f, 0), .079f);
        eyes = p.Print(head, "Sleepy eyes", V(0, .019f, -.065f));
    }

    public void Pose(float t, float step, float yaw, float attention)
    {
        float pace = Sin(step);
        tummy.localEulerAngles = V(12, yaw, pace * 4f);
        tummy.localPosition = V(0, .493f + .027f * Abs(pace) + .013f * Sin(t * 2.7f));
        head.localEulerAngles = V(3 * Sin(t * 1.9f), 4 * Sin(t * .84f), 9 * attention + 2 * Sin(2 * t));
        tail.localEulerAngles = V(0, 12, -11 + 15 * Sin(t * 2.6f) + 7 * attention);
        bell.localEulerAngles = V(0, 0, 15 * pace + 4 * Sin(t * 3));
        eyes.localScale = V(1, Clamp(.9f + attention * .1f, .05f, .06f + Abs(Repeat(t, 4.3f) - .4f) * 9f), 1);
        for (int i = 0; i < 2; i++)
        {
            int s = i * 2 - 1;
            feet[i].localPosition = V(s * .218f, Max(0, s * pace) * .081f, s * pace * .068f);
            arms[i].localEulerAngles = V(14 * pace * s, 0, 9 * pace + (i == 1 ? attention * (109 + 14 * Sin(t * 7)) : -8));
            ears[i].localEulerAngles = V(0, 0, s * (4 + 4 * Sin(3 * t + i) - 9 * attention));
        }
    }
}
