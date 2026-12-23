using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using Object = UnityEngine.Object;

public sealed partial class Campus
{
    internal PaperModel ExploreGrounds => models["Grounds"];
    internal IEnumerable<PaperModel> ExploreScenery => models.Values;
}

/// <summary>Reversible folds on the existing artwork, after the regular campus pose.</summary>
internal sealed partial class ExplorePopups : IDisposable
{
    static class Motion
    {
        internal const float SmallRadius = 3.43f, LargeRadius = 5.42f, FullHeight = 3.2f;
        internal const float Clearance = 1.21f, Stagger = .17f;
        internal const float RiseTime = .59f, FoldTime = 1.03f;
        internal const float RestAngle = 85.7f, Thickness = .025f, Rebound = 1.32f;
        internal const float TallFold = .44f, LeafFold = .72f, PageGap = .014f;
        internal const float RiseGain = .117f, FoldGain = .081f;
        internal const float RiseClip = .158f, FoldClip = .205f, FoldStart = .259f;
        internal const float Fade = .016f, SoundGap = .124f, SoundDrift = .121f;
    }

    // A distance band keeps a fold from chattering while the reader is on the threshold.
    // The position seed separates adjacent plants without touching Unity's random state.
    abstract class Hinge
    {
        protected readonly Vector3 anchor;
        readonly float near, far, variation, along;
        float phase, start;
        bool placed;
        internal float Lift { get; private set; }
        internal bool Open { get; private set; }
        protected virtual bool Driven => false;
        protected virtual bool TallSheet => false;

        protected Hinge(Vector3 anchor, float radius, float along = 1, float margin = Motion.Clearance)
        {
            this.anchor = anchor;
            this.along = along;
            variation = Repeat(anchor.x * .641f + anchor.z * .413f, 1);
            radius += (variation - .5f) * Motion.Stagger;
            near = radius * radius;
            far = (radius + margin) * (radius + margin);
        }

        internal bool Step(Vector3 player, float dt)
        {
            var delta = anchor - player;
            delta.x *= along;
            bool next = delta.sqrMagnitude <= (Open ? far : near);
            if (!placed || dt >= 1)
            {
                placed = true;
                Open = next;
                phase = 1;
                Lift = Open ? 1 : 0;
                Pose(player, Lift, dt);
                return false;
            }
            bool changed = next != Open;
            if (changed)
            {
                Open = next;
                start = Lift;
                phase = 0;
            }
            if (phase >= 1)
            {
                if (Driven) Pose(player, Lift, dt);
                return false;
            }
            float duration = (Open ? Motion.RiseTime : Motion.FoldTime) * Lerp(.93f, 1.12f, variation);
            phase = Min(1, phase + dt / duration);
            // A fast approach can outrun the spring and catch a flattened canopy.
            // Finish lifting before the reader enters its sweep, even on a return visit.
            if (Open && TallSheet)
                phase = Max(phase, InverseLerp(near, near * .36f, delta.sqrMagnitude));
            float t = SmoothStep(0, 1, phase);
            if (Open)
            {
                float d = t - 1;
                t = 1 + d * d * ((Motion.Rebound + 1) * d + Motion.Rebound);
            }
            float stop = Open ? 1 : 0;
            Lift = phase == 1 ? stop : LerpUnclamped(start, stop, t);
            Pose(player, Lift, dt);
            return changed;
        }

        protected abstract void Pose(Vector3 player, float amount, float dt);
        internal abstract void Restore();
    }

    internal const string ShortMount = "Telescoping court fixture";
    enum Style { Ordinary, Tall, Avenue, Direction, Sundial, Planter }

    class Prop : Hinge
    {
        readonly Transform paper;
        readonly Quaternion rotation;
        readonly Vector3 position, scale, pivot, axis, foldedScale;
        readonly float lip, backEdge;
        readonly Style style;
        Quaternion heading;
        protected override bool Driven => style is Style.Direction or Style.Sundial;
        protected override bool TallSheet => style is Style.Avenue or Style.Tall;

        internal Prop(Transform paper, Bounds bounds, bool baked, Style style)
            : base(paper.TransformPoint(baked ? new Vector3(bounds.center.x, bounds.min.y, bounds.center.z) : Vector3.zero),
                Lerp(Motion.SmallRadius, Motion.LargeRadius, bounds.size.y * Abs(paper.lossyScale.y) / Motion.FullHeight))
        {
            this.paper = paper;
            this.style = style;
            heading = rotation = paper.localRotation;
            position = paper.localPosition;
            scale = paper.localScale;
            bool alongZ = baked && bounds.size.z > bounds.size.x;
            // Face away from the path even when the artist used a different yaw for every tree.
            bool away = style == Style.Avenue && (rotation * Vector3.forward).z * position.z < 0;
            axis = alongZ ? Vector3.back : away ? Vector3.left : Vector3.right;
            float length = style is Style.Tall or Style.Avenue ? Motion.TallFold :
                           style == Style.Sundial ? Motion.LeafFold : 1;
            foldedScale = alongZ ? new Vector3(scale.x * Motion.Thickness, scale.y, scale.z)
                                 : new Vector3(scale.x, scale.y * length, scale.z * Motion.Thickness);
            if (style == Style.Planter)
            {
                foldedScale = new Vector3(scale.x, scale.y * Garden.ThinRim, scale.z);
                return;
            }
            if (baked)
            {
                pivot = alongZ ? new Vector3(bounds.max.x, bounds.min.y, bounds.center.z)
                               : new Vector3(bounds.center.x, bounds.min.y, bounds.max.z);
                lip = Max(0, -bounds.min.y * scale.y);
                backEdge = alongZ ? bounds.size.x * scale.x : bounds.size.z * scale.z;
            }
            else
            {
                float rest = Motion.RestAngle * Deg2Rad;
                float front = away ? -bounds.min.z : bounds.max.z;
                lip = Max(0, front * foldedScale.z * Sin(rest) - bounds.min.y * foldedScale.y * Cos(rest));
            }
        }

        protected override void Pose(Vector3 player, float amount, float dt)
        {
            if (!paper) return;
            if (style == Style.Direction)
            {
                // FollowRoads runs immediately before us. Keep its player-facing yaw separate
                // from the pitch so the posted sign cannot lift itself at a distance.
                Vector3 look = anchor - player;
                look.y = 0;
                if (amount > 0 && look.sqrMagnitude > .5f && look.sqrMagnitude < 140)
                {
                    var yaw = Quaternion.Inverse(paper.parent.rotation) * Quaternion.LookRotation(look);
                    heading = Quaternion.Slerp(heading, yaw, dt >= 1 ? 1 : 1 - Exp(-dt * 2.7f));
                }
            }
            if (amount == 1)
            {
                if (style == Style.Direction)
                {
                    paper.localScale = scale;
                    paper.SetLocalPositionAndRotation(position, heading);
                }
                else Restore();
                return;
            }
            var foot = position + heading * Vector3.Scale(scale, pivot);
            float angle = style == Style.Planter ? 0 : (1 - amount) * Motion.RestAngle;
            var turn = heading * Quaternion.AngleAxis(angle, axis);
            float rise = amount > 1 ? -Sin(angle * Deg2Rad) * backEdge : (1 - amount) * (lip + Motion.PageGap);
            var size = Vector3.Lerp(foldedScale, scale, amount * amount);
            paper.localScale = size;
            paper.SetLocalPositionAndRotation(foot + Vector3.up * rise - turn * Vector3.Scale(size, pivot), turn);
        }

        internal override void Restore()
        {
            if (!paper) return;
            paper.localScale = scale;
            paper.SetLocalPositionAndRotation(position, rotation);
        }
    }

    // The GardenDial already has scored hinges. Reuse its exact open pose and inside chord.
    sealed class ClockPetal : Hinge
    {
        readonly Transform bed;
        readonly Quaternion rotation;
        protected override bool Driven => true;

        internal ClockPetal(Transform bed) : base(bed.position, Motion.SmallRadius)
        {
            this.bed = bed;
            rotation = bed.localRotation;
        }

        protected override void Pose(Vector3 player, float amount, float dt)
        {
            if (bed) bed.localRotation = Quaternion.SlerpUnclamped(Quaternion.identity, rotation, amount);
        }

        internal override void Restore()
        {
            if (bed) bed.localRotation = rotation;
        }
    }

    readonly List<Hinge> hinges = new();
    readonly ExploreFauna fauna;
    readonly AudioSource gestures;
    readonly AudioClip rise, fold;
    float silence, rustlePhase;
    int opening, closing;
    internal Transform[] Lamps { get; }

    internal ExplorePopups(Campus campus, AudioSource gestures, AudioClip turnLeaf)
    {
        this.gestures = gestures;
        rise = Rustle(turnLeaf, "Paper lift", 0, Motion.RiseClip);
        fold = Rustle(turnLeaf, "Paper settle", Motion.FoldStart, Motion.FoldClip);
        fauna = new ExploreFauna(campus);
        var lights = new List<Transform>();
        var grounds = campus.ExploreGrounds;
        for (int i = 0; grounds.Find($"Lamp{i}", out var lamp); i++)
            lights.Add(lamp);
        foreach (var model in campus.ExploreScenery)
            if (model.document == "Lantern" && model.Find("SouthPost", out var post))
                lights.Add(post);
        void CollectLamps(string document, string prefix)
        {
            foreach (var page in campus.ExploreScenery)
            {
                if (page.document != document) continue;
                for (int i = 0; page.Find($"{prefix}{i}", out var light); i++) lights.Add(light);
            }
        }
        CollectLamps(nameof(CampusAtlas.Landmark.GinkgoWalk), "NovemberLight");
        CollectLamps(nameof(CampusAtlas.Landmark.Innovation), "Parade");
        CollectLamps(nameof(CampusAtlas.Landmark.Library), "BookLight");
        CollectLamps(nameof(CampusAtlas.Landmark.Library), "DeskLantern");
        Lamps = lights.ToArray();

        foreach (var model in campus.ExploreScenery)
        {
            if (model.document == nameof(CampusAtlas.Landmark.SunField)) BindField(model);
            if (model.document == nameof(CampusAtlas.Landmark.FlowerClock))
                for (int i = 0; model.Find($"Bed{i}", out var bed); i++)
                    hinges.Add(new ClockPetal(bed));
            foreach (Transform prop in model.transform)
            {
                if (!prop.gameObject.activeInHierarchy || !prop.TryGetComponent<MeshFilter>(out var cut) || !cut.sharedMesh) continue;
                // Fixed fixtures follow their colliders. A folded post used to lie across the apron.
                if (model.document == nameof(CampusAtlas.Landmark.FlightGate)) continue;
                string name = prop.name;
                int length = name.Length;
                while (length > 0 && (char.IsDigit(name[length - 1]) || name[length - 1] is '-' or '_' or '.'))
                    length--;
                var kind = name.Substring(0, length);
                if (kind is "SpringBorders" or "ReedBanks" or "Parterre" or "Hibiscus" or "Jasmine" or
                    "FlowerSeat" or "Fennel" or "Terrace" or "ClockBorder" or "Border" or "Strip" or "Stems")
                    BindGarden(model, cut, kind);
                else if (kind == "Tree" && model == grounds)
                    hinges.Add(PorchTree.Bind(prop, cut.sharedMesh.bounds));
                else if (kind is "Tree" or "BlossomStand" or "WestWillow" or "EastWillow")
                    hinges.Add(new Prop(prop, cut.sharedMesh.bounds, false, Style.Tall));
                else if (kind == "Pine")
                    hinges.Add(PorchTree.Bind(prop, cut.sharedMesh.bounds, Style.Avenue));
                else if (kind is "Golden" or "Contrast")
                    hinges.Add(new Prop(prop, cut.sharedMesh.bounds, false, Style.Avenue));
                else if (kind == "TreeSeat")
                    hinges.Add(new Prop(prop, cut.sharedMesh.bounds, false, Style.Planter));
                else if (kind is "Dovecote" or "Wicker" or "Study" or
                    "WoodChair" or "Reading" or
                    "Seat" or "Chat" or "ArenaSeats" or "PracticeSeats" or "Net" or
                    "Bike" or "WheelBay" or "SpringCycle" or "CycleClock")
                    AddProp(prop);
            }
        }
        foreach (var filter in grounds.GetComponentsInChildren<MeshFilter>())
            if (filter.name.StartsWith("Finger", StringComparison.Ordinal) && filter.sharedMesh)
                hinges.Add(new Prop(filter.transform, filter.sharedMesh.bounds, false, Style.Direction));
    }

    // Runtime additions can be empty pivots with nested printed cuts. Exclude collision
    // children even when inactive; their transforms belong to the atlas.
    internal void AddProp(Transform prop, bool bakedOrigin = false)
    {
        if (!prop || !prop.gameObject.activeInHierarchy || prop.GetComponentInChildren<PaperVolume>(true)
                || prop.name.StartsWith(ExploreLanternPosts.Prefix, StringComparison.Ordinal)) return;
        if (BoundsOf(prop, out var bounds))
            hinges.Add(new Prop(prop, bounds, bakedOrigin, prop.name == ShortMount ? Style.Tall : Style.Ordinary));
    }

    static bool BoundsOf(Transform root, out Bounds bounds)
    {
        bool found = false;
        bounds = default;
        foreach (var filter in root.GetComponentsInChildren<MeshFilter>(true))
        {
            if (!filter.sharedMesh) continue;
            var local = filter.sharedMesh.bounds;
            var matrix = root.worldToLocalMatrix * filter.transform.localToWorldMatrix;
            for (int mask = 0; mask < 8; ++mask)
            {
                var corner = new Vector3((mask & 1) == 0 ? local.min.x : local.max.x,
                    (mask & 2) == 0 ? local.min.y : local.max.y, (mask & 4) == 0 ? local.min.z : local.max.z);
                var v = matrix.MultiplyPoint3x4(corner);
                if (found) bounds.Encapsulate(v);
                else { bounds = new Bounds(v, Vector3.zero); found = true; }
            }
        }
        return found;
    }

    // Separate attacks from the campus turn-leaf recording. A cluster has a single
    // rustle, even if dozens of small cuts open on adjacent frames.
    static AudioClip Rustle(AudioClip leaf, string name, float from, float duration)
    {
        int count = RoundToInt(leaf.frequency * duration);
        int fade = RoundToInt(leaf.frequency * Motion.Fade);
        var samples = new float[count];
        if (!leaf.GetData(samples, RoundToInt(leaf.frequency * from)))
            throw new InvalidOperationException("The campus page sound is unavailable");
        for (int i = 0; i < fade; ++i)
        {
            float gain = SmoothStep(0, 1, i / (float)fade);
            samples[i] *= gain;
            samples[count - i - 1] *= gain;
        }
        var clip = AudioClip.Create(name, count, 1, leaf.frequency, false);
        if (!clip.SetData(samples, 0)) throw new InvalidOperationException(name);
        return clip;
    }

    internal void Tick(Vector3 player, float dt)
    {
        if (dt <= 0) return;
        fauna.Tick(player, dt);
        foreach (var hinge in hinges)
        {
            if (!hinge.Step(player, dt)) continue;
            if (hinge.Open) opening++;
            else closing++;
        }
        foreach (var sheet in sheets) sheet.Flush();
        silence = Max(0, silence - dt);
        if (gestures.mute || dt >= 1) opening = closing = 0;
        if (silence > 0 || opening + closing == 0) return;
        bool up = opening >= closing;
        // Leave air between neighbouring beds, particularly on a continuous walk
        // through all the sunflower ranks. Vary the cadence without retuning footsteps.
        rustlePhase = Repeat(rustlePhase + .618f, 1);
        var sound = up ? rise : fold;
        float gain = up ? Motion.RiseGain : Motion.FoldGain;
        gestures.PlayOneShot(sound, gain * Lerp(.78f, 1, rustlePhase));
        silence = sound.length + Motion.SoundGap + Motion.SoundDrift * rustlePhase;
        if (up) opening = 0;
        else closing = 0;
    }

    public void Dispose()
    {
        fauna.Restore();
        foreach (var hinge in hinges) hinge.Restore();
        foreach (var sheet in sheets) sheet.Dispose();
        foreach (var item in mechanisms)
            if (item) item.enabled = true;
        Object.Destroy(rise);
        Object.Destroy(fold);
    }
}
