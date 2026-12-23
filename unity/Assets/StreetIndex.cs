using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Local pedestrian graph for the open campus. Each edge lies on a published centreline,
/// or is a short walk between two streets. Candidate legs are swept by the live controller before use.</summary>
public sealed class StreetIndex
{
    readonly struct Hop
    {
        public readonly int to;
        public readonly float cost;
        public Hop(int next,float c){to=next;cost=c;}
    }
    readonly List<Vector3> knots=new(1100);
    readonly List<List<Hop>> neighbours=new(1100);
    readonly Dictionary<Vector2Int,List<int>> cells=new();
    readonly HashSet<ulong> blocked=new();
    readonly SortedSet<(float cost,int node)> open=new();
    readonly List<int> chain=new(108);
    readonly int[] parent;
    readonly float[] best;
    readonly bool[] seen;
    const float Cell=4.6f;

    static ulong Edge(int a,int b)=>((ulong)(uint)a<<32)|(uint)b;
    static Vector2Int Bin(Vector3 p)=>new(FloorToInt(p.x/Cell),FloorToInt(p.z/Cell));
    static float Between(Vector3 a,Vector3 b)
    {
        a.y=b.y=0;
        return Vector3.Distance(a,b);
    }

    public StreetIndex(CampusAtlas atlas)
    {
        // Two permanent scratch points keep requests out of the fixed spatial index.
        for(int j=0;j<2;j++){knots.Add(Vector3.zero);neighbours.Add(new List<Hop>(16));}
        foreach(var road in atlas.road)AddStreet(road.points);
        foreach(var path in atlas.side)AddStreet(path.points);
        foreach(var place in atlas.places)Knot(place.Front);
        foreach(var item in atlas.details)Knot(item.front);
        foreach(var mark in atlas.site)Knot(mark.origin+mark.entry);
        var gate=atlas.site[0];
        AddStreet(new[]{gate.origin+gate.entry, gate.origin+new Vector3(gate.stop.x,0,-3.33f),
                        gate.Waypoint,gate.Entrance,gate.origin+gate.room,atlas.road[0].points[0]});
        parent=new int[knots.Count];
        best=new float[parent.Length];
        seen=new bool[parent.Length];
    }

    void Join(int a,int b,float factor)
    {
        if(a==b)return;
        float d=Between(knots[a],knots[b]);
        var list=neighbours[a];
        for(int i=0;i<list.Count;i++)
            if(list[i].to==b)
            {
                if(list[i].cost>d*factor)list[i]=new Hop(b,d*factor);
                return;
            }
        list.Add(new Hop(b,d*factor));
    }

    void Neighbours(int j,float radius)
    {
        Vector2Int tile=Bin(knots[j]);
        int count=CeilToInt(radius/Cell);
        for(int z=tile.y-count;z<=tile.y+count;z++)
            for(int x=tile.x-count;x<=tile.x+count;x++)
            {
                if(!cells.TryGetValue(new Vector2Int(x,z),out var bucket))continue;
                foreach(int p in bucket)
                {
                    float dist=Between(knots[j],knots[p]);
                    if(dist>radius)continue;
                    Join(j,p,j<2?1.094f:1.245f);
                    if(j>=2)Join(p,j,1.245f);
                }
            }
    }

    int Knot(Vector3 where)
    {
        var tile=Bin(where);
        if(!cells.TryGetValue(tile,out var bucket))
        {
            bucket=new List<int>(4);
            cells.Add(tile,bucket);
        }
        foreach(int id in bucket)if(Between(where,knots[id])<.034f)return id;
        int n=knots.Count;
        knots.Add(where);
        neighbours.Add(new List<Hop>(5));
        Neighbours(n,3.83f);
        bucket.Add(n);
        return n;
    }

    void AddStreet(Vector3[] points)
    {
        int prior=Knot(points[0]);
        for(int i=1;i<points.Length;i++)
        {
            var a=points[i-1];
            var b=points[i];
            int n=Max(1,CeilToInt(Between(a,b)/3.31f));
            for(int j=1;j<=n;j++)
            {
                int k=Knot(Vector3.Lerp(a,b,j/(float)n));
                Join(prior,k,1);Join(k,prior,1);
                prior=k;
            }
        }
    }

    public int Count=>knots.Count;

    public bool Start(Vector3 here,Vector3 there)
    {
        blocked.Clear();
        knots[0]=here;knots[1]=there;
        for(int i=0;i<2;i++)
        {
            neighbours[i].Clear();
            Neighbours(i,9.74f);
            if(neighbours[i].Count<4)Neighbours(i,18.15f);
        }
        if(Between(here,there)<12.87f)Join(0,1,1);
        return neighbours[0].Count>0&&neighbours[1].Count>0;
    }

    // The last two points change on every request, so attach them without changing a street node.
    public bool Search()
    {
        Array.Clear(seen,0,seen.Length);
        Array.Fill(best,float.PositiveInfinity);
        best[0]=0;
        open.Clear();
        open.Add((0,0));
        chain.Clear();
        while(open.Count>0)
        {
            var top=open.Min;
            open.Remove(top);
            int j=top.node;
            if(seen[j])continue;
            if(j==1)
            {
                for(int k=1;k!=0;k=parent[k])chain.Add(k);
                chain.Add(0);
                chain.Reverse();
                return true;
            }
            seen[j]=true;
            void Expand(int to,float weight)
            {
                float trial=best[j]+weight;
                if(seen[to]||trial>=best[to]||blocked.Contains(Edge(j,to)))return;
                parent[to]=j;
                best[to]=trial;
                open.Add((trial+Between(knots[to],knots[1]),to));
            }
            foreach(var edge in neighbours[j])Expand(edge.to,edge.cost);
            if(j==0)continue;
            foreach(var tail in neighbours[1])
                if(tail.to==j){Expand(1,tail.cost);break;}
        }
        return false;
    }

    public void Avoid(int i)=>blocked.Add(Edge(chain[i-1],chain[i]));
    public Vector3 this[int i]=>knots[chain[i]];
    public int Length=>chain.Count;
}
