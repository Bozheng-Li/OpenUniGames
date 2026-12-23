using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Rebind an archived walk to surveyed entrances, keeping the old links and discoveries.</summary>
internal static class ExploreRelocation
{
    internal static Vector3 Project(Vector3 position,int edition)
    {
        var atlas=CampusAtlas.Current;
        if(edition!=2)return atlas.Migrate(position,edition);
        var old=CampusAtlas.Second;
        var former=ExploreLayout.Legacy.points;
        var current=ExploreLayout.Points;
        // A bookmark is rigid at its threshold. Between two distant doors, blend their
        // displacements so an old footprint does not jump to the other side of a road.
        float total=0, nearest=float.MaxValue;
        Vector3 shift=default,local=default;
        void Anchor(Vector3 from,Vector3 to)
        {
            float dx=position.x-from.x,dz=position.z-from.z;
            float d=dx*dx+dz*dz;
            float weight=1/(.42f+d);
            weight*=weight;
            var v=to-from;
            if(d<nearest){nearest=d;local=v;}
            total+=weight;
            shift+=v*weight;
        }
        for(int i=0;i<old.site.Length;i++)
        {
            Anchor(old.centres[i],atlas.centres[i]);
            Anchor(old.site[i].origin+old.site[i].entry,atlas.site[i].origin+atlas.site[i].entry);
            Anchor(old.road[i].centre,atlas.road[i].centre);
        }
        for(int i=0;i<former.Length;i++)Anchor(former[i].entrance,current[i].entrance);
        var result=position+Vector3.Lerp(local,shift/Max(total,.00000001f),SmoothStep(0,1,InverseLerp(.15f,4,nearest)));
        result.y=position.y;
        return result;
    }

    internal static bool Nearest(ExploreGround ground,ref Vector3 at,out float y)
    {
        if(ground.Sample(at,out y))return true;
        for(int i=1;i<=60;i++)
        {
            int probes=Min(72,8+i*3);
            for(int j=0;j<probes;j++)
            {
                float angle=2*PI*j/probes;
                var p=at+new Vector3(Sin(angle),0,Cos(angle))*(.173f*i);
                if(!ground.Sample(p,out y))continue;
                p.y=y;
                at=p;
                return true;
            }
        }
        return false;
    }

    internal static ExploreTrailData Transfer(ExploreArchive.Entry saved,Campus campus,Footprints floors,ref Vector3 start)
    {
        if(saved==null || saved.edition==CampusAtlas.Current.edition && saved.trail.IsValid())return saved?.trail;
        var before=saved.trail;
        var ground=new ExploreGround(campus,floors);
        var search=new ExploreTrailSearch(ground);
        var route=new Queue<(Vector3 point,int node)>();
        var atlas=CampusAtlas.Current;
        var after=new ExploreTrailData {marks=(int[])before.marks.Clone(),leftGate=before.leftGate,anchor=before.anchor};
        Vector3 gate=atlas.centres[0]+atlas.site[0].entry;
        Vector3 Seat(Vector3 p)
        {
            if(!Nearest(ground,ref p,out float y))
            {
                float best=float.PositiveInfinity;
                var nearest=gate;
                foreach(var lane in atlas.side)
                foreach(var q in lane.points)
                {
                    float d=(p-q).sqrMagnitude;
                    if(d>=best||!ground.Sample(q,out float level))continue;
                    best=d;
                    nearest=q;
                    nearest.y=level;
                }
                return nearest;
            }
            p.y=y;
            return p;
        }
        foreach(var p in before.points)after.points.Add(Seat(Project(p,saved.edition)));
        after.points[0]=Seat(gate);
        for(int id=1;id<after.marks.Length;id++)
        {
            int key=after.marks[id];
            if(key<=0)continue;
            Vector3 goal=id>=Campus.Names.Length?ExploreLayout.Points[id-Campus.Names.Length].entrance:
                id==11?gate:atlas.site[id].Waypoint;
            after.points[key]=Seat(goal);
        }
        // A stretched street may need more short hops than the original sheet contained.
        // Plan each detour only where a wall or a new bank crosses a former edge.
        void Bridge(int from,int to)
        {
            var a=after.points[from];var b=after.points[to];
            route.Clear();
            if(ground.Connect(a,b))route.Enqueue((b,to));
            else if(!search.Plan(a,b,route,out _))return;
            int prior=from;
            while(route.Count!=0)
            {
                Vector3 target=route.Dequeue().point;
                int count=Max(1,CeilToInt(Vector3.Distance(a,target)/.73f));
                for(int i=1;i<=count;i++)
                {
                    int index=to;
                    if(route.Count>0||i<count)
                    {
                        Vector3 next=Vector3.Lerp(a,target,i/(float)count);
                        if(!ground.Sweep(after.points[prior],next,out Vector3 foot))return;
                        index=after.points.Count;
                        after.points.Add(foot);
                    }
                    if(Vector3.Distance(after.points[prior],after.points[index])>ExploreTrailMap.Longest)return;
                    after.links.Add(new Vector2Int(prior,index));
                    prior=index;
                }
                a=target;
            }
        }
        foreach(var edge in before.links)Bridge(edge.x,edge.y);
        start=Seat(start);
        var anchor=after.points[before.anchor];
        if(Vector3.Distance(start,anchor)>.31f||!ground.Connect(start,anchor))
        {
            after.anchor=after.points.Count;
            after.points.Add(start);
            Bridge(before.anchor,after.anchor);
        }
        return after;
    }
}
