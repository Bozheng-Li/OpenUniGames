using System;
using UnityEngine;

/// <summary>Exploration-only streets in the same world coordinates as the open book.</summary>
[Serializable]
internal sealed class ExploreLayout
{
    // These fields are populated directly by JsonUtility.
#pragma warning disable CS0649
    [Serializable]
    public sealed class Point
    {
        public int id;
        public string name, form, sign;
        public Vector3 entrance, centre;
        public float radius, width, depth, yaw;
    }

    [Serializable]
    public sealed class Obstacle
    {
        public Vector3[] polygon;
    }

    [Serializable]
    public sealed class Block
    {
        public float minX, maxX, minZ, maxZ, height;
    }

    [Serializable]
    public sealed class Road
    {
        public Vector3[] line;
        public float width;
        public string type;
    }

    public Point[] points;
    public Vector3[] bounds;
    public Obstacle[] obstacles;
    public Block[] blocks;
    public Road[] roads;
#pragma warning restore CS0649

    const float DoorRadius = 2.35f;
    const float PairDistance = .015f;
    static ExploreLayout loaded,legacy;
    internal static ExploreLayout Legacy => legacy ??= Read();
    static ExploreLayout Current => loaded ??= ExploreCampusIndex.Bind(Legacy);
    [NonSerialized] ExploreGroundLots lots;
    internal static ExploreGroundLots Lots => Current.lots ??= new ExploreGroundLots();

    internal static Point[] Points => Current.points;
    internal static Vector3[] Bounds => Current.bounds;
    internal static Obstacle[] Obstacles => Current.obstacles;
    internal static Block[] Blocks => Current.blocks;
    internal static Road[] Roads => Current.roads;
    internal static int Count => Campus.Names.Length + Points.Length;

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    static void Reset() => loaded = legacy = null;

    static bool Finite(Vector3 p) => float.IsFinite(p.x) && float.IsFinite(p.y) && float.IsFinite(p.z);

    static void Check(Vector3[] path, int size)
    {
        if (path == null || path.Length < size || !Array.TrueForAll(path, Finite))
            throw new FormatException("Incomplete campus outline.");
    }

    static ExploreLayout Read()
    {
        var file = Resources.Load<TextAsset>("ExploreStreets");
        if (!file) throw new InvalidOperationException("Missing ExploreStreets.");
        var plan = JsonUtility.FromJson<ExploreLayout>(file.text);
        if (plan?.points == null) throw new FormatException("Missing exploration landmarks.");
        Check(plan.bounds, 3);
        for (int i = 0; i < plan.points.Length; ++i)
        {
            var p = plan.points[i];
            if (p == null || p.id != Campus.Names.Length + i || string.IsNullOrWhiteSpace(p.name) ||
                !Finite(p.entrance) || !Finite(p.centre) || !float.IsFinite(p.radius) || p.radius < 0 ||
                !float.IsFinite(p.width + p.depth + p.yaw))
                throw new FormatException($"Invalid exploration landmark at index {i}.");
            if (p.radius == 0) p.radius = DoorRadius;
        }

        plan.blocks ??= Array.Empty<Block>();
        plan.obstacles ??= Array.Empty<Obstacle>();
        plan.roads ??= Array.Empty<Road>();
        foreach (var b in plan.blocks)
            if (b == null || !(b.minX < b.maxX && b.minZ < b.maxZ && b.height >= 0) ||
                !float.IsFinite(b.minX + b.maxX + b.minZ + b.maxZ + b.height))
                throw new FormatException("Invalid exploration building outline.");
        foreach (var water in plan.obstacles) Check(water?.polygon, 3);
        foreach (var road in plan.roads)
        {
            Check(road?.line, 2);
            if (!float.IsFinite(road.width) || road.width <= 0)
                throw new FormatException("Invalid path width.");
        }
        return plan;
    }

    // Grounds keeps numbered trees and their volume proxies as separate children.
    // Hide only verified pairs inside a new footprint. Other trunk volumes include lamps.
    internal static int ClearConflicts(Campus world)
    {
        var openings = Lots;
        var grounds = world.ExploreGrounds;
        var volumes = grounds.GetComponentsInChildren<PaperVolume>();
        int removed = 0;
        for (int i = 0; grounds.Find($"Tree{i}", out var tree); ++i)
        {
            if (!tree.gameObject.activeSelf || !openings.Blocked(tree.position)) continue;
            foreach (var trunk in volumes)
            {
                if (trunk.purpose != PaperVolume.Use.Trunk) continue;
                var gap = trunk.transform.position - tree.position;
                if (gap.x * gap.x + gap.z * gap.z > PairDistance * PairDistance) continue;
                trunk.GetComponent<BoxCollider>().enabled = false;
                tree.gameObject.SetActive(false);
                ++removed;
                break;
            }
        }
        return removed;
    }
}
