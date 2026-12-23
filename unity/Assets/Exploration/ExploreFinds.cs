using System;
using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;
using Site = CampusAtlas.Landmark;

// Stable slip numbers are independent of instantiation order, language and camera.
internal sealed class ExploreFinds : IDisposable
{
    enum Kind { Petal, Husk, Ginkgo, Snow, Feather, Star, Reed, Bib, Bookmark }
    const float Reach = 1.68f, Height = .57f, Radius = .265f;
    const float CatchTime = .39f, ShowTime = .42f, ViewRadius = 18;
    const int Rings = 5, Angles = 12;
    const float Spacing = .24f;

    sealed class Slip
    {
        internal int id;
        internal Kind kind;
        internal Vector3 foot;
        internal Transform cut;
        internal bool taken;
        internal float shown, flight;
    }

    readonly Transform eye;
    readonly List<Slip> slips = new();
    readonly Mesh[] cuts = ExploreFindCuts.Sheets();
    readonly int[] counts = new int[(int)Kind.Bookmark + 1];
    internal readonly List<int> Collected = new();
    internal int Nearby { get; private set; } = -1;
    internal int Found { get; private set; } = -1;
    internal int CountOf(int kind) => counts[kind];

    internal ExploreFinds(Transform root, Camera camera, ExploreTrail trail, int[] saved)
    {
        eye = camera.transform;
        var atlas = CampusAtlas.Current;
        CampusAtlas.Site Page(Site site) => atlas.site[(int)site];
        Vector3 Disc(Site site) => Page(site).origin + Page(site).disc;
        Vector3 Margin(Site site) => Page(site).origin + Page(site).letter;
        Vector3 Path(Site site, int index) => atlas.road[(int)site].points[index];
        var glow = new MaterialPropertyBlock();

        void Place(int id, Kind kind, Vector3 anchor)
        {
            if (saved != null && Array.IndexOf(saved, id) >= 0)
            {
                Collected.Add(id);
                counts[(int)kind]++;
                return;
            }
            if (!Landing(trail, anchor, out var foot))
            {
                Debug.LogWarning($"Skipping exploration slip {id}: no adjacent paper surface.");
                return;
            }

            var node = Shape(root, cuts[(int)kind], Cream, foot);
            node.name = $"Slip {id} {kind}";
            node.gameObject.SetActive(false);
            glow.SetFloat("_Glow", kind == Kind.Star ? .76f : .095f);
            node.GetComponent<MeshRenderer>().SetPropertyBlock(glow);
            slips.Add(new Slip { id = id, kind = kind, foot = foot, cut = node });
        }

        Place(0, Kind.Petal, Page(Site.FlightGate).origin + Page(Site.FlightGate).entry + V(-.58f, 0, 1.6f));
        Place(1, Kind.Petal, Disc(Site.Assembly));
        Place(2, Kind.Petal, Margin(Site.InkLake));
        Place(3, Kind.Petal, Disc(Site.FlowerClock));
        Place(4, Kind.Husk, Disc(Site.TeachingB));
        Place(5, Kind.Husk, Disc(Site.SunField));
        Place(6, Kind.Husk, Page(Site.SunField).Waypoint + V(-.32f, 0, 1.11f));
        Place(7, Kind.Husk, Path(Site.SunField, 2));
        Place(8, Kind.Ginkgo, Disc(Site.FieldHouse));
        Place(9, Kind.Ginkgo, Path(Site.FieldHouse, 2));
        Place(10, Kind.Ginkgo, Disc(Site.GinkgoWalk));
        Place(11, Kind.Ginkgo, Margin(Site.GinkgoWalk));
        Place(12, Kind.Snow, Disc(Site.Innovation));
        Place(13, Kind.Snow, Path(Site.Innovation, 11));
        Place(14, Kind.Snow, Disc(Site.Library));
        Place(15, Kind.Snow, Margin(Site.Library));
        Place(16, Kind.Feather, Page(Site.InkLake).Waypoint);
        Place(17, Kind.Feather, Path(Site.TeachingB, 3));
        Place(18, Kind.Feather, Disc(Site.PigeonCourt));
        Place(19, Kind.Feather, Margin(Site.PigeonCourt));
        Place(20, Kind.Star, Disc(Site.FlightGate));
        Place(21, Kind.Star, Path(Site.FlightGate, 1));
        Place(22, Kind.Star, Path(Site.InkLake, 2));
        Place(23, Kind.Star, Path(Site.SunField, 1));
        Place(24, Kind.Star, Page(Site.Innovation).Waypoint);
        Place(25, Kind.Star, Page(Site.Library).Waypoint);
        Place(26, Kind.Reed, Disc(Site.InkLake));
        Place(27, Kind.Reed, Path(Site.InkLake, 1));
        Place(28, Kind.Bib, Page(Site.FieldHouse).Waypoint);
        Place(29, Kind.Bib, atlas.Runner(4));
        Place(30, Kind.Bookmark, Page(Site.Library).Entrance);
        Place(31, Kind.Bookmark, Page(Site.Library).origin + V(3.27f, 0, -2.95f));
    }

    static bool Landing(ExploreTrail trail, Vector3 origin, out Vector3 foot)
    {
        // If an authored bench covers a margin, look immediately around it, on the same floor.
        for (int ring = 0; ring <= Rings; ++ring)
        for (int i = 0; i < (ring == 0 ? 1 : Angles); ++i)
        {
            float a = i * 2 * PI / Angles;
            var at = origin + V(Sin(a), 0, Cos(a)) * (ring * Spacing);
            if (!trail.Sample(at, out float y) || Abs(at.y - y) > Height) continue;
            foot = new Vector3(at.x, y, at.z);
            return true;
        }
        foot = default;
        return false;
    }

    internal void Tick(Vector3 player, bool night, bool use, float time, float dt)
    {
        Found = Nearby = -1;
        float best = Reach * Reach;
        Slip candidate = null;
        foreach (var slip in slips)
        {
            if (slip.taken && slip.flight >= 1) continue;
            float distance = (player - slip.foot).sqrMagnitude;
            bool available = distance < ViewRadius * ViewRadius && (night || slip.kind != Kind.Star);
            slip.shown = MoveTowards(slip.shown, available || slip.taken ? 1 : 0, dt / ShowTime);
            if (slip.taken) slip.flight = Min(1, slip.flight + dt / CatchTime);
            bool visible = slip.shown > 0 && slip.flight < 1;
            var cut = slip.cut;
            if (visible != cut.gameObject.activeSelf) cut.gameObject.SetActive(visible);
            if (!visible) continue;

            float sway = time * 2.4f + slip.id * 1.77f;
            float f = slip.flight;
            float scale = SmoothStep(0, Radius, slip.shown) * (1 - f * f);
            var at = slip.foot + Vector3.up * (Height + .083f * Sin(sway));
            at = Vector3.Lerp(at, player + Vector3.up * .46f, f) + Vector3.up * (.71f * Sin(PI * f));
            cut.SetPositionAndRotation(at, eye.rotation *
                Quaternion.Euler(14 * Cos(sway), 23 * Sin(sway), 11 * Sin(sway * .64f) + 211 * f));
            cut.localScale = Vector3.one * scale;
            if (!available || slip.taken || distance >= best || Abs(player.y - slip.foot.y) > Height) continue;
            best = distance;
            candidate = slip;
        }

        if (candidate == null) return;
        int kind = (int)candidate.kind;
        if (use)
        {
            candidate.taken = true;
            Collected.Add(candidate.id);
            Collected.Sort();
            counts[kind]++;
            Found = kind;
        }
        else Nearby = kind;
    }

    public void Dispose()
    {
        foreach (var mesh in cuts) UnityEngine.Object.Destroy(mesh);
    }
}
