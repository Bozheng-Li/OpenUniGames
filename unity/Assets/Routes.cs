using System;
using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

public sealed partial class Campus
{
    readonly Dictionary<string,PaperModel> models=new(StringComparer.Ordinal);
    readonly Transform[,] directions=new Transform[11,2];
    static readonly System.Lazy<string[]> cachedShortName = new(() => new string[] {StoryText.Get("Routes.001"),StoryText.Get("Routes.002"),StoryText.Get("Routes.003"),StoryText.Get("Routes.004"),StoryText.Get("Routes.005"),StoryText.Get("Routes.006"),StoryText.Get("Routes.007"),StoryText.Get("Routes.008"),StoryText.Get("Routes.009"),StoryText.Get("Routes.010"),StoryText.Get("Routes.011")});
    static string[] ShortName => cachedShortName.Value;

    void CollectModels()
    {
        foreach(var model in UnityEngine.Object.FindObjectsByType<PaperModel>())
        {
            if(!models.TryAdd(model.document,model))throw new InvalidOperationException($"Duplicate site {model.document}");
        }
        RegisterScenery();
        RecordCovers();
        var paths=models["Grounds"];
        InstallDoors(paths);
        for(int j=0;j<11;j++)
        {
            for(int k=0;k<2;k++)
            {
                var r=directions[j,k]=paths.Part($"Finger{j}_{k*2-1}");
                int to=k==0?End(j):j;
                Label(r,ShortName[to],-.179f,1.074f,-.166f,.207f,Blue);
                var back=Group(r,0,0,.031f);
                back.localRotation=Quaternion.Euler(0,180,0);
                Label(back,ShortName[to],.088f,1.074f,-.024f,.197f,Blue);
            }
        }
    }
    public PaperModel Artwork(int site)=>models[CampusAtlas.Current.site[site].id];

    public void FollowRoads(Vector3 player,float t,bool folding)
    {
        for(int j=0;j<11;j++)for(int k=0;k<2;k++)
        {
            var board=directions[j,k];
            if(lyingDown.Contains(board))continue;
            var target=player-board.position;
            target.y=0;
            if(target.sqrMagnitude<140&&target.sqrMagnitude>.5f)
                board.rotation=Quaternion.Slerp(board.rotation,Quaternion.LookRotation(-target),1-Exp(-Time.deltaTime*2.7f));
        }
    }

    public bool RoadClear(int id)
    {
        var bridge=bridges[id];
        if(!bridge.Connected())return false;
        if(!models["Grounds"].Part($"Gutter{id}").gameObject.activeInHierarchy)return false;
        for(int i=0;i<=40;i++)
        {
            var sample=bridge.start+bridge.axis*(bridge.span*i/40);
            if(!bridge.Surface(sample,out var height)||height<=(id==1||id==2||id==10?-1.7f:-2.08f))return false;
        }
        return true;
    }
}
