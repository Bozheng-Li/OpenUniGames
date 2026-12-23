#if UNITY_EDITOR
using System;
using System.IO;
using UnityEngine;

// Batch only. An unused, explicit QA profile is mandatory for this test.
public partial class Letter
{
    public static void CheckCommunity()
    {
        string prefix=LocalRecords.Prefix;
        string root=LocalRecords.Root;
        if (!Application.isBatchMode || !prefix.StartsWith("Foldbook.QA.OCCheck",StringComparison.Ordinal) ||
            Directory.Exists(root)) throw new InvalidOperationException("Use a new OCCheck profile");
        void Check(bool good,string test)
        {
            if (!good) throw new InvalidDataException("Community check failed: "+test);
            Debug.Log("COMMUNITY "+test+" passed");
        }

        string[] keys={prefix+FormerSolo,prefix+FormerPair,prefix+"Foldbook.Exploration.1",
            prefix+"Foldbook.Memory.1",prefix+"Foldbook.Tandem.1",prefix+"Foldbook.Exploration.1.previous"};
        foreach(string key in keys)
            if (PlayerPrefs.HasKey(key)) throw new InvalidOperationException("Test profile in use");
        var host=new GameObject("Community check");
        try
        {
            var archived=Path.Combine(root,"Services","Packs","grove.json");
            LocalRecords.Write(archived,"previous edition");
            var pad=TouchText.Load();
            Check(TouchDeck.StickAxis(Vector2.one,pad.radius,pad.deadzone)==Vector2.zero &&
                TouchDeck.StickAxis(Vector2.up*pad.radius*2,pad.radius,pad.deadzone)==Vector2.up,"thumbstick limits");
            var viewport=new Rect(10,20,140,90);
            Check(PocketMap.Project(Vector3.zero,Vector3.zero,viewport,2)==viewport.center &&
                PocketMap.Project(Vector3.forward,Vector3.zero,viewport,2)==viewport.center-2*Vector2.up,"north-up map");
            Check(FlyleafText.Read().touchControls.Length==5,"touch guide");
            foreach(var edges in new[]{new Rect(0,-120,1280,960),new Rect(0,0,1280,720),new Rect(-150,0,1580,720)})
            {
                var back=TouchPad.PuzzleBack(edges);
                Check(!back.Overlaps(new Rect(27,29,315,210)) && edges.Contains(back.min)
                    && edges.Contains(back.max),"puzzle header at "+edges.width+" x "+edges.height);
            }
            CampusServices.Refresh();
            Check(File.ReadAllText(archived)=="previous edition" && CampusServices.Select(1) &&
                CampusServices.At(0).schoolId==CampusServices.At(1).schoolId &&
                CampusServices.At(1).schoolId==CampusServices.At(2).schoolId,"isolated catalog upgrade");
            CampusServices.Schedule(0);
            CampusServices.Arrive("Xiasha");
            var story=host.AddComponent<Letter>();
            story.saveSpace=prefix;
            var trail=new ExploreTrailData {marks=new int[Campus.Names.Length]};
            trail.points.Add(new Mail().pos);
            var walk=new ExploreArchive.Entry {version=1,edition=CampusAtlas.Current.edition,position=trail.points[0],
                trail=trail,finds=new[]{7},lamps=Array.Empty<int>()};
            PlayerPrefs.SetString(keys[0],JsonUtility.ToJson(new Mail {stage=3,bridges=3,edition=walk.edition}));
            PlayerPrefs.SetString(keys[1],JsonUtility.ToJson(new Mail {stage=7,bridges=7,hasPartner=true,edition=walk.edition}));
            PlayerPrefs.SetString(keys[2],JsonUtility.ToJson(walk));
            PlayerPrefs.SetString(keys[3],"{}");
            PlayerPrefs.SetString(keys[4],JsonUtility.ToJson(new TandemRecord {chapter=2}));
            PlayerPrefs.SetString(keys[5],JsonUtility.ToJson(walk));
            Check(story.LoadTravel(false).stage==3 && story.LoadTravel(true).stage==7 &&
                new ExploreArchive(prefix).Last?.finds[0]==7 && TandemRecord.Load(keys[4]).chapter==2 &&
                LegacyRecords.Retired, "old solo, couple, exploration, tandem and retired notice");
            string limit=new string('x',Edition.Text.idLimit);
            Check(!PlayerProfile.Valid("") && !PlayerProfile.Valid(" ") && !PlayerProfile.Valid("id/other") &&
                !PlayerProfile.Valid(limit+"a") && PlayerProfile.Valid(limit) && PlayerProfile.Valid("Ab_2-x"),
                "ID boundaries and characters");
            Check(PlayerProfile.Current.Save("Sheet7",Figure.Cat,Gear.Scarf|Gear.Lantern) &&
                !PlayerProfile.Current.Save("Sheet7",Figure.Cat,(Gear)8),"ownership");
            string card=Path.Combine(root,"User","player.json");
            string before=File.ReadAllText(card);
            CampusServices.Schedule(1);
            CampusServices.Arrive("Jiaogong");
            Check(new ExploreArchive(prefix).Last==null && before==File.ReadAllText(card),"campus scope isolation");
            string grove=prefix+"Foldbook.Jiaogong.1";
            LocalRecords.SetString(grove,"scope-test");
            CampusServices.Schedule(0);
            CampusServices.Arrive("Xiasha");
            LocalRecords.Save();
            Check(story.LoadTravel(false).stage==3 && story.LoadTravel(true).stage==7 &&
                File.Exists(Path.Combine(root,"Maps","Explore","zjs","grove","Foldbook.Jiaogong.1.json")),
                "pending records remain scoped across scene changes");
            string oldPath=Path.Combine(root,"Maps","Story","paper","lake","Foldbook.3.Upgrade.json");
            LocalRecords.Write(oldPath,"retained");
            Check(LocalRecords.GetString(prefix+"Foldbook.3.Upgrade")=="retained" && File.Exists(oldPath),
                "previous parallel progress is copied on first access");
            string current=Path.Combine(root,"Maps","Story","zjs","xiasha","Foldbook.3.Protected.json");
            LocalRecords.Write(current,"newer");
            LocalRecords.Write(Path.Combine(Path.GetDirectoryName(oldPath),"Foldbook.3.Protected.json"),"earlier");
            Check(LocalRecords.GetString(prefix+"Foldbook.3.Protected")=="newer","current campus takes precedence");
            Check(Postbox.Local(System.Net.IPAddress.Loopback) && Postbox.Local(System.Net.IPAddress.Parse("192.168.1.2")) &&
                !Postbox.Local(System.Net.IPAddress.Parse("203.0.113.7")),"LAN address filter");
            Check(TandemBook.Read().looks.Length==6 && ExplorePass.Read().places.Length==6 &&
                ExploreFlightPlan.Read().speed.Length==6,"playable figures and travel list");
            string lake=Path.Combine(root,"Maps","Explore","zjs","xiasha");
            Directory.Move(lake,lake+"-removed");
            Check(new ExploreArchive(prefix).Last==null && PlayerPrefs.HasKey(keys[2]) && PlayerPrefs.HasKey(keys[5]) &&
                before==File.ReadAllText(card) && story.LoadTravel(true).stage==7,"map removal and legacy receipts");
            CampusServices.Refresh();
            Check(CampusServices.Select(0) && CampusServices.Select(1) && CampusServices.Select(2) && CampusServices.Count==3 && CampusServices.At(0).Allows(CampusMode.Duo) && !CampusServices.At(2).Allows(CampusMode.Story),"shipped services");
            string path=Path.Combine(root,"Services",CampusServices.At(0).path);
            string pack=File.ReadAllText(path);
            File.Move(path,path+".held");
            Check(!CampusServices.Select(0) && CampusServices.Notice==Edition.Text.absent && CampusServices.Select(0,true),"missing pack and fallback");
            LocalRecords.Write(path,"{");
            Check(!CampusServices.Select(0) && CampusServices.Notice==Edition.Text.corrupt && CampusServices.Select(0,true),"corrupt pack and fallback");
            LocalRecords.Write(path,pack.Replace(CampusServices.At(0).branch,"unrelated"));
            Check(!CampusServices.Select(0) && CampusServices.Notice==Edition.Text.mismatch && CampusServices.Select(0,true),"wrong branch and fallback");
            LocalRecords.Write(path,pack);
            var catalog=Path.Combine(root,"Services","catalog-v3.json");
            LocalRecords.Write(catalog,"{}");
            CampusServices.Refresh();
            Check(CampusServices.Notice==Edition.Text.badCatalog && CampusServices.Select(0,true),"catalog recovery");
        }
        finally
        {
            UnityEngine.Object.DestroyImmediate(host);
            foreach(string key in keys)PlayerPrefs.DeleteKey(key);
        }
    }
}
#endif
