using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Plan on the street network, validate against the current folds, and walk with the normal controller.</summary>
public partial class Letter
{
    StreetIndex streets;
    readonly List<Vector3> signedWalk=new(186);
    int attempts;

    bool StreetWalk(Vector3 destination)
    {
        path.Clear();
        waitAtEdge=0;
        if(afloat||ride>0||slip>0||Mending||Patching||Racing)return false;
        var index=streets??=new StreetIndex(Atlas);
        attempts=0;
        if(!index.Start(P,destination))return false;
        while(++attempts<=62&&index.Search())
        {
            signedWalk.Clear();
            signedWalk.Add(P);
            var at=P;
            for(int j=1;j<index.Length;j++)
            {
                Vector3 next=index[j];
                if(!SightLine(at,next,out var hit)||j==index.Length-1&&next.y>1&&Abs(next.y-hit.y)>.236f)
                {
                    if(replay&&attempts<=12)Debug.Log($"BYPASS {attempts} routing from {at} to {next} blocked at {hit}");
                    index.Avoid(j);
                    break;
                }
                at=hit;
                signedWalk.Add(at);
            }
            if(index.Length!=signedWalk.Count)continue;
            for(int j=0;j<signedWalk.Count-1;)
            {
                // Smooth the sub-division points without straightening the bends in the walks.
                int take=j+1;
                for(int k=j+2;k<signedWalk.Count&&k<=j+6;k++)
                {
                    var start=signedWalk[j];var end=signedWalk[k];
                    if(Gap(start,end)>10.41f)break;
                    bool close=true;
                    for(int m=j+1;m<k;m++)
                    {
                        var axis=end-start;
                        float ratio=Clamp01(Vector3.Dot(signedWalk[m]-start,axis)/Max(.0001f,axis.sqrMagnitude));
                        if(Gap(start+axis*ratio,signedWalk[m])>.421f){close=false;break;}
                    }
                    if(!close||!SightLine(start,end,out var foot)||Abs(foot.y-end.y)>.179f)break;
                    take=k;
                }
                path.Enqueue(signedWalk[take]);
                j=take;
            }
            return path.Count>0;
        }
        // Find a way out of an interior or around a very tight porch, then rejoin a nearby lane.
        if(Gap(P,destination)<18.08f&&Detour(P,destination,.257f,out _))return true;
        return false;
    }

    bool TakeStreet(Vector3 dest)
    {
        if(StreetWalk(dest))return true;
        Say(StoryText.Get("SideStreets.001"),true);
        return false;
    }
}
