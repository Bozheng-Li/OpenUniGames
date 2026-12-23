using System;
using System.Collections;
using UnityEngine;
using static Campus;
using static Paper;
using static UnityEngine.Mathf;

public partial class Letter
{
    // Diagnose each direction in isolation. Proof() separately walks the whole campus without resets.
    IEnumerator AuditRoads()
    {
        mail=new Mail{stage=12,bridges=11,repairs=3,bits=2047,first=1,last=2,throughSlot=true,sun=new[]{0,0,0}};
        won=true;
        foreach(var bridge in campus.bridges)
        {
            bridge.bound=true;
            for(int k=0;k<bridge.fold.Length;k++)bridge.fold[k]=bridge.pattern[k]-(k==0?0:bridge.pattern[k-1]);
            bridge.Pose(1,true);
        }
        View(1);
        yield return null;
        int lost=0;
        for(int pass=0;pass<3;pass++)
        {
            float dt=1f/(pass==0?60:pass==1?90:180);
            for(int index=0;index<24;index++)
            {
                int j=index/2;
                int start=j<11?index%2==0?j:End(j):Atlas.shortcuts[index-22].start;
                int dest=j<11?index%2==0?End(j):j:Atlas.shortcuts[index-22].end;
                mail.stage=j<11?12:11;
                mail.echoes=0;
                side=0;
                timedOut=0;
                P=StopPoint(start);
                if(!Ground(P,out var y,true))throw new InvalidOperationException($"Invalid start {start} {P}");
                P=V(P.x,y,P.z);
                itinerary.Clear();
                if(!Lane(start,dest))throw new InvalidOperationException($"Missing road {index}");
                ContinueLane(false);
                bool ready=Chart();
                float metres=0;
                Vector3 prior=P;
                foreach(Vector3 point in path){metres+=Gap(prior,point);prior=point;}
                // The east-west trip crosses the full expanded campus. Give all rates the same travel time,
                // plus one frame to release each waypoint. Any controller timeout still fails the route.
                int limit=Mathf.CeilToInt((metres/6.2f+1.75f)/dt)+path.Count*2;
                int ticks=0;
                for(;ticks<limit&&ready&&path.Count>0;ticks++)Walk(Vector3.zero,false,dt);
                if(!ready||path.Count!=0||timedOut>0||Gap(P,StopPoint(dest))>.09f||dest==4&&Abs(P.y-Campus.Lecture)>.05f)
                {
                    Debug.LogError($"FAIL {start} -> {dest} {P} dt={dt} length={metres:F2} ticks={ticks}/{limit} next {(path.Count>0?path.Peek():Goal)}");
                    lost++;
                }
                else Debug.Log($"ROUTE {start} -> {dest} at {P} in {ticks}/{limit} ticks, arc={metres:F2}");
            }
        }
        mail.stage=12;
        int notesChecked=0;
        for(int j=0;j<4;j++)
        {
            var start=StopPoint(Stops[j]);
            P=start;
            timedOut=0;
            for(int n=0;n<2;n++)
            {
                bool ready=ToNote(j,start,n==0);
                for(int tick=0;tick<3600&&ready&&path.Count>0;tick++)Walk(Vector3.zero,false,1f/60);
                if(!ready||path.Count!=0||timedOut>0||Gap(P,n==0?NotePoint(j):start)>.09f)
                {
                    Debug.LogError($"FAIL letter {j} path {n} from {P}");
                    break;
                }
                notesChecked++;
            }
        }
        Debug.Log($"DETOURS {notesChecked}/8");
        Debug.Log($"ROADS {72-lost}/72 traversals");
        Application.Quit(lost==0&&notesChecked==8?0:28);
    }
}
