using System;
using System.Collections.Generic;
using UnityEngine;

/// <summary>Local save payload. Links index the actual steps taken, including branches and intersections.</summary>
[Serializable]
internal sealed class ExploreTrailData
{
    public List<Vector3> points = new();
    public List<Vector2Int> links = new();
    public int[] marks;
    public int anchor;
    public bool leftGate;

    // Several bridges moved or changed pitch without changing the atlas edition.
    // Re-seat the old steps on the live pleats while preserving every recorded link.
    internal Vector3 RefitBridges(Campus world, ExploreGround ground, Vector3 start)
    {
        var roads = CampusAtlas.Current.road;
        var edge = new float[roads.Length];
        for (int i = 0; i < roads.Length; ++i)
        {
            var road = roads[i];
            var bridge = world.bridges[i];
            edge[i] = road.channel * .5f;
            bool Stranded(Vector3 p) =>
                Mathf.Abs(Vector3.Dot(p - road.centre, road.Side)) <= edge[i] &&
                Mathf.Abs(Vector3.Dot(p - road.centre, road.axis)) <= road.Span * .5f &&
                !bridge.Surface(p, out _);
            if (!Stranded(start) && !points.Exists(Stranded)) continue;
            while (edge[i] > 0 && !bridge.Surface(road.centre + road.Side * edge[i], out _))
                edge[i] -= ExploreGround.Stride;
        }
        Vector3 Align(Vector3 p)
        {
            for (int i = 0; i < roads.Length; ++i)
            {
                var road = roads[i];
                var offset = p - road.centre;
                float side = Vector3.Dot(offset, road.Side);
                float past = Mathf.Abs(Vector3.Dot(offset, road.axis)) - road.Span * .5f;
                if (Mathf.Abs(side) > road.channel * .5f || past > ExploreTrailMap.Longest) continue;
                p -= road.Side * (side - Mathf.Clamp(side, -edge[i], edge[i]));
                if (ground.Sample(p, out float y)) p.y = y;
                return p;
            }
            return p;
        }
        var original = points;
        points = points.ConvertAll(Align);
        if (IsValid()) return Align(start);
        points = original;
        return start;
    }

    public bool IsValid(bool legacy=false)
    {
        if (points == null || links == null || marks == null ||
            marks.Length < Campus.Names.Length || marks.Length > ExploreLayout.Count ||
            points.Count == 0 || anchor < 0 || anchor >= points.Count || marks[0] != 0) return false;
        foreach (int id in marks)
            if (id < -1 || id >= points.Count) return false;
        foreach (var p in points)
            if (!(Mathf.Abs(p.y)<=Campus.Landing+1) || !float.IsFinite(p.x) || !float.IsFinite(p.z) ||
                !legacy&&!ExploreGround.Contains(p) || legacy&&(Mathf.Abs(p.x)>310||Mathf.Abs(p.z)>225)) return false;
        foreach (var edge in links)
            if (edge.x < 0 || edge.y < 0 || edge.x >= points.Count || edge.y >= points.Count ||
                edge.x == edge.y || Vector3.Distance(points[edge.x], points[edge.y]) > ExploreTrailMap.Longest)
                return false;
        return true;
    }
}

/// <summary>Snap nearby footprints only across clear ground. Map routes never fall back to unexplored cells.</summary>
internal sealed class ExploreTrailMap
{
    const float Spacing = .62f, Join = .37f, VisitRadius = 3.46f, DoorRadius = 1.27f;
    internal const float Longest = Spacing + Join + ExploreGround.Stride * 2 + ExploreGround.MaxRiser;
    readonly ExploreGround ground;
    readonly CampusAtlas atlas = CampusAtlas.Current;
    readonly List<(Vector3 a, Vector3 b)> trace = new();
    readonly List<List<int>> adjacent = new();
    readonly float leaveRadius;

    internal ExploreTrailData Data { get; }
    internal IReadOnlyList<(Vector3 a, Vector3 b)> Trace => trace;
    internal int Visited { get; private set; }
    Vector3 Anchor => Data.points[Data.anchor];

    internal ExploreTrailMap(ExploreGround ground, Vector3 start, ExploreTrailData saved)
    {
        this.ground = ground;
        leaveRadius = Vector3.Distance(atlas.road[0].Start, atlas.centres[0]) - DoorRadius;
        Data = saved ?? new ExploreTrailData { marks = new int[ExploreLayout.Count] };
        if (saved == null)
        {
            Array.Fill(Data.marks, -1);
            Data.points.Add(start);
            Data.marks[0] = 0;
        }
        else if (!saved.IsValid()) throw new ArgumentException("Invalid campus trail.", nameof(saved));
        // The first twelve bookmark slots never move. Additional doors are append-only.
        int count = Data.marks.Length;
        if (count < ExploreLayout.Count)
        {
            Array.Resize(ref Data.marks, ExploreLayout.Count);
            Array.Fill(Data.marks, -1, count, Data.marks.Length - count);
        }

        for (int i = 0; i < Data.points.Count; ++i) adjacent.Add(new List<int>(2));
        foreach (var link in Data.links) Link(link.x, link.y);
        for (int i = 0; i < Campus.Names.Length; ++i)
            if (Data.marks[i] >= 0) Visited |= 1 << i;

        if (Vector3.Distance(Anchor, start) > Longest || !Clear(Anchor, start))
        {
            int resumed = Data.points.IndexOf(start);
            Data.anchor = resumed >= 0 ? resumed : Add(start);
        }
    }

    internal Vector3 Bookmark(int id) => Data.points[Data.marks[id]];

    bool Clear(Vector3 a, Vector3 b) => ground.Connect(a, b) && ground.Connect(b, a);

    int Add(Vector3 point)
    {
        adjacent.Add(new List<int>(2));
        Data.points.Add(point);
        return Data.points.Count - 1;
    }

    void Link(int a, int b)
    {
        adjacent[a].Add(b);
        adjacent[b].Add(a);
        trace.Add((Data.points[a], Data.points[b]));
    }

    void Pin(Vector3 point, bool corner)
    {
        if (point == Anchor) return;
        int next = -1;
        float radius = Join * Join;
        // An exact bend keeps the walk reversible even when the next step grazes a corner.
        if (!corner)
        {
            for (int i = 0; i < Data.points.Count; ++i)
            {
                var candidate = Data.points[i];
                float d = (point - candidate).sqrMagnitude;
                if (d > radius || !Clear(candidate, point) || !Clear(Anchor, candidate)) continue;
                next = i;
                radius = d;
            }
        }
        if (next < 0) next = Add(point);
        if (Data.anchor == next) return;
        if (!adjacent[Data.anchor].Contains(next))
        {
            Link(Data.anchor, next);
            Data.links.Add(new Vector2Int(Data.anchor, next));
        }
        Arrive(next);
    }

    internal void Arrive(int next)
    {
        Data.anchor = next;
        Discover();
    }

    // An aerial shortcut is not a walkable edge. Rejoin an existing island of
    // footsteps only when the final short stride is possible in both directions.
    internal void Land(Vector3 foot)
    {
        if (Vector3.Distance(foot, atlas.centres[0]) >= leaveRadius) Data.leftGate = true;
        float distance = Longest;
        int nearest = -1;
        for (int i = 0; i < Data.points.Count; ++i)
        {
            float gap = Vector3.Distance(Data.points[i], foot);
            if (gap >= distance || !Clear(foot, Data.points[i])) continue;
            distance = gap;
            nearest = i;
        }
        if (nearest < 0) Arrive(Add(foot));
        else
        {
            Arrive(nearest);
            if (distance > Join) Pin(foot, true);
        }
    }

    void Discover()
    {
        foreach (var place in ExploreLayout.Points)
        {
            var d = (Anchor - place.entrance).sqrMagnitude;
            if (d > place.radius * place.radius || Data.marks[place.id] >= 0 &&
                d >= (Bookmark(place.id) - place.entrance).sqrMagnitude) continue;
            if (ground.Sweep(Anchor, place.entrance, out _)) Data.marks[place.id] = Data.anchor;
        }
        int i = atlas.Nearest(Anchor);
        var site = atlas.site[i];
        int id = i == 0 ? Campus.Names.Length - 1 : i;
        if (i == 0 && !Data.leftGate) return;
        float gap = Vector3.Distance(Anchor, site.Waypoint);
        if (gap > VisitRadius && Vector3.Distance(Anchor, site.origin) > VisitRadius &&
            Vector3.Distance(Anchor, site.origin + site.entry) > DoorRadius && site.RoomWeight(Anchor) < .5f) return;
        if (Data.marks[id] >= 0 && gap >= Vector3.Distance(Bookmark(id), site.Waypoint)) return;
        Data.marks[id] = Data.anchor;
        Visited |= 1 << id;
    }

    internal void Record(Vector3 previous, Vector3 point)
    {
        if (!Data.leftGate && Vector3.Distance(point, atlas.centres[0]) >= leaveRadius)
            Data.leftGate = true;
        if (!Clear(Anchor, point)) Pin(previous, true);
        if ((point - Anchor).sqrMagnitude >= Spacing * Spacing) Pin(point, false);
    }

    internal bool Route(Vector3 current, int id, Queue<(Vector3 point, int node)> route)
    {
        if (id < 0 || id >= Data.marks.Length || Data.marks[id] < 0) return false;
        int target = Data.marks[id];
        var previous = new int[adjacent.Count];
        var cost = new float[adjacent.Count];
        Array.Fill(cost, float.PositiveInfinity);
        var open = new SortedSet<(float cost, int index)>();
        open.Add((0, Data.anchor));
        cost[Data.anchor] = 0;
        while (open.Count > 0)
        {
            var item = open.Min;
            open.Remove(item);
            int from = item.index;
            if (from == target)
            {
                var path = new Stack<int>();
                for (int n = target; n != Data.anchor; n = previous[n]) path.Push(n);
                if (current != Anchor) route.Enqueue((Anchor, Data.anchor));
                foreach (var n in path) route.Enqueue((Data.points[n], n));
                return true;
            }
            foreach (int next in adjacent[from])
            {
                var a = Data.points[from];
                var b = Data.points[next];
                float travel = item.cost + Vector3.Distance(a, b);
                if (travel >= cost[next] || !ground.Connect(a, b)) continue;
                open.Remove((cost[next], next));
                previous[next] = from;
                cost[next] = travel;
                open.Add((travel, next));
            }
        }
        return false;
    }
}
