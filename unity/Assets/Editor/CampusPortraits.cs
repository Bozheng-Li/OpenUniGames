using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using static UnityEngine.Mathf;
using Object=UnityEngine.Object;

/// <summary>Letterpress miniatures. The press uses the imported mesh, joint transform and original
/// vertex inks. It works without a graphics device and never opens or writes to a scene.</summary>
public static class CampusPortraits
{
    const int Size=256,Samples=3,Wide=Samples*Size;
    static readonly Vector3 Light=new Vector3(-.42f,.68f,-.8f).normalized;
    static readonly Color Shade=new(.44f,.25f,.19f,.66f);
    static readonly Color Stock=new(1f,.979f,.87f,1);
    static readonly Color[] pixels=new Color[Wide*Wide];
    static readonly float[] z=new float[pixels.Length];
    static readonly Color[] print=new Color[Size*Size];

    [MenuItem("Foldbook/Print landmark portraits")]
    public static void Print()
    {
        var atlas=CampusAtlas.Current;
        var city=Load("LetterCity");
        foreach(var mark in atlas.site)Print(city.Part(mark.id));
        foreach(var detail in new[]{"GlassPyramid","Blossom","Promenade"})Print(city.Part(detail));
        var districts=Load("PocketDistricts");
        foreach(var place in atlas.places)Print(districts.Part(place.id));
        AssetDatabase.Refresh();
    }

    public static void ProofCity()
    {
        var source=Load("LetterCity");
        foreach(var mark in CampusAtlas.Current.site)Print(source.Part(mark.id));
        foreach(var detail in new[]{"GlassPyramid","Blossom","Promenade"})Print(source.Part(detail));
        AssetDatabase.Refresh();
    }

    static PaperModel Load(string master)
    {
        var source=AssetDatabase.LoadAssetAtPath<GameObject>($"{Press.Studio}/Prefabs/{master}.prefab");
        if(!source)throw new FileNotFoundException(master);
        return source.GetComponent<PaperModel>();
    }

    sealed class Part
    {
        public Vector3[] v,n;
        public Color32[] c;
        public int[] tri;

        public Part(MeshFilter cut,Matrix4x4 view)
        {
            var tx=view*cut.transform.localToWorldMatrix;
            var mesh=cut.sharedMesh;
            v=mesh.vertices;
            n=mesh.normals;
            c=mesh.colors32;
            tri=mesh.triangles;
            for(int i=0;i<v.Length;i++)
            {
                v[i]=tx.MultiplyPoint3x4(v[i]);
                n[i]=tx.MultiplyVector(n[i]).normalized;
            }
        }
        public void Draw(Vector3 centre,float size)
        {
            for(int i=0;i<v.Length;i++)v[i]=(v[i]-centre)*size+new Vector3(Wide/2,Wide/2,0);
            for(int j=0;j<tri.Length;j+=3)
            {
                int a=tri[j],b=tri[j+1],d=tri[j+2];
                Raster(v[a],v[b],v[d],n[a],c[a],c[b],c[d]);
            }
        }
    }

    [MenuItem("Foldbook/Print cat portraits")]
    public static void Cats()
    {
        var pair=Load("PaperCats");
        Print(pair.Part("Orange"));
        Print(pair.Part("Teal"));
        var evening=Load("EveningCats");
        Print(evening.Part("Snow"));
        Print(evening.Part("Inkwell"));
        AssetDatabase.Refresh();
    }

    [MenuItem("Foldbook/Print trip portraits")]
    public static void Trips()
    {
        var entries=JsonUtility.FromJson<PreviewBook>(File.ReadAllText("Assets/Community/Resources/ServiceCatalogZh.json"));
        foreach(var entry in entries.services)
        {
            if(string.IsNullOrEmpty(entry.art))continue;
            var model=Load(entry.scene+"Halls");
            var roots=entry.scene=="GdutLongdong"&&entry.art=="Teaching"
                ? new[]{model.Part("Teaching"),model.Part("Lecture"),model.Part("Seminar")}
                : new[]{model.Part(entry.art)};
            Print(roots,entry.scene);
        }
        var student=Letter.PrintStudent();
        try { Print(new[]{student.transform},"Student"); }
        finally
        {
            foreach(var part in student.GetComponentsInChildren<MeshFilter>(true))
                if(!AssetDatabase.Contains(part.sharedMesh))Object.DestroyImmediate(part.sharedMesh);
            Object.DestroyImmediate(student);
        }
        AssetDatabase.Refresh();
    }
    [Serializable] sealed class PreviewBook { public Preview[] services; }
    [Serializable] sealed class Preview { public string scene, art; }

    static bool IsInterior(Transform node,Transform root)
    {
        for(var cur=node;cur&&cur!=root;cur=cur.parent)
            if(cur.name.StartsWith("Interior_",StringComparison.Ordinal))return true;
        return false;
    }

    static void Print(Transform root,string portrait=null)=>Print(new[]{root},portrait);

    static void Print(Transform[] roots,string portrait=null)
    {
        var root=roots[0];
        var pitch=portrait!=null&&portrait!="Student"?22f:root.name is "FieldTwo" or "SouthSports" or "NorthSports"?21f:7f;
        var view=Matrix4x4.Rotate(Quaternion.Euler(-pitch,portrait!=null&&portrait!="Student"?-27:root.name=="FlightGate"?-3:5,0))*root.worldToLocalMatrix;
        var pieces=roots.SelectMany(r=>r.GetComponentsInChildren<MeshFilter>().Where(p=>!IsInterior(p.transform,r)))
            .Select(p=>new Part(p,view)).ToArray();
        var frame=new Bounds(pieces[0].v[0],Vector3.zero);
        foreach(var part in pieces)foreach(var v in part.v)frame.Encapsulate(v);
        float size=(Wide-34*Samples)/Max(frame.size.x,frame.size.y);
        Array.Clear(pixels,0,pixels.Length);
        Array.Fill(z,float.PositiveInfinity);
        foreach(var part in pieces)part.Draw(frame.center,size);
        PressCut();
        var output=new Texture2D(Size,Size,TextureFormat.RGBA32,false);
        try
        {
            output.SetPixels(print);
            output.Apply();
            var directory=StationeryImport.Root+"Places";
            Directory.CreateDirectory(directory);
            File.WriteAllBytes(directory+"/"+(portrait??root.name)+".png",output.EncodeToPNG());
        }
        finally {Object.DestroyImmediate(output);}
    }

    static void Raster(Vector3 a,Vector3 b,Vector3 c,Vector3 normal,Color first,Color second,Color third)
    {
        Vector3 u=b-a,v=c-a;
        float area=u.x*v.y-u.y*v.x;
        if(Abs(area)<.001f)return;
        float fac=1f/area;
        int left=FloorToInt(Min(a.x,Min(b.x,c.x))),right=CeilToInt(Max(a.x,Max(b.x,c.x)));
        int low=FloorToInt(Min(a.y,Min(b.y,c.y))),high=CeilToInt(Max(a.y,Max(b.y,c.y)));
        if(normal.z>0)normal=-normal;
        float lit=Clamp01(Vector3.Dot(Light,normal));
        var ink=new Color(.77f+.33f*lit,.72f+.37f*lit,.73f+.32f*lit,1);
        for(int y=low;y<high;y++)for(int x=left;x<right;x++)
        {
            float dx=x+.5f-a.x,dy=y+.5f-a.y;
            float h=(dx*v.y-dy*v.x)*fac,k=(dy*u.x-dx*u.y)*fac;
            if(h<0||k<0||h+k>1)continue;
            float distance=a.z+u.z*h+v.z*k;
            int i=y*Wide+x;
            if(distance>=z[i])continue;
            z[i]=distance;
            var color=(first*(1-h-k)+second*h+third*k)*ink;
            color.a=1;
            pixels[i]=color;
        }
    }

    static void PressCut()
    {
        // Average colour in premultiplied form, then trim a narrow card border and offset cast.
        var mask=new bool[print.Length];
        for(int y=0;y<Size;y++)for(int x=0;x<Size;x++)
        {
            int i=y*Size+x;
            Color sum=Color.clear;
            for(int h=0;h<Samples;h++)for(int w=0;w<Samples;w++)
                sum+=pixels[(y*Samples+h)*Wide+x*Samples+w];
            print[i]=sum/(Samples*Samples);
            mask[i]=sum.a>0;
        }
        bool Nearby(int at)
        {
            for(int y=-4;y<=4;y++)for(int x=-4;x<=4;x++)
                if(x*x+y*y<=17&&mask[at+y*Size+x])return true;
            return false;
        }
        for(int y=5;y<Size-12;y++)for(int x=11;x<Size-5;x++)
        {
            int i=y*Size+x;
            if(print[i].a>.999f)continue;
            if(Nearby(i))print[i]+=Stock*(1-print[i].a);
            else if(Nearby(i+6*Size-4))print[i]=Shade;
        }
    }
}
