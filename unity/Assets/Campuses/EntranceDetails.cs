using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static CutStock;

// Attach details to the actual sign pivot so the lintel follows an unfolding facade.
// None of these small pieces changes a door trigger or walking collision.
internal sealed class EntranceDetails : IDisposable
{
    readonly ExploreWalkerPaper paper=new();
    readonly List<Transform> hoods=new();
    readonly Dictionary<int,Mesh> shapes=new();
    readonly MaterialPropertyBlock props=new();
    readonly float distance;
    internal EntranceDetails(float distance)=>this.distance=distance;

    internal void Add(Transform sign,float width,float height,float depth)
    {
        if(width<1.1f||height>1.2f||width<height*2)return;
        var hood=Group(sign,0,height*.5f+.04f,depth,"Pleated entrance canopy");
        var slot=RoundToInt(Min(width,6)*5);
        if(!shapes.TryGetValue(slot,out var mesh))
        {
            float span=slot*.2f;
            int count=Max(4,RoundToInt(span/.37f));
            float bay=span/count;
            for(int i=0;i<count;i++)
            {
                float x=bay*i-span*.5f;
                var a=V(x,0,0);var b=V(x+bay,0,0);
                var c=b+V(0,-.052f,-.347f);var d=a+V(0,-.052f,-.347f);
                paper.Panel(i%2==0?"467785":"578e8a",Kraft,V(0,-.019f),a,b,c,d);
                paper.Rod(Core,a+V(0,.008f),d+V(0,.008f),.011f);
                paper.Plank(Blue,Kraft,V(x+bay*.5f,-.07f,-.344f),bay-.005f,.042f,.051f);
                paper.Plank(Gold,Ochre,V(x+bay*.5f,-.109f,-.367f),bay-.007f,.013f,.012f);
            }
            for(int side=-1;side<=1;side+=2)
            {
                float x=side*(span*.5f-.06f);
                paper.Rod(Blue,V(x,-.184f),V(x,-.05f,-.276f),.024f);
                paper.Rod(Kraft,V(x,-.033f),V(x,-.219f),.029f);
                var bulb=V(x-side*.19f,-.072f,-.213f);
                paper.Sleeve(Blue,Teal,bulb,bulb+V(0,-.037f),.046f,.098f,1,8);
                paper.Sleeve(Cream,Gold,bulb+V(0,-.035f),bulb+V(0,-.087f),.082f,.06f,1,8);
            }
            var canopy=paper.Bind(hood,"Scored zinc and folded brackets");
            mesh=canopy.GetComponent<MeshFilter>().sharedMesh;
            shapes.Add(slot,mesh);
        }
        else
        {
            var canopy=Group(hood,title:"Scored zinc and folded brackets");
            canopy.gameObject.AddComponent<MeshFilter>().sharedMesh=mesh;
            var renderer=canopy.gameObject.AddComponent<MeshRenderer>();
            renderer.sharedMaterial=Resources.Load<Material>("Stocks/Card");
            props.SetFloat("_Mask",0);
            renderer.SetPropertyBlock(props);
        }
        hoods.Add(hood);
    }
    internal void Step(Vector3 a,Vector3 b,float dt)
    {
        float radius=distance*distance;
        foreach(var trim in hoods)
        {
            float d=Min((trim.position-a).sqrMagnitude,(trim.position-b).sqrMagnitude);
            bool visible=d<radius;
            if(visible!=trim.gameObject.activeSelf)trim.gameObject.SetActive(visible);
            if(!visible)continue;
            float open=SmoothStep(0,1,InverseLerp(distance*.61f,distance*.21f,Sqrt(d)));
            var angle=Quaternion.Euler(68*(1-open)+4*Sin(PI*open),0,0);
            trim.localRotation=dt>=1||open==0?angle:Quaternion.Slerp(trim.localRotation,angle,1-Exp(-dt*12));
        }
    }
    public void Dispose()=>paper.Dispose();
}
