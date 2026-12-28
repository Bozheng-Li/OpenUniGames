#if UNITY_EDITOR
using System;
using System.IO;
using System.Linq;
using UnityEditor.SceneManagement;
using UnityEngine;

// Exercise the saved meshes and the normal walking code outside Play mode.
// The archive check is deliberately limited to a new, explicit QA profile.
public static class ScutAudit
{
    public static void Check()
    {
        if (!LocalRecords.Prefix.StartsWith("Foldbook.QA.OCCheck",StringComparison.Ordinal) || Directory.Exists(LocalRecords.Root))
            throw new InvalidOperationException("Supply an unused -foldprofile OCCheck followed by letters or digits.");
        int count=0;
        foreach (string id in CampusDoor.Scenes.Skip(1))
        {
            var sheet=CampusSheet.Read(id);
            if (sheet.guide==null) continue;
            var scene=EditorSceneManager.OpenPreviewScene($"Assets/Scenes/{id}.unity");
            try
            {
                var visit=scene.GetRootGameObjects().SelectMany(o=>o.GetComponentsInChildren<CampusVisit>()).Single();
                CampusServices.Arrive(id);
                Verify(visit,sheet);
                count++;
            }
            finally { EditorSceneManager.ClosePreviewScene(scene); }
        }
        if (count==0) throw new InvalidDataException("No multi-storey campus found.");
        Debug.Log($"STOREYS complete campuses={count}");
    }

    static void Verify(CampusVisit visit,CampusSheet sheet)
    {
        var spec=CampusWalk.Read();
        var guide=sheet.guide;
        var volumes=new[]{visit.halls,visit.gardens}.SelectMany(m=>m.GetComponentsInChildren<PaperVolume>());
        var floors=new Footprints(spec.RouteRadius,volumes);
        var trail=new CampusTrail(sheet,spec,floors,sheet.Start);
        int routes=0,levels=0,flights=0,returns=0,failures=0;
        void Require(bool ok,string why)
        {
            if(!ok) throw new InvalidDataException($"{sheet.name} / {why} at {trail.Position:F3}");
        }
        void Go(Vector3 goal,string why)
        {
            Require(trail.Aim(goal),why+" no route to "+goal);
            for(int i=0;trail.Moving && i<18000;i++)
            {
                var before=trail.Position;
                trail.Step(Vector3.zero,.173f);
                var d=trail.Position-before;
                Require(d.x*d.x+d.z*d.z<.175f*.175f && Mathf.Abs(d.y)<spec.rise*2+.002f,why+" discontinuity");
            }
            Require(!trail.Moving && Vector3.Distance(trail.Position,goal)<.045f,why+" stopped short of "+goal);
            routes++;
        }
        foreach (var mark in guide.prints) Require(visit.halls.Find(mark.part,out _),mark.part);
        foreach (var mark in guide.street) Require(visit.gardens.Find(mark.part,out _),mark.part);
        foreach (var h in guide.houses)
        {
            try
            {
                Require(trail.Top(h.site.Door,out var door),h.id+" blocked door");
                trail.Land(door);
                for (int i=0;i<h.Count;i++)
                {
                    string label=h.id+"/"+(i+1);
                    var aim=h.Aim(i);
                    Go(aim,label);
                    Require(sheet.Room(trail.Position)==h.site && h.Floor(trail.Position)==i,label+" level");
                    levels++;
                    for (int k=0;k<16;k++)
                    {
                        var d=h.site.rotation*Quaternion.Euler(0,k*22.5f,0)*Vector3.forward;
                        for(int j=0;j<32;j++)
                        {
                            var before=trail.Position;
                            trail.Step(d,spec.stride);
                            if (before==trail.Position || !h.site.Inside(trail.Position)) break;
                        }
                        try { Go(aim,label+" aisle "+k); returns++; }
                        catch (InvalidDataException e)
                        {
                            Debug.Log("AISLE "+e.Message+" local="+h.site.Local(trail.Position).ToString("F3"));
                            failures++;
                            trail.Land(aim);
                        }
                    }
                }
                Go(door,h.id+" leave");
                Go(h.Aim(h.Count-1),h.id+" full climb");
                for(int i=h.Count-2;i>=0;i--) Go(h.Aim(i),h.id+" return "+i);
                for(int i=0;i+1<h.Count;i++)
                {
                    float a=h.heights[i],b=h.heights[i+1],m=(a+b)*.5f,x=h.half*.5f,z=h.run+h.landing*.5f;
                    Vector3 At(float u,float y,float v)=>h.OnFlight(u,y,v);
                    void Walk(Vector3 to)
                    {
                        var delta=to-trail.Position;
                        delta.y=0;
                        trail.Step(delta,delta.magnitude);
                        Require(Vector3.Distance(trail.Position,to)<.12f,h.id+" manual flight "+i+" to "+to);
                    }
                    Go(At(-x,a,-.82f),h.id+" stair foot");
                    Walk(At(-x,m,z));
                    Walk(At(x,m,z));
                    Walk(At(x,b,-.82f));
                    flights++;
                }
                var half=h.OnFlight(-h.half*.5f,(h.heights[0]+h.heights[1])*.5f,h.run+h.landing*.5f);
                Go(half,h.id+" half landing");
                Go(h.Aim(0),h.id+" change direction");
                Debug.Log($"VISITED {h.id} levels={h.Count}");
            }
            catch (InvalidDataException e) { Debug.Log("MISSED "+e.Message); failures++; }
        }
        Require(trail.Top(sheet.Start,out var start),"arrival");
        trail.Land(start);
        foreach (var platform in guide.platforms)
        {
            platform.Bind(visit.gardens,trail);
            Go(platform.point,platform.part+" boarding");
            Require(platform.At(trail.Position) && !platform.At(trail.Position+Vector3.up*2) &&
                sheet.Room(platform.point)==null,platform.part+" wrong boarding level");
            Go(platform.destination.Door,platform.part+" landmark");
            Go(platform.point,platform.part+" return");
            trail.Land(platform.point);
        }
        int booths=0;
        foreach (var stop in guide.stops)
        {
            Require(visit.gardens.Find(stop.part,out _) && visit.halls.Find(stop.ticket,out _),stop.key+" placards");
            Require(trail.Top(stop.Approach(),out var approach,true) || trail.Top(stop.Approach(true),out approach,true),stop.key);
            Go(approach,stop.key+" poster");
            if (stop.HasStall)
            {
                Require(visit.gardens.Find(stop.stall,out var table),stop.key+" missing fair");
                Require(trail.Top(stop.Counter,out var stand,true),stop.key+" booth approach");
                Go(stand,stop.key+" sign up");
                Require(stop.AtStall(trail.Position) && !stop.AtStall(stand+Vector3.up*3) &&
                    Vector3.Distance(table.TransformPoint(0,0,-1.611f),stand)<.08f,stop.key+" booth location");
                booths++;
            }
            Go(stop.Goal,stop.key+" ticket");
            Require(stop.AtGoal(trail.Position) && !stop.AtGoal(trail.Position+Vector3.up*3),stop.key+" level");
        }
        if (sheet.name==CampusDoor.ScutGzic)
        {
            var clock=ScutClock.Bind(visit.halls);
            Require(clock!=null,"clock tower");
            clock.Set(new DateTime(2026,1,1,15,30,0));
            for (int i=0;i<4;i++)
                Require(Quaternion.Angle(visit.halls.Part("Minute_"+i).localRotation,Quaternion.Euler(0,0,-180))<.1f &&
                    Quaternion.Angle(visit.halls.Part("Hour_"+i).localRotation,Quaternion.Euler(0,0,-105))<.1f,"clock hands");
        }
        int cases=0;
        foreach (var exhibit in guide.exhibits)
        {
            string key=exhibit.key;
            Require(visit.halls.Find(exhibit.Pivot,out var model) && model.parent.name=="Cabinet_"+key &&
                model.GetComponent<MeshFilter>().sharedMesh.vertexCount>100 &&
                model.GetComponent<MeshRenderer>().sharedMaterials.Length>0,key+" missing model");
            Require(Vector3.Distance(model.parent.position,exhibit.Stand)<.023f &&
                Quaternion.Angle(model.parent.rotation,exhibit.Facing)<.2f,key+" case and plan disagree");
            Go(exhibit.Goal,key+" display");
            // The cabinet proxy starts 0.94 m ahead. A wall in the first
            // 0.88 m would allow collection through glass from another room.
            for (int i=1;i<=11;i++)
                Require(!floors.Touches(exhibit.Goal+Vector3.up*1.26f+exhibit.Facing*Vector3.forward*(i*.08f),.043f),
                    key+" display obscured");
            Require(sheet.Room(trail.Position)==exhibit.building.site && exhibit.InReach(trail.Position) &&
                !exhibit.InReach(trail.Position+Vector3.up*3.25f) && !exhibit.InReach(trail.Position-Vector3.up*3.25f) &&
                !exhibit.InReach(exhibit.Stand+exhibit.Facing*Vector3.forward),key+" reading distance");
            cases++;
        }
        if (sheet.name is CampusDoor.ScutDxc or CampusDoor.ScutGzic) Require(cases==8 && booths==4 && guide.platforms.Length==5,"incomplete exhibition or fair");
        var first=guide.houses[0];
        Go(first.Aim(first.Count-1),"return from activity");
        var stamp=sheet.sites.First(s=>s.Collectible).id;
        var archive=new CampusArchive(sheet,spec);
        archive.Data.stamps.Add(stamp);
        archive.Data.accepted=archive.Data.completed=archive.Data.floors=archive.Data.scutMiniatures=null;
        Require(archive.Store(start,null),"write legacy page");
        archive=new CampusArchive(sheet,spec);
        Require(archive.Has(stamp) && archive.Data.accepted.Count+archive.Data.completed.Count+archive.Data.floors.Count+archive.Data.scutMiniatures.Count==0,"upgrade");
        foreach (var e in guide.exhibits) archive.Data.scutMiniatures.Add(e.key);
        if (cases>0) archive.Data.scutMiniatures.AddRange(new[]{"retired",guide.exhibits[0].key});
        archive.Data.completed.Add(guide.stops[0].key);
        archive.Data.accepted.Add(guide.stops[^1].key);
        archive.Data.floors.Add(first.id+"/"+first.Count);
        Require(archive.Store(trail.Position,null),"write upper level");
        var restored=new CampusArchive(sheet,spec);
        var resumed=new CampusTrail(sheet,spec,new Footprints(spec.RouteRadius,volumes),restored.Data.position);
        Require(!restored.Recovered && restored.Has(stamp) && restored.Data.completed.Contains(guide.stops[0].key) &&
                restored.Data.accepted.Contains(guide.stops[^1].key) && restored.Data.floors.Contains(first.id+"/"+first.Count) &&
                restored.Data.scutMiniatures.SequenceEqual(guide.exhibits.Select(e=>e.key)) &&
                Vector3.Distance(resumed.Position,trail.Position)<.01f,"restore floor, album and activity");
        Debug.Log($"STOREYS {sheet.name} levels={levels} routes={routes} aisles={returns} stairs={flights} activities={guide.stops.Length} exhibits={cases} booths={booths} platforms={guide.platforms.Length} failures={failures}");
        Require(failures==0,"walking regressions");
    }
}
#endif
