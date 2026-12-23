using UnityEngine;
using static UnityEngine.Mathf;

internal sealed partial class ExplorePopups
{
    // Some trunks on the old sheet stand in the apron of an exploration entrance.
    // Keep the artist's feet and collision volumes fixed while parting the crowns.
    sealed class PorchTree : Hinge
    {
        const float HalfWidth = 3.15f, FullLean = .4f, Foreground = 3.6f, Doorstep = .75f;
        const float Approach = 6.06f, Reading = 2.84f, Low = 19, High = 74;
        const float CrownLength = .28f, CrownDepth = .77f;
        const float ArchInside = 67, ArchForward = 37, ArchBack = -58;
        readonly Transform tree;
        readonly Vector3 root, scale, entrance;
        readonly Quaternion original;
        readonly float side, lean, lip, direction;
        float last = -1;
        protected override bool Driven => Lift > 0;

        internal static Hinge Bind(Transform tree, Bounds bounds, Style fallback = Style.Tall)
        {
            foreach (var site in ExploreLayout.Points)
            {
                if (!site.form.StartsWith("teaching", System.StringComparison.Ordinal) &&
                    site.form is not ("conference" or "labs" or "forum")) continue;
                var gap = tree.position - site.entrance;
                if (Abs(gap.x) > HalfWidth || gap.z < -Foreground || gap.z > Doorstep) continue;
                return new PorchTree(tree, bounds, site);
            }
            return new Prop(tree, bounds, false, fallback);
        }

        PorchTree(Transform tree, Bounds bounds, ExploreLayout.Point site)
            : base(tree.position, Lerp(Motion.SmallRadius, Motion.LargeRadius,
                bounds.size.y * Abs(tree.lossyScale.y) / Motion.FullHeight))
        {
            this.tree = tree;
            entrance = site.entrance;
            root = tree.localPosition;
            scale = tree.localScale;
            original = tree.localRotation;
            float x = anchor.x - entrance.x;
            side = Sign(x);
            if (site.form == "forum")
            {
                // Fan the two crowns to opposite sides of the fork sign.
                bool inner = Abs(x) < HalfWidth * .5f;
                lean = inner ? ArchInside : High;
                direction = -side * (inner ? ArchForward : ArchBack);
            }
            else
            {
                float tight = InverseLerp(HalfWidth, FullLean, Abs(x));
                lean = Lerp(Low, High, tight * tight);
            }
            lip = Max(Abs(bounds.min.x), Abs(bounds.max.x)) * scale.x * Motion.Thickness + Motion.PageGap;
        }

        protected override void Pose(Vector3 player, float amount, float dt)
        {
            if (!tree) return;
            Vector3 gap = entrance - player;
            gap.y = 0;
            float near = SmoothStep(0, 1, InverseLerp(Approach, Reading, gap.magnitude));
            if (amount == 1 && last == near) return;
            last = amount == 1 ? near : -1;
            float angle = lean * near;
            float flatten = angle * angle / (High * High);
            var open = new Vector3(.04f + .96f * Cos(angle * Deg2Rad),
                                   1 - CrownLength * flatten, 1 - CrownDepth * flatten);
            var closed = new Vector3(Motion.Thickness, Motion.TallFold, 1);
            var size = Vector3.Lerp(closed, open, amount * amount);
            var turn = Quaternion.AngleAxis(-side * LerpUnclamped(Motion.RestAngle, angle, amount), Vector3.forward);
            if (direction != 0) turn = Quaternion.AngleAxis(direction * near, Vector3.up) * turn;
            tree.localScale = Vector3.Scale(scale, size);
            tree.SetLocalPositionAndRotation(root + Vector3.up * (lip * (1 - Clamp01(amount))),
                turn * Quaternion.Slerp(Quaternion.identity, original, amount * amount));
        }

        internal override void Restore()
        {
            if (!tree) return;
            tree.localScale = scale;
            tree.SetLocalPositionAndRotation(root, original);
        }
    }
}
