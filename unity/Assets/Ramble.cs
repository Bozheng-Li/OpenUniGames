using System;
using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static Campus;
using static UnityEngine.Mathf;

/// <summary>Walk routes use the same doorways, heights and folding bridges as manual input.</summary>
public partial class Letter
{
    static Vector3 StopPoint(int id) => Atlas.site[id].Waypoint;
    static readonly Vector2Int[] Bearings={
        Vector2Int.right,Vector2Int.left,Vector2Int.up,Vector2Int.down,
        new(1,1),new(-1,1),new(-1,-1),new(1,-1)
    };
    readonly List<Vector3> itinerary=new(160);
    readonly List<Vector3> lane=new(36);
    float waitAtEdge;
    int timedOut;
    bool Returning=>S==11&&!Crossing;
    int MemoryIndex
    {
        get
        {
            if(!Returning)return 0;
            foreach(int k in Atlas.echo)if((mail.echoes&1<<k)==0)return k;
            return 0;
        }
    }
    Vector3 NextEcho=>StopPoint(MemoryIndex);
    bool FinishReturn()
    {
        if(!Returning||Stamps!=4)return false;
        RememberWay();
        int next=MemoryIndex;
        if(next!=0)
        {
            Say(StoryText.Get("Ramble.001")+Names[next]+StoryText.Get("Ramble.002"));
            return false;
        }
        if(Gap(P,StopPoint(0))>1.03f)return false;
        if(paired&&Gap(other.pos,StopPoint(0))>3.57f)
        {
            Say(StoryText.Get("Ramble.003"));
            return false;
        }
        return true;
    }
    static readonly System.Lazy<string[]> cachedRecollections = new(() => new string[] {
        StoryText.Get("Ramble.004"),StoryText.Get("Ramble.005"),StoryText.Get("Ramble.006"),StoryText.Get("Ramble.007"),
        StoryText.Get("Ramble.008"),StoryText.Get("Ramble.009"),StoryText.Get("Ramble.010"),StoryText.Get("Ramble.011"),
        StoryText.Get("Ramble.012"),StoryText.Get("Ramble.013")
    });
    static string[] Recollections => cachedRecollections.Value;

    void RememberWay()
    {
        if(!Returning)return;
        int k=MemoryIndex;
        if((mail.echoes&1<<k)!=0||Gap(P,StopPoint(k))>(k==4?1.243f:1.896f))return;
        if(k==4&&Abs(P.y-Campus.Lecture)>.271f)return;
        mail.echoes|=1<<k;
        if(!asGuest)Say(Recollections[k]);
    }

    static int NextSite(int start,int dest,int open)
    {
        if(start==dest)return dest;
        // Shortest chain of the open bookmark roads. The last span makes the library a loop.
        int n=Sites.Length;
        var walked=new bool[n];
        var costs=new float[n];
        var hop=new int[n];
        for(int k=0;k<n;k++){costs[k]=float.MaxValue;hop[k]=-1;}
        costs[start]=0;
        while(true)
        {
            int u=-1;
            for(int k=0;k<n;k++)
                if(!walked[k]&&(u<0||costs[k]<costs[u]))u=k;
            if(u<0||costs[u]==float.MaxValue)return -1;
            if(u==dest)return hop[u];
            walked[u]=true;
            for(int i=0;i<open;i++)
            {
                int v=i==u?End(i):End(i)==u?i:-1;
                if(v<0||walked[v])continue;
                var track=Atlas.road[i].points;
                float cost=costs[u];
                for(int j=1;j<track.Length;j++)cost+=Gap(track[j],track[j-1]);
                if(cost>=costs[v])continue;
                costs[v]=cost;
                hop[v]=u==start?v:hop[u];
            }
        }
    }

    void FirstBank(int id,bool arriving=false)
    {
        var r=Atlas.road[id];
        lane.Clear();
        lane.Add(StopPoint(id));
        lane.AddRange(r.lead);
        // Keep the approach on the near side of the torn strip until it has been patched.
        for(int i=0;i<=r.Bank;i++)
            if(!arriving||!Tear||Vector3.Dot(r.points[i]-r.Repair,r.axis)<-.035f)
                lane.Add(r.points[i]);
        lane.Add(arriving?Goal:r.Start-.309f*r.axis);
    }

    void LastBank(int id,bool advance)
    {
        var r=Atlas.road[id];
        lane.Add(r.End+.308f*r.axis);
        int count=r.points.Length;
        if(advance&&(id==7||id==6))count--;
        for(int i=r.Bank+1;i<count;i++)lane.Add(r.points[i]);
        if(advance)return;
        lane.AddRange(r.link);
        lane.Add(StopPoint(End(id)));
    }

    bool Lane(int a,int b)
    {
        lane.Clear();
        if(a==b){lane.Add(StopPoint(a));return true;}
        if(Returning)
        {
            foreach(var shortCut in Atlas.shortcuts)
                if(a==shortCut.start&&b==shortCut.end)
                {
                    lane.Add(StopPoint(a));
                    lane.AddRange(shortCut.via);
                    lane.Add(StopPoint(b));
                    return true;
                }
        }
        int id=End(a)==b?a:End(b)==a?b:-1;
        if(id<0||id>=mail.bridges)return false;
        FirstBank(id);
        LastBank(id,false);
        if(a!=id)lane.Reverse();
        return true;
    }

    // Begin along the nearest segment, including when the reader requests a route halfway across a bridge.
    void ContinueLane(bool alreadyThere)
    {
        int begin=0;
        if(alreadyThere&&lane.Count>1)
        {
            float best=float.MaxValue;
            for(int j=1;j<lane.Count;j++)
            {
                var d=lane[j]-lane[j-1];
                d.y=0;
                if(d.sqrMagnitude<.0001f)continue;
                var point=lane[j-1]+d*Clamp01(Vector3.Dot(P-lane[j-1],d)/d.sqrMagnitude);
                float distance=Gap(P,point);
                if(distance>best+.007f)continue;
                best=distance;
                begin=distance<.483f?j:j-1;
            }
        }
        for(int i=begin;i<lane.Count;i++)
            if(itinerary.Count==0||Gap(lane[i],itinerary[^1])>.027f)itinerary.Add(lane[i]);
    }

    int ClosestBookmark()
    {
        int best=0;
        for(int j=1;j<Sites.Length&&j<=mail.bridges;j++)
            if(Gap(P,StopPoint(j))<Gap(P,StopPoint(best)))best=j;
        return best;
    }

    bool SelectRoads(int start,int finish)
    {
        int at=start;
        for(int j=0;j<Sites.Length;j++)
        {
            int next=NextSite(at,finish,mail.bridges);
            if(next<0||!Lane(at,next))return false;
            ContinueLane(itinerary.Count==0);
            if(next==finish)return true;
            at=next;
        }
        return false;
    }

    bool Homecoming()
    {
        int at=ClosestBookmark();
        foreach(int k in Atlas.echo)
        {
            if((mail.echoes&(1<<k))!=0)continue;
            if(Lane(at,k))ContinueLane(itinerary.Count==0);
            else if(!SelectRoads(at,k))return false;
            at=k;
        }
        if(itinerary.Count==0)return SelectRoads(at,0);
        return true;
    }

    void Visit(int dest)
    {
        path.Clear();
        if(dest<0||dest>=Sites.Length||dest>=S||ride>0||slip>0||afloat||Mending||Patching)return;
        itinerary.Clear();
        bool route=dest==0&&Returning?Homecoming():SelectRoads(ClosestBookmark(),dest);
        if(!route||!Chart())Say(StoryText.Get("Ramble.014"),true);
    }

    // Used both by the optional trail from the map and by the recorded journey.
    bool TraceGoal(bool afterBridge)
    {
        itinerary.Clear();
        if(afterBridge)
        {
            lane.Clear();
            LastBank(S-1,true);
            ContinueLane(true);
        }
        else if(Crossing)
        {
            FirstBank(S-1,true);
            ContinueLane(true);
        }
        else itinerary.Add(Goal);
        return Chart();
    }

    bool Chart()
    {
        path.Clear();
        waitAtEdge=0;
        var at=P;
        foreach(var next in itinerary)
        {
            if(Gap(at,next)<.023f)continue;
            if(SightLine(at,next,out var hit)&&(next.y<1||Abs(next.y-hit.y)<.36f))
            {
                at=hit;
                path.Enqueue(at);
                continue;
            }
            if(Detour(at,next,.235f,out var end)||Detour(at,next,.137f,out end))
            {
                at=end;
                continue;
            }
            if(replay)Debug.LogError($"NO WALK {S}.{I} leg {at} to {next} blocked at {hit}");
            path.Clear();
            return false;
        }
        return true;
    }

    static bool OnGateLip(Vector3 q)=>Abs(q.x-Sites[0].x)<3.942f&&Abs(q.z-Sites[0].z+2.565f)<.159f;

    bool ReachSurface(Vector3 feet,float prior,out float height)
    {
        if(!Ground(feet,out height,true))return false;
        float delta=height-prior;
        if(OnGateLip(feet)&&Abs(delta)>.31f)
            return (won||delta<0)&&Abs(delta)<=.444f;
        return Abs(delta)<=.401f;
    }

    bool SightLine(Vector3 a,Vector3 b,out Vector3 feet)
    {
        feet=a;
        int n=Max(1,CeilToInt(Gap(a,b)/.063f));
        var d=(b-a)/n;
        for(int j=0;j<n;j++)
        {
            // Resolve in the very same axial order as Walk. No diagonal corner cutting.
            if(Abs(d.x)>.00001f)
            {
                float prior=feet.y;
                feet.x+=d.x;
                if(!ReachSurface(feet,prior,out float height))return false;
                feet.y=height;
            }
            if(Abs(d.z)>.00001f)
            {
                float prior=feet.y;
                feet.z+=d.z;
                if(!ReachSurface(feet,prior,out float height))return false;
                feet.y=height;
            }
        }
        feet.x=b.x;
        feet.z=b.z;
        return true;
    }


    readonly struct Node
    {
        public readonly Vector3 point;
        public readonly Vector3Int parent;
        public readonly float cost;
        public Node(Vector3 point,Vector3Int parent,float cost)
        {
            this.point=point;
            this.parent=parent;
            this.cost=cost;
        }
    }

    readonly Dictionary<Vector3Int,Node> nodes=new();
    readonly Stack<Vector3> trailSteps=new();
    readonly SortedSet<(float f,int ticket,Vector3Int pos)> frontier=new(
        Comparer<(float f,int ticket,Vector3Int pos)>.Create((a,b)=>
        a.f==b.f?a.ticket.CompareTo(b.ticket):a.f.CompareTo(b.f)));
    readonly HashSet<Vector3Int> settled=new();

    bool Detour(Vector3 origin,Vector3 dest,float pitch,out Vector3 end)
    {
        end=origin;
        nodes.Clear();
        trailSteps.Clear();
        frontier.Clear();
        settled.Clear();
        var zero=Vector3Int.zero;
        nodes[zero]=new Node(origin,zero,0);
        int ticket=0;
        frontier.Add((Gap(origin,dest),ticket++,zero));
        float maxCost=Gap(origin,dest)+26;
        while(frontier.Count>0&&settled.Count<12450)
        {
            var top=frontier.Min;
            frontier.Remove(top);
            if(!settled.Add(top.pos))continue;
            var current=nodes[top.pos];
            if(Gap(current.point,dest)<2.141f&&SightLine(current.point,dest,out end)&&
                (dest.y<1||Abs(end.y-dest.y)<.388f))
            {
                for(var at=top.pos;at!=zero;at=nodes[at].parent)trailSteps.Push(nodes[at].point);
                var anchor=origin;
                var prior=origin;
                while(trailSteps.Count>0)
                {
                    var step=trailSteps.Pop();
                    if(!SightLine(anchor,step,out var projected)||Abs(step.y-projected.y)>.267f)
                    {
                        path.Enqueue(prior);
                        anchor=prior;
                    }
                    prior=step;
                }
                if(!SightLine(anchor,end,out var result)||Abs(result.y-end.y)>.261f)path.Enqueue(prior);
                path.Enqueue(end);
                return true;
            }
            foreach(var dir in Bearings)
            {
                int x=top.pos.x+dir.x,z=top.pos.z+dir.y;
                var target=V(origin.x+x*pitch,current.point.y,origin.z+z*pitch);
                float cost=current.cost+pitch*dir.magnitude;
                float priority=cost+Gap(target,dest);
                if(priority>maxCost)continue;
                if(!SightLine(current.point,target,out var reached))continue;
                var k=new Vector3Int(x,RoundToInt((reached.y-origin.y)*3.7f),z);
                if(settled.Contains(k)||nodes.TryGetValue(k,out var older)&&older.cost<=cost)continue;
                nodes[k]=new Node(reached,top.pos,cost);
                frontier.Add((priority,ticket++,k));
            }
        }
        return false;
    }

    void FollowGap(float dt,Vector3 old)
    {
        if(path.Count==0)return;
        if(Gap(P,old)>.00001f || jump>0){waitAtEdge=0;return;}
        waitAtEdge+=dt;
        if(waitAtEdge<.361f)return;
        if(replay)Debug.LogError($"STALLED {S}.{I} at {P} for {path.Peek()}");
        timedOut++;
        path.Clear();
        waitAtEdge=0;
        Say(StoryText.Get("Ramble.015"),true);
    }
}

