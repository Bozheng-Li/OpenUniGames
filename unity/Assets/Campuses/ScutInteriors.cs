using System.Collections.Generic;
using UnityEngine;

// Furnishings are local to their storey. Keep the silhouette, landing,
// stair geometry and walk volumes active from every viewing distance.
internal sealed class ScutInteriors
{
    sealed class Room
    {
        internal CampusSheet.Site site;
        internal Renderer[] furnishings;
        internal bool visible=true;
    }

    readonly List<Room> rooms=new();
    Vector3 previous;
    bool sampled;

    internal ScutInteriors(ScutGuide guide,PaperModel halls)
    {
        foreach(var h in guide.houses)
        {
            var props=new List<Renderer>();
            for(int i=0;i<h.Count;i++)
            {
                string key=i==0?"Interior_"+h.id:"Salon_"+h.id+"_"+(i+1);
                if(halls.Find(key,out var model))props.AddRange(model.GetComponentsInChildren<Renderer>(true));
            }
            rooms.Add(new Room{site=h.site,furnishings=props.ToArray()});
        }
    }

    internal void ShowAround(Vector3 eye)
    {
        if(sampled && (eye-previous).sqrMagnitude<.64f)return;
        previous=eye;
        sampled=true;
        foreach(var room in rooms)
        {
            var site=room.site;
            var at=site.Local(eye);
            float dx=Mathf.Max(0,Mathf.Abs(at.x)-site.w*.5f);
            float dz=Mathf.Max(0,Mathf.Abs(at.z)-site.d*.5f);
            float dy=Mathf.Max(0,at.y-site.house.Roof);
            // Allow a five-metre overlap when the camera turns at a window.
            float range=room.visible?45:40;
            bool show=dx*dx+dy*dy+dz*dz<range*range;
            if(show==room.visible)continue;
            room.visible=show;
            foreach(var renderer in room.furnishings)renderer.forceRenderingOff=!show;
        }
    }
}
