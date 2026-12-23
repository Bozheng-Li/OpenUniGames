using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;
using static Paper;

public partial class Letter
{
    internal bool ByLibrary => enabled && !title && !map && !paused && !paired && !studying && !replay &&
        box==null && edit==null && ring<0 && choice<0 && !bookOpen && !AtClock &&
        LibraryGate.Near(P);
    // Bind to the existing moving door in the campus edition, preserving its hinge.
    internal void BindLibraryName(string sign)
    {
        if(campus==null || !campus.Artwork(10).Find("FrontDoors",out var door) || door.Find("Library nameplate")) return;
        var panel=Group(door,0,-.238f,-8.166f,"Library nameplate");
        Box(panel,0,0,0,3.144f,.312f,.052f,"205d61");
        foreach(int side in new[]{-1,1})
        {
            Box(panel,side*.965f,0,-.031f,.647f,.012f,.01f,"ecb971");
            Oval(panel,side*1.364f,0,-.042f,.03f,.03f,Gold);
        }
        for(int i=0;i<sign.Length;i++)
        {
            var t=Label(panel,sign[i].ToString(),(i-(sign.Length-1)*.5f)*.345f,.015f,-.05f,.245f,Cream);
            t.GetComponent<MeshRenderer>().shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
        }
    }
    internal bool ReducedPaper => lowMotion;
    internal AudioClip StampChime => ding;
    internal AudioClip PageTurn => turnLeaf;
    internal AudioClip PageFoot => steps[0,0];
}

internal sealed partial class ExploreMode
{
    partial void LibraryOnFoot(ref bool allowed);
    internal bool VisitingStacks
    {
        get
        {
            bool allowed=enabled && page==Page.Walking && LibraryGate.Near(trail.Position);
            if(allowed)LibraryOnFoot(ref allowed);
            return allowed;
        }
    }
}

// The visit is a reversible overlay on Xiasha. No scene change, save-slot write
// or recreation of the campus. Keep per-visit state separate from the host.
internal sealed class LibraryHost : IDisposable
{
    readonly bool audio=AudioListener.pause;
    readonly float distance=QualitySettings.shadowDistance;
    readonly bool fog=RenderSettings.fog;
    readonly float begin=RenderSettings.fogStartDistance, end=RenderSettings.fogEndDistance;
    readonly FogMode mode=RenderSettings.fogMode;
    readonly Color haze=RenderSettings.fogColor;
    readonly Material sky=RenderSettings.skybox;
    readonly Light sun=RenderSettings.sun;
    readonly List<Behaviour> previous=new();
    readonly Dictionary<string,Vector4> vectors=new();
    readonly Dictionary<string,float> levels=new();
    readonly CursorLockMode cursor=Cursor.lockState;
    readonly bool visible=Cursor.visible;

    internal LibraryHost(Letter story,ExploreMode walk)
    {
        void Park(Behaviour b)
        {
            if (!b || !b.enabled) return;
            previous.Add(b);
            b.enabled=false;
        }
        Park(story);
        Park(walk);
        foreach (var c in Camera.allCameras) Park(c);
        foreach (var l in UnityEngine.Object.FindObjectsByType<Light>()) Park(l);
        foreach (string name in new[]{"_Reader","_Friend","_ReadingRoom","_WalkSeason","_WalkMist","_WalkWeather","_Shaft"})
        {
            vectors[name]=Shader.GetGlobalVector(name);
            Shader.SetGlobalVector(name,Vector4.zero);
        }
        foreach (string name in new[]{"_Morning","_Evening","_Sunset"})
            levels[name]=Shader.GetGlobalFloat(name);
        QualitySettings.shadowDistance=70;
        AudioListener.pause=true;
        Cursor.lockState=CursorLockMode.None;
        Cursor.visible=true;
    }

    public void Dispose()
    {
        RenderSettings.fog=fog;
        RenderSettings.fogStartDistance=begin;
        RenderSettings.fogEndDistance=end;
        RenderSettings.fogMode=mode;
        RenderSettings.fogColor=haze;
        RenderSettings.skybox=sky;
        RenderSettings.sun=sun;
        foreach(var p in vectors) Shader.SetGlobalVector(p.Key,p.Value);
        foreach(var p in levels) Shader.SetGlobalFloat(p.Key,p.Value);
        QualitySettings.shadowDistance=distance;
        AudioListener.pause=audio;
        Cursor.lockState=cursor;
        Cursor.visible=visible;
        foreach(var b in previous) if (b) b.enabled=true;
        previous.Clear();
    }
}
