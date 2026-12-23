using UnityEngine;
using static UnityEngine.Mathf;
using Landmark = CampusAtlas.Landmark;

/// <summary>Samples the unfolded scene at a specified floor. Both routing and motion use the same sweep.</summary>
internal sealed class ExploreGround
{
    // Footpaths' local dimensions for the few surfaces without a PaperVolume.
    const float PyramidHalf = 1.648f;
    const float SnowHalf = 1.189f, SnowStart = .19f, SnowEnd = 2.746f;
    const float SnowBase = .195f, SnowRise = .111f, SnowTread = .412f;
    const int SnowSteps = 4;
    internal const float Stride = .085f;
    internal const float MaxRiser = .53f;
    const float StepUp = .25f, TopProbe = .76f, TreadAllowance = .10f;
    const float RayPitch = .066f, RaySlope = .095f;
    const float PaperTop = .029f, ProbeSpacing = .18f, ProbeRadius = 12;
    const int Bearings = 32;
    const int Refinements = 7;

    readonly CampusAtlas atlas = CampusAtlas.Current;
    readonly ExploreGroundLots lots = ExploreLayout.Lots;
    readonly Campus campus;
    readonly Footprints floors;
    readonly float low, high;

    internal ExploreGround(Campus campus, Footprints floors)
    {
        this.campus = campus;
        this.floors = floors;
        low = -Stride;
        high = Campus.Landing + Stride;
        foreach (var bridge in campus.bridges)
        foreach (var joint in bridge.joints)
        {
            low = Min(low, joint.y - Stride);
            high = Max(high, joint.y + Stride);
        }
    }

    bool InStacks(Vector3 at)
    {
        var library = atlas.site[(int)Landmark.Library];
        return at.x < library.origin.x - library.volume.x && library.RoomWeight(at) > .5f;
    }

    internal float Side(Vector3 at)
    {
        if (InStacks(at) && !floors.Sample(at, 0, false, true, out _, out _)) return 1;
        return atlas.site[(int)Landmark.FlightGate].RoomWeight(at);
    }

    bool Footing(Vector3 p, bool survey, out float y, out bool deck)
    {
        // The planning flag opens the gate threshold but keeps tables solid.
        bool narrow = atlas.site[(int)Landmark.FlightGate].RoomWeight(p) > .5f;
        if (floors.Sample(p, 0, narrow, true, out y, out deck)) return true;
        // Reserve a small stride margin at the bottom of stair flights when surveying.
        // Higher up, the quay landing overlaps its last tread and needs the full step.
        bool allowLip = !survey || p.y > MaxRiser;
        if (allowLip && floors.Sample(p, TreadAllowance, narrow, true, out y, out deck)) return true;
        // A low deck can end underneath a rising gallery. Probe from the base
        // page as well so clearance doesn't depend on which side we walked from.
        if (p.y > PaperTop && p.y <= StepUp)
        {
            var lower = p;
            lower.y = 0;
            if (floors.Sample(lower, 0, narrow, true, out y, out deck)) return true;
        }
        return InStacks(p) && floors.Sample(p, 0, true, true, out y, out deck);
    }

    internal static bool Contains(Vector3 p) =>
        float.IsFinite(p.x) && float.IsFinite(p.z) && CampusAtlas.Current.Contains(p);

    bool Surface(Vector3 p, out float y, bool survey = false)
    {
        y = 0;
        if (!Contains(p)) return false;
        for (int i = 0; i < atlas.road.Length; ++i)
        {
            var road = atlas.road[i];
            var d = p - road.centre;
            if (Abs(Vector3.Dot(d, road.axis)) > road.Span * .5f ||
                Abs(Vector3.Dot(d, road.Side)) > road.channel * .5f) continue;
            var bridge = campus.bridges[i];
            return bridge.bound && bridge.Surface(p, out y) && !lots.Blocked(p, onDeck: true);
        }
        if (lots.Blocked(p)) return false;

        var snow = p - atlas.centres[(int)Landmark.Library];
        var scale=CampusScale.Read;
        int stair=FloorToInt((-snow.z-scale.snowOrigin)/scale.snowTread);
        if (Abs(snow.x)<=SnowHalf && stair>=0 && stair<scale.snowRise.Length)
        {
            y=.187f+scale.snowRise[stair];
            return true;
        }
        if(atlas.Pontoon(p,out y))return floors.ClearPontoon(p,y);
        var pyramid = p - atlas.centres[(int)Landmark.Assembly];
        if (Max(Abs(pyramid.x), Abs(pyramid.z)) < PyramidHalf) return false;
        if (!Footing(p, survey, out y, out bool deck)) return false;
        if(!deck && Max(Abs(pyramid.x),Abs(pyramid.z))<3.47f)y=.34f;
        return atlas.Shoreline(p,deck,ref y);
    }

    internal bool Sample(Vector3 p, out float y)
    {
        if (Surface(p, out y)) return true;
        // Several waypoints are specified at zero even on a raised clock or plinth.
        p.y += TopProbe;
        return Surface(p, out y);
    }

    // Only reversible steps may enter the footprint graph. In particular, avoid silently
    // dropping from the classroom to its pilotis when they share the same plan position.
    bool Advance(Vector3 from, Vector3 target, out Vector3 next, bool survey)
    {
        next = target;
        next.y = from.y;
        if (!Surface(next, out float y, survey) || Abs(y - from.y) > MaxRiser) return false;
        next.y = y;
        if (from.y - y <= StepUp) return true;
        var previous = from;
        previous.y = y;
        return Surface(previous, out float back, survey) && Abs(back - from.y) < Stride;
    }

    internal bool Sweep(Vector3 from, Vector3 target, out Vector3 end, bool survey = false)
    {
        var span = target - from;
        span.y = 0;
        int steps = Max(1, CeilToInt(span.magnitude / Stride));
        end = from;
        for (int i = 1; i <= steps; ++i)
        {
            var point = i == steps ? target : from + span * (i / (float)steps);
            if (!Advance(end, point, out end, survey)) return false;
        }
        return true;
    }

    internal bool Connect(Vector3 from, Vector3 to, bool survey = false) =>
        Sweep(from, to, out var end, survey) && Abs(to.y - end.y) < Stride;

    // Use exactly the same reversible sweep as a saved edge, including sub-steps
    // that graze a curved corner by less than one floating-point unit.
    internal bool Step(Vector3 from, Vector3 target, out Vector3 next) =>
        Sweep(from, target, out next) && Connect(next, from);

    internal bool Target(Ray ray, Vector3 from, out Vector3 point, out bool adjusted)
    {
        point = default;
        adjusted = false;
        if (ray.direction.y > -RaySlope) return false;
        bool floor = Pick(ray, out point);
        float depth = ((floor ? Max(PaperTop, point.y) : PaperTop) - ray.origin.y) / ray.direction.y;
        if (depth < 0) return false;
        if (!ExploreGroundLots.FirstWall(ray, depth, out var hit) && floor) return true;
        adjusted = true;
        hit.y = PaperTop;
        return Nearby(hit, from, out point);
    }

    // Prefer the closest edge of the clicked footprint, breaking equal-distance
    // ties on the side facing the walker.
    bool Nearby(Vector3 hit, Vector3 from, out Vector3 point)
    {
        point = default;
        float distance = float.PositiveInfinity;
        for (float r = ProbeSpacing; r <= ProbeRadius; r += ProbeSpacing)
        {
            for (int i = 0; i < Bearings; ++i)
            {
                float angle = i * (2 * PI / Bearings);
                var axis = new Vector3(Cos(angle), 0, Sin(angle));
                var candidate = hit + axis * r;
                if (!Sample(candidate, out float y)) continue;
                float a = r - ProbeSpacing, b = r;
                for (int j = 0; j < Refinements; ++j)
                {
                    float mid = (a + b) * .5f;
                    if (Sample(hit + axis * mid, out _)) b = mid;
                    else a = mid;
                }
                // Leave a small clearance beyond the edge so smoothing can reach it.
                float gap = Min(r, b + Stride);
                candidate = hit + axis * gap;
                if (!Sample(candidate, out y)) continue;
                candidate.y = y;
                float cost = b + Vector3.Distance(candidate, from) * .0005f;
                if (cost >= distance) continue;
                distance = cost;
                point = candidate;
            }
            if (distance < float.PositiveInfinity) return true;
        }
        return false;
    }

    // The standable surfaces include procedural pleats, pontoons and inclined proxies
    // without raycastable meshes. Intersect the height field front to back.
    internal bool Pick(Ray ray, out Vector3 point)
    {
        point = default;
        if (ray.direction.y > -RaySlope) return false;
        float start = Max(0, (high - ray.origin.y) / ray.direction.y);
        float limit = (low - ray.origin.y) / ray.direction.y;
        for (float depth = start; depth <= limit + RayPitch; depth += RayPitch)
        {
            var p = ray.GetPoint(depth);
            if (!Surface(p, out float y) || y < p.y || y - p.y > RayPitch * 2) continue;
            float a = Max(start, depth - RayPitch), b = depth;
            for (int i = 0; i < Refinements; ++i)
            {
                float middle = (a + b) * .5f;
                var candidate = ray.GetPoint(middle);
                if (Surface(candidate, out float floor) && floor >= candidate.y) b = middle;
                else a = middle;
            }
            point = ray.GetPoint(b);
            if (!Surface(point, out y) || Abs(point.y - y) > RayPitch) continue;
            point.y = y;
            return true;
        }
        return false;
    }
}
