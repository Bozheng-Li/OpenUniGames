using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Local A* for a fresh click. The recorded trail uses its own graph and never calls this search.</summary>
internal sealed class ExploreTrailSearch
{
    // A lattice narrower than the passage left for a side-on reader.
    const float Pitch = .30f, Layer = 1.2f, Weight = 1.37f;
    const int ExpansionLimit = 8192;
    static readonly Vector2Int[] Directions = {
        Vector2Int.up, Vector2Int.right, Vector2Int.down, Vector2Int.left,
        new(1, 1), new(1, -1), new(-1, -1), new(-1, 1)
    };

    readonly ExploreGround ground;
    readonly Dictionary<Vector3Int, (float cost, Vector3 at, Vector3Int parent)> best = new();
    readonly SortedSet<(float score, int ticket, Vector3Int cell)> open = new(
        Comparer<(float score, int ticket, Vector3Int cell)>.Create((a, b) =>
            a.score != b.score ? a.score.CompareTo(b.score) : a.ticket.CompareTo(b.ticket)));
    readonly HashSet<Vector3Int> closed = new();
    readonly List<Vector3> reverse = new();

    internal ExploreTrailSearch(ExploreGround ground) => this.ground = ground;

    internal bool Plan(Vector3 start, Vector3 goal, Queue<(Vector3 point, int node)> route,
                       out Vector3 landing, bool allowNear = false)
    {
        // Approaching the raised classroom from the new northern districts, the
        // pilotis share its plan coordinates. Aim for the actual foot of the stairs
        // first so distant origins cannot shift the lattice off the narrow landing.
        var school = CampusAtlas.Current.site[(int)CampusAtlas.Landmark.TeachingB];
        bool Upstairs(Vector3 p) => p.y >= school.Entrance.y - ExploreGround.Stride && school.RoomWeight(p) > 0;
        if (Upstairs(start) != Upstairs(goal) && Vector3.Distance(start, goal) > school.entry.magnitude)
        {
            var foot = school.origin + school.entry;
            if (ground.Sample(foot, out float y))
            {
                foot.y = y;
                if (Segment(start, foot, route, out _, false) &&
                    Segment(foot, goal, route, out landing, false)) return true;
                route.Clear();
            }
        }
        return Segment(start, goal, route, out landing, allowNear);
    }

    bool Segment(Vector3 start, Vector3 goal, Queue<(Vector3 point, int node)> route,
                 out Vector3 landing, bool allowNear)
    {
        landing = goal;
        if (ground.Connect(start, goal, true))
        {
            route.Enqueue((goal, -1));
            return true;
        }

        best.Clear();
        open.Clear();
        closed.Clear();
        int ticket = 0;
        var origin = new Vector3Int(0, RoundToInt(start.y / Layer), 0);
        var nearest = origin;
        float distance = Vector3.Distance(start, goal);
        open.Add((0, ticket++, origin));
        best[origin] = (0, start, origin);

        while (open.Count != 0 && closed.Count < ExpansionLimit)
        {
            var head = open.Min;
            open.Remove(head);
            var cell = head.cell;
            if (!closed.Add(cell)) continue;
            var current = best[cell];
            float gap = Vector3.Distance(current.at, goal);
            if (gap < Pitch * 3 && ground.Connect(current.at, goal, true))
            {
                Smooth(cell, origin, goal, route);
                return true;
            }
            if (gap < distance)
            {
                nearest = cell;
                distance = gap;
            }
            foreach (var d in Directions)
            {
                int x = cell.x + d.x, z = cell.z + d.y;
                var p = new Vector3(start.x + x * Pitch, current.at.y, start.z + z * Pitch);
                if (!ground.Sweep(current.at, p, out var next, true)) continue;
                var key = new Vector3Int(x, RoundToInt(next.y / Layer), z);
                if (closed.Contains(key)) continue;

                float cost = current.cost + Vector3.Distance(current.at, next);
                if (best.TryGetValue(key, out var old) && cost >= old.cost) continue;
                best[key] = (cost, next, cell);
                open.Add((cost + Weight * Vector3.Distance(next, goal), ticket++, key));
            }
        }
        // A visible inner court may be closed on every side. Only a mouse click can
        // settle for its closest accessible edge. Bookmarks need an exact arrival.
        if (!allowNear || nearest == origin) return false;
        landing = best[nearest].at;
        Smooth(best[nearest].parent, origin, landing, route);
        return true;
    }

    void Smooth(Vector3Int cell, Vector3Int origin, Vector3 goal, Queue<(Vector3 point, int node)> route)
    {
        reverse.Clear();
        reverse.Add(goal);
        for (var at = cell; at != origin; at = best[at].parent) reverse.Add(best[at].at);
        var anchor = best[origin].at;
        for (int i = reverse.Count - 1; i > 0; --i)
        {
            if (ground.Connect(anchor, reverse[i - 1], true)) continue;
            anchor = reverse[i];
            route.Enqueue((anchor, -1));
        }
        route.Enqueue((goal, -1));
    }
}
