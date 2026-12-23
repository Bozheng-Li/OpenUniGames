using UnityEngine;
using static UnityEngine.Mathf;
using Ride = ExploreRide;

internal sealed partial class ExploreAirspace
{
    internal float Altitude(Vector3 p) => Max(0, p.y - (sheet?.Elevation(p) ?? 0));

    // A turning circle is appropriate while descending with no fixed heading.
    // In flight use the footprint of the folded part in its current heading.
    // The small overlapping discs include the bank angle and the moving tassel.
    internal float Highest(Vector3 p, float yaw, Ride ride)
    {
        var fore = new Vector3(Sin(yaw * Deg2Rad), 0, Cos(yaw * Deg2Rad));
        var beam = new Vector3(fore.z, 0, -fore.x);
        float top = 0;
        void Check(float offset, float length, float radius)
        {
            var centre = p + fore * length + beam * offset;
            top = Max(top, Roof(centre, radius));
            if (p.y>=4 || ride==Ride.Skiff) return;
            // Project each wing onto the moving birds, including the face.
            // A full turn circle here would block the adjacent dry landing.
            foreach (var swan in swans)
            {
                if (!swan) continue;
                var local = swan.InverseTransformPoint(centre);
                float dx = local.x-Clamp(local.x,-.76f,.91f);
                float width = .48f+radius/Max(.1f,swan.lossyScale.x);
                if (dx*dx+local.z*local.z < width*width)
                    top=Max(top,swan.position.y+1.93f*swan.lossyScale.y);
            }
        }
        switch (ride)
        {
            case Ride.Sword:
                Check(0, .05f, .49f);
                Check(0, -.52f, .55f);
                Check(0, -1.11f, .39f);
                Check(0, -1.74f, .46f);
                Check(0, .72f, .42f);
                Check(0, 1.32f, .32f);
                break;
            case Ride.Plane:
            case Ride.Crane:
                bool crane = ride == Ride.Crane;
                Check(0, -.31f, .82f);
                Check(0, crane ? .73f : .49f, .54f);
                if (crane) Check(0, -.96f, .47f);
                else Check(0, 1.12f, .43f);
                for (int s = -1; s <= 1; s += 2)
                {
                    Check(s * .66f, -.39f, .61f);
                    Check(s * (crane ? 1.22f : .96f), -.8f, .49f);
                }
                break;
            default:
                Check(0, 0, plan.radius[(int)ride] + plan.folded * plan.radius[0]);
                break;
        }
        return top;
    }

    internal bool Unfold(Vector3 p, float yaw, Ride mode, out float side)
    {
        side = 1;
        var margin = plan.radius[(int)mode] + plan.folded * plan.radius[0];
        if (!Within(p, margin) || Sheltered(p) || Highest(p, yaw, mode) > p.y + plan.nearHeight)
            return false;
        if (mode == Ride.Canopy) return true;
        // Try the other hand if an upright page is next to the walker.
        var right = new Vector3(Cos(yaw * Deg2Rad), 0, -Sin(yaw * Deg2Rad));
        float reach = mode == Ride.Sword ? .64f : .79f;
        bool Free(float sign) => Roof(p + right * (reach * sign), .57f) <= p.y + plan.nearHeight;
        if (Free(1)) return true;
        side = -1;
        return Free(-1);
    }
}
