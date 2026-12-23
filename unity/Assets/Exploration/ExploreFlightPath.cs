using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

// The indent between the two northern districts is not flyable. Plot a
// polyline on the same sheet that bounds free flight. Only the inside of
// re-entrant corners needs additional waypoints.
internal sealed partial class ExploreAirspace
{
    readonly CampusSheet.Outline border;

    static CampusSheet.Outline Outline(Vector3[] edge)
    {
        var coords = new float[edge.Length * 2];
        for (int i=0; i<edge.Length; i++)
        {
            coords[2*i] = edge[i].x;
            coords[2*i+1] = edge[i].z;
        }
        return new CampusSheet.Outline(coords);
    }

    static float Cross(Vector2 a, Vector2 b) => a.x*b.y-a.y*b.x;
    static Vector2 XZ(Vector3 p) => new(p.x,p.z);

    void Corners(List<Vector3> nodes, float radius)
    {
        var polygon = border.Corners;
        float winding = 0;
        int n = polygon.Count;
        for (int i=0;i<n;i++) winding+=Cross(polygon[i],polygon[(i+1)%n]);
        float inward = Sign(winding);
        for (int i=0;i<n;i++)
        {
            Vector2 tip = polygon[i];
            Vector2 a = (tip-polygon[(i+n-1)%n]).normalized;
            Vector2 b = (polygon[(i+1)%n]-tip).normalized;
            if (Cross(a,b)*inward >= -.0001f) continue;
            Vector2 normal = Vector2.Perpendicular(a+b)*inward;
            float divisor = 1+Vector2.Dot(a,b);
            if (divisor < .001f) continue;
            Vector2 p = tip + normal * ((radius+plan.sweep)/divisor);
            Vector3 point = new(p.x,0,p.y);
            if (Within(point,radius)) nodes.Add(point);
        }
    }

    // Both ends are already inside the inset. A swept circle can leave the
    // sheet only if its centre crosses an edge or grazes a vertex.
    bool ClearLine(Vector3 from, Vector3 to, float radius)
    {
        Vector2 a = XZ(from), ray = XZ(to)-a;
        float length = ray.sqrMagnitude;
        if (length < .000001f) return true;
        var vertices = border.Corners;
        Vector2 prev = vertices[vertices.Count-1];
        for (int i=0;i<vertices.Count;i++)
        {
            Vector2 next = vertices[i], edge = next-prev, d = next-a;
            float t = Clamp01(Vector2.Dot(d,ray)/length);
            if ((d-t*ray).sqrMagnitude < radius*radius) return false;
            float det = Cross(ray,edge);
            if (Abs(det)>.000001f)
            {
                float u=Cross(prev-a,ray)/det;
                float v=Cross(prev-a,edge)/det;
                if (u>=0 && u<=1 && v>=0 && v<=1) return false;
            }
            prev=next;
        }
        return true;
    }

    bool Chart(Vector3 from, Vector3 to, float radius, List<Vector3> route)
    {
        if (!Within(from,radius) || !Within(to,radius)) return false;
        if (ClearLine(from,to,radius))
        {
            route.Add(to);
            return true;
        }
        var nodes = new List<Vector3> {from, to};
        Corners(nodes,radius);
        var distance = new float[nodes.Count];
        System.Array.Fill(distance,float.PositiveInfinity);
        distance[0]=0;
        var used = new bool[nodes.Count];
        var previous = new int[nodes.Count];
        for (;;)
        {
            int best=-1;
            for (int i=0;i<nodes.Count;i++)
                if (!used[i] && float.IsFinite(distance[i]) && (best<0 || distance[i]<distance[best]))
                    best=i;
            if (best<0) return false;
            if (best==1) break;
            used[best]=true;
            for (int i=1;i<nodes.Count;i++)
            {
                if (used[i]) continue;
                float cost=distance[best]+Vector2.Distance(XZ(nodes[best]),XZ(nodes[i]));
                if (cost>=distance[i] || !ClearLine(nodes[best],nodes[i],radius)) continue;
                distance[i]=cost;
                previous[i]=best;
            }
        }
        for (int i=1;i!=0;i=previous[i]) route.Add(nodes[i]);
        route.Reverse();
        return true;
    }

    internal bool Route(Vector3 from, Vector3 to, float radius, List<Vector3> route, out float altitude)
    {
        route.Clear();
        altitude=plan.cruise;
        if (!Chart(from,to,radius,route)) return false;
        foreach (var next in route)
        {
            float roof=Corridor(from,next,radius);
            altitude=Max(altitude,roof+plan.nearHeight);
            if (altitude>plan.ceiling) return false;
            from=next;
        }
        return true;
    }
}
