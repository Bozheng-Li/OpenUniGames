using System;
using UnityEngine;
using static ExploreJournal;
using static UnityEngine.Mathf;

internal sealed class PocketMap : IDisposable
{
    internal static readonly Rect Window=new(1060,66,196,140);
    internal static readonly Rect StoryWindow=new(1060,142,196,140);
    readonly Texture image;
    readonly Bounds world,content;
    readonly ExploreMapSheet drawing;
    readonly CampusSheet campus;
    readonly Vector3[] pins;
    readonly float span;

    internal PocketMap(CampusSheet campus=null)
    {
        this.campus=campus;
        if(campus==null)
        {
            var outline=ExploreLayout.Bounds;
            var extent=new Bounds(outline[0],Vector3.zero);
            foreach(var p in outline) extent.Encapsulate(p);
            extent.Expand(6);
            drawing=new ExploreMapSheet(500,384);
            content=extent;
            world=drawing.PrintPocket(extent);
            image=drawing.Book;
            pins=CampusAtlas.Current.centres;
        }
        else
        {
            image=Resources.Load<Texture2D>(campus.name+"Ink");
            world=content=campus.border.Bounds;
            pins=Array.ConvertAll(campus.sites,item=>item.Door);
        }
        span=Min(content.size.x,content.size.z*1.40f)*.49f;
    }

    internal static Vector2 Project(Vector3 location,Vector3 centre,Rect area,float scale) =>
        area.center+new Vector2(location.x-centre.x,centre.z-location.z)*scale;

    internal void Draw(ExploreJournal ui,Vector3 here,float yaw,Vector3? target=null,bool story=false)
    {
        var frame=story ? StoryWindow : Window;
        var area=new Rect(frame.x+5,frame.y+5,frame.width-10,frame.height-10);
        float scale=area.width/span;
        float half=area.height/scale*.5f;
        var centre=new Vector3(Clamp(here.x,content.min.x+span*.5f,content.max.x-span*.5f),0,
            Clamp(here.z,content.min.z+half,content.max.z-half));
        var uv=new Rect((centre.x-span*.5f-world.min.x)/world.size.x,
            (centre.z-half-world.min.z)/world.size.z,span/world.size.x,2*half/world.size.z);
        ui.Tab(frame,ui.Over(frame)?Gold:PaperWhite);
        ui.Crop(area,image,uv);
        var inset=new Rect(area.x+5,area.y+5,area.width-10,area.height-10);
        for(int i=0;i<pins.Length;i++)
        {
            var point=Project(pins[i],centre,area,scale);
            if(!inset.Contains(point))continue;
            ui.Dot(point,3.7f,PaperWhite);
            ui.Dot(point,2.45f,campus!=null && campus.sites[i].Open ? Teal : Navy);
        }
        Vector2 Bound(Vector2 p) => new(Clamp(p.x,inset.x,inset.xMax),Clamp(p.y,inset.y,inset.yMax));
        if(target.HasValue)
        {
            var destination=Bound(Project(target.Value,centre,area,scale));
            ui.Dot(destination,7,Navy);
            ui.Dot(destination,5,Gold);
            ui.Dot(destination,2.4f,Ink);
        }
        var face=new Vector2(Sin(yaw*Deg2Rad),-Cos(yaw*Deg2Rad));
        var pin=Bound(Project(here,centre,area,scale));
        var across=new Vector2(-face.y,face.x);
        var arrow=Paper.Dye(Paper.Red);
        ui.Stroke(pin+face*3+across*4,pin+face*12,3.5f,Navy);
        ui.Stroke(pin+face*3-across*4,pin+face*12,3.5f,Navy);
        ui.Dot(pin,8,Navy);
        ui.Dot(pin,6.5f,PaperWhite);
        ui.Dot(pin,4.8f,arrow);
        var north=new Vector2(frame.xMax-21,frame.y+21);
        ui.Dot(north,12,PaperWhite);
        ui.Text(CampusWords.Text.north,new Rect(north.x-14,north.y-13,28,26),14,Navy);
        ui.Box(new Rect(frame.x+9,frame.yMax-4,35,4),Gold);
    }

    public void Dispose()=>drawing?.Dispose();
}
