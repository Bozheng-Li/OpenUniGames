using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>
/// Moves the existing reader over the open campus. With the bridges bound and posed,
/// <code>
/// var gate = CampusAtlas.Current.site[0];
/// var trail = new ExploreTrail(campus, floors, gate.origin + gate.entry, null);
/// if (trail.Aim(gate.Waypoint)) trail.Step(Vector3.zero, .1f, 0);
/// Debug.Log(trail.Position);
/// </code>
/// </summary>
internal sealed class ExploreTrail : ITravelTrail
{
    const float Arrival = .0001f, RailAssist = .79f, AssistRate = .58f;
    const int RetryLimit = 2;
    readonly ExploreGround ground;
    readonly ExploreTrailMap map;
    readonly ExploreTrailSearch search;
    readonly Queue<(Vector3 point, int node)> route = new();
    Vector3 destination;
    int retries;

    public Vector3 Position { get; private set; }
    public float Side => ground.Side(Position);
    internal bool Moving => route.Count > 0;
    internal bool Adjusted { get; private set; }
    internal Vector3 Destination => Moving ? destination : Position;
    internal int Visited => map.Visited;
    internal int MarkCount => Data.marks.Length;
    internal bool Known(int id) => id >= 0 && id < MarkCount && Data.marks[id] >= 0;
    internal IReadOnlyList<(Vector3 a, Vector3 b)> Trace => map.Trace;
    internal ExploreTrailData Data => map.Data;

    internal Footprints Floors { get; }

    internal ExploreTrail(Campus campus, Footprints floors, Vector3 start, ExploreTrailData saved)
    {
        Floors = floors;
        ground = new ExploreGround(campus, floors);
        search = new ExploreTrailSearch(ground);
        if (saved != null && saved.marks?.Length == Campus.Names.Length && saved.IsValid())
            start = saved.RefitBridges(campus, ground, start);
        if (!ground.Sample(start, out float level) && !ExploreRelocation.Nearest(ground,ref start,out level) && !RestoreFooting(saved, ref start, out level))
        {
            var gate = CampusAtlas.Current.site[0];
            start = gate.origin + gate.entry;
            if (!ground.Sample(start, out level))
                throw new InvalidOperationException("The campus entrance has no walkable surface.");
        }
        start.y = level;
        Position = start;
        map = new ExploreTrailMap(ground, start, saved);
    }

    // A new wing may cover a place recorded on an earlier edition. Resume on the
    // nearest surviving footprint in the same graph, never inside the new building.
    bool RestoreFooting(ExploreTrailData saved, ref Vector3 start, out float level)
    {
        level = 0;
        if (saved == null || !saved.IsValid()) return false;
        int nearest = -1;
        float distance = float.PositiveInfinity;
        for (int i = 0; i < saved.points.Count; ++i)
        {
            var p = saved.points[i];
            float gap = (p - start).sqrMagnitude;
            if (gap >= distance || !ground.Sample(p, out float y) || Abs(y - p.y) > ExploreGround.Stride)
                continue;
            nearest = i;
            distance = gap;
            level = y;
        }
        if (nearest < 0) return false;
        saved.anchor = nearest;
        start = saved.points[nearest];
        return true;
    }

    public bool Sample(Vector3 at, out float y) => ground.Sample(at, out y);
    internal Vector3 Bookmark(int id) => map.Bookmark(id);
    public void Cancel() => route.Clear();

    public void Land(Vector3 foot)
    {
        Cancel();
        if (!ground.Sample(foot, out float y) || Abs(y - foot.y) > ExploreGround.Stride)
            throw new InvalidOperationException("Unsafe landing on the walker's page.");
        foot.y = y;
        Position = foot;
        map.Land(foot);
    }

    internal bool Click(Ray ray)
    {
        Cancel();
        Adjusted = false;
        if (!ground.Target(ray, Position, out var point, out var changed)) return false;
        if (!search.Plan(Position, point, route, out destination, true)) return false;
        Adjusted = changed || destination != point;
        retries = RetryLimit;
        return true;
    }

    public bool Aim(Vector3 goal)
    {
        Cancel();
        Adjusted = false;
        if (!ground.Sample(goal, out float y)) return false;
        goal.y = y;
        if (!search.Plan(Position, goal, route, out destination)) return false;
        retries = RetryLimit;
        return true;
    }

    internal bool Visit(int id)
    {
        Cancel();
        Adjusted = false;
        if (!map.Route(Position, id, route)) return false;
        destination = Bookmark(id);
        return true;
    }

    internal void Step(Vector3 direction, float distance, float air)
    {
        direction.y = 0;
        bool manual = direction.sqrMagnitude > 0;
        if (manual)
        {
            Cancel();
            direction.Normalize();
        }
        while (distance > 0 && (manual || Moving))
        {
            float step = Min(distance, ExploreGround.Stride);
            Vector3 target;
            bool arriving = false;
            int node = -1;
            if (manual)
            {
                target = air > 0 ? Position + direction * step : Approach(direction, step);
            }
            else
            {
                var waypoint = route.Peek().point;
                node = route.Peek().node;
                var delta = waypoint - Position;
                delta.y = 0;
                float remaining = delta.magnitude;
                if (remaining < Arrival)
                {
                    if (node >= 0) map.Arrive(node);
                    route.Dequeue();
                    continue;
                }
                arriving = remaining <= step;
                if (arriving) step = remaining;
                target = arriving ? waypoint : Position + delta * (step / remaining);
            }

            if (!ground.Step(Position, target, out var next))
            {
                // A fractional frame can graze a rounded corner between the planner's samples.
                // Keep the parallel component and approach the same waypoint again.
                if (!Slide(target, out next) && (manual || !RoundCorner(target, out next)))
                {
                    Cancel();
                    // A click may need a new approach to the last riser. A map route
                    // must never leave its recorded edges, even when a prop has moved.
                    if (!manual && node < 0 && retries > 0)
                    {
                        --retries;
                        search.Plan(Position, destination, route, out _);
                    }
                    return;
                }
                arriving = false;
            }
            if (node < 0) map.Record(Position, next);
            else if (arriving) map.Arrive(node);
            Position = next;
            if (arriving) route.Dequeue();
            distance -= step;
        }
    }

    // Align a straight approach to the gate slit and the offset western stair rail.
    // Diagonal input always overrides the assist, and the stride length stays constant.
    Vector3 Approach(Vector3 direction, float step)
    {
        var atlas = CampusAtlas.Current;
        var gate = atlas.site[(int)CampusAtlas.Landmark.FlightGate];
        var school = atlas.site[(int)CampusAtlas.Landmark.TeachingB];
        var slot = gate.origin + gate.room - Position;
        var stair = school.origin + school.entry - Position;
        if (direction.x == 0 && gate.RoomWeight(Position) > .5f && Abs(slot.x) < gate.volume.x)
            direction.x = Clamp(slot.x / step, -AssistRate, AssistRate);
        else if (direction.z == 0 && direction.x > 0 && Abs(stair.x) < school.volume.y && Abs(stair.z) < RailAssist)
            direction.z = Clamp(stair.z / step, -AssistRate, AssistRate);
        return Position + direction.normalized * step;
    }

    bool Slide(Vector3 target, out Vector3 next)
    {
        var along = target;
        along.x = Position.x;
        if (along.z != Position.z && ground.Step(Position, along, out next)) return true;
        target.z = Position.z;
        next = Position;
        return target.x != Position.x && ground.Step(Position, target, out next);
    }

    bool RoundCorner(Vector3 target, out Vector3 next)
    {
        var forward = target - Position;
        forward.y = 0;
        var side = new Vector3(forward.z, 0, -forward.x);
        return ground.Step(Position, Position + (forward + side) * .5f, out next) ||
               ground.Step(Position, Position + (forward - side) * .5f, out next);
    }
}
