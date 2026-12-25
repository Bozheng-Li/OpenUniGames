using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

public sealed partial class Campus
{
    readonly List<Branch> roadside=new(256);

    // The stem stays in its slot. As the player passes the tree the crown folds
    // sideways like a margin flap. Lock the side until the sheet lies flat again.
    sealed class Branch
    {
        readonly Transform tree;
        readonly Quaternion planted;
        readonly Vector3 basePoint;
        readonly float radius,height;
        float edge;
        Vector3 bend;

        public Branch(Transform pivot)
        {
            tree=pivot;
            planted=pivot.rotation;
            basePoint=pivot.position;
            var b=tree.GetComponent<MeshRenderer>().bounds;
            radius=Max(b.extents.x,b.extents.z)*.846f;
            height=b.size.y;
        }

        public bool CloserTo(Vector3 first,Vector3 second)=>(basePoint-first).sqrMagnitude<(basePoint-second).sqrMagnitude;
        public void See(Vector3 foot,Vector3 lens,Vector3 right,Vector3 fore,float reach,float dt,
                        HashSet<Transform> folded)
        {
            var from=basePoint-foot;
            bool moving=bend.sqrMagnitude>.000001f;
            if(!moving&&from.sqrMagnitude>1210)return;
            if(folded.Count>0&&folded.Contains(tree)){bend=Vector3.zero;return;}
            float along=Vector3.Dot(from,fore);
            float across=Vector3.Dot(from,right);
            float force=0;
            if(along>.37f&&along<reach+radius&&Abs(across)<radius+2.24f)
            {
                float line=Lerp(foot.y+.9f,lens.y,Clamp01(along/Max(.001f,reach)));
                float canopy=SmoothStep(1,0,InverseLerp(height*.89f,height+.54f,line));
                force=SmoothStep(0,1,InverseLerp(.37f,1.746f,along));
                force*=SmoothStep(1,0,InverseLerp(reach+.38f,reach+radius,along))*canopy;
                force*=SmoothStep(1,0,InverseLerp(radius*.36f+.61f,radius+2.24f,Abs(across)));
            }
            if(!moving&&force<.001f)return;
            if(!moving||dt>=1)edge=across>=0?1:-1;
            Vector3 direction=(right*edge+.17f*fore).normalized;
            float tilt=Clamp((radius+1.46f-Abs(across))*14.6f,19,58);
            Vector3 desired=direction*(force*tilt);
            bend=dt>=1?desired:Vector3.Lerp(bend,desired,1-Exp(-dt*(desired.sqrMagnitude<bend.sqrMagnitude?6.13f:12.5f)));
            if(bend.sqrMagnitude<.00059f)
            {
                tree.rotation=planted;
                bend=Vector3.zero;
                return;
            }
            tree.rotation=Quaternion.AngleAxis(bend.magnitude,Vector3.Cross(Vector3.up,bend))*planted;
        }
    }

    internal void ClearPaths(Vector3 a,Vector3 eyeA,Vector3 b,Vector3 eyeB,float dt)
    {
        var da=Vector3.ProjectOnPlane(eyeA-a,Vector3.up);
        var db=Vector3.ProjectOnPlane(eyeB-b,Vector3.up);
        var fa=da.normalized;var fb=db.normalized;
        var ra=Vector3.Cross(fa,Vector3.up);var rb=Vector3.Cross(fb,Vector3.up);
        foreach(var tree in roadside)
            if(tree.CloserTo(a,b))tree.See(a,eyeA,ra,fa,da.magnitude,dt,lyingDown);
            else tree.See(b,eyeB,rb,fb,db.magnitude,dt,lyingDown);
    }

    public void MakeWay(Vector3 p,Vector3 eye,float dt)
    {
        var d=eye-p;
        d.y=0;
        float reach=d.magnitude;
        if(reach>29){reach=0;dt=1;}
        Vector3 forward=reach>.002f?d/reach:Vector3.zero;
        Vector3 right=Vector3.Cross(forward,Vector3.up);
        foreach(var branch in roadside)branch.See(p,eye,right,forward,reach,dt,lyingDown);
    }
}
