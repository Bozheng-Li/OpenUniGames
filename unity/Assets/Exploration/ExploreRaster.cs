using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

internal sealed partial class ExploreAirspace
{
    static bool FixedArtwork(string document, string name, bool visible)
    {
        if (document=="Grounds") return !name.StartsWith("Margin_",System.StringComparison.Ordinal);
        if (document=="InkLake")
            return !name.StartsWith("Head",System.StringComparison.Ordinal) &&
                   !name.StartsWith("Neck",System.StringComparison.Ordinal);
        if (document=="SunField") return visible;
        return true;
    }

    void Rasterize(IEnumerable<PaperModel> models)
    {
        var vertices = new List<Vector3>();
        var triangles = new List<int>();
        foreach (var model in models)
        {
            foreach (var node in model.Parts)
            {
                if (!node || !node.TryGetComponent<MeshRenderer>(out var r)) continue;
                // Use the full lantern posts, signs, willow branches and gates.
                // The painted margin is outside the cut. Swans are sampled live.
                if (!FixedArtwork(model.document,node.name,r.enabled)) continue;
                // Large triangles on a hillside are walking surfaces, not roofs.
                if (sheet != null && (node.name.StartsWith("CourtyardStock_") ||
                    node.name is "BindingBoard" or "DistantFold")) continue;
                var cell = r.bounds;
                // Reeds are batched across both shores of Moon Bay. Their
                // shared bounds include the navigable channel between them.
                // Low reeds in Keming meet the hull below flight height.
                float cutoff = node.name == "Rushes" ? plan.waterline-.21f : plan.nearHeight;
                if (cell.max.y < cutoff || node.name == "Reeds") continue;
                // A batch (e.g. all the numbers on the residence doors) can span
                // a whole district. Rasterize its individual faces, not its box.
                if (cell.size.x * cell.size.z < 1.5f || !node.TryGetComponent<MeshFilter>(out var filter) ||
                    !filter.sharedMesh || !filter.sharedMesh.isReadable)
                {
                    Stamp(cell.min, cell.max);
                    continue;
                }
                var mesh = filter.sharedMesh;
                mesh.GetVertices(vertices);
                var matrix = node.localToWorldMatrix;
                for (int i = 0; i < vertices.Count; ++i) vertices[i] = matrix.MultiplyPoint3x4(vertices[i]);
                for (int sub = 0; sub < mesh.subMeshCount; sub++)
                {
                    mesh.GetTriangles(triangles, sub);
                    for (int i = 0; i < triangles.Count; i += 3)
                    {
                        var a = vertices[triangles[i]];
                        var b = vertices[triangles[i + 1]];
                        var c = vertices[triangles[i + 2]];
                        var high = Vector3.Max(a, Vector3.Max(b, c));
                        if (high.y > cutoff) Face(a,b,c,high);
                    }
                }
            }
        }
        foreach (var volume in Object.FindObjectsByType<PaperVolume>())
        {
            if (volume.purpose is PaperVolume.Use.Water or PaperVolume.Use.Crease) continue;
            var box = volume.GetComponent<BoxCollider>();
            var cell = box.bounds;
            if (cell.max.y <= plan.nearHeight) continue;
            if (cell.size.x*cell.size.z < 1.5f) Stamp(cell.min,cell.max);
            else if (sheet==null) Solid(box,cell);
        }
    }

    int Column(float x) => Clamp(FloorToInt((x - origin.x) / plan.chart), 0, width - 1);
    int Row(float z) => Clamp(FloorToInt((z - origin.z) / plan.chart), 0, depth - 1);

    // Keep Xiasha's hinged storeys solid when open. A rotated wall must
    // reserve its actual footprint, not the two empty corners of its bounds.
    void Solid(BoxCollider box, Bounds cell)
    {
        var t = box.transform;
        if (Abs(t.up.y)<.99999f || Abs(t.right.x*t.right.z)<.0001f)
        {
            Stamp(cell.min,cell.max);
            return;
        }
        var p = t.TransformPoint(box.center);
        var u = t.TransformVector(Vector3.right*(box.size.x*.5f));
        var v = t.TransformVector(Vector3.forward*(box.size.z*.5f));
        var a = p-u-v;
        var b = p+u-v;
        var c = p+u+v;
        var d = p-u+v;
        Stamp(cell.min,cell.max,a,b,c,true);
        Stamp(cell.min,cell.max,c,d,a,true);
    }

    // Clip each broad roof face to a strip one chart row deep. A triangle
    // can cross the strip even when none of its vertices lies in that strip.
    static void Span(Vector3 a, Vector3 b, float start, float end, ref float lo, ref float hi)
    {
        if (b.z<a.z) (a,b)=(b,a);
        if (a.z>end || b.z<start) return;
        float left=a.x, right=b.x;
        if (a.z<start) left=Lerp(a.x,b.x,(start-a.z)/(b.z-a.z));
        if (b.z>end) right=Lerp(a.x,b.x,(end-a.z)/(b.z-a.z));
        lo=Min(lo,Min(left,right));
        hi=Max(hi,Max(left,right));
    }

    void Face(Vector3 a, Vector3 b, Vector3 c, Vector3 high)
    {
        var low = Vector3.Min(a, Vector3.Min(b,c));
        bool wide = high.x-low.x>plan.chart && high.z-low.z>plan.chart;
        Stamp(low,high,a,b,c,wide);
    }

    void Stamp(Vector3 low, Vector3 high, Vector3 a=default, Vector3 b=default, Vector3 c=default,
        bool trim=false)
    {
        var bounds = new Bounds();
        bounds.SetMinMax(low, high);
        bool lowBranch = false;
        if (low.y < plan.waterline + 2.58f)
            foreach (var bay in bays)
                if (bay.Intersects(bounds)) { lowBranch = true; break; }
        int left = Column(low.x), right = Column(high.x), near = Row(low.z), far = Row(high.z);
        float step = plan.chart;
        var plane = trim && high.y-low.y>step ? Vector3.Cross(b-a,c-a) : default;
        bool sloping = Abs(plane.y)>.0001f && Abs(plane.y)>.05f*plane.magnitude;
        if (sloping) plane /= -plane.y;
        for (int z = near; z <= far; ++z)
        {
            float row = origin.z+z*step;
            int first=left, last=right;
            if (trim)
            {
                float start=row-.0001f, end=row+step+.0001f;
                float lo = high.x, hi = low.x;
                Span(a,b,start,end,ref lo,ref hi);
                Span(b,c,start,end,ref lo,ref hi);
                Span(c,a,start,end,ref lo,ref hi);
                if (hi<lo) continue;
                first = Max(first, Column(lo-.0001f));
                last = Min(last, Column(hi+.0001f));
            }
            for (int x=first; x<=last; ++x)
            {
                int i = x + z * width;
                float top=high.y;
                if (sloping)
                {
                    // The uphill corner gives an upper bound, even on a
                    // partially filled cell. Never extrapolate past the ridge.
                    float u=origin.x+(plane.x>0?x+1:x)*step;
                    float v=row+(plane.z>0?step:0);
                    top=Clamp(a.y+(u-a.x)*plane.x+(v-a.z)*plane.z+.001f,low.y,high.y);
                }
                tops[i] = Max(tops[i],top);
                if (!lowBranch) continue;
                if (!lowObstacles.TryGetValue(i, out var cuts)) lowObstacles[i] = cuts = new List<Bounds>();
                cuts.Add(bounds);
            }
        }
    }
}
