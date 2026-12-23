using System;
using System.Collections;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

public sealed partial class Campus
{
    const int Scored=4, Scattered=34, Drifting=24;
    readonly Transform[] pinned=new Transform[Scored], plait=new Transform[Scored];
    readonly Transform[] dry=new Transform[Scattered], falling=new Transform[Drifting];
    readonly Vector3[] swept=new Vector3[Scattered], blown=new Vector3[Drifting];
    readonly float[] weight=new float[Scored], hop=new float[Scattered];
    Transform souvenir;
    bool stirring;

    void Trees()
    {
        var page=Artwork(8);
        for(int i=0;i<Scored;i++)
        {
            pinned[i]=page.Part($"Plait{i}A");
            plait[i]=page.Part($"Plait{i}B");
        }
        for(int i=0;i<Scattered;i++)swept[i]=(dry[i]=page.Part($"Skip{i}")).position;
        for(int i=0;i<Drifting;i++)blown[i]=(falling[i]=page.Part($"Tumble{i}")).position;
        souvenir=page.Part("PressedLeaf");
    }

    static float SquareXZ(Vector3 a)
    {
        return a.x*a.x+a.z*a.z;
    }

    static float GinkgoDraft(Vector3 leaf, Vector3 reader)
    {
        var delta=reader-leaf;
        float drift=1-SmoothStep(0,1,InverseLerp(1.21f*1.21f,2.33f*2.33f,SquareXZ(delta)));
        float below=1-SmoothStep(0,1,InverseLerp(.12f,.89f,delta.y));
        return Max(0,delta.y+1.738f)*drift*below;
    }

    public void Flutter(Vector3 p,Vector3 friend,float t,float dt,int printed,float draw)
    {
        bool snap=dt>=1;
        for(int i=0;i<Scored;i++)
        {
            float target=printed>i?1:printed==i?draw:0;
            if(!snap&&weight[i]==target)continue;
            weight[i]=snap?target:MoveTowards(weight[i],target,dt*3.78f);
            float angle=SmoothStep(106,0,weight[i]);
            plait[i].localRotation=Quaternion.AngleAxis(i%2==0?angle:-angle,Vector3.forward);
        }
        var q=Sites[8]-p;
        bool near=SquareXZ(q)<244||SquareXZ(Sites[8]-friend)<244;
        if(!near&&!stirring&&!snap)return;
        stirring=near;
        souvenir.localRotation=Quaternion.Euler(printed>4?-3:-62+7*Sin(t*2),0,4*Sin(t));
        for(int i=0;i<Scattered;i++)
        {
            Vector3 a=swept[i]-p,b=swept[i]-friend;
            float touch=Min(SquareXZ(a),SquareXZ(b));
            if(touch>.368f&&hop[i]==0&&!snap)continue;
            float f=hop[i]=MoveTowards(hop[i],touch<.366f?1:0,dt*3.77f);
            int sign=i%2==0?-1:1;
            dry[i].position=swept[i]+V(sign*.487f*f,.34f*f+.237f*Sin(f*PI),Cos(i*8.73f)*.356f*f);
            dry[i].rotation=Quaternion.Euler(151*f,51*i+sign*132*f,-8+12*f);
        }
        // Always return to the canopy outside the camera's focus. No particle billboards.
        for(int i=0;i<Drifting;i++)
        {
            float u=Repeat(t*(.097f+.008f*(i%6))+i*.618f,1);
            float a=u*tau*(1+i%3)+i*73;
            float y=Lerp(4.89f+.38f*(i%4),.193f,u);
            float sway=1-SmoothStep(0,1,InverseLerp(.89f,1,u));
            var leaf=blown[i]+V(.87f*u+.321f*Cos(a),y-blown[i].y,.153f*Sin(2*a)*sway);
            leaf.y+=Max(GinkgoDraft(leaf,p),GinkgoDraft(leaf,friend));
            falling[i].position=leaf;
            falling[i].rotation=Quaternion.Euler(168*Sin(a)*sway,110*i+u*370,Cos(a)*48*sway);
        }
    }

    const float tau=2*PI;
    public bool JoinedLeaves(int completed)
    {
        var atlas=CampusAtlas.Current;
        for(int k=0;k<Scored;k++)
        {
            var a=pinned[k];
            var b=plait[k];
            if((a.position-atlas.Leaf(k)).sqrMagnitude>.000001f)return false;
            float length=(atlas.Leaf(k+1)-atlas.Leaf(k)).magnitude;
            Vector3 end=a.TransformPoint(V(0,0,length));
            if((b.TransformPoint(V(0,0,length))-end).sqrMagnitude>.000001f||
               (end-atlas.Leaf(k+1)).sqrMagnitude>.000001f)return false;
            if((k<completed)!=(Vector3.Angle(a.up,b.up)<.081f))return false;
        }
        return true;
    }
}

public partial class Letter
{
    int sole=-1;
    float travel;
    Vector3 lastHeel;
    bool OnVeins=>S==8&&!Crossing&&I<4;
    Vector3 Stem=>Atlas.Leaf(I+1)-Atlas.Leaf(I);
    float LeafWeight
    {
        get
        {
            if(!OnVeins)return 0;
            float at=sole==I?travel:0;
            if(paired&&other.sole==I)at=Max(at,other.travel);
            return at;
        }
    }

    void ThroughAutumn(float time,float dt)
    {
        int count=S>8?5:S==8?I:0;
        campus.Flutter(P,paired?other.pos:P,time,dt,count,LeafWeight);
    }

    void SlideLeaf(bool wrong)
    {
        path.Clear();
        slip=.51f;
        lastHeel=Atlas.Leaf(I);
        lastHeel.y=.227f;
        jump=0;
        if(wrong)Say(StoryText.Get("GoldenWalk.001"),true);
        else Play(.81f,true);
    }

    bool Sliding(float dt)
    {
        if(slip<=0)return false;
        slip=Max(0,slip-dt);
        P=Vector3.Lerp(P,lastHeel,slip==0?1:Min(1,dt*12));
        travel=MoveTowards(travel,0,dt*3.38f);
        if(slip==0)sole=-1;
        return true;
    }

    void LeafKeys(bool undoLeaf,bool clue)
    {
        if(!OnVeins)return;
        if(undoLeaf&&sole==I&&slip<=0)SlideLeaf(false);
        if(clue)Say(sole==I?I%2==0?StoryText.Get("GoldenWalk.002"):StoryText.Get("GoldenWalk.003"):StoryText.Get("GoldenWalk.004"));
    }

    Vector3 SteadyFoot(Vector3 delta)
    {
        if(!OnVeins||sole!=I||delta.sqrMagnitude<.000001f||jump>0)return delta;
        var direction=Stem.normalized;
        if(Vector3.Dot(direction,delta.normalized)<.64f)return delta;
        var q=P-Atlas.Leaf(I);
        q.y=0;
        float next=Vector3.Dot(q,direction)+delta.magnitude;
        return Vector3.ClampMagnitude(direction*next-q,delta.magnitude);
    }

    void WalkLeaf()
    {
        if(!OnVeins||slip>0||jump>0)return;
        var stem=Atlas.Leaf(I);
        var p=P-stem;
        p.y=0;
        if(sole!=I)
        {
            if(p.sqrMagnitude<.156f)
            {
                sole=I;
                travel=0;
                Play(1.07f,true);
            }
            else if(p.x>1.041f&&p.x<1.972f&&Abs(P.z-Campus.Sites[8].z)<1.464f)SlideLeaf(true);
            return;
        }
        Vector3 f=Stem;
        float meter=Vector3.Dot(p,f)/f.sqrMagnitude;
        float error=(p-f*meter).magnitude;
        if(error>.593f||meter<travel-.181f||meter>travel+.136f)
        {
            SlideLeaf(true);
            return;
        }
        travel=Max(travel,meter);
        if(meter<.893f)return;
        sole=-1;
        travel=0;
        Next();
        PaperAction(crease);
    }

    void FoliageView(ref Vector3 view,ref Vector3 offset)
    {
        var delta=P-Campus.Sites[8];
        if(Abs(delta.x)>11.72f||Abs(delta.z)>6.72f)return;
        float fade=SmoothStep(1,0,InverseLerp(6.453f,11.72f,Abs(delta.x)))*
                   SmoothStep(1,0,InverseLerp(2.691f,6.72f,Abs(delta.z)));
        float action=SmoothStep(1,0,InverseLerp(3.621f,5.867f,Abs(delta.x)));
        bool west=anticipation.x<-.31f;
        float follow=OnVeins?1:west?-1:1;
        var lookTo=P+V(follow*1.277f,.897f,-delta.z*.184f);
        var oblique=V(-5.764f*follow,2.419f,-.739f);
        var mapEye=V(-.075f,6.995f,-1.898f);
        if(OnVeins||S==8&&I==4)
        {
            lookTo=Vector3.Lerp(lookTo,P+V(.77f,.406f,-.428f*delta.z),action);
            oblique=Vector3.Lerp(oblique,mapEye,action);
        }
        // The east end of the administration building borders the west entrance.
        float limit=Campus.Sites[8].x-7.044f;
        float sideGap=limit-lookTo.x;
        if(oblique.x<sideGap&&lookTo.x>limit)
        {
            float push=Min(1,(sideGap-oblique.x)/3.18f);
            oblique.x=sideGap;
            oblique.y+=push*2.213f;
            oblique.z-=push*.452f;
        }
        view=Vector3.Lerp(view,lookTo,fade);
        offset=Vector3.Lerp(offset,oblique,fade);
    }
}

