using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

/// <summary>The same paper chain drives the Blender pivots, fold preview and walking surface.</summary>
public sealed partial class Crease
{
    public readonly float Length,span;
    public readonly Vector3 start,axis;
    public readonly int[] pattern,fold;
    public readonly Vector2[] joints;
    public readonly Transform root;
    public int selected;
    public bool bound;
    public float drag;
    readonly Transform[] hinges,corners;
    readonly Transform guide;
    readonly float[] angle;
    bool settled;

    public Crease(PaperModel sheets,CampusAtlas.Road route,bool fixedAlready,int road)
    {
        links=route.coupling;
        pattern=route.fold;
        int n=pattern.Length;
        Length=route.length;
        fold=new int[n];
        joints=new Vector2[n+1];
        angle=new float[n];
        hinges=new Transform[n];
        corners=new Transform[n];
        bound=fixedAlready;
        axis=route.axis;
        span=route.Span;
        start=route.Start;
        root=sheets.Part($"Span{road}");
        guide=sheets.Part($"Sights{road}");
        if((start-root.position).sqrMagnitude>.0001f||Vector3.Dot(root.forward,axis)<.9999f)
            throw new System.InvalidOperationException($"Road {road} does not meet its binding");
        for(int i=0;i<n;i++)
        {
            hinges[i]=sheets.Part($"Leaf{road}_{i}");
            corners[i]=sheets.Part($"Eye{road}_{i}");
            if(bound)fold[i]=pattern[i]-(i==0?0:pattern[i-1]);
        }
        if(!bound)
        {
            fold[0]=1;
            fold[1]=-1;
        }
        Pose(1,true);
    }

    public void Pose(float dt,bool instant=false)
    {
        if(settled&&bound&&!instant)return;
        float a=0,weight=instant?1:1-Exp(-18*dt);
        for(int i=0;i<fold.Length;i++)
        {
            a+=Preview(i,drag);
            angle[i]=Lerp(angle[i],a,weight);
            var q=joints[i];
            hinges[i].localPosition=V(0,q.y,q.x);
            hinges[i].localRotation=Quaternion.Euler(-45*angle[i],0,0);
            joints[i+1]=q+Length*new Vector2(Cos(angle[i]*PI/4),Sin(angle[i]*PI/4));
            bool active=corners[i].gameObject.activeSelf;
            if(active==bound)corners[i].gameObject.SetActive(!bound);
            if(!bound)
            {
                float z=(i==selected?.134f:.046f)+(i==selected?.018f*Sin(Time.time*5):0);
                corners[i].localPosition=V(1.172f,z,.49f*Length);
            }
        }
        if(guide.gameObject.activeSelf==bound)guide.gameObject.SetActive(!bound);
        settled=instant&&bound;
    }

    public bool Aligned()
    {
        int a=0;
        for(int i=0;i<fold.Length;i++)
        {
            a+=fold[i];
            if(a!=pattern[i])return false;
        }
        return true;
    }

    public void Turn(int delta)
    {
        for(int i=fold.Length-1;i>=selected;i--)fold[i]=RoundToInt(Preview(i,delta));
        drag=0;
    }

    public int Hint()
    {
        int a=0;
        for(int j=0;j<fold.Length;j++)
        {
            a+=fold[j];
            if(a==pattern[j])continue;
            selected=j;
            return pattern[j]>a?1:-1;
        }
        return 0;
    }

    public Vector3 Handle(int i)=>corners[i].position;

    public void Desk(float aspect,out Vector3 aim,out Vector3 offset)
    {
        float x0=0,x1=span,y0=-.6f,y1=1.43f;
        foreach(var joint in joints)
        {
            x0=Min(x0,joint.x);
            x1=Max(x1,joint.x);
            y0=Min(y0,joint.y);
            y1=Max(y1,joint.y);
        }
        float spanX=x1-x0,spanY=y1-y0;
        float portrait=Max(1,(16f/9)/aspect);
        float d=Max(7.68f,Max(1.99f+spanX*1.18f*portrait,4.711f+spanY*1.486f));
        aim=start+axis*((x0+x1)*.5f)+Vector3.up*((y1+y0)*.5f-.275f);
        offset=(root.right*.774f+Vector3.up*.61f-axis*.174f)*d;
    }

    public bool Surface(Vector3 world,out float y)
    {
        var p=root.InverseTransformPoint(world);
        y=0;
        if(Abs(p.x)>1.41f)return false;
        for(int i=0;i<fold.Length;i++)
        {
            var a=joints[i];
            var b=joints[i+1];
            if(p.z<a.x-.01f||p.z>b.x+.01f)continue;
            y=Lerp(a.y,b.y,InverseLerp(a.x,b.x,p.z))+.011f;
            return true;
        }
        return false;
    }

    public bool Connected()
    {
        var anchor=start;
        for(int i=0;i<hinges.Length;i++)
        {
            if(Vector3.Distance(anchor,hinges[i].position)>.0008f)return false;
            anchor=hinges[i].TransformPoint(V(0,0,Length));
        }
        return !bound||Vector3.Distance(start+span*axis,anchor)<.001f;
    }
}
