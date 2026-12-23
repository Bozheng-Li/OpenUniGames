using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Rendering;
using static UnityEngine.Mathf;
using Object = UnityEngine.Object;

internal sealed partial class ExplorePopups
{
    static class Garden
    {
        internal const float RowReach = 3.19f, RowWidth = .45f, BorderReach = 3.4f;
        // Release the smaller outer strips on the return path before the south fence.
        internal const float WildReach = 2.23f, WildWidth = .30f, WildExit = .31f, Fan = 27f;
        internal const float PrimaryLength = .73f, WildLength = .56f;
        internal const float SeedAngle = 86.4f, SeedDepth = .044f;
        internal const float MainClearance = .112f, WildClearance = .067f;
        internal const float InkPad = .151f, PadPitch = 11f;
        internal const float ThinRim = .23f, RootInset = .026f;
        internal const float CullingPadding = 4.7f;
    }

    // One transient copy per renderer. The original triangles, UVs, inks and material
    // slots remain intact. A group of moving flowers incurs just one upload per sheet.
    sealed class Sheet : IDisposable
    {
        readonly MeshFilter filter;
        readonly Mesh source, page;
        readonly Vector3[] points, normals, posed, shaded;
        bool dirty;

        internal Sheet(MeshFilter filter, Vector3[] points)
        {
            this.filter = filter;
            source = filter.sharedMesh;
            this.points = points;
            normals = source.normals;
            posed = (Vector3[])points.Clone();
            shaded = (Vector3[])normals.Clone();
            page = Object.Instantiate(source);
            page.MarkDynamic();
            var bounds = source.bounds;
            bounds.Expand(Garden.CullingPadding);
            page.bounds = bounds;
            filter.sharedMesh = page;
        }

        internal void Fold(Cut cut, Matrix4x4 m, bool upright)
        {
            dirty = true;
            if (upright)
            {
                int count = cut.end - cut.first;
                Array.Copy(points, cut.first, posed, cut.first, count);
                Array.Copy(normals, cut.first, shaded, cut.first, count);
                return;
            }
            var normal = m.inverse.transpose;
            for (int i = cut.first; i < cut.end; ++i)
            {
                posed[i] = m.MultiplyPoint3x4(points[i]);
                // Foldbook/Fibres normalizes the interpolated world normal.
                shaded[i] = normal.MultiplyVector(normals[i]);
            }
        }

        internal void Flush()
        {
            if (!dirty) return;
            dirty = false;
            page.SetVertices(posed, 0, posed.Length, MeshUpdateFlags.DontRecalculateBounds);
            page.SetNormals(shaded, 0, shaded.Length, MeshUpdateFlags.DontRecalculateBounds);
        }

        public void Dispose()
        {
            if (filter && filter.sharedMesh == page) filter.sharedMesh = source;
            Object.Destroy(page);
        }
    }

    sealed class Shoot : Hinge
    {
        readonly Sheet sheet;
        readonly Cut cut;
        readonly Vector3 pivot;
        readonly Transform head, holder, stalk;
        readonly Quaternion breeze;
        readonly float clearance, length, fan;
        protected override bool Driven => head && Lift < 1;

        static bool Sun(Plant plant) => plant is Plant.Sunflower or Plant.WildSun;

        internal Shoot(Sheet sheet, Cut cut, Transform stalk, Vector3 pivot, Transform head)
            : base(stalk.TransformPoint(pivot),
                cut.plant == Plant.WildSun ? Garden.WildReach : Sun(cut.plant) ? Garden.RowReach : Garden.BorderReach,
                cut.plant == Plant.WildSun ? Garden.WildWidth : Sun(cut.plant) ? Garden.RowWidth : 1,
                cut.plant == Plant.WildSun ? Garden.WildExit : Motion.Clearance)
        {
            this.sheet = sheet;
            this.cut = cut;
            this.pivot = pivot;
            this.head = head;
            this.stalk = stalk;
            length = cut.plant == Plant.WildSun ? Garden.WildLength : Garden.PrimaryLength;
            // Fan the flat stalks away from the central aisle. With a north-facing
            // camera a stalk pointing due north can still read as standing upright.
            if (Sun(cut.plant)) fan = Sign(stalk.localPosition.x + pivot.x) * Garden.Fan;
            clearance = cut.plant switch
            {
                Plant.Sunflower => Garden.MainClearance,
                Plant.WildSun => Garden.WildClearance,
                Plant.Bud => -Garden.RootInset,
                _ => Max(0, Garden.InkPad - pivot.y) + Motion.PageGap
            };
            if (!head) return;
            // Keep Face's original local pose and live breeze. Its disc and the batched
            // stem use exactly the same root transform throughout the arc.
            holder = new GameObject("Petiole").transform;
            holder.SetParent(stalk, false);
            breeze = head.localRotation;
            head.SetParent(holder, false);
        }

        protected override void Pose(Vector3 player, float amount, float dt)
        {
            if (head && amount < 1)
                head.localRotation = Quaternion.Slerp(Quaternion.identity, head.localRotation, amount);
            // SunDress writes Face each frame. A resting head needs its breeze damped,
            // but the associated vertex range does not need another upload.
            if (holder && applied == amount) return;
            applied = amount;
            float folded = 1 - Clamp01(amount);
            Vector3 size;
            float pitch, rise;
            switch (cut.plant)
            {
                case Plant.Rim:
                case Plant.Clump:
                    // These cuts are circular. Collapse the stepped sides onto the base
                    // while keeping the coloured top broad enough to read from above.
                    size = new Vector3(1, LerpUnclamped(Garden.ThinRim, 1, amount), 1);
                    pitch = rise = 0;
                    break;
                case Plant.Pad:
                    float curl = Sin(PI * amount);
                    size = new Vector3(1, Lerp(.34f, 1, amount), Lerp(.49f, 1, amount));
                    pitch = Garden.PadPitch * curl;
                    rise = Max(0, curl) * .055f;
                    break;
                default:
                    pitch = (1 - amount) * Garden.SeedAngle;
                    size = new Vector3(1, Lerp(length, 1, amount), Lerp(Garden.SeedDepth, 1, amount * amount));
                    rise = folded * clearance;
                    break;
            }
            var turn = Quaternion.AngleAxis(pitch, Vector3.right);
            if (fan != 0) turn = Quaternion.AngleAxis(folded * fan, Vector3.up) * turn;
            var position = pivot + Vector3.up * rise - turn * Vector3.Scale(size, pivot);
            var pose = Matrix4x4.TRS(position, turn, size);
            sheet.Fold(cut, pose, amount == 1);
            if (!holder) return;
            holder.localScale = size;
            holder.SetLocalPositionAndRotation(position, turn);
        }

        float applied = -1;

        internal override void Restore()
        {
            if (head && stalk && head.parent == holder)
            {
                head.SetParent(stalk, false);
                head.localRotation = breeze;
            }
            if (holder) Object.Destroy(holder.gameObject);
        }
    }

    // The paper sun has a second fold facing the field. Leave the radial trigger,
    // the north-facing rest pose and the artist's moving rays intact.
    sealed class SunPass : Prop
    {
        const float Start = -.86f, Behind = .8f, Inner = 2.47f, Outer = 4.24f;
        const float Fan = 29, Shoulder = .52f, Pleat = .47f, Thin = .85f;
        const float Clear = 2.91f, Beyond = Motion.LargeRadius + Motion.Clearance;
        const float Pitch = -74f, BendMark = .41f, RaiseMark = .19f;
        readonly ExplorePopups owner;
        readonly Transform dial;
        readonly Vector3 tucked;
        bool bent;

        internal SunPass(ExplorePopups owner, Transform dial, Bounds bounds)
            : base(dial, bounds, false, Style.Sundial)
        {
            this.owner = owner;
            this.dial = dial;
            tucked = Vector3.Scale(dial.localScale, new Vector3(.38f, .376f, .18f));
        }

        protected override void Pose(Vector3 player, float amount, float dt)
        {
            base.Pose(player, amount, dt);
            if (!dial) return;
            var delta = player - anchor;
            float cross = SmoothStep(0, 1, InverseLerp(Start, Behind, delta.z));
            float shade = Clamp01(amount) * SmoothStep(0, 1, InverseLerp(Outer, Inner, Abs(delta.x)));
            float bow = shade * cross * SmoothStep(0, 1, InverseLerp(Beyond, Clear, delta.z));
            if (bent ? bow < RaiseMark : bow > BendMark)
            {
                bent = !bent;
                if (Open && dt < 1)
                {
                    if (bent) owner.closing++;
                    else owner.opening++;
                }
            }
            if (bow <= 0) return;
            float ordinary = (1 - amount) * Motion.RestAngle;
            // Over the axle turn edge-on past the nearer shoulder, then rest in the aisle.
            float arc = shade * Sin(PI * cross);
            float turn = Fan * arc * Clamp(delta.x / Shoulder, -1, 1);
            dial.localRotation = Quaternion.AngleAxis(Fan * bow, Vector3.up) * dial.localRotation
                * Quaternion.AngleAxis((Pitch - ordinary) * bow, Vector3.right)
                * Quaternion.AngleAxis(turn, Vector3.forward);
            dial.localScale = Vector3.Scale(Vector3.Lerp(dial.localScale, tucked, bow),
                new Vector3(1 - Pleat * arc, 1, 1 - Thin * arc));
        }
    }

    readonly List<Sheet> sheets = new();
    readonly List<MeshRenderer> mechanisms = new();

    void BindField(PaperModel field)
    {
        // The puzzle carries an axle above every row, targets on each disc and a
        // strip of repair tape. Suppress only those impressions during a free walk.
        foreach (var renderer in field.GetComponentsInChildren<MeshRenderer>())
        {
            if (!renderer.enabled) continue;
            string name = renderer.name;
            if (name is not ("Stuck" or "RepairRack" or "Spool") &&
                !name.StartsWith("Tape", StringComparison.Ordinal) &&
                !name.StartsWith("Actuator", StringComparison.Ordinal) &&
                !name.StartsWith("Compass", StringComparison.Ordinal) &&
                !name.StartsWith("Follower", StringComparison.Ordinal) &&
                !name.StartsWith("Fin", StringComparison.Ordinal)) continue;
            renderer.enabled = false;
            mechanisms.Add(renderer);
        }
        if (field.Find("Solstice", out var dial) && BoundsOf(dial, out var bounds))
            hinges.Add(new SunPass(this, dial, bounds));
    }

    static Vector3 Foot(Vector3[] points, Cut cut)
    {
        int cap = cut.plant switch
        {
            Plant.Sunflower or Plant.WildSun => GardenCuts.StemCap,
            Plant.Lotus => 5,
            _ => 0
        };
        if (cap > 0)
        {
            Vector3 sum = Vector3.zero;
            for (int i = 0; i < cap; ++i) sum += points[cut.first + i];
            return sum / cap;
        }
        var bounds = new Bounds(points[cut.first], Vector3.zero);
        for (int i = cut.first + 1; i < cut.end; ++i) bounds.Encapsulate(points[i]);
        var point = bounds.center;
        if (cut.plant is not (Plant.Pad or Plant.Rim)) point.y = bounds.min.y;
        return point;
    }

    void BindGarden(PaperModel art, MeshFilter filter, string kind)
    {
        var mesh = filter.sharedMesh;
        var points = mesh.isReadable ? mesh.vertices : null;
        var parts = new List<Cut>();
        if (points == null || !GardenCuts.Read(mesh, kind, points, parts))
        {
            // A future artist export can still hinge as one cut. Mixed islands with
            // fixed shore stones or paths must stay on the page if their layout changed.
            if (kind is not ("ReedBanks" or "SpringBorders"))
                AddProp(filter.transform, kind is not ("Stems" or "Strip"));
            Debug.LogWarning($"Unrecognized garden cuts on {art.document}/{filter.name}.");
            return;
        }
        var sheet = new Sheet(filter, points);
        sheets.Add(sheet);
        for (int i = 0; i < parts.Count; ++i)
        {
            var cut = parts[i];
            Transform head = null;
            if (cut.plant == Plant.Sunflower)
                head = art.Part($"Face{filter.name.Substring(kind.Length)}_{i}");
            hinges.Add(new Shoot(sheet, cut, filter.transform, Foot(points, cut), head));
        }
    }
}
