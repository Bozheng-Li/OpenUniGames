using System;
using UnityEngine;
using UnityEngine.Rendering;
using static UnityEngine.Mathf;
using Sky = ExploreDay.Sky;

/// <summary>A single, camera-local mesh of scored drops. Their paths are stable in world space.</summary>
internal sealed class ExploreWeatherCuts : IDisposable
{
    const int Count=288, Corners=6;
    const float Spread=20, Height=9;
    readonly Vector3[] points=new Vector3[Count*Corners];
    readonly Color32[] dye=new Color32[Count*Corners];
    readonly Vector3[] seed=new Vector3[Count];
    readonly Vector2[] rim=new Vector2[Corners];
    readonly Camera eye;
    readonly Mesh mesh;
    readonly GameObject root;
    readonly Material stock;

    public ExploreWeatherCuts(Camera camera)
    {
        eye=camera;
        mesh=new Mesh {name="Folded precipitation"};
        mesh.MarkDynamic();
        var random=new System.Random(250617);
        float Pick()=>(float)random.NextDouble();
        var faces=new int[Count*12];
        for(int j=0;j<Corners;j++)rim[j]=new Vector2(Cos(j*PI/3),Sin(j*PI/3));
        for(int i=0;i<Count;i++)
        {
            seed[i]=new Vector3(Pick()*Spread,Pick(),Pick()*Spread);
            for(int k=0;k<4;k++)
            {
                int at=i*12+k*3;
                faces[at]=i*Corners;
                faces[at+1]=i*Corners+k+1;
                faces[at+2]=i*Corners+k+2;
            }
        }
        mesh.vertices=points;
        mesh.colors32=dye;
        mesh.triangles=faces;
        root=new GameObject("Paper rain and snow");
        root.AddComponent<MeshFilter>().sharedMesh=mesh;
        var paper=root.AddComponent<MeshRenderer>();
        stock=new Material(Resources.Load<Shader>("WeatherCuts")){name="Rice-paper weather"};
        paper.sharedMaterial=stock;
        paper.shadowCastingMode=ShadowCastingMode.Off;
        paper.receiveShadows=false;
        root.SetActive(false);
    }

    public void Step(Vector3 at,ExploreDay settings,float time,float inside)
    {
        bool wet=settings.weather==Sky.Rain;
        bool visible=(wet||settings.weather==Sky.Snow)&&inside<.985f;
        if(root.activeSelf!=visible)root.SetActive(visible);
        if(!visible)return;
        var right=eye.transform.right;
        var up=wet?new Vector3(-.29f,1,.09f):eye.transform.up;
        var view=eye.transform.forward;
        var camera=eye.transform.position;
        float ground=Max(.082f,at.y-.035f);
        root.transform.position=new Vector3(at.x,ground,at.z);
        Vector3 centre=root.transform.position;
        for(int i=0;i<Count;i++)
        {
            var s=seed[i];
            float t=Repeat(s.y+time*(wet?.87f:.103f)*(1+.061f*(i%6)),1);
            float turn=i*2.107f+time*(.91f+.03f*(i%9));
            float dx=wet?t*2.61f:.41f*Sin(turn)+time*.31f;
            float dz=wet?-t*.81f:.39f*Cos(turn*.83f);
            var q=new Vector3(Repeat(s.x-at.x+dx,Spread)-Spread*.5f,Height*(1-t),Repeat(s.z-at.z+dz,Spread)-Spread*.5f);
            float depth=Vector3.Dot(centre+q-camera,view);
            float size=Clamp01((depth-2.61f)*.68f)*Clamp01(Min(t,1-t)*18)*(1-inside);
            float opacity=(wet?.52f:.96f)*size;
            if(q.sqrMagnitude<2.44f)opacity*=.26f;
            float r=size*(wet?.011f:.024f+.007f*(i%5));
            var u=right*(wet?r:r*(.56f+.43f*Sin(turn)));
            var v=up*(wet?.129f+.033f*(i%4):r);
            if(!wet)u+=view*Cos(turn)*r*.58f;
            Color32 paper=wet?new Color(.72f,.91f,1,opacity):new Color(1,.988f,.957f,opacity);
            for(int j=0;j<Corners;j++)
            {
                int k=i*Corners+j;
                points[k]=q+u*rim[j].x+v*rim[j].y;
                dye[k]=paper;
                if(j==1||j==2)dye[k].r=(byte)(paper.r*.77f);
            }
        }
        mesh.vertices=points;
        mesh.colors32=dye;
        mesh.bounds=new Bounds(new Vector3(0,Height*.5f,0),new Vector3(Spread+1,Height+1,Spread+1));
    }

    public void Dispose()
    {
        UnityEngine.Object.Destroy(root);
        UnityEngine.Object.Destroy(mesh);
        UnityEngine.Object.Destroy(stock);
    }
}
