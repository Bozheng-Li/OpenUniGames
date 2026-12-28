using UnityEngine;
using UnityEngine.Rendering;
using static UnityEngine.Mathf;

// Render the original folded mesh only when the reader changes the angle.
// No duplicate scene objects, colliders or switches on the live display case.
internal sealed class ScutMiniature : System.IDisposable
{
    readonly Camera lens;
    readonly Material paper;
    readonly CommandBuffer draw;
    internal readonly RenderTexture Picture;
    Mesh mesh;
    float yaw, pitch, zoom;

    internal ScutMiniature()
    {
        lens=new GameObject("Paper model viewer",typeof(Camera)).GetComponent<Camera>();
        lens.enabled=false;
        lens.orthographic=true;
        lens.clearFlags=CameraClearFlags.SolidColor;
        lens.backgroundColor=Paper.Dye("f2e6ce");
        lens.cullingMask=0;
        lens.allowHDR=false;
        lens.useOcclusionCulling=false;
        lens.nearClipPlane=.1f;
        lens.farClipPlane=6;
        lens.aspect=2;
        Picture=new RenderTexture(1224,612,24,RenderTextureFormat.ARGB32) {
            name="Paper model plate",filterMode=FilterMode.Bilinear,wrapMode=TextureWrapMode.Clamp,
            antiAliasing=SystemInfo.supportsMultisampledTextures>0?2:1
        };
        lens.targetTexture=Picture;
        draw=new CommandBuffer { name="Model and cast shadow" };
        lens.AddCommandBuffer(CameraEvent.BeforeForwardOpaque,draw);
        paper=new Material(Resources.Load<Shader>("ScutDisplay"));
    }

    internal void Show(Transform model)
    {
        mesh=model.GetComponent<MeshFilter>().sharedMesh;
        var inks=model.GetComponent<MeshRenderer>().sharedMaterials;
        draw.Clear();
        var block=new MaterialPropertyBlock();
        for (int i=0;i<mesh.subMeshCount;i++) draw.DrawMesh(mesh,Matrix4x4.identity,paper,i,0);
        for (int i=0;i<mesh.subMeshCount;i++)
        {
            var ink=inks[i];
            block.Clear();
            block.SetColor("_Color",ink.color);
            if (ink.mainTexture) block.SetTexture("_MainTex",ink.mainTexture);
            if (ink.HasProperty("_Brass")) block.SetFloat("_Brass",ink.GetFloat("_Brass"));
            draw.DrawMesh(mesh,Matrix4x4.identity,paper,i,1,block);
        }
        Reset();
    }

    internal void Reset()
    {
        yaw=-23; pitch=24; zoom=1;
        Draw();
    }

    internal void Move(float turn,float tilt,float magnify)
    {
        if (turn==0 && tilt==0 && magnify==0 && Picture.IsCreated()) return;
        yaw=Repeat(yaw+turn,360);
        pitch=Clamp(pitch+tilt,5,82);
        zoom=Clamp(zoom+magnify,.8f,2.15f);
        Draw();
    }

    void Draw()
    {
        var angle=Quaternion.Euler(pitch,yaw,0);
        var bounds=mesh.bounds;
        var size=bounds.extents;
        // Account for each corner of the base when changing from side to top view.
        float radius=Max(.492f,Vector3.Dot(size,AbsAxis(angle*Vector3.up)),
            .5f*Vector3.Dot(size,AbsAxis(angle*Vector3.right)));
        lens.orthographicSize=(radius+.055f)/zoom;
        lens.transform.SetPositionAndRotation(bounds.center-angle*Vector3.forward*3,angle);
        lens.Render();
    }

    static Vector3 AbsAxis(Vector3 v)=>new(Abs(v.x),Abs(v.y),Abs(v.z));

    public void Dispose()
    {
        // During scene teardown Unity can destroy the preview camera before CampusVisit.
        if (lens)
        {
            lens.RemoveCommandBuffer(CameraEvent.BeforeForwardOpaque,draw);
            lens.targetTexture=null;
            Object.Destroy(lens.gameObject);
        }
        draw.Release();
        if (Picture)
        {
            Picture.Release();
            Object.Destroy(Picture);
        }
        if (paper) Object.Destroy(paper);
    }
}
