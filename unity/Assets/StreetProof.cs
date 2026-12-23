using System;
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using static Campus;
using static UnityEngine.Mathf;
using Token=System.Diagnostics.Stopwatch;

/// <summary>Continuous open-campus circuit with a return traversal. All positions after the initial
/// south approach are reached by walking. The same doors and controller are used in the Player.</summary>
public partial class Letter
{
    static readonly string[] Circuit={
        "FlightGate","Assembly","InkLake","FlowerClock","Library","Digital",
        "TeachingA","TeachingB","TeachingC","MoonBay","PigeonCourt","TeachingD",
        "TeachingE","TeachingF","EastGate","Innovation","YouthSquare","Chulan",
        "Environment","Food","Humanities","Conference","GinkgoWalk","Electronics","Computing",
        "ForeignLanguages","International","Design","Oriental","SunField","SouthSports",
        "Swimming","FieldHouse","FieldTwo","Economy","Business","Activities","NorthSports",
        "NorthGate","Xingyun","Clinic","Qianjiang","Qingfeng","Jinsha","NorthGate","FlightGate"
    };

    void LastSeason()
    {
        mail=new Mail{stage=12,bridges=11,repairs=3,bits=2047,first=1,last=2,throughSlot=true,sun=new[]{0,0,0}};
        won=true;
        foreach(var b in campus.bridges)
        {
            b.bound=true;
            for(int k=0;k<b.fold.Length;k++)b.fold[k]=b.pattern[k]-(k==0?0:b.pattern[k-1]);
            b.Pose(1,true);
        }
    }

    bool CheckStreet(string from,string name,Vector3 where,int rate)
    {
        var watch=Token.StartNew();
        bool routed=StreetWalk(where);
        watch.Stop();
        float travel=0;
        var prior=P;
        int count=path.Count;
        foreach(var point in path){travel+=Gap(prior,point);prior=point;}
        int budget=CeilToInt(rate*(travel/6.2f+1.28f))+3*count;
        int stalled=timedOut;
        int frames=0;
        while(routed&&path.Count>0&&frames++<budget)Walk(Vector3.zero,false,1f/rate);
        bool arrived=routed&&path.Count==0&&stalled==timedOut&&Gap(P,where)<.081f;
        string reason=arrived?"STREET":"BLOCKED street";
        Debug.Log($"{reason} {from} to {name} now {P} aim {where} legs={count} metres={travel:F2} replans={attempts} plan={watch.Elapsed.TotalMilliseconds:F2}ms frames={frames}");
        return arrived;
    }

    IEnumerator AuditPaving()
    {
        LastSeason();
        yield return null;
        var args=Environment.GetCommandLineArgs();
        int index=Array.IndexOf(args,"-foldfootprints");
        if(index>=0)
        {
            using var output=new System.IO.StreamWriter(args[index+1]);
            output.WriteLine("asset,part,role,x,y,z,width,height,depth,yaw");
            foreach(var volume in UnityEngine.Object.FindObjectsByType<PaperVolume>())
            {
                var box=volume.GetComponent<BoxCollider>();
                if(!box.enabled)continue;
                var t=volume.transform;
                var p=t.TransformPoint(box.center);
                var s=Vector3.Scale(box.size,t.lossyScale);
                string source=volume.GetComponentInParent<PaperModel>().document;
                output.WriteLine(FormattableString.Invariant($"{source},{volume.name},{volume.purpose},{p.x},{p.y},{p.z},{s.x},{s.y},{s.z},{t.eulerAngles.y}"));
            }
        }
        int spans=0,conflicts=0;
        Vector3 Footing(Vector3 p)
        {
            // An isolated span may start on the raised rim of the clock or at the top of a flight.
            // Locate its first surface before testing both complete approaches.
            var q=p;
            for(int level=0;level<=5;level++)
            {
                q.y=p.y+level*.2f;
                if(!Ground(q,out float y,true))continue;
                p.y=y;
                break;
            }
            return p;
        }
        void Survey(string key,Vector3[] points)
        {
            for(int j=1;j<points.Length;j++)
            {
                spans++;
                var a=Footing(points[j-1]);
                var b=Footing(points[j]);
                if(SightLine(a,b,out var hit)&&Abs(hit.y-b.y)<.061f&&SightLine(b,a,out hit)&&Abs(hit.y-a.y)<.061f)continue;
                conflicts++;
                Debug.Log($"PAVING {key}.{j} {a} -> {b} at {hit} : {floors.Obstacle(hit)}");
            }
        }
        for(int j=0;j<Atlas.road.Length;j++)Survey("spine"+j,Atlas.road[j].points);
        for(int j=0;j<Atlas.side.Length;j++)Survey("lane"+j,Atlas.side[j].points);
        Debug.Log($"SURVEY {spans} spans, {conflicts} centreline conflicts");
        Application.Quit(conflicts>0?39:0);
    }

    IEnumerator AuditStreets()
    {
        LastSeason();
        var addresses=new Dictionary<string,Vector3>();
        var rooms=new Dictionary<string,Campus.Interior>();
        foreach(var site in Atlas.site)
            addresses.Add(site.id,site.origin+site.entry);
        foreach(var q in campus.interiors)
        {
            rooms.Add(q.info.id,q);
            addresses.Add(q.info.id,q.info.Front);
        }
        if(new HashSet<string>(Circuit).Count!=addresses.Count)
            throw new InvalidOperationException("Campus circuit omits an address");
        var start=addresses[Circuit[0]];
        if(!Ground(start,out float y,true))throw new InvalidOperationException("Missing gate approach");
        start.y=y;
        P=start;
        View(1);
        yield return null;
        int visits=0,legs=0;
        for(int pass=0;pass<2;pass++)
        {
            string previous=Circuit[0];
            for(int j=1;j<Circuit.Length;j++)
            {
                string id=Circuit[pass==0?j:Circuit.Length-1-j];
                if(!CheckStreet(previous,id,addresses[id],pass==0?60:180)){Application.Quit(38);yield break;}
                previous=id;
                legs++;
                if(!rooms.TryGetValue(id,out var room))continue;
                var place=room.info;
                if(!WalkAtDoor(place.Threshold)||!WalkAtDoor(place.Interior))
                    throw new InvalidOperationException($"Arrival at {id}");
                ShowHalls(1);
                if(exhibit!=room||!LookInside()||(mail.visits&(1L<<room.slot))==0)
                    throw new InvalidOperationException("Lost stamp at "+id);
                if(!WalkAtDoor(place.Threshold)||!WalkAtDoor(place.Front))
                    throw new InvalidOperationException($"Departure from {id}");
                visits++;
            }
        }
        if(Gap(P,start)>.081f||mail.visits!=(1L<<rooms.Count)-1)throw new InvalidOperationException("Missing return");
        Debug.Log($"STREETS {legs} walks, {visits} visits at {rooms.Count} doors, {streets.Count-2} lane points, return {P}");
        Application.Quit(0);
    }
}
