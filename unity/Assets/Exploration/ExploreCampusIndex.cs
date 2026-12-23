using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Only the labels and archive slot numbers survive from the smaller second print.</summary>
internal static class ExploreCampusIndex
{
    // Never sort by a localised title. Legacy slots 44 and 46 share a building with a story landmark.
    static readonly string[] Slots={
        "ForeignLanguages","International","Design","Oriental","Electronics","Computing","Food",
        "Environment","Economy","Business","Activities","TeachingA","TeachingC","TeachingD","TeachingE",
        "TeachingF","Digital","Humanities","Conference","FieldTwo","SouthSports","Swimming","NorthGate",
        "Xingyun","Qianjiang","Jinsha","Qingfeng","Clinic","EastGate","Chulan","MoonBay","YouthSquare",
        "Innovation","NorthSports","FieldHouse"
    };

    // The archive holds two gate visits and a second bookmark at Innovation.
    // Both basketball courts, the stadium and the twin halls have distinct pins.
    internal static string Address(int id)
    {
        if (id<Campus.Names.Length) return CampusAtlas.Current.site[id==11 ? 0 : id].id;
        int slot=id-Campus.Names.Length;
        if (slot>=Slots.Length) return ExploreLayout.Points[slot].form;
        return Slots[slot]=="FieldHouse" ? "TwinHalls" : Slots[slot];
    }

    internal static ExploreLayout Bind(ExploreLayout prior)
    {
        var a=CampusAtlas.Current;
        var map=new ExploreLayout {bounds=a.boundary,blocks=Array.Empty<ExploreLayout.Block>()};
        var pins=new List<ExploreLayout.Point>();
        for(int i=0;i<Slots.Length;i++)
        {
            var old=prior.points[i];
            if(old.id!=Campus.Names.Length+i)throw new FormatException("Invalid archive slot for "+Slots[i]);
            var pin=new ExploreLayout.Point {id=old.id,name=old.name,form=old.form,sign=old.sign,radius=2.26f};
            var info=Array.Find(a.places,b=>b.id==Slots[i]);
            if(info!=null)
            {
                pin.name=info.label;
                pin.centre=info.origin;
                pin.entrance=info.Front;
                pin.width=info.width;
                pin.depth=info.depth;
            }
            else if(Slots[i]=="Innovation")
            {
                pin.centre=a.site[9].origin;
                pin.entrance=a.site[9].origin+a.site[9].entry;
                pin.width=7;
                pin.depth=3;
            }
            else if(Slots[i]=="FieldHouse")
            {
                var arena=a.site[(int)CampusAtlas.Landmark.FieldHouse].origin;
                pin.centre=arena+a.track.court;
                pin.entrance=arena+a.track.hallPath[1];
                pin.width=28;
                pin.depth=15;
            }
            else throw new FormatException("Missing campus place "+Slots[i]);
            pins.Add(pin);
        }
        foreach(var d in a.details)
        {
            if(Array.IndexOf(Slots,d.id)>=0)continue;
            pins.Add(new ExploreLayout.Point {id=Campus.Names.Length+pins.Count, name=d.label,form=d.id,
                centre=d.centre,entrance=d.front,width=d.width,depth=d.depth,radius=2.1f});
        }
        map.points=pins.ToArray();
        // Print the entire shoreline from the atlas. Dry decks and steps remain
        // owned by the actual placed meshes and their authored water volumes.
        map.obstacles=Array.ConvertAll(a.waters,w=>new ExploreLayout.Obstacle {polygon=w.bank});
        var lines=new List<ExploreLayout.Road>();
        foreach(var road in a.road)lines.Add(new ExploreLayout.Road {type="main",line=road.points,width=road.width});
        foreach(var lane in a.side)lines.Add(new ExploreLayout.Road {type=lane.grade=="Deck"?"bridge":"lane",
            line=lane.points,width=lane.width});
        map.roads=lines.ToArray();
        return map;
    }
}
