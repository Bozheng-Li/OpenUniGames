using System.Collections.Generic;
using UnityEngine;

// Use the printed street centre lines for longer walks on maps with a connected
// road network. The normal collision grid still handles off-road destinations.
internal sealed partial class CampusTrail
{
    readonly Dictionary<Vector3,List<Vector3>> lanes=new();

    readonly HashSet<Vector3> levelPoints=new();

    bool LaneFoot(Vector3 p,bool layered,out Vector3 foot)
    {
        if (!layered) return Top(p,out foot,true);
        foot=p;
        return Fit(p,spec.RouteRadius,out foot.y) && Mathf.Abs(foot.y-p.y)<=spec.rise;
    }

    bool AlongRoads(Vector3 end)
    {
        // A nearby upstairs entrance may require a long detour to the foot.
        if ((Position-end).sqrMagnitude<100 && Mathf.Abs(Position.y-end.y)<spec.rise) return false;
        if (lanes.Count==0)
        {
            void Join(Vector3 a,Vector3 b)
            {
                if (!lanes.TryGetValue(a,out var exits)) lanes.Add(a,exits=new());
                exits.Add(b);
            }
            foreach (var road in sheet.roads)
            {
                var v=road.line;
                for (int i=2;i<v.Length;i+=2)
                {
                    Vector3 a=road.Vertex(i-2), b=road.Vertex(i);
                    if (road.kind=="street" || road.levels is { Length: >0 })
                    {
                        levelPoints.Add(a);
                        levelPoints.Add(b);
                    }
                    Join(a,b);
                    Join(b,a);
                }
            }
        }
        var goal=new Vector3(end.x,0,end.z);
        if (!lanes.ContainsKey(goal))
        {
            // Retain the level of a pin on a landing above another flight.
            foreach (var point in levelPoints)
                if ((point-end).sqrMagnitude<.0016f) { goal=point; break; }
            if (!lanes.ContainsKey(goal)) return false;
        }

        // Search backwards so a walker mid-block can join either end of a
        // segment. Check the small approach from the actual foot position too.
        var next=new Dictionary<Vector3,Vector3>();
        var cost=new Dictionary<Vector3,float>{{goal,0}};
        var open=new List<Vector3>{goal};
        while (open.Count>0)
        {
            int i=0;
            for (int j=1;j<open.Count;j++)
                if (cost[open[j]]<cost[open[i]]) i=j;
            var a=open[i];
            open.RemoveAt(i);
            foreach (var b in lanes[a])
            {
                float d=cost[a]+Vector3.Distance(a,b);
                if (cost.TryGetValue(b,out var old) && old<=d) continue;
                if (!cost.ContainsKey(b)) open.Add(b);
                cost[b]=d;
                next[b]=a;
            }
        }
        var here=Position;
        Vector3 join=default,first=default;
        float best=float.PositiveInfinity;
        foreach (var a in cost.Keys)
        foreach (var b in lanes[a])
        {
            bool layered=levelPoints.Contains(a) && levelPoints.Contains(b);
            here.y=layered ? Position.y : 0;
            var delta=b-a;
            var p=a+delta*Mathf.Clamp01(Vector3.Dot(here-a,delta)/delta.sqrMagnitude);
            float approach=Vector3.Distance(here,p);
            float score=approach*2+Vector3.Distance(p,a)+cost[a];
            if (approach>9 || score>=best || !LaneFoot(p,layered,out var foot) || !Segment(Position,foot)) continue;
            best=score;
            join=foot;
            first=a;
        }
        if (float.IsInfinity(best)) return false;
        chain.Clear();
        chain.Add(join);
        for (var at=first;;at=next[at])
        {
            if (!LaneFoot(at,levelPoints.Contains(at),out var foot) || !Segment(chain[^1],foot)) return false;
            chain.Add(foot);
            if (at.Equals(goal)) break;
        }
        foreach (var point in chain) steps.Enqueue(point);
        Destination=end;
        return true;
    }
}
