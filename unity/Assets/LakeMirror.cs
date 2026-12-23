using UnityEngine;
using static Campus;
using static Paper;

/// <summary>Planar ink impression for the lake. The paper water layer never draws into its own reflection.</summary>
public partial class Letter
{
    Camera reflection;
    RenderTexture lakeImage;
    MeshRenderer[] wetlands;
    readonly Plane[] banks=new Plane[6];
    const int WaterLayer=4;

    void LakePrint()
    {
        if(Application.isBatchMode||!cam)return;
        if(wetlands==null)
        {
            var sheets=new System.Collections.Generic.List<MeshRenderer>();
            foreach(var model in FindObjectsByType<PaperModel>())
            {
                if(!model.Find("RippleSheet",out var surface))continue;
                surface.gameObject.layer=WaterLayer;
                var foil=surface.GetComponent<MeshRenderer>();
                if(model.document!="InkLake")
                {
                    var writing=new MaterialPropertyBlock();
                    foil.GetPropertyBlock(writing);
                    writing.SetFloat("_Distortion",model.document=="MoonBay"?.237f:.37f);
                    foil.SetPropertyBlock(writing);
                }
                sheets.Add(foil);
            }
            wetlands=sheets.ToArray();
        }
        bool visible=false;
        GeometryUtility.CalculateFrustumPlanes(cam,banks);
        foreach(var sheet in wetlands)
        {
            if(!sheet||!sheet.enabled)continue;
            var bounds=sheet.bounds;
            if(bounds.SqrDistance(cam.transform.position)>25*25||!GeometryUtility.TestPlanesAABB(banks,bounds))continue;
            visible=true;
            break;
        }
        if(!visible||cam.transform.position.y<WaterLevel+.042f)
        {
            Shader.SetGlobalFloat("_InkDepth",0);
            return;
        }
        if(!reflection)
        {
            reflection=Group(transform,0,0,0,"Reverse impression").gameObject.AddComponent<Camera>();
            reflection.enabled=false;
            lakeImage=new RenderTexture(640,360,16,RenderTextureFormat.ARGB32)
            {
                name="Waterside letterpress",
                filterMode=FilterMode.Bilinear,
                wrapMode=TextureWrapMode.Clamp,
                useMipMap=false,
                antiAliasing=1
            };
            lakeImage.Create();
        }
        reflection.CopyFrom(cam);
        reflection.enabled=false;
        reflection.targetTexture=lakeImage;
        reflection.cullingMask=cam.cullingMask&~(1<<WaterLayer);
        reflection.allowMSAA=false;
        reflection.farClipPlane=39;
        var flip=Matrix4x4.identity;
        flip.m11=-1;
        flip.m13=WaterLevel*2;
        var from=cam.transform.position;
        reflection.transform.position=flip.MultiplyPoint(from);
        reflection.worldToCameraMatrix=cam.worldToCameraMatrix*flip;
        var axis=reflection.worldToCameraMatrix.MultiplyVector(Vector3.up);
        var through=reflection.worldToCameraMatrix.MultiplyPoint(V(0,WaterLevel+.017f));
        var plane=new Vector4(axis.x,axis.y,axis.z,-Vector3.Dot(axis,through));
        reflection.projectionMatrix=cam.CalculateObliqueMatrix(plane);
        bool saved=GL.invertCulling;
        try
        {
            GL.invertCulling=!saved;
            reflection.Render();
        }
        finally {GL.invertCulling=saved;}
        Shader.SetGlobalTexture("_LakeMirror",lakeImage);
        Shader.SetGlobalFloat("_InkDepth",1);
    }

    void CloseStudio()
    {
        if(lakeImage){lakeImage.Release();Destroy(lakeImage);}
        if(canopy)Destroy(canopy);
        campus?.ReleaseWater();
        campus?.ReleaseGate();
        campus?.ReleaseWords();
    }
}
