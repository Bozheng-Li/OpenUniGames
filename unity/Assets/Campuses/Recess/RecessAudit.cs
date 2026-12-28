#if UNITY_EDITOR
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using static RecessChecks;

public static class RecessAudit
{
    // The menu command is read-only. The batch check additionally verifies saves
    // only in an explicitly named, fresh test profile.
    [MenuItem("Foldbook/Verify/Single-player campus games")]
    public static void Check()
    {
        if (EditorApplication.isPlayingOrWillChangePlaymode)
            throw new InvalidOperationException("Verify campus games outside Play mode");
        bool saves=Application.isBatchMode && LocalRecords.Prefix.StartsWith("Foldbook.QA.OCCheck",StringComparison.Ordinal)
            && !Directory.Exists(LocalRecords.Root);
        var cards=RecessGame.Cards;
        Require(cards.Length==4 && cards.Select(c=>c.scene).Distinct().Count()==4,"campus list");
        Require(cards.Select(c=>c.game).Distinct().Count()==4,"game list");
        Require(RecessGame.Bind(new CampusSheet{name="Tonglu"},null,null)==null,"another school");
        Require(Resources.Load<Texture2D>("Recess/Pieces"),"missing cut-outs");
        Run(512);
        int routes=0;
        foreach (var card in cards)
        {
            Require(Resources.Load<Texture2D>("Recess/"+card.game) &&
                Resources.Load<Texture2D>("Recess/"+card.game+"Table"),card.scene+" / art");
            Require(CampusDoor.Scenes.Contains(card.scene),card.scene+" / missing campus");
            var sheet=CampusSheet.Read(card.scene);
            var venue=sheet.sites.Single(s=>s.id==card.site);
            var scene=EditorSceneManager.OpenPreviewScene("Assets/Scenes/"+card.scene+".unity");
            try
            {
                var visit=scene.GetRootGameObjects().SelectMany(o=>o.GetComponentsInChildren<CampusVisit>()).Single();
                var spec=CampusWalk.Read();
                var floors=new[]{visit.halls,visit.gardens}.SelectMany(m=>m.GetComponentsInChildren<PaperVolume>());
                var trail=new CampusTrail(sheet,spec,new Footprints(spec.RouteRadius,floors),sheet.Start);
                Require(trail.Aim(venue.Door),card.scene+" / no route");
                for (int i=0;i<16000 && trail.Moving;i++) trail.Step(Vector3.zero,.12f);
                Require(!trail.Moving && Vector3.Distance(trail.Position,venue.Door)<spec.reach,card.scene+" / arrival");
                Debug.Log("RECESS walked to "+card.scene+" / "+venue.title+" at "+trail.Position);
                routes++;
                if (!saves) continue;
                CampusServices.Arrive(card.scene);
                string key=RecessGame.RecordKey(card.scene);
                var archive=new CampusArchive(sheet,spec);
                archive.Data.stamps.Add(sheet.sites.First(s=>s.Collectible).id);
                Require(archive.Store(trail.Position,null),card.scene+" / archive");
                string original=LocalRecords.GetString(LocalRecords.Prefix+"Foldbook."+card.scene+".1");
                var game=RecessGame.Bind(sheet,null,null);
                Require(game!=null && game.Venue==venue && game.record.rounds==0,card.scene+" / new record");
                Require(game.record.Post(key,900,false) && game.record.Post(key,350,true),card.scene+" / save");
                var read=RecessGame.Record.Read(key);
                Require(read.best==900 && read.onsite && read.rounds==2,card.scene+" / restore");
                Require(LocalRecords.GetString(LocalRecords.Prefix+"Foldbook."+card.scene+".1")==original &&
                    !string.IsNullOrEmpty(original),card.scene+" / separate exploration archive");
                Require(File.Exists(Path.Combine(LocalRecords.Root,"Maps","Explore",CampusServices.Scope,
                    "Foldbook."+card.scene+".Recess.1.json")),card.scene+" / scope");
                string bad=key+".damaged";
                LocalRecords.SetString(bad,"{\"best\":2000}");
                LocalRecords.Save();
                var guarded=RecessGame.Record.Read(bad);
                Require(!guarded.Post(bad,600,true) && !guarded.onsite && guarded.rounds==0 &&
                    LocalRecords.GetString(bad)=="{\"best\":2000}",card.scene+" / preserve invalid record");
            }
            finally { EditorSceneManager.ClosePreviewScene(scene); }
        }
        Debug.Log($"RECESS verified 4 single-player games, 512 seeds each, {routes} installed venues, saves={saves}");
    }
}
#endif
