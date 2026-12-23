using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Spatial index for solid wings and waterways, independent of building labels and courtyards.</summary>
internal sealed class ExploreGroundLots
{
    const float Cell = 5f;
    const float Radius = .211f;

    // A visible cut through a facade only affects picking. The footprint stays solid.
    internal static System.Func<Ray, ExploreLayout.Block, float, float, bool> OpenSection;

    readonly struct Lot
    {
        internal readonly float minX, minZ, maxX, maxZ;
        internal readonly Vector3[] polygon;

        internal Lot(ExploreLayout.Block b)
        {
            minX = b.minX;
            minZ = b.minZ;
            maxX = b.maxX;
            maxZ = b.maxZ;
            polygon = null;
        }

        internal Lot(Vector3[] points)
        {
            polygon = points;
            minX = maxX = points[0].x;
            minZ = maxZ = points[0].z;
            foreach (var p in points)
            {
                minX = Min(minX, p.x);
                minZ = Min(minZ, p.z);
                maxX = Max(maxX, p.x);
                maxZ = Max(maxZ, p.z);
            }
        }

        internal bool Near(Vector3 p)
        {
            float dx = p.x - Clamp(p.x, minX, maxX);
            float dz = p.z - Clamp(p.z, minZ, maxZ);
            return dx * dx + dz * dz <= Radius * Radius;
        }
    }

    readonly Dictionary<Vector2Int, List<Lot>> lots = new();
    readonly List<ExploreLayout.Road> decks = new();

    internal ExploreGroundLots()
    {
        foreach (var block in ExploreLayout.Blocks) Add(new Lot(block));
        // Journal silhouettes are approximate. Both modes use the imported banks for collisions.
        foreach (var road in ExploreLayout.Roads)
            if (road.type == "bridge" && road.width > Radius * 2) decks.Add(road);
    }

    static int Index(float x) => FloorToInt(x / Cell);

    void Add(Lot lot)
    {
        int east = Index(lot.maxX + Radius), north = Index(lot.maxZ + Radius);
        for (int z = Index(lot.minZ - Radius); z <= north; ++z)
        for (int x = Index(lot.minX - Radius); x <= east; ++x)
        {
            var key = new Vector2Int(x, z);
            if (!lots.TryGetValue(key, out var group)) lots.Add(key, group = new List<Lot>());
            group.Add(lot);
        }
    }

    static bool Touches(Vector3 p, Vector3 a, Vector3 b, float width)
    {
        var d = b - a;
        var offset = p - a;
        d.y = offset.y = 0;
        float t = d.sqrMagnitude == 0 ? 0 : Clamp01(Vector3.Dot(offset, d) / d.sqrMagnitude);
        return (offset - d * t).sqrMagnitude <= width * width;
    }

    internal static bool Inside(Vector3 p, Vector3[] polygon, bool shore = false)
    {
        bool inside = false;
        var a = polygon[^1];
        foreach (var b in polygon)
        {
            if (shore && Touches(p, a, b, Radius)) return true;
            if ((a.z > p.z) != (b.z > p.z) && p.x < a.x + (p.z - a.z) * (b.x - a.x) / (b.z - a.z))
                inside = !inside;
            a = b;
        }
        return inside;
    }

    bool OnBridge(Vector3 p)
    {
        foreach (var deck in decks)
        for (int i = 1; i < deck.line.Length; ++i)
            if (Touches(p, deck.line[i - 1], deck.line[i], deck.width * .5f - Radius)) return true;
        return false;
    }

    static bool Clip(float origin, float direction, float low, float high, ref float near, ref float far)
    {
        if (direction == 0) return origin >= low && origin <= high;
        float a = (low - origin) / direction;
        float b = (high - origin) / direction;
        near = Max(near, Min(a, b));
        far = Min(far, Max(a, b));
        return near <= far;
    }

    // A pick on a high roof would otherwise land on an unrelated street behind it.
    internal static bool FirstWall(Ray ray, float limit, out Vector3 hit)
    {
        bool found = false;
        var o = ray.origin;
        var d = ray.direction;
        foreach (var b in ExploreLayout.Blocks)
        {
            if (b.height <= 0) continue;
            float near = Max(0, (b.height - o.y) / d.y), far = limit;
            if (!Clip(o.x, d.x, b.minX, b.maxX, ref near, ref far) ||
                !Clip(o.z, d.z, b.minZ, b.maxZ, ref near, ref far) || near >= limit) continue;
            if (OpenSection?.Invoke(ray, b, near, far) == true) continue;
            found = true;
            limit = near;
        }
        hit = ray.GetPoint(limit);
        return found;
    }

    internal bool Blocked(Vector3 p, bool onDeck = false)
    {
        if (!lots.TryGetValue(new Vector2Int(Index(p.x), Index(p.z)), out var group)) return false;
        foreach (var lot in group)
        {
            if (!lot.Near(p)) continue;
            if (lot.polygon == null) return true;
            if (!onDeck && Inside(p, lot.polygon, true) && !OnBridge(p)) return true;
        }
        return false;
    }
}
