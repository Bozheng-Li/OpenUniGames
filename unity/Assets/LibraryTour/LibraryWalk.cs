using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed class LibraryWalk
{
    internal static readonly Vector3[] Stops =
    {
        V(0,0,-6.53f), V(0,0,-1.389f), V(.275f,0,-.77f), V(-1.81f,0,-1.17f),
        V(2.19f,0,5.821f), V(1.87f,0,6.942f), V(3.149f,0,6.46f)
    };
    static readonly Vector3[] Entry =
    {
        V(0,0,-12.33f), V(0,0,-4.66f), V(1.35f,0,-4.39f), V(.59f,0,-4.56f),
        V(2.643f,0,-3.71f), V(2.643f,0,-3.71f), V(2.643f,0,-3.71f)
    };
    readonly Queue<Vector3> route=new();
    readonly int room;
    internal bool admitted;
    internal Vector3 Here { get; private set; }
    internal float Pace { get; private set; }
    internal bool Follow { get; private set; }
    internal bool Moving => route.Count>0;
    internal bool Close => Distance(Here,Stops[room])<1.03f;
    internal float Remaining => Distance(Here,Stops[room]);

    internal LibraryWalk(int index,bool door)
    {
        room=index;
        admitted=door;
        Here=OnFloor(Entry[index]);
    }

    static float Distance(Vector3 a,Vector3 b) => Vector2.Distance(new(a.x,a.z),new(b.x,b.z));

    Vector3 OnFloor(Vector3 p)
    {
        p.y=.023f;
        if(room==0 && p.z<-10) p.y-=Clamp((-10-p.z)*.278f,0,1.645f);
        if(room==0 && p.x>4.04f && p.x<6.6f && p.z>8.13f) p.y=.122f;
        return p;
    }

    bool Clear(Vector3 p)
    {
        float x=p.x,z=p.z;
        bool Inside(float cx,float cz,float width,float depth) =>
            Abs(x-cx)<width*.5f+.349f && Abs(z-cz)<depth*.5f+.349f;
        if(room==0)
        {
            float r=x*x+(z+1.65f)*(z+1.65f);
            if(r<4.55f*4.55f || z<-15.65f || Abs(x)>12.04f || z>10.15f) return false;
            if(z>-.3f && x*x+(z+8.6f)*(z+8.6f)>19.63f*19.63f) return false;
            if(z>9.661f && Abs(x)<2.78f) return false;
            if(Abs(x)>11.36f && z<-9 || Inside(Sign(x)*10.09f,-8.13f,.592f,.59f)) return false;
            if(Abs(x)>7.68f && z>5.51f || x>9.84f && z>3.76f) return false;
            return true;
        }
        if(Abs(x)>9.56f || z< -5.87f || z>14.1f) return false;
        if(Inside(Sign(x)*6.07f,-2.1f,.763f,.791f) && !(x<0 && room==3)) return false;
        if(Inside(Sign(x)*8.91f,7.53f,.75f,.75f) || Inside(Sign(x)*8.76f,13.9f,.77f,.77f))return false;
        if(room==1)
        {
            if(z>8.7f || Abs(x)>7.8f || z>6 && Abs(x)>4.5f) return false;
            if(Inside(-3.871f,4.83f,4.616f,.913f) || Inside(3.089f,5.134f,4.48f,2.16f))return false;
            if(Abs(z)<1.02f && Abs(x)>2.084f && Abs(x)<6.52f) return false;
            if(Abs(z)<1.139f && Abs(x)<2.11f && (Abs(x)>.272f || !admitted)) return false;
            return true;
        }
        if(x>8.04f && z>-.29f && z<4.86f) return false;
        bool door=Abs(x-2.61f)<.92f || room==6 && Abs(x+5.731f)<.925f;
        if(!door && z>3.182f && z<4.47f) return false;
        if(!door && z>4.46f && z<5.489f && (Abs(x-2.61f)<1.85f || room==6&&Abs(x+5.731f)<1.89f)) return false;
        if(Inside(6.546f,3.28f,2,.72f)) return false;
        if(z<3.801f)
        {
            if(room==2) return !Inside(-2.963f,1.419f,7.089f,2.261f) &&
                !Inside(1.335f,.621f,1.191f,1.244f) && !Inside(5.218f,1.76f,1.466f,.831f);
            if(room==6) return !Inside(-1.72f,2.891f,1.49f,.66f);
            if(Inside(-2.967f,.312f,4.22f,1.877f) || Inside(-5.26f,-2.9f,4.91f,.981f)) return false;
            if(room==4 && Inside(-3.263f,-3.183f,4.23f,2))return false;
            if(room==5 && Inside(-4.4f,-4.38f,2.87f,2))return false;
            return true;
        }
        if(room==6)
        {
            if(Inside(-.64f,5.731f,3.16f,1.92f) || Inside(5.371f,5.211f,1.126f,.94f)) return false;
            for(int i=0;i<3;i++)
                if(Inside(x>2.61f?5.874f:-.65f,6.88f+2.553f*i,4.49f,1.891f))return false;
            if(x< -3.1f && (Inside(-5.701f,9.189f,5.68f,.859f)||z>11.724f||
                Inside(-8.36f,6.862f,3.06f,1.925f)))return false;
            return true;
        }
        if(room==4 && (Inside(.131f,5.608f,1.977f,.812f)||Inside(5.241f,5.806f,1.161f,.963f))) return false;
        for(int k=0;k<3;k++)
        {
            float row=7.823f+k*2.831f;
            if(Inside(-1.746f,row,5.697f,.779f)||Inside(7.059f,row,5.698f,.78f))return false;
        }
        return !Inside(-6.467f,7.17f,4.237f,2.097f) && !Inside(-6.317f,11.692f,4.237f,2.009f)
            && !Inside(2.642f,14.8f,4.207f,1.849f) && !Inside(9,5.892f,1.688f,.747f);
    }

    internal void GoToStop()
    {
        Plan(Stops[room]);
        Follow=true;
    }

    // A quarter-unit lattice keeps tap-to-walk on the same aisles as keyboard movement.
    internal void Plan(Vector3 target)
    {
        route.Clear();
        Follow=false;
        const float unit=.25f;
        Vector2Int Cell(Vector3 v)=>new(RoundToInt(v.x/unit),RoundToInt(v.z/unit));
        Vector3 Spot(Vector2Int tile)=>V(tile.x*unit,0,tile.y*unit);
        var origin=Cell(Here);
        var destination=Cell(target);
        var open=new Queue<Vector2Int>();
        var back=new Dictionary<Vector2Int,Vector2Int>();
        open.Enqueue(origin);
        back[origin]=origin;
        var near=origin;
        float gap=Distance(Here,target);
        var directions=new[]{Vector2Int.up,Vector2Int.left,Vector2Int.right,Vector2Int.down};
        while(open.Count>0)
        {
            var pos=open.Dequeue();
            float error=Distance(Spot(pos),target);
            if(error<gap){near=pos;gap=error;}
            if(pos==destination){near=pos;break;}
            foreach(var direction in directions)
            {
                var next=pos+direction;
                if(back.ContainsKey(next)||!Clear(Spot(next)))continue;
                back[next]=pos;
                open.Enqueue(next);
            }
        }
        var corners=new Stack<Vector3>();
        var prior=Vector2Int.zero;
        for(var item=near;item!=origin;item=back[item])
        {
            var heading=item-back[item];
            if(prior!=heading) corners.Push(Spot(item));
            prior=heading;
        }
        while(corners.Count>0) route.Enqueue(corners.Pop());
    }

    internal float Step(Vector2 axis,float dt)
    {
        float speed=room==0?4.56f:3.21f;
        var move=V(axis.x,0,axis.y);
        if(move.sqrMagnitude>.003f){route.Clear();Follow=false;}
        else if(route.Count>0)
        {
            move=route.Peek()-Here;
            move.y=0;
            move=Vector3.ClampMagnitude(move/Max(.0001f,speed*dt),1);
        }
        else return 0;
        var old=Here;
        int count=Max(1,CeilToInt(speed*dt/.067f));
        var delta=move*speed*dt/count;
        for(int i=0;i<count;i++)
        {
            var candidate=Here+V(delta.x);
            if(Clear(candidate))Here=candidate;
            candidate=Here+V(0,0,delta.z);
            if(Clear(candidate))Here=candidate;
        }
        Here=OnFloor(Here);
        float length=Distance(old,Here);
        Pace+=length*3.04f;
        if(route.Count>0 && Distance(Here,route.Peek())<.02f) route.Dequeue();
        if(dt>.001f && length<.00001f) route.Clear();
        return length;
    }
}
