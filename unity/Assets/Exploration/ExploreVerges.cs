using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal static partial class ExploreVerges
{
    const float Grade = .016f;
    const string Pine = "327563", Bark = "935035", Heart = "CA8251", Frame = "20535B";
    const string GoldLeaf = "E8A644", Core = "FFF0C8", Mint = "A9D08C";

    internal static void Make(ExplorePress page)
    {
        for (int i = 0; i < Trees.Length; ++i)
        {
            var at = Trees[i];
            float yaw = Along(at);
            var tree = page.Prop(V(at.x, Grade, at.y), yaw, 1);
            Sapling(tree, at, i);
        }
        for (int i = 0; i < Seats.Length; ++i)
        {
            var at = Seats[i];
            var bench = page.Prop(V(at.x, Grade, at.y), Facing(at));
            Bench(bench, i);
        }
        foreach (var at in Bins)
            Basket(page.Prop(V(at.x, Grade, at.y), Facing(at)));
        for (int i = 0; i < Flowers.Length; ++i)
        {
            var at = Flowers[i];
            Border(page.Prop(V(at.x, Grade, at.y), Along(at), 1), i, at);
        }
    }

    // Local forward is the direction in which the paper lies down.
    static Vector2 Roadside(Vector2 root, out Vector2 tangent)
    {
        float gap = float.MaxValue;
        Vector2 offset = Vector2.up;
        tangent = Vector2.right;
        foreach (var road in ExploreLayout.Roads)
        for (int i = 1; i < road.line.Length; ++i)
        {
            var a = road.line[i - 1];
            var delta = road.line[i] - a;
            var axis = new Vector2(delta.x, delta.z);
            if (axis.sqrMagnitude < .0001f) continue;
            var rel = root - new Vector2(a.x, a.z);
            var across = rel - axis * Clamp01(Vector2.Dot(rel, axis) / axis.sqrMagnitude);
            if (across.sqrMagnitude >= gap) continue;
            gap = across.sqrMagnitude;
            offset = across;
            tangent = axis;
        }
        tangent.Normalize();
        return offset.normalized;
    }

    static float Facing(Vector2 at) => Roadside(at, out _).y > 0 ? 0 : 180;

    static float Along(Vector2 at)
    {
        var outward = Roadside(at, out var tangent);
        // Lamps lie along the forward tangent. Rake the crowns the other way, off the walking line.
        var direction = -tangent + outward * .28f;
        var tip = at + direction * 2.54f;
        if (!ExploreGroundLots.Inside(V(tip.x, 0, tip.y), ExploreLayout.Bounds)) direction = tangent;
        return Atan2(direction.x, direction.y) * Rad2Deg;
    }

    static void Bench(ExplorePress p, int seed)
    {
        string slat = seed % 3 == 1 ? "A94C31" : "B76B3D";
        for (int side = -1; side <= 1; side += 2)
        {
            float x = .494f * side;
            p.Box(x, .018f, 0, .089f, .034f, .31f, Frame);
            p.Beam(V(x, .03f, -.116f), V(x, .238f, -.073f), .041f, .044f, Pine);
            p.Beam(V(x, .03f, .116f), V(x, .238f, .073f), .041f, .044f, Pine);
            p.Box(x, .212f, 0, .057f, .034f, .297f, Frame);
            p.Beam(V(x, .142f, .106f), V(x, .518f, .151f), .034f, .034f, Frame);
            p.Box(x, .309f, -.101f, .037f, .186f, .036f, Pine);
            p.Box(x, .397f, 0, .056f, .041f, .274f, GoldLeaf);
        }
        for (int j = -1; j <= 1; ++j)
            p.Box(0, .247f, .101f * j, 1.32f, .039f, .093f, j == 0 ? Heart : slat);
        p.Box(0, .407f, .097f, 1.32f, .088f, .036f, slat);
        p.Box(0, .513f, .106f, 1.32f, .088f, .036f, Heart);
        p.Box(0, .562f, .105f, 1.32f, .012f, .039f, Core);
        if (seed % 3 != 1) return;
        // A two-page booklet with a bent corner, left open on a few seats.
        p.Box(-.196f, .274f, -.02f, .238f, .017f, .149f, Blue, -12);
        p.Box(-.196f, .288f, -.02f, .222f, .016f, .14f, Cream, -12);
        p.Box(-.196f, .298f, -.02f, .009f, .008f, .14f, GoldLeaf, -12);
        p.Tri(V(-.308f, .298f, -.048f), V(-.25f, .298f, -.1f), V(-.269f, .339f, -.075f), Core);
    }

    static void Basket(ExplorePress p)
    {
        p.Box(0, .025f, 0, .354f, .05f, .272f, Frame);
        p.Box(0, .193f, 0, .306f, .311f, .243f, Blue);
        for (int i = -2; i <= 2; ++i)
        {
            p.Box(i * .062f, .179f, -.131f, .051f, .249f, .026f, i % 2 == 0 ? Heart : Paper.Tan);
            p.Box(i * .062f, .179f, .131f, .051f, .249f, .026f, Heart);
        }
        p.Box(0, .322f, 0, .329f, .038f, .289f, Frame);
        p.Box(0, .348f, 0, .303f, .024f, .253f, Ink);
        for (int side = -1; side <= 1; side += 2)
            p.Box(side * .153f, .389f, 0, .021f, .124f, .213f, Frame);
        p.Box(0, .459f, 0, .38f, .04f, .304f, Teal);
        p.Box(0, .433f, -.14f, .38f, .021f, .024f, GoldLeaf);
    }
}
