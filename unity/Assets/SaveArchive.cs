using System;
using UnityEngine;
using static Paper;
using static Campus;

/// <summary>File storage with read-only legacy import. An optional -foldprofile name isolates play tests from both regular saves.</summary>
public partial class Letter
{
    const string FormerSolo = "Foldbook.3", FormerPair = "Foldbook.Pair.1";
    string saveSpace = "";
    string Slot => saveSpace + FormerSolo + ".Atlas";
    string PairSlot => saveSpace + FormerPair + ".Atlas";
    bool dataRepaired;
    bool HasProgress => LocalRecords.HasKey(Slot) || LocalRecords.HasKey(saveSpace + FormerSolo);

    void PrepareArchive()
    {
        saveSpace = LocalRecords.Prefix;
        if (!replay) mail = LoadTravel(false, preserveBroken: false);
    }

    bool TryReadTravel(string key, out Mail data)
    {
        data = null;
        if (!LocalRecords.HasKey(key)) return false;
        try
        {
            var item = JsonUtility.FromJson<Mail>(LocalRecords.GetString(key));
            if (item == null || item.stage is <0 or >12 || item.bridges < 0 || item.bridges > Math.Min(item.stage, 11)
                || item.sun?.Length != 3 || item.part < 0 || item.part >= (item.stage==12 ? 1 : Parts[item.stage])
                || item.first is <-1 or >2 || item.last is <-1 or >2 || item.bits is <0 or >2047
                || item.keepsakes is <0 or >15 || item.repairs is <0 or >3 || item.adhesion is <0 or >Campus.Ribs || !Array.TrueForAll(item.sun, x=>x is >=0 and <=3))
                return false;
            data = item;
            return true;
        }
        catch(ArgumentException)
        {
            Debug.LogWarning("Could not parse travel record. Keeping the original bytes.");
            return false;
        }
    }

    Mail LoadTravel(bool dual, bool preserveBroken = true)
    {
        string current = dual ? PairSlot : Slot;
        string legacy = saveSpace + (dual ? FormerPair : FormerSolo);
        bool ok = TryReadTravel(current,out var item);
        if (!ok && LocalRecords.HasKey(current))
        {
            if (preserveBroken) LocalRecords.SetString(current + ".unreadable",LocalRecords.GetString(current));
            dataRepaired = true;
        }
        if (!ok && !TryReadTravel(current+".previous",out item) && !TryReadTravel(legacy,out item)) item = new Mail();
        return Relocate(item);
    }

    static Mail Relocate(Mail item)
    {
        var atlas = CampusAtlas.Current;
        if (item.edition < atlas.edition)
        {
            item.pos = atlas.Migrate(item.pos,item.edition);
            if (item.hasPartner) item.partner = atlas.Migrate(item.partner,item.edition);
            if(item.stage==7&&item.bridges==7&&item.part>0)
            {
                if(item.edition<2)item.lap=item.part-1;
                item.pos=atlas.Runner(item.lap);
            }
            if(item.stage>3){item.hour=MeetingHour;item.clock=MeetingTick;}
            if(item.stage>4||item.stage==4&&item.part>0)item.cleaned=Campus.ClearSlate;
            if(item.stage>6||item.stage==6&&item.part>1)item.rolled=Campus.Washi;
            item.edition = atlas.edition;
        }
        return item;
    }

    bool NearbyFooting(Vector3 lost,out Vector3 found)
    {
        found=lost;
        if(!float.IsFinite(lost.x)||!float.IsFinite(lost.z)||!float.IsFinite(lost.y))return false;
        // Search outwards only during recovery. A tiny patch between two
        // walls is unsafe unless there is room to take a step off it.
        for(int ring=1;ring<=60;ring++)
        {
            int count=8+ring*2;
            for(int j=0;j<count;j++)
            {
                float angle=2*Mathf.PI*j/count;
                var point=lost+V(Mathf.Sin(angle),0,Mathf.Cos(angle))*(ring*.173f);
                if(!Ground(point,out float height,true))continue;
                point.y=height;
                bool Step(Vector3 direction)=>
                    Ground(point+direction*.34f,out float floor,true)&&Mathf.Abs(floor-height)<.53f;
                if(!Step(Vector3.forward)&&!Step(Vector3.back)&&!Step(Vector3.left)&&!Step(Vector3.right))continue;
                found=point;
                return true;
            }
        }
        return false;
    }

    void RecoverPlace()
    {
        Vector3 Safe(Vector3 at)
        {
            bool inBoat = S == 2 && !Crossing && I > 0;
            if (inBoat) return Sites[2]+V(float.IsFinite(at.x)?Mathf.Clamp(at.x-Sites[2].x,-1.28f,1.28f):0,.27f);
            if (float.IsFinite(at.x) && float.IsFinite(at.y) && float.IsFinite(at.z) && Ground(at,out float h,true))
            {
                at.y=h;
                return at;
            }
            dataRepaired=true;
            if (Crossing) return campus.bridges[S-1].start-campus.bridges[S-1].axis*.68f;
            if(NearbyFooting(at,out var nearby))return nearby;
            var home = CampusAtlas.Current.site[S>=11?0:S];
            var target=home.origin+home.entry;
            if(Ground(target,out float floor,true))target.y=floor;
            return target;
        }
        P=Safe(P);
        if(NearSlot(P,.12f))side=1;
        if (paired && other != null)
        {
            other.pos=Safe(other.pos);
            if(NearSlot(other.pos,.12f))other.side=1;
        }
    }

    void RestoreFolds()
    {
        if(!Crossing||mail.unfinished==null)return;
        var bridge=campus.bridges[S-1];
        if(mail.unfinished.Length!=bridge.fold.Length||!Array.TrueForAll(mail.unfinished,x=>x>=-2&&x<=2))return;
        Array.Copy(mail.unfinished,bridge.fold,bridge.fold.Length);
        bridge.Pose(1,true);
    }

    void WriteTravel()
    {
        string slot = paired ? PairSlot : Slot;
        if (paired) RecordPair();
        mail.edition=CampusAtlas.Current.edition;
        mail.unfinished=Crossing ? (int[])campus.bridges[S-1].fold.Clone() : null;
        string next=JsonUtility.ToJson(mail);
        if (LocalRecords.HasKey(slot))
        {
            string prior=LocalRecords.GetString(slot);
            if (prior == next) return;
            if (TryReadTravel(slot,out _)) LocalRecords.SetString(slot+".previous",prior);
            else LocalRecords.SetString(slot+".unreadable",prior);
        }
        LocalRecords.SetString(slot,next);
        LocalRecords.Save();
    }

    void KeepAndRestart(bool dual)
    {
        string current=dual ? PairSlot : Slot;
        var preceding=LoadTravel(dual);
        LocalRecords.SetString(current+".archive",JsonUtility.ToJson(preceding));
        var fresh=Relocate(new Mail { music=mail.music });
        LocalRecords.SetString(current,JsonUtility.ToJson(fresh));
        LocalRecords.Save();
        title=true;
        if(dual){box?.Dispose();box=null;paired=false;}
        if(dual)UnityEngine.SceneManagement.SceneManager.LoadScene(0);
        else CampusDoor.RestartStory();
    }
}
