using System;
using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

/// <summary>Six façade axles, twenty-six couplers and their folding end shutters.</summary>
public sealed partial class Campus
{
    sealed class Tower
    {
        readonly Transform front,rear;
        readonly Transform[] ties=new Transform[2],corners=new Transform[2];
        readonly Transform[,] shutters;
        readonly Transform[] plates;
        readonly Vector3[] offsets;
        readonly int index;
        readonly float shift;
        readonly float clear;
        readonly Vector3 depth;
        readonly FoldedLevel[] leaves;
        // Each crease carries the same floor delta on the front, rear and two inner ties.
        // The sign alternates so the stack never leans over the next street.
        sealed class FoldedLevel
        {
            readonly Transform front,rear,slab;
            readonly Transform[] tips=new Transform[2],braces=new Transform[2],sides=new Transform[2];
            readonly Vector3[] foot=new Vector3[2],sideOrigin=new Vector3[2];
            readonly Vector3 depth;
            readonly float rise;
            readonly int direction;

            public FoldedLevel(PaperModel art,int group,int index,Transform slab,Transform[,] shutters)
            {
                string suffix=index==0?"":$"_{index}";
                direction=(index&1)==0?1:-1;
                front=art.Part($"Mullion{group}F{suffix}");
                rear=art.Part($"Mullion{group}R{suffix}");
                depth=rear.localPosition-front.localPosition;
                this.slab=slab;
                rise=slab.localPosition.y-front.localPosition.y;
                if(Abs(rise-CampusScale.Read.storey)>.0002f)
                    throw new InvalidOperationException("Research floor pitch differs from the paper gauge");
                for(int i=0;i<2;i++)
                {
                    int sign=i*2-1;
                    tips[i]=art.Part($"Corner{group}_{sign}{suffix}");
                    braces[i]=art.Part($"Tie{group}_{sign}{suffix}");
                    sides[i]=shutters[i,index];
                    foot[i]=braces[i].localPosition-front.localPosition;
                    sideOrigin[i]=sides[i].localPosition-front.localPosition;
                }
            }

            public Vector3 Fold(Vector3 pivot,float angle)
            {
                var hinge=Quaternion.AngleAxis(direction*angle,Vector3.right);
                front.SetLocalPositionAndRotation(pivot,hinge);
                rear.SetLocalPositionAndRotation(pivot+depth,hinge);
                Vector3 next=pivot+hinge*(Vector3.up*rise);
                slab.localPosition=next;
                for(int j=0;j<2;j++)
                {
                    int sign=j*2-1;
                    braces[j].SetLocalPositionAndRotation(pivot+foot[j],hinge);
                    tips[j].localRotation=Quaternion.AngleAxis(-sign*SmoothStep(0,88,angle/17.6f),Vector3.up);
                    sides[j].SetLocalPositionAndRotation(pivot+sideOrigin[j],Quaternion.AngleAxis(sign*angle,Vector3.forward));
                }
                return next;
            }

            public Vector3 Check(Vector3 pivot)
            {
                static void Near(Vector3 a,Vector3 b)
                {
                    if((a-b).sqrMagnitude>1.76e-7f)
                        throw new InvalidOperationException($"Detached research hinge {a} -> {b}");
                }
                Near(front.localPosition,pivot);
                Near(front.lossyScale,Vector3.one);
                Near(rear.lossyScale,Vector3.one);
                var step=Vector3.up*rise;
                Near(front.TransformPoint(step),slab.position);
                Near(rear.TransformPoint(step),slab.TransformPoint(depth));
                Near(rear.localPosition,pivot+depth);
                for(int j=0;j<2;j++)
                {
                    Near(braces[j].TransformPoint(step),slab.TransformPoint(foot[j]));
                    Near(sides[j].localPosition,pivot+sideOrigin[j]);
                    float top=sides[j].TransformPoint(step).y;
                    if(Abs(top-slab.position.y)>.00042f)
                        throw new InvalidOperationException("Side page misses its ceiling");
                }
                return slab.localPosition;
            }
        }

        public Tower(PaperModel model,int index,float shift)
        {
            this.index=index;
            this.shift=shift;
            front=model.Part($"Mullion{index}F");
            rear=model.Part($"Mullion{index}R");
            depth=rear.localPosition-front.localPosition;
            var levels=new List<Transform>();
            while(model.Find($"Storey{index}_{levels.Count+1}",out var t))levels.Add(t);
            if(levels.Count<2)throw new InvalidOperationException("No beams at laboratory");
            plates=levels.ToArray();
            shutters=new Transform[2,plates.Length];
            offsets=Array.ConvertAll(plates,t=>t.localPosition-front.localPosition);
            clear=offsets[^1].y;
            for(int side=0;side<2;side++)
            {
                int sign=2*side-1;
                corners[side]=model.Part($"Corner{index}_{sign}");
                ties[side]=model.Part($"Tie{index}_{sign}");
                for(int j=0;j<plates.Length;j++)
                    shutters[side,j]=model.Part($"Shutter{index}_{sign}_{j}");
            }
            if(model.Find($"Mullion{index}F_1",out _))
            {
                leaves=new FoldedLevel[plates.Length];
                for(int j=0;j<plates.Length;j++)leaves[j]=new FoldedLevel(model,index,j,plates[j],shutters);
            }
        }

        public void Open(float t)
        {
            if(leaves!=null)
            {
                Vector3 pivot=Vector3.zero;
                float deploy=InverseLerp(shift,shift+.771f,t);
                for(int k=0;k<leaves.Length;k++)
                {
                    // Open each pair together. Successive mountain / valley joints follow the heel.
                    float wait=(k/2)*.078f;
                    float reach=InverseLerp(wait,.688f+wait,deploy);
                    float pleat=SmoothStep(CampusScale.Read.innovationPleat,0,reach);
                    pivot=leaves[k].Fold(pivot,pleat);
                }
                return;
            }
            float angle=SmoothStep(78,0,InverseLerp(shift,shift+.771f,t));
            var r=Quaternion.AngleAxis(angle,Vector3.right);
            front.localRotation=rear.localRotation=r;
            // An equal opposing crank holds each floor horizontal.
            for(int k=0;k<plates.Length;k++)
                plates[k].localPosition=front.localPosition+r*offsets[k];
            for(int side=0;side<2;side++)
            {
                ties[side].localRotation=r;
                corners[side].localRotation=Quaternion.AngleAxis((1-2*side)*SmoothStep(0,89,angle/8.8f),Vector3.up);
                var inward=Quaternion.AngleAxis((side*2-1)*angle,Vector3.forward);
                for(int k=0;k<plates.Length;k++)
                {
                    var flap=shutters[side,k];
                    var root=k==0?front.localPosition:plates[k-1].localPosition;
                    flap.localPosition=V(flap.localPosition.x,root.y,root.z);
                    flap.localRotation=inward;
                }
            }
        }

        public void Check()
        {
            if(leaves!=null)
            {
                var pin=Vector3.zero;
                foreach(var leaf in leaves)pin=leaf.Check(pin);
                if(Abs(pin.z)>CampusScale.Read.storey+.001f||pin.y>clear+.001f)
                    throw new InvalidOperationException($"Folded spine {index} outside its frame");
                return;
            }
            if((front.lossyScale-Vector3.one).sqrMagnitude>.000001f||
                Abs(Vector3.Distance(front.position,front.TransformPoint(Vector3.up*clear))-clear)>.0004f)
                throw new InvalidOperationException($"Facade {index} changed size");
            for(int i=0;i<plates.Length;i++)
            {
                var plate=plates[i];
                float gap=Vector3.Distance(front.TransformPoint(offsets[i]),plate.position);
                float gapBack=Vector3.Distance(rear.TransformPoint(offsets[i]),plate.TransformPoint(depth));
                if(Max(gap,gapBack)>.00041f)throw new InvalidOperationException($"Axle gap {index}, level {i+1}");
                for(int side=0;side<2;side++)
                {
                    var anchor=ties[side].TransformPoint(offsets[i]);
                    var foot=plate.TransformPoint(ties[side].localPosition-front.localPosition);
                    var shutter=shutters[side,i];
                    var heel=shutter.localPosition;
                    var expected=i>0?plates[i-1].localPosition:front.localPosition;
                    if(Vector3.Distance(anchor,foot)>.00043f||Abs(expected.z-heel.z)+Abs(expected.y-heel.y)>.00011f)
                        throw new InvalidOperationException($"Side linkage gap {index}, level {i+1}");
                }
            }
        }
    }

    readonly Tower[] towers=new Tower[3];
    readonly Transform[] handsOfTime=new Transform[5];
    public readonly Transform[] exhibit=new Transform[2];
    Transform laboratory,crownJoint,pinwheel;
    public float Erected {get;private set;}
    public float Laboratory {get;private set;}

    void Science()
    {
        var model=Artwork(9);
        towers[0]=new Tower(model,0,.123f);
        towers[1]=new Tower(model,1,0);
        towers[2]=new Tower(model,2,.228f);
        laboratory=model.Part("OpenLaboratory");
        if(model.Find("CrownJoint",out crownJoint))
        {
            Label(model.Part("InnovationSign"),StoryText.Get("Relief.001"),0,0,-.012f,.478f,Cream);
            Label(model.Part("InstituteSign"),StoryText.Get("Relief.002"),0,0,-.012f,.286f,Cream);
        }
        pinwheel=model.Part("Windmill");
        for(int j=0;j<5;j++)handsOfTime[j]=model.Part(j<3?$"Orbit{j}":$"OrbitPinion{j-3}");
        exhibit[0]=model.Part("Orbits");
        exhibit[1]=model.Part("Anemometer");
        PrepareWords(model);
    }

    public void CheckTowers()
    {
        foreach(var tower in towers)tower.Check();
    }

    public void RaisePaper(float target,float dt)
    {
        if(dt<1&&target==Erected)return;
        Erected=dt>=1?target:MoveTowards(Erected,target,dt*.396f);
        foreach(var tower in towers)tower.Open(Erected);
    }

    static float WorkshopAt(Vector3 pos)
    {
        var delta=CampusAtlas.Current.site[9].Local(pos);
        return SmoothStep(1,0,InverseLerp(6.137f,8.741f,Abs(delta.x)))*
               SmoothStep(1,0,InverseLerp(2.68f,5.86f,Abs(delta.z-7.719f)));
    }

    public void ShowLabs(Vector3 a,Vector3 b,int complete,float t,float dt,float play)
    {
        RaisePaper(complete==4?1:complete*.042f,dt);
        float approach=Max(WorkshopAt(a),WorkshopAt(b));
        if(dt<1&&approach==0&&Laboratory==0)return;
        Laboratory=dt>=1?approach:MoveTowards(Laboratory,approach,dt*1.59f);
        laboratory.localRotation=Quaternion.AngleAxis(77*SmoothStep(0,1,Laboratory),Vector3.right);
        if(crownJoint)crownJoint.localRotation=Quaternion.Inverse(laboratory.localRotation);
        pinwheel.localRotation=Quaternion.Euler(0,0,t*27+play*4.44f);
        for(int i=0;i<5;i++)
        {
            float speed=i==3?-1:i==4?1.25f:2.41f/(1+i*.77f);
            handsOfTime[i].localRotation=Quaternion.Euler(0,i*90+(t*14.6f+play)*speed,0);
        }
    }
}

public partial class Letter
{
    float crank,impulse,flyUp;
    int NearDevice()
    {
        if(campus.Laboratory<.38f||Gap(P,Campus.Sites[9])>12)return -1;
        for(int i=0;i<campus.exhibit.Length;i++)
            if(Gap(P,campus.exhibit[i].position)<2.213f)return i;
        return -1;
    }
    bool WindUp()
    {
        int near=NearDevice();
        if(near<0)return false;
        impulse=445;
        Say(near==0?StoryText.Get("Relief.003"):StoryText.Get("Relief.004"));
        Play(1.445f,true);
        return true;
    }
    void Workshop(float time,float dt)
    {
        impulse=MoveTowards(impulse,0,dt*211);
        crank=Repeat(crank+impulse*dt,36000f);
        campus.ShowLabs(P,paired?other.pos:P,Cards,time,dt,crank);
        campus.ArrangeWords(Cards,Mending?SealProgress:0,dt);
    }
    void LaboratoryView(ref Vector3 target,ref Vector3 offset)
    {
        var site=CampusAtlas.Current.site[9];
        var delta=site.Local(P);
        if(delta.sqrMagnitude>618)return;
        Vector3 Turn(float x,float y,float z)=>site.Orient(V(x,y,z));
        if(Mending)
        {
            target=campus.words[I].position+Turn(0,.017f,-.132f);
            offset=Turn(I==0?-1.83f:I==1?1.093f:-.784f,.538f,-3.795f);
            return;
        }
        if(flyUp>Time.time)
        {
            float u=1-Clamp01((flyUp-Time.time)/3.458f);
            float h=CampusScale.Read.innovationDeck+CampusScale.Read.storey*9;
            float rising=SmoothStep(0,1,u);
            target=site.At(V(.161f,Lerp(h*.236f,h*.492f,rising),5.353f));
            offset=Vector3.Lerp(Turn(-8.148f,3.208f,-21.976f),Turn(2.354f,-1.643f,-39.32f),rising);
            return;
        }
        float plaza=SmoothStep(1,0,InverseLerp(5.14f,10.972f,Abs(delta.x)))*
                    SmoothStep(1,0,InverseLerp(3.817f,10.153f,Abs(delta.z+.397f)));
        target=Vector3.Lerp(target,P+Turn(-.143f*delta.x,1.521f,1.348f),plaza);
        offset=Vector3.Slerp(offset,Turn(-.246f*delta.x,2.719f,-8.237f),plaza);
        if(campus.Laboratory<=.001f)return;
        float inside=campus.Laboratory*SmoothStep(1,0,InverseLerp(6.97f,10.59f,Abs(delta.x)))*
            SmoothStep(1,0,InverseLerp(3.842f,6.44f,Abs(delta.z-7.71f)));
        float hall=SmoothStep(1,0,InverseLerp(.964f,2.091f,Abs(delta.x-1.462f)));
        bool reverse=delta.z>10.23f;
        var side=Vector3.Lerp(V(.743f,2.473f,-4.346f),V(.132f,1.17f,-4.02f),hall);
        if(reverse)side.z=-side.z;
        target=Vector3.Lerp(target,P+Turn(0,1.067f,reverse?-.613f:.527f),inside);
        offset=Vector3.Slerp(offset,site.Orient(side),inside);
    }
}
