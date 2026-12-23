using System;
using UnityEngine;
using static UnityEngine.Mathf;

// The projector uses the same two passes during play and during recording.
// The clean pass is preserved before the second pass adds the type.
[DisallowMultipleComponent]
internal sealed class PageFinish : MonoBehaviour
{
    Material grade;
    internal bool HoldType {get;set;}
    internal void Install(PictureStory story)
    {
        GetComponent<Camera>().depthTextureMode|=DepthTextureMode.Depth;
        grade=new Material(Resources.Load<Shader>("GuideBook/PageLight"));
    }

    internal void Set(float t,float depth,float iris,float warmth,bool words,bool title)
    {
        grade.SetVector("_Print",new Vector4(depth,iris,warmth,t));
    }

    void OnRenderImage(RenderTexture input,RenderTexture output)
    {
        if(!grade){Graphics.Blit(input,output);return;}
        var blur=RenderTexture.GetTemporary(Max(input.width/3,1),Max(input.height/3,1),0,input.format);
        blur.filterMode=FilterMode.Bilinear;
        Graphics.Blit(input,blur,grade,2);
        grade.SetTexture("_Soft",blur);
        Graphics.Blit(input,output,grade,0);
        RenderTexture.ReleaseTemporary(blur);
    }

    internal void Release()
    {
        if(grade)Destroy(grade);
    }
}
