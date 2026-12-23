using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal static partial class ExploreVerges
{
    // Low groups sit clear of the buildings and verges. A walker can step through the leaves.
    static readonly Vector2[] Flowers =
    {
        new(-65.64f, 74.56f), new(-55.58f, 78.11f), new(-43.3f, 78.83f), new(-42.41f, 77.58f),
        new(-32.87f, 76.6f), new(-21.26f, 77f), new(-14.96f, 77.54f), new(-4.3f, 79.84f),
        new(8.94f, 77.1f), new(23.13f, 80.42f), new(33.89f, 83.69f), new(51.49f, 81.56f),
        new(-55.22f, 66.37f), new(-53.48f, 64.88f), new(-47.63f, 64.97f), new(-39.21f, 63.66f),
        new(-32.68f, 65.14f), new(-25.83f, 65.09f), new(-21.32f, 65.17f), new(-4.03f, 64.28f),
        new(10.22f, 65.71f), new(16.65f, 65.82f), new(22.73f, 65.86f), new(41.87f, 65.86f),
        new(46.13f, 64.12f), new(-39.15f, 1.56f), new(-39.61f, 9.1f), new(-32.86f, -1.31f),
        new(-47.34f, -2.08f), new(-55.13f, 3.3f), new(-55.89f, 7f), new(-55.56f, 11.47f),
        new(-56.1f, 24.34f), new(-55.17f, 26.15f), new(-55.55f, 33.21f), new(-53.39f, 43.79f),
        new(-53.67f, 47.81f), new(-52.93f, 55.43f), new(-48.22f, 56.99f), new(-44.76f, 49.52f),
        new(-49.15f, 51.17f), new(-45.11f, 40.11f), new(-46.15f, 44.54f), new(-35.24f, 59.33f),
        new(-24.03f, 61.49f), new(-15.83f, 55.59f), new(17.41f, -3.7f), new(22.48f, -3.32f),
        new(25.5f, -2.72f), new(29.61f, -1.5f), new(34.71f, 3.01f), new(36.27f, -2.07f),
        new(39.86f, -1.64f), new(48.14f, 11.21f), new(57.5f, 3.53f), new(64.98f, 7.74f),
        new(68.3f, 13.79f), new(71.55f, 16.66f), new(77.75f, 30.72f), new(73.44f, 38.76f),
        new(66.44f, 38.93f), new(55.87f, 54.31f), new(67.38f, 56.09f), new(71.27f, 62.13f),
        new(77.08f, 62.6f), new(75.87f, 51.22f), new(69.52f, 46.78f), new(62.13f, 43.09f),
        new(45.66f, 57.81f), new(42.37f, 55.78f), new(35.69f, 59.24f)
    };

    static void Border(ExplorePress p, int i, Vector2 at)
    {
        bool north = at.y > 60;
        bool east = at.x > 50;
        string petal = north ? "AEDAD7" : east ? Orange : i % 2 == 0 ? Rose : "F9CF50";
        string edge = north ? Cream : east ? Gold : i % 2 == 0 ? Bloom[4] : Core;
        for (int j = -1; j <= 1; ++j)
        {
            var basePoint = V(j * .297f, .005f, .116f * Cos(i * .764f + j * 2.125f));
            float height = .306f + .091f * Sin(i * 2.78f + j);
            Blades(p, basePoint, height, i + j);
            if (i % 5 == 1)
            {
                var atLeaf = basePoint + V(0, height * .674f);
                var face = V(j * .224f, .76f, -.512f).normalized;
                Rosette(p, atLeaf, face, .264f, north ? Frost : Camphor, 1, i);
                Rosette(p, atLeaf + V(0, .085f), Vector3.up, .191f, north ? Frost : Camphor, 3, i + 1);
                continue;
            }
            var top = basePoint + V(.087f * Cos(i + j), height + .17f, -.071f * j);
            p.Beam(basePoint, top, .016f, .018f, Pine);
            var tip = Vector3.Lerp(basePoint, top, .45f);
            Blade(p, tip, tip + V(j < 0 ? -.163f : .163f, .14f, .061f), .044f, Leaf, Mint);
            Petals(p, top, height * .417f, petal, edge, i + j);
        }
    }
}
