using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

// A plan of the closed paper roofs. Footprints alone only describe the walkable
// storeys and leave the upper facade and the open ends of the library unguarded.
internal sealed partial class ExploreAirspace
{
    readonly CampusAtlas atlas;
    readonly CampusSheet sheet;
    readonly ITravelTrail trail;
    readonly ExploreFlightPlan plan;
    readonly float[] tops;
    readonly List<Bounds> bays = new();
    readonly Dictionary<int, List<Bounds>> lowObstacles = new();
    readonly Transform[] swans;
    readonly KemingFlock flock;
    readonly int width, depth;
    readonly Vector3 origin;
    readonly CampusAtlas.Water[] channels;
    readonly Vector3 bridge;
    const float GroundPad = .26f;

    internal ExploreAirspace(Campus campus, ExploreTrail trail, ExploreFlightPlan plan)
    {
        atlas = CampusAtlas.Current;
        border = Outline(atlas.boundary);
        this.trail = trail;
        this.plan = plan;
        channels = System.Array.FindAll(atlas.waters, w => w.id is "MoonBay" or "YueyaLake");
        bridge = System.Array.Find(atlas.places, w => w.id == "MoonBay").origin;
        var area = new Bounds(atlas.boundary[0], Vector3.zero);
        foreach (var p in atlas.boundary) area.Encapsulate(p);
        origin = area.min;
        width = 1 + CeilToInt(area.size.x / plan.chart);
        depth = 1 + CeilToInt(area.size.z / plan.chart);
        tops = new float[width * depth];
        bays.Add(new Bounds(atlas.centres[(int)CampusAtlas.Landmark.InkLake], V(19, 6, 11)));
        foreach (var channel in channels)
        {
            var box = new Bounds(channel.bank[0], Vector3.up * 6);
            foreach (var point in channel.bank) box.Encapsulate(point);
            bays.Add(box);
        }
        swans = campus.swans;
        Rasterize(campus.ExploreScenery);
        // The articulated lids may still be open when a walk is resumed indoors.
        foreach (var place in atlas.places)
        {
            if (place.floors < 1 || place.angle == 0 || place.id is "Qianjiang" or "Jinsha") continue;
            var corner = V(place.width * .5f, place.floors * CampusScale.Read.storey, place.depth * .5f);
            Stamp(place.origin - corner, place.origin + corner);
        }
    }

    internal ExploreAirspace(CampusSheet sheet, CampusTrail trail, ExploreFlightPlan plan, PaperModel[] models,
        KemingFlock flock = null)
    {
        this.sheet = sheet;
        this.flock = flock;
        border = sheet.border;
        this.trail = trail;
        this.plan = plan;
        var area = sheet.border.Bounds;
        // Keep the branches which reach past the cut edge in the raster.
        // This only pads the height samples. The border still limits travel.
        area.Expand(new Vector3(24*plan.chart,0,24*plan.chart));
        origin = area.min;
        width = 1 + CeilToInt(area.size.x / plan.chart);
        depth = 1 + CeilToInt(area.size.z / plan.chart);
        tops = new float[width * depth];
        foreach (var pond in sheet.waters)
        {
            if (!pond.navigable) continue;
            var bounds = pond.shore.Bounds;
            bounds.Expand(Vector3.up * 6);
            bays.Add(bounds);
        }
        swans = System.Array.Empty<Transform>();
        Rasterize(models);
    }

    internal float Roof(Vector3 p, float margin)
    {
        float height = sheet?.Elevation(p) ?? 0;
        int left = Column(p.x - margin), right = Column(p.x + margin);
        int near = Row(p.z - margin), far = Row(p.z + margin);
        for (int z = near; z <= far; ++z)
        {
            float dz = Max(0, Abs(p.z - (origin.z + (z + .5f) * plan.chart)) - plan.chart * .5f);
            for (int x = left; x <= right; ++x)
            {
                float dx = Max(0, Abs(p.x - (origin.x + (x + .5f) * plan.chart)) - plan.chart * .5f);
                if (dx * dx + dz * dz <= margin * margin + .00001f)
                    height = Max(height, tops[x + z * width]);
            }
        }
        return height;
    }

    internal bool Within(Vector3 p, float radius) => border.Contains(p,radius);

    internal bool OpenSky(Vector3 p, float margin) =>
        Within(p, margin) && Roof(p, margin) <= p.y + plan.nearHeight &&
        !Sheltered(p);

    internal bool Sheltered(Vector3 p)
    {
        if (sheet != null) return sheet.Room(p, GroundPad) != null;
        foreach (var site in atlas.site)
            if (site.RoomWeight(p) > .65f) return true;
        return false;
    }

    internal bool Afloat(Vector3 p)
    {
        if (sheet != null) return sheet.Wet(p,0,true);
        if (atlas.Pontoon(p, out _)) return false;
        float height = 0;
        if (!atlas.Shoreline(p, false, ref height))
        {
            var d = p - atlas.centres[(int)CampusAtlas.Landmark.InkLake];
            return Abs(d.x) >= (Abs(d.z) > 2.94f ? 1.84f : 1.28f);
        }
        foreach (var channel in channels)
        {
            if (!ExploreGroundLots.Inside(p, channel.bank)) continue;
            // The two stone crossings divide Yueya into three surveyed polygons.
            if (channel.id == "YueyaLake") return true;
            var d = p - bridge;
            float x = (d.x + 4.213f) / 2.51f, z = (d.z + 2.82f) / 1.76f;
            return Abs(d.x) > .97f && x * x + z * z > 1;
        }
        return false;
    }

    // Sample the folded bow, beam and stern separately. A turning circle would
    // forbid even straight passage in the narrow eastern channel.
    bool ClearBand(Vector3 p, float beam, float bottom, float top)
    {
        int left = Column(p.x - beam), right = Column(p.x + beam);
        int near = Row(p.z - beam), far = Row(p.z + beam);
        for (int z = near; z <= far; ++z)
        for (int x = left; x <= right; ++x)
        {
            if (!lowObstacles.TryGetValue(x + z * width, out var cuts)) continue;
            foreach (var cut in cuts)
            {
                if (cut.min.y>=top || cut.max.y<=bottom) continue;
                var closest = cut.ClosestPoint(p);
                float dx = closest.x - p.x, dz = closest.z - p.z;
                if (dx * dx + dz * dz <= beam * beam) return false;
            }
        }
        return true;
    }

    bool HullClear(Vector3 p, float beam)
    {
        if (!ClearBand(p,beam,p.y-.21f,p.y+.734f)) return false;
        for (int i = 0; i < swans.Length; ++i)
        {
            if (!swans[i]) continue;
            var d = swans[i].InverseTransformPoint(p);
            // The swan's bill is on its local +X axis.
            float dx = d.x - Clamp(d.x, -.76f, .86f);
            float side = .48f + beam / Max(.1f, swans[i].lossyScale.x);
            if (dx * dx + d.z * d.z < side * side) return false;
        }
        return true;
    }

    internal float RowingPace(Vector3 at, Vector3 course) => flock?.Pace(at,course) ?? 1;

    internal bool Water(Vector3 p, float bearing = 0) => Water(p,bearing,out _);

    internal bool Water(Vector3 p, float bearing, out bool yielding)
    {
        yielding=false;
        if (!Afloat(p)) return false;
        p.y = Deck(p);
        Vector3 bow = V(Sin(bearing * Deg2Rad), 0, Cos(bearing * Deg2Rad));
        Vector3 side = V(bow.z, 0, -bow.x);
        for (int i = -5; i <= 5; ++i)
        {
            var q = p + bow * (i * .2f * plan.radius[(int)ExploreRide.Skiff]);
            float beam = .398f - Max(0, Abs(i) - 3) * .12f;
            if (!Afloat(q) || !Afloat(q + side * beam) || !Afloat(q - side * beam) ||
                !HullClear(q, beam)) return false;
            if (flock!=null && !flock.Clear(q,beam))
            {
                yielding=true;
                return false;
            }
        }
        return true;
    }

    // The borrowed skiff is 37% of the letter's boat. Its deck sits
    // just above the local water, including Yueya's lower teaching reach.
    internal float Deck(Vector3 p)
    {
        if (sheet!=null) return plan.waterline;
        foreach (var channel in channels)
            if (channel.id=="YueyaLake" && ExploreGroundLots.Inside(p,channel.bank)) return .067f+.033f;
        return Campus.WaterLevel+.033f;
    }

    internal bool Board(Vector3 from, out Vector3 seat) => Board(from, out seat, out _);

    internal bool Board(Vector3 from, out Vector3 seat, out float bearing)
    {
        seat = from;
        bearing = 0;
        int best = -1;
        // The first point which holds a stationary hull may face straight into
        // the next bend. Prefer a clear first half-stroke, keeping the launch
        // within easy reach of the original bank even in a narrow channel.
        int stroke = CeilToInt(plan.radius[(int)ExploreRide.Skiff]/plan.chart);
        for (float distance = 0; distance <= plan.bank; distance += plan.chart)
        for (int i = 0; i < 48; ++i)
        {
            float angle = i * PI / 24;
            var p = from + V(Sin(angle), 0, Cos(angle)) * distance;
            if (!Afloat(p)) continue;
            p.y = Deck(p);
            if (!CrossBank(from,p,true)) continue;
            for (int side=0; side<3; ++side)
            {
                float yaw=angle*Rad2Deg + (side==0 ? 0 : side==1 ? 90 : -90);
                if (!Water(p, yaw)) continue;
                float direction=yaw*Deg2Rad;
                var push=V(Sin(direction),0,Cos(direction))*plan.chart;
                int room=0;
                while (room<stroke && Water(p+push*(room+1),yaw)) room++;
                if (room<=best) continue;
                seat=p;
                bearing=Repeat(yaw,360);
                best=room;
                if (best==stroke) return true;
            }
        }
        return best>=0;
    }

    internal bool Dry(Vector3 p, out Vector3 foot)
    {
        foot = p;
        foot.y = sheet?.Elevation(foot) ?? 0;
        if (sheet != null)
        {
            if (!Within(foot, GroundPad) || Roof(foot, GroundPad) > foot.y+plan.nearHeight ||
                Sheltered(foot) || sheet.Wet(foot,-plan.shore) ||
                !trail.Sample(foot,out float level) || Abs(level-foot.y)>plan.nearHeight) return false;
            foot.y=level;
            return true;
        }
        if (!Within(foot, GroundPad) || Roof(foot, GroundPad) > plan.nearHeight || Sheltered(foot) ||
            atlas.Wet(foot) || !trail.Sample(foot, out var height)) return false;
        // The paper foliage overhangs the drawn waterline. Leave room for
        // the expanded figure to stand clear of the cut edge.
        for (int i = 0; i < 8; i++)
        {
            float a = i * PI / 4;
            var shore = foot + V(Sin(a), 0, Cos(a)) * plan.shore;
            if (atlas.Wet(shore)) return false;
            foreach (var sheet in atlas.waters)
                if (ExploreGroundLots.Inside(shore, sheet.bank)) return false;
        }
        foreach (var sheet in atlas.waters)
            if (ExploreGroundLots.Inside(foot, sheet.bank)) return false;
        foot.y = height;
        return trail.Sample(foot, out float check) && Abs(height - check) < ExploreGround.Stride;
    }

    bool ClearForLanding(Vector3 p, float margin) => Roof(p, margin) <= (sheet?.Elevation(p) ?? 0);

    // An overhead ornament can cover the boat in plan view. Test the
    // animated body at its actual elevation and scale throughout the arc.
    bool CrossBank(Vector3 from, Vector3 to, bool boarding)
    {
        int steps = Max(21,CeilToInt(Vector3.Distance(from,to)*2/plan.sweep));
        for (int i=0; i<=steps; ++i)
        {
            var p = ExploreVoyage.BankStep(from,to,(float)i/steps,boarding,out float folded);
            float scale = Lerp(1,plan.folded,folded);
            float width = .427f*scale+.04f;
            if (!Within(p,width) || !ClearBand(p,width,p.y-.036f,p.y+1.37f*scale+.09f)) return false;
            if (flock!=null && p.y<.96f && !flock.Clear(p,width)) return false;
        }
        return true;
    }

    internal bool Disembark(Vector3 from, Vector3 lastBank, out Vector3 foot, float nextWing = GroundPad)
    {
        // Keep the exact departure point between radial samples, especially
        // where a reed bed leaves only a few centimetres of clear shoreline.
        var d=lastBank-from;
        d.y=0;
        bool canReturn=d.sqrMagnitude<=plan.bank*plan.bank && ClearForLanding(lastBank,GroundPad) &&
            Dry(lastBank,out lastBank) && CrossBank(from,lastBank,false);
        if (nextWing>GroundPad)
        {
            // A narrow landing can strand the next sheet under an overhang.
            // Prefer a clear take-off area within the same reachable bank arc.
            if (canReturn && Within(lastBank,nextWing) && ClearForLanding(lastBank,nextWing))
            { foot=lastBank; return true; }
            if (Nearest(from,out foot,nextWing,disembarking:true)) return true;
        }
        if (canReturn) { foot=lastBank; return true; }
        return Nearest(from,out foot,GroundPad,disembarking:true);
    }

    internal bool Nearest(Vector3 from, out Vector3 foot, float margin = GroundPad, bool disembarking = false, bool launch = false)
    {
        if (Dry(from, out foot) && Within(foot, margin) && ClearForLanding(foot, margin) &&
            (!launch || Board(foot, out _))) return true;
        float step = disembarking ? plan.chart*.5f : plan.chart;
        float range = disembarking || launch ? plan.bank : plan.cruise;
        int rings = CeilToInt(range/step);
        for (int ring=1; ring<=rings; ring++)
        {
            float d = Min(range,step*ring);
            int rays = Min(disembarking ? 256 : 96, CeilToInt(2 * PI * d / step) + 8);
            for (int i = 0; i < rays; i++)
            {
                float a = i * PI * 2 / rays;
                var p = from + V(Sin(a) * d, 0, Cos(a) * d);
                if (ClearForLanding(p, margin) && Within(p, margin) && Dry(p, out foot) &&
                    (!disembarking || CrossBank(from, p, false)) &&
                    (!launch || Board(foot, out _))) return true;
            }
        }
        return false;
    }

    internal float Corridor(Vector3 start, Vector3 destination, float radius)
    {
        var d = destination - start;
        d.y = 0;
        int slices = Max(1, CeilToInt(d.magnitude / plan.sweep));
        float height = 0;
        for (int i = 0; i <= slices; ++i)
        {
            var p = start + d * ((float)i / slices);
            if (!Within(p, radius)) return float.PositiveInfinity;
            height = Max(height, Roof(p, radius));
        }
        return height;
    }
}
