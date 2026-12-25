using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

// One mesh per moving part. Coordinates on each piece are measured from its hinge.
// Front and back are separated by an ochre cut edge. The shadow follows the same
// transformed outline, projected from the upper left onto its supporting page.
internal sealed class PopupStock
{
    internal readonly Transform root;
    internal readonly Material stock;
    readonly List<Mesh> meshes=new();
    readonly List<Shadow> shadows=new();
    const int Layer=30;
    const string Core="c89155";

    internal PopupStock()
    {
        root=Group(null,4096,0,0,"Opening press");
        stock=new Material(Resources.Load<Shader>("FolioStock"))
            { mainTexture=Resources.Load<Material>("Stocks/Stationery").mainTexture };
    }

    internal void Dispose()
    {
        if(root)
        {
            root.gameObject.SetActive(false);
            Object.Destroy(root.gameObject);
        }
        Object.Destroy(stock);
        foreach(var mesh in meshes) Object.Destroy(mesh);
    }

    internal void Project()
    {
        foreach(var shadow in shadows)shadow.Project();
    }

    sealed class Shadow
    {
        internal Transform source, page, target;
        internal Mesh mesh;
        internal Vector3[] points, result;
        internal float z;
        internal void Project()
        {
            target.gameObject.SetActive(source.gameObject.activeSelf && page.gameObject.activeSelf);
            if(!target.gameObject.activeSelf)return;
            Matrix4x4 matrix=page.worldToLocalMatrix*source.localToWorldMatrix;
            for(int i=0;i<points.Length;i++)
            {
                var v=matrix.MultiplyPoint3x4(points[i]);
                float cast=Max(0,z-v.z);
                result[i]=V(v.x+.32f*cast,v.y-.38f*cast,z);
            }
            mesh.vertices=result;
            mesh.RecalculateBounds();
        }
    }

    internal sealed class Cutouts
    {
        internal readonly Transform pivot;
        readonly PopupStock press;
        internal bool ReverseInk;
        readonly List<Vector3> verts=new();
        readonly List<Vector3> normals=new();
        readonly List<Color32> ink=new();
        readonly List<int> triangles=new();
        readonly List<Vector2> uv=new();

        internal Cutouts(PopupStock press,Transform parent,string name,float x,float y,float depth)
        {
            this.press=press;
            pivot=Group(parent,x,y,-depth,name);
        }

        void Point(Vector3 v,Vector3 n,Color32 c)
        {
            verts.Add(v);
            normals.Add(n);
            ink.Add(c);
            uv.Add(new Vector2(v.x,v.y)/252f);
        }

        // Convex or star-shaped die cuts, ordered round the perimeter.
        internal void Cut(string tint,float depth,float ply,params float[] rim)
        {
            int count=rim.Length/2;
            var centre=Vector3.zero;
            var front=new Vector3[count];
            var back=Vector3.forward*ply;
            float area=0;
            for(int i=0;i<count;i++)
            {
                var p=front[i]=V(rim[2*i],rim[2*i+1],-depth);
                centre+=p/count;
                int j=(i+1)%count;
                area+=p.x*rim[2*j+1]-p.y*rim[2*j];
            }
            for(int face=0;face<2;face++)
            {
                var shift=back*face;
                var normal=face==0?Vector3.back:Vector3.forward;
                var pigment=Dye(face==0||ReverseInk?tint:Cream);
                int start=verts.Count;
                Point(centre+shift,normal,pigment);
                for(int i=0;i<count;i++)
                {
                    Point(front[i]+shift,normal,pigment);
                    triangles.Add(start);triangles.Add(start+1+i);triangles.Add(start+1+(i+1)%count);
                }
            }
            Color32 edge=Dye(Core);
            for(int i=0;i<count;i++)
            {
                Vector3 a=front[i],b=front[(i+1)%count];
                Vector3 normal=Vector3.Cross(b-a,back).normalized*Sign(area);
                int k=verts.Count;
                Point(a,normal,edge);Point(b,normal,edge);Point(b+back,normal,edge);Point(a+back,normal,edge);
                triangles.AddRange(new[]{k,k+1,k+2,k,k+2,k+3});
            }
        }

        internal void Rect(string tint,float x,float y,float w,float h,float z,float ply=1.3f)
        {
            Cut(tint,z,ply,x,y,x+w,y,x+w,y+h,x,y+h);
        }

        internal void Oval(string tint,float x,float y,float w,float h,float z,int count=32)
        {
            var rim=new float[count*2];
            for(int i=0;i<count;i++)
            {
                float a=2*PI*i/count;
                rim[i*2]=x+w*Cos(a);
                rim[i*2+1]=y+h*Sin(a);
            }
            Cut(tint,z,1.4f,rim);
        }

        internal void Line(string tint,float a,float b,float c,float d,float width,float depth)
        {
            var off=new Vector2(b-d,c-a).normalized*(width*.5f);
            Cut(tint,depth,.6f,a+off.x,b+off.y,c+off.x,d+off.y,c-off.x,d-off.y,a-off.x,b-off.y);
        }

        internal Transform Seal()
        {
            var mesh=new Mesh { name=pivot.name };
            mesh.SetVertices(verts);mesh.SetNormals(normals);mesh.SetUVs(0,uv);
            mesh.SetColors(ink);mesh.SetTriangles(triangles,0);
            press.Attach(pivot,mesh);
            return pivot;
        }
    }

    void Attach(Transform owner,Mesh mesh)
    {
        meshes.Add(mesh);
        owner.gameObject.layer=Layer;
        owner.gameObject.AddComponent<MeshFilter>().sharedMesh=mesh;
        var surface=owner.gameObject.AddComponent<MeshRenderer>();
        surface.sharedMaterial=stock;
        surface.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
        surface.receiveShadows=false;
    }

    internal Cutouts Stamp(Transform parent,string name,float x,float y,float z)=>new(this,parent,name,x,y,z);

    internal void Cast(Transform source,Transform page,string hue,float plane=1)
    {
        var original=source.GetComponent<MeshFilter>().sharedMesh;
        var shade=Object.Instantiate(original);
        var points=original.vertices;
        var colors=new Color32[points.Length];
        var normals=new Vector3[points.Length];
        Color32 colour=Dye(hue);
        for(int i=0;i<points.Length;i++){colors[i]=colour;normals[i]=Vector3.back;}
        shade.colors32=colors;
        shade.normals=normals;
        shade.MarkDynamic();
        var shadow=Group(page,0,0,0,source.name+" / shadow");
        Attach(shadow,shade);
        shadows.Add(new Shadow{target=shadow,source=source,page=page,mesh=shade,points=points,result=new Vector3[points.Length],z=-plane});
    }

    internal Camera Camera()
    {
        var eye=Group(root,0,0,-1900,"Opening camera").gameObject.AddComponent<Camera>();
        eye.orthographic=true;
        eye.clearFlags=CameraClearFlags.SolidColor;
        eye.backgroundColor=Dye("e2c9a2");
        eye.cullingMask=1<<Layer;
        eye.farClipPlane=2850;
        eye.depth=22;
        eye.allowHDR=false;
        eye.allowMSAA=true;
        return eye;
    }
}
