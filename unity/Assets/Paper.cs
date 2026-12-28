using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
public static class Paper {
 public const string Cream="FFFbed",Ink="392536",Blue="173451",Red="e53c2a",Gold="ffd246",Brown="945738",Tan="d89860",Teal="398e91",Rose="f68a91",Orange="ffad36",Leaf="589357";
 public static readonly string[] Season={"ffdfd9","ffec89","ffbc6f","c2eff9"};
 static Dictionary<string,Material> cache=new(); static Mesh cube,disc; public static Font font;
 static Material printed;
 static void RefreshType(Font changed)
 {
    if(font==changed&&printed)printed.mainTexture=font.material.mainTexture;
 }
 // Keep the same paper geometry and camera framing on handheld displays.
 public static void ConfigureCamera(Camera eye,float distance,float split)
 {
    bool mobile=Application.isMobilePlatform;
    bool limited=mobile && SystemInfo.systemMemorySize>0 && SystemInfo.systemMemorySize<3500;
    Application.targetFrameRate=Application.platform==RuntimePlatform.WebGLPlayer?-1:limited?30:60;
    QualitySettings.vSyncCount=0;
    eye.allowHDR=false;
    eye.allowMSAA=!limited;
    eye.renderingPath=RenderingPath.Forward;
    QualitySettings.antiAliasing=limited?0:mobile?2:4;
    QualitySettings.shadows=limited?ShadowQuality.HardOnly:ShadowQuality.All;
    QualitySettings.shadowResolution=limited?ShadowResolution.Medium:mobile?ShadowResolution.High:ShadowResolution.VeryHigh;
    QualitySettings.shadowDistance=limited?Min(26,distance):distance;
    QualitySettings.shadowCascades=limited?0:2;
    QualitySettings.shadowCascade2Split=split;
 }
 public static Font CampusFont(int size)
 {
    if(Application.platform==RuntimePlatform.OSXPlayer || Application.platform==RuntimePlatform.OSXEditor)
    {
        var native=Font.CreateDynamicFontFromOSFont(new[]{"PingFang SC","Heiti SC","Hiragino Sans GB"},size);
        if(native)return native;
    }
    var type=Resources.Load<Font>("Type/NotoSansCJKsc-Regular");
    if(!type)throw new System.InvalidOperationException("Missing the bundled CJK font.");
    return type;
 }
 public static void PrepareType()
 {
    if(printed)Object.Destroy(printed);
    printed=new Material(Resources.Load<Shader>("InkType")){mainTexture=font.material.mainTexture};
    Font.textureRebuilt-=RefreshType;
    Font.textureRebuilt+=RefreshType;
 }

 static readonly Dictionary<string,Color> pigments=new();
 public static Color Dye(string hex)
 {
    if(pigments.TryGetValue(hex,out var c))return c;
    if(!ColorUtility.TryParseHtmlString("#"+hex,out c))throw new System.FormatException(hex);
    pigments[hex]=c;
    return c;
 }
 public static Material Mat(string hex){if(!cache.TryGetValue(hex,out var m)){var baseInk=Resources.Load<Material>("Stocks/"+(hex==Gold?"Gold":"Card"));m=baseInk?new Material(baseInk):new Material(Resources.Load<Shader>("Card"));m.color=Dye(hex);m.enableInstancing=true;cache[hex]=m;}return m;}
 public static Vector3 V(float x=0,float y=0,float z=0)=>new(x,y,z);
 public static Transform Group(Transform parent,float x=0,float y=0,float z=0,string title="Fold"){var t=new GameObject(title).transform;t.SetParent(parent,false);t.localPosition=V(x,y,z);return t;}
 public static Transform Shape(Transform p,Mesh mesh,string color,Vector3 pos){var t=Group(p);t.localPosition=pos;t.gameObject.AddComponent<MeshFilter>().sharedMesh=mesh;t.gameObject.AddComponent<MeshRenderer>().sharedMaterial=Mat(color);return t;}
 public static Transform Box(Transform p,float x,float y,float z,float w,float h,float d,string c){if(!cube){var b=GameObject.CreatePrimitive(PrimitiveType.Cube);cube=b.GetComponent<MeshFilter>().sharedMesh;Object.Destroy(b);}var t=Shape(p,cube,c,V(x,y,z));t.localScale=V(w,h,d);return t;}
 public static Mesh Polygon(params Vector2[] a){int n=a.Length;var v=new Vector3[n+1];var tri=new int[n*3];for(int i=0;i<n;i++){v[i+1]=a[i];v[0]+=v[i+1]/n;tri[i*3]=0;tri[i*3+1]=(i+1)%n+1;tri[i*3+2]=i+1;}var tex=new Vector2[n+1];for(int i=0;i<=n;i++)tex[i]=v[i];var m=new Mesh{vertices=v,triangles=tri,uv=tex};m.RecalculateNormals();return m;}
 public static Transform Oval(Transform p,float x,float y,float z,float rx,float ry,string c,bool flat=false){if(!disc){var pts=new Vector2[36];for(int j=0;j<36;j++)pts[j]=new Vector2(Cos(j*PI/18),Sin(j*PI/18));disc=Polygon(pts);}var t=Shape(p,disc,c,V(x,y,z));t.localScale=V(rx,ry,1);if(flat)t.localEulerAngles=V(90);return t;}
 public static Transform Cut(Transform p,float x,float y,float z,string c,params float[] xy){var pts=new Vector2[xy.Length/2];for(int i=0;i<pts.Length;i++)pts[i]=new Vector2(xy[i*2],xy[i*2+1]);return Shape(p,Polygon(pts),c,V(x,y,z));}
 public static Transform Label(Transform p,string text,float x,float y,float z,float height,string c=Ink){var t=Group(p,x,y,z,text);var m=t.gameObject.AddComponent<TextMesh>();m.font=font;m.GetComponent<MeshRenderer>().sharedMaterial=printed;m.fontSize=72;m.characterSize=height/7.2f;m.anchor=TextAnchor.MiddleCenter;m.alignment=TextAlignment.Center;m.text=text;m.color=Dye(c);return t;}
 public static Transform Sheet(Transform p,float x,float y,float z,float w,float d,string c,float depth=.12f){var t=Group(p,x,y,z);Box(t,.065f,-depth-.032f,-.075f,w,.062f,d,Brown);Box(t,0,-depth/2,0,w,depth,d,Cream);Box(t,0,0,0,w,.018f,d,c);return t;}
 public static Transform Flower(Transform p,float x,float y,float z,float r,string c,int n=5){var t=Group(p,x,y,z);for(int j=0;j<n;j++){float b=j*2*PI/n;Oval(t,Sin(b)*r*.58f,Cos(b)*r*.58f,0,r*2.2f/n,.56f*r,c).localEulerAngles=V(0,0,-b*Rad2Deg);}Oval(t,0,0,-.016f,.34f*r,.34f*r,Gold);return t;}
 public static void Merge(Transform root){var parts=new Dictionary<Material,List<CombineInstance>>();foreach(var f in root.GetComponentsInChildren<MeshFilter>()){var r=f.GetComponent<MeshRenderer>();if(!f.sharedMesh||!r||!r.enabled||f.GetComponent<TextMesh>())continue;var m=r.sharedMaterial;if(!parts.ContainsKey(m))parts[m]=new();parts[m].Add(new CombineInstance{mesh=f.sharedMesh,transform=root.worldToLocalMatrix*f.transform.localToWorldMatrix});r.enabled=false;}foreach(var kv in parts){var mesh=new Mesh{indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};mesh.CombineMeshes(kv.Value.ToArray());var t=Group(root);t.gameObject.AddComponent<MeshFilter>().sharedMesh=mesh;t.gameObject.AddComponent<MeshRenderer>().sharedMaterial=kv.Key;}}
}
