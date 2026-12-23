using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

// Paper extension between the authored meadow and the new, larger walk boundary.
internal sealed partial class ExploreStreets
{
    static float Cross(Vector3 v, Vector3 w) => v.x * w.z - v.z * w.x;

    static Vector3 Furthest(Vector3 from, Vector3 dir, Vector3[] loop)
    {
        float length = 0;
        var a = loop[^1] - from;
        foreach (var p in loop)
        {
            var b = p - from;
            var edge = b - a;
            float cross = Cross(dir, edge);
            if (Abs(cross) > .000001f)
            {
                float t = Cross(a, dir) / cross;
                if (t >= -.0001f && t <= 1.0001f) length = Max(length, Cross(a, edge) / cross);
            }
            a = b;
        }
        return from + dir * length;
    }

    void Ground()
    {
        var pasture = Page("Unfolded margins");
        var backing = Page("Paper edges and new banks");
        var angles = new SortedSet<float>();
        Vector3 centre = V(0, 0, 31);
        foreach (var contour in new[] { atlas.boundary, ExploreLayout.Bounds })
            foreach (var v in contour) angles.Add(Atan2(v.z - centre.z, v.x - centre.x));
        Vector3 Edge(float a, bool inner) => Furthest(centre, V(Cos(a), 0, Sin(a)), inner ? atlas.boundary : ExploreLayout.Bounds);
        var north = Vector3.up;
        var previous = Edge(angles.Max, true);
        var far = Edge(angles.Max, false);
        foreach (var angle in angles)
        {
            var next = Edge(angle, true);
            var other = Edge(angle, false);
            pasture.Panel(previous, next, other, far, "a3c56e");
            var rim = (other - far).normalized;
            var strip = V(-rim.z, 0, rim.x) * .235f;
            backing.Panel(far, far + strip, other + strip, other, "efd38e");
            backing.Panel(far, other, other - north * .091f, far - north * .091f, "e1b364");
            backing.Panel(far - north * .091f, other - north * .091f, other - north * .48f, far - north * .48f, "9b6644");
            previous = next;
            far = other;
        }
        pasture.Finish(1);
        var ribbons = Page("College walks");
        var streets = Page("Second Avenue");
        for (int j = 0; j < ExploreLayout.Roads.Length; ++j)
        {
            var road = ExploreLayout.Roads[j];
            var lane = road.type == "walk" ? ribbons : streets;
            var path = road.line;
            float half = road.width * .5f;
            for (int k = 1; k < path.Length; ++k)
            {
                var a = path[k - 1];
                var b = path[k];
                var step = (b - a).normalized;
                float length = (b - a).magnitude;
                var across = V(-step.z, 0, step.x);
                float baseY = .009f + (j % 9) * .0008f;
                void Band(float from, float to, float wide, float off, float height, string hex)
                {
                    var left = a + north * height + across * (off - wide * .5f);
                    var right = left + across * wide;
                    lane.Panel(left + step * from, right + step * from, right + step * to, left + step * to, hex);
                }

                if (road.type == "bridge")
                {
                    int count = CeilToInt(length / .43f);
                    Band(0, length, road.width, 0, .026f, "88432b");
                    for (int i = 0; i < count; ++i)
                        Band(i * length / count, (i + 1) * length / count - .013f, road.width, 0, .033f,
                             i % 3 == 0 ? "fed795" : "edb476");
                    for (int side = -1; side <= 1; side += 2)
                    {
                        Band(0, length, .052f, side * (half - .082f), .039f, "a34125");
                        for (int i = 0; i <= 4; ++i)
                        {
                            var leg = a + step * (i * length / 4) + across * (side * (half + .035f));
                            lane.Box(leg.x, .169f, leg.z, .11f, .31f, .11f, "9c5636");
                            lane.Box(leg.x, .338f, leg.z, .14f, .052f, .14f, "ffd890");
                        }
                    }
                    continue;
                }

                bool avenue = road.type == "street";
                Band(-.14f, length + .14f, road.width + .14f, 0, .003f, "cda677");
                Band(-.145f, length + .145f, road.width, 0, baseY, avenue ? "8a8389" : "f5deaf");
                if (avenue)
                {
                    for (int i = 0; i < length; i += 2)
                        Band(i, Min(length, i + .94f), .076f, 0, .022f, "fff5cc");
                    for (int i = -1; i <= 1; i += 2)
                    {
                        Band(0, length, .12f, (half - .22f) * i, .019f, Cream);
                        Band(-.12f, length, 1.02f, (half + .57f) * i, .018f, "eed8b4");
                    }
                    if (k + 1 < path.Length)
                    {
                        var next = (path[k + 1] - b).normalized;
                        var turn = Cross(step, next);
                        if (Abs(turn) > .0001f)
                        {
                            // Continue the outer paving and paint across the opening of the bend.
                            var after = V(-next.z, 0, next.x);
                            var left = turn > 0 ? -after : across;
                            var right = turn > 0 ? -across : after;
                            void Bend(float inner, float outer, float height, string color)
                            {
                                var centreline = b + north * height;
                                lane.Panel(centreline + left * inner, centreline + left * outer,
                                    centreline + right * outer, centreline + right * inner, color);
                            }
                            Bend(half + .06f, half + 1.08f, .0178f, "eed8b4");
                            Bend(half - .28f, half - .16f, .0188f, Cream);
                        }
                    }
                }
                else
                {
                    Band(0, length, .061f, .9f * half, baseY + .0012f, "e3b785");
                    for (float s = .59f; s < length - .13f; s += 1.16f)
                    {
                        float span = (FloorToInt(s) % 3 == 1 ? .55f : .91f) * road.width;
                        Band(s, s + .011f, span, .018f, baseY + .0024f, "d8b687");
                    }
                }
                if (k < path.Length - 1) Disc(lane, b, baseY - .0006f, half, half, avenue ? "8a8389" : "f5deaf", 16);
            }
        }
        foreach (float x in new[] { -12, 39.35f, -49.45f })
        for (int i = -4; i <= 4; ++i)
            streets.Box(x, .025f, 69.55f + i * .39f, 1.79f, .004f, .215f, Cream);
        ribbons.Finish(0);
        streets.Finish();
        foreach (var water in ExploreLayout.Obstacles) Stream(backing, water.polygon);
        backing.Finish();
    }

    internal static void Disc(ExplorePress b, Vector3 centre, float y, float rx, float rz, string color, int count)
    {
        var left = centre + V(0, y, rz);
        for (int i = 1; i <= count; ++i)
        {
            float a = 2 * PI * i / count;
            var right = centre + V(Sin(a) * rx, y, Cos(a) * rz);
            b.Tri(centre + V(0, y), left, right, color);
            left = right;
        }
    }

    static void Stream(ExplorePress page, Vector3[] water)
    {
        // Clip ears for concave bends. The boardwalk sits just above its printed waves.
        var loop = new List<Vector3>(water);
        float area = 0;
        var previous = loop[^1];
        foreach (var p in loop)
        {
            var rim = V(0, .021f);
            area += Cross(previous, p);
            page.Beam(previous + rim, p + rim, .08f, .01f, "f4e0ab");
            previous = p;
        }
        float direction = Sign(area);
        while (loop.Count >= 3)
        {
            int count = loop.Count;
            for (int i = 0; i < count; ++i)
            {
                var a = loop[(i + count - 1) % count];
                var b = loop[i];
                var c = loop[(i + 1) % count];
                if (Cross(b - a, c - a) * direction <= 0) continue;
                bool skip = false;
                foreach (var p in loop)
                {
                    if (p == a || p == b || p == c) continue;
                    if (Cross(b - a, p - a) * direction > 0 && Cross(c - b, p - b) * direction > 0 &&
                        Cross(a - c, p - c) * direction > 0) { skip = true; break; }
                }
                if (skip) continue;
                var high = V(0, .021f);
                page.Tri(a + high, b + high, c + high, count % 2 == 0 ? "62babb" : "67c1bd");
                Vector3 mid = (a + b + c) / 3;
                float length = Clamp((c - b).magnitude * .17f, .07f, .47f);
                page.Box(mid.x, .023f, mid.z, length, .003f, .024f, "caf2d8");
                loop.RemoveAt(i);
                break;
            }
            if (loop.Count == count) break;
        }
    }
}
