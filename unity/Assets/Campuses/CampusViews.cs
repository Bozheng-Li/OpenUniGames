using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using Site = CampusSheet.Site;

// Ground views use plan coordinates. Indoor views use metres relative to the
// printed floor, including the rotation of its building and any plinth.
[Serializable]
internal sealed class CampusViews
{
    [Serializable]
    internal sealed class View
    {
        public string id, site, title, clue, memory;
        public int floor;
        public float x, z, tx, ty, tz, fov;
        [NonSerialized] internal Site owner;
        internal Vector3 Mark => floor==0 ? new Vector3(x,0,z) : owner.directory.At(floor-1,x,z);
        internal Vector3 Subject => floor==0 ? new Vector3(tx,ty,tz) : owner.directory.At(floor-1,tx,tz)+Vector3.up*ty;
        internal bool Resolve(CampusTrail trail,out Vector3 p)
        {
            if (floor==0) return trail.Top(Mark,out p,true);
            p=Mark;
            return trail.Sample(p,out var y) && Abs(y-p.y)<.028f;
        }
        internal bool Walk(CampusTrail trail) => Resolve(trail,out var at) && (floor==0 ?
            trail.Aim(at) : trail.AimFloor(owner.directory,floor-1,at,false));
        internal bool Near(Vector3 foot,Site room)
        {
            if (floor==0 ? room!=null || Abs(foot.y)>.35f : room!=owner || Abs(foot.y-Mark.y)>.14f) return false;
            return (foot-Mark).sqrMagnitude<1.27f*1.27f;
        }
    }

    public View[] views;
    internal static View[] Read(CampusSheet sheet)
    {
        var file=Resources.Load<TextAsset>(sheet.name+"Views");
        var list=file?JsonUtility.FromJson<CampusViews>(file.text)?.views:null;
        if (list==null || list.Length is <1 or >6) throw new FormatException("Check view index "+sheet.name);
        var ids=new HashSet<string>();
        foreach (var v in list)
        {
            if (v==null || string.IsNullOrEmpty(v.id) || v.id.Length>32 || !ids.Add(v.id) ||
                !Array.TrueForAll(v.id.ToCharArray(),char.IsLetterOrDigit)) throw new FormatException("Invalid view id");
            v.owner=Array.Find(sheet.sites,s=>s.id==v.site);
            if (v.owner==null || v.floor<0 || v.floor>(v.owner.directory?.Count??0) ||
                string.IsNullOrWhiteSpace(v.title) || string.IsNullOrWhiteSpace(v.clue) || string.IsNullOrWhiteSpace(v.memory) ||
                !float.IsFinite(v.x+v.z+v.tx+v.ty+v.tz+v.fov) || v.fov is <25 or >75 ||
                !sheet.border.Contains(v.Mark) || v.floor>0 && !v.owner.Inside(v.Mark) ||
                (v.Subject-v.Mark-Vector3.up*1.56f).sqrMagnitude<.3f)
                throw new FormatException("Invalid view "+v.id);
        }
        return list;
    }
}
