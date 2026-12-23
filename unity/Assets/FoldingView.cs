using System;
using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

public sealed partial class Campus
{
    /// <summary>Fold the foreground scenery towards the outside of the sheet before using a tool.</summary>
    sealed class Margin
    {
        public readonly Transform hinge;
        readonly Quaternion rest;
        readonly Quaternion lift;
        float position;
        public Margin(Transform hinge,Vector3 outwards,float tilt)
        {
            this.hinge=hinge;
            rest=hinge.rotation;
            lift=Quaternion.AngleAxis(tilt,Vector3.Cross(Vector3.up,outwards))*rest;
        }

        public bool Set(bool open,float dt)
        {
            float next=MoveTowards(position,open?1:0,dt>=1?1:dt*2.64f);
            if(position!=next)hinge.rotation=Quaternion.Slerp(rest,lift,SmoothStep(0,1,next));
            position=next;
            return position>0;
        }
    }

    readonly List<Margin>[] margins=new List<Margin>[11];
    readonly HashSet<Transform> lyingDown=new();
    int spreading=-1;

    void RegisterScenery()
    {
        for(int i=0;i<margins.Length;i++)margins[i]=new List<Margin>();
        foreach(var book in models.Values)
        {
            foreach(var pivot in book.Parts)
            {
                if(!pivot)continue;
                string n=pivot.name;
                bool finger=n.StartsWith("Finger",StringComparison.Ordinal);
                bool lamp=n.StartsWith("Lamp",StringComparison.Ordinal)||n.StartsWith("NovemberLight",StringComparison.Ordinal);
                bool tree=n.StartsWith("Tree",StringComparison.Ordinal)||n.EndsWith("Willow",StringComparison.Ordinal)
                    ||n.StartsWith("Willow",StringComparison.Ordinal)
                    ||n.StartsWith("Golden",StringComparison.Ordinal)||n.StartsWith("Contrast",StringComparison.Ordinal)
                    ||n.StartsWith("Wood",StringComparison.Ordinal);
                if(!lamp&&!tree&&!finger||!pivot.TryGetComponent<MeshRenderer>(out _))continue;
                if(n.StartsWith("Tree_",StringComparison.Ordinal)||n.StartsWith("Willow",StringComparison.Ordinal))roadside.Add(new Branch(pivot));
                for(int j=0;j<11;j++)
                {
                    var road=CampusAtlas.Current.road[j];
                    var from=pivot.position-road.centre;
                    float distance=Vector3.Dot(road.Side,from);
                    float along=Vector3.Dot(road.axis,from);
                    if(distance<1.759f||distance>(tree?10.778f:5.642f)||Abs(along+.642f)>(tree?5.673f:4.352f))continue;
                    var outwards=(road.Side+Clamp(along*.165f,-.64f,.64f)*road.axis).normalized;
                    margins[j].Add(new Margin(pivot,outwards,lamp?76:finger?84:68));
                }
            }
        }
    }

    public void FoldAside(int page,float dt)
    {
        if(spreading==page&&page<0)return;
        if(spreading!=page&&spreading>=0)
        {
            bool returning=false;
            foreach(var leaf in margins[spreading])returning|=leaf.Set(false,page>=0?1:dt);
            if(returning)return;
            lyingDown.Clear();
        }
        if(page>=0)
        {
            foreach(var leaf in margins[page])
            {
                if(spreading!=page)lyingDown.Add(leaf.hinge);
                leaf.Set(true,dt);
            }
        }
        spreading=page;
    }
}

public partial class Letter
{
    void FoldingView(ref Vector3 view,ref Vector3 offset,float dt)
    {
        campus.FoldAside(edit==null?-1:S-1,dt);
        if(edit!=null)edit.Desk(cam.aspect,out view,out offset);
        else if(Patching)
        {
            var road=Atlas.road[S-1];
            view=campus.BedOfPatch(mail.repairs).position+V(0,.118f,0);
            offset=V(0,3.614f)-road.axis*2.604f;
        }
    }
}
