using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Geometry, labels and navigation on the bound street sheet. Coordinates stay in campus units.</summary>
[Serializable]
public sealed class TravelSheet
{
    [Serializable]
    public sealed class Area
    {
        public string name,caption;
        public string[] list;
        [NonSerialized] public Address[] items;
        [NonSerialized] public float zoom;
        [NonSerialized] public Vector2 centre;
    }

    [Serializable]
    public sealed class Street
    {
        public string id;
        public float x,z;
        public bool vertical;
        [NonSerialized] public string mark;
    }

    public sealed class Address
    {
        public string id,name,shortName,caption;
        public int site=-1,side=-1,detail=-1;
        public Vector2 at;
        public Vector3 arrival;
        public Texture2D cut;
        public float radius;
        public int group;
        public bool OnFoot=>detail>=0||side>=0||id=="TwinHalls";
    }

    public Area[] districts;
    public Street[] lanes;
    public string[] shortcuts,titles,notes;
    public float west,north,width,height,maxZoom;
    [NonSerialized] public Texture2D ground;
    [NonSerialized] public Address[] all;
    public Address Current {get;private set;}
    public int District {get;private set;}
    public Area Open=>districts[District];
    public float Zoom {get;private set;}
    public float Metre=>Pane.width/width*Zoom;
    public bool Whole=>Zoom<1.015f;
    public static readonly Rect Pane=new(0,0,846,487.37f);
    public static readonly Vector2 Start=new(51,116);
    public static Vector2 Local(Vector3 p)=>new(p.x,p.z);
    Vector2 centre,target;
    float factor;
    Vector2 Mid=>new(west+width*.5f,north-height*.5f);
    static readonly Vector2 Up=new(1,-1);
    Dictionary<string,Address> entries;
    public Address this[string id]=>entries[id];

    public static TravelSheet Unfold(CampusAtlas atlas)
    {
        var sheet=JsonUtility.FromJson<TravelSheet>(Resources.Load<TextAsset>("TravelBook").text);
        sheet.Index(atlas);
        return sheet;
    }

    void Index(CampusAtlas atlas)
    {
        entries=new();
        ground=Resources.Load<Texture2D>("Stationery/Streets");
        if(!ground||width<1||height<1||Abs(width/height-Pane.width/Pane.height)>.01f||
            Abs(width/height-(float)ground.width/ground.height)>.01f||maxZoom<=1)
            throw new InvalidOperationException("Check the printed map extent");
        var records=new Dictionary<string,Address>();
        for(int i=0;i<atlas.site.Length;i++)
        {
            var mark=atlas.site[i];
            records.Add(mark.id,new Address{id=mark.id,name=titles[i],shortName=shortcuts[i],
                caption=notes[i],at=Local(mark.origin),arrival=mark.origin+mark.entry,site=i});
        }
        for(int i=0;i<atlas.places.Length;i++)
        {
            var mark=atlas.places[i];
            var shortName=mark.label.Split('·')[0].Trim();
            if(mark.id=="Swimming"||mark.id=="SouthSports")shortName=mark.label.Split('·')[1].Trim();
            records.Add(mark.id,new Address{id=mark.id,name=mark.label,shortName=shortName,caption=mark.note,
                at=Local(mark.origin),arrival=mark.Front,side=i});
        }
        var sport=atlas.site[(int)CampusAtlas.Landmark.FieldHouse];
        records.Add("TwinHalls",new Address{id="TwinHalls",name=StoryText.Get("TravelSheet.001"),shortName=StoryText.Get("TravelSheet.001"),
            caption=StoryText.Get("TravelSheet.002"),at=Local(sport.origin+atlas.track.court),
            arrival=sport.origin+atlas.track.hallPath[1],site=(int)CampusAtlas.Landmark.FieldHouse});
        for(int i=0;i<atlas.details.Length;i++)
        {
            var mark=atlas.details[i];
            string shortName=mark.number>0?mark.label.Substring(0,1)+mark.number:mark.label;
            string caption=mark.id switch
            {
                "YueyaLake"=>StoryText.Get("TravelSheet.003"),
                "ShurenSquare"=>StoryText.Get("TravelSheet.004"),
                "GarageOne"=>StoryText.Get("TravelSheet.005"),
                "GateFour"=>StoryText.Get("TravelSheet.006"),
                "GardenGate"=>StoryText.Get("TravelSheet.007"),
                "FirstPitch"=>StoryText.Get("TravelSheet.008"),
                "Mingyue"=>StoryText.Get("TravelSheet.009"),
                "Liushui"=>StoryText.Get("TravelSheet.010"),
                _=>mark.sector!=6?StoryText.Get("TravelSheet.011"):
                    mark.centre.x< -192?StoryText.Get("TravelSheet.012"):
                    mark.centre.x< -131?StoryText.Get("TravelSheet.013"):
                    mark.centre.x<68?StoryText.Get("TravelSheet.014"):StoryText.Get("TravelSheet.015")
            };
            records.Add(mark.id,new Address{id=mark.id,name=mark.label,shortName=shortName,caption=caption,
                at=Local(mark.centre),arrival=mark.front,detail=i,group=mark.sector});
        }
        all=new Address[records.Count];
        int j=0;
        foreach(var item in records.Values)
        {
            if(item.detail>=0)
            {
                item.radius=atlas.details[item.detail].number>0?4.8f:6.3f;
                all[j++]=item;
                continue;
            }
            var alias=item.id=="TwinHalls"?"FieldHouse":item.id;
            if(item.id!="FieldHouse")item.cut=Resources.Load<Texture2D>("Stationery/Places/"+alias);
            if(!item.cut&&item.id!="FieldHouse")throw new InvalidOperationException("Unprinted portrait "+alias);
            item.radius=item.id switch {
                "FieldHouse" or "FieldTwo"=>19, "FlightGate" or "Jinsha" or "Qianjiang"=>24,
                "Swimming" or "EastGate" or "InkLake" or "TwinHalls"=>20, _=>16
            };
            all[j++]=item;
        }
        foreach(var road in lanes)road.mark=road.vertical?string.Join("\n",road.id.ToCharArray()):road.id;
        foreach(var p in all)entries.Add(p.id,p);
        for(int d=0;d<districts.Length;d++)
        {
            var area=districts[d];
            var contents=new List<string>(area.list);
            foreach(var site in atlas.details)if(site.sector==d)contents.Add(site.id);
            if(d==6)
            {
                // The first leaf indexes the gates and refectories. Numbered housing is
                // grouped by campus, rather than by the order the meshes were imported.
                var onFoot=contents.GetRange(area.list.Length,contents.Count-area.list.Length);
                string Order(string id)
                {
                    string[] stops={"Mingyue","Liushui","Graduate"};
                    if(Array.IndexOf(stops,id)>=0)return "0"+id;
                    var item=entries[id];
                    return (item.detail>=0 && atlas.details[item.detail].number>0 ? id[0] switch { 'Y'=>"1", 'J'=>"2", _=>"3" } : "4")+id;
                }
                onFoot.Sort((a,b)=>string.CompareOrdinal(Order(a),Order(b)));
                contents.RemoveRange(area.list.Length,onFoot.Count);
                contents.AddRange(onFoot);
            }
            area.items=new Address[contents.Count];
            Vector2 low=Vector2.positiveInfinity,high=Vector2.negativeInfinity;
            for(int k=0;k<contents.Count;k++)
            {
                var entry=entries[contents[k]];
                area.items[k]=entry;
                if(entry.group==0)entry.group=d;
                low=Vector2.Min(low,entry.at);
                high=Vector2.Max(high,entry.at);
            }
            area.centre=d==0?Mid:(high+low)*.5f;
            area.zoom=d==0?1:Min(maxZoom,Min(width/(high.x-low.x+29),height/(high.y-low.y+30)));
        }
        foreach(var p in all)if(p.group==0)throw new InvalidOperationException("Unlisted address "+p.id);
    }

    public void Home(int story,Vector3 player)
    {
        Switch(0);
        Current=story<districts[0].items.Length?Open.items[story]:story==11?Open.items[0]:Nearest(player);
        Zoom=factor=1;
        centre=target=Mid;
    }

    public Address Nearest(Vector3 p)
    {
        float gap=float.PositiveInfinity;
        Address nearest=null;
        Vector2 here=Local(p);
        foreach(var item in all)
        {
            float distance=(item.at-here).sqrMagnitude;
            if(distance<gap){nearest=item;gap=distance;}
        }
        return nearest;
    }

    public void Switch(int to)
    {
        District=(to+districts.Length)%districts.Length;
        if(Array.IndexOf(Open.items,Current)<0)Current=Open.items[0];
        factor=Open.zoom;
        target=Bounds(Open.centre,factor);
    }

    public void Choose(Address item,bool centreOn=false)
    {
        if(item==null)return;
        if(Array.IndexOf(Open.items,item)<0)Switch(item.group);
        Current=item;
        if(centreOn || item.detail>=0 && item.group==6 && factor<2.48f)
            Focus(item.at,Max(factor,3.35f));
        if(!Fits(item.at))target=Bounds(item.at,factor);
    }

    public void Row(int direction)
    {
        var choices=Open.items;
        int i=Array.IndexOf(choices,Current);
        Choose(choices[(i+direction+choices.Length)%choices.Length]);
    }

    public void Focus(Vector2 point,float power)
    {
        factor=Clamp(power,1,maxZoom);
        target=Bounds(point,factor);
    }

    Vector2 Bounds(Vector2 at,float zoom)
    {
        var radius=new Vector2(width,height)*(.5f*(1-1f/zoom));
        return Vector2.Min(Mid+radius,Vector2.Max(Mid-radius,at));
    }

    bool Fits(Vector2 at)
    {
        var spread=new Vector2(width,height)*(.42f/factor);
        return Abs(at.x-target.x)<=spread.x&&Abs(at.y-target.y)<=spread.y;
    }

    public void Wheel(Vector2 cursor,float delta)
    {
        if(Abs(delta)<.0001f)return;
        float ticks=Abs(delta)>=100?delta/120:delta;
        float next=Clamp(factor*Exp(.207f*Clamp(ticks,-5,5)),1,maxZoom);
        var anchor=Vector2.Scale(cursor-Pane.center,Up)*(width/Pane.width);
        target=Bounds(target+anchor*(1/factor-1/next),next);
        factor=next;
    }

    public void Pan(Vector2 delta)
    {
        centre=target=Bounds(centre-Vector2.Scale(delta,Up)/Metre,Zoom);
        factor=Zoom;
    }

    public void Animate(float dt)
    {
        float response=1-Exp(-dt*17);
        Zoom=Lerp(Zoom,factor,response);
        centre=Vector2.Lerp(centre,target,response);
        if(Abs(Zoom-factor)<.0002f)Zoom=factor;
        if((centre-target).sqrMagnitude<.00001f)centre=target;
    }

    public Vector2 Point(Vector2 p)=>Pane.center+Vector2.Scale(p-centre,Up)*Metre;
    public Vector2 Point(Vector3 p)=>Point(Local(p));
    public Rect Window=>new((centre.x-west)/width-.5f/Zoom,(centre.y-north)/height+1-.5f/Zoom,1/Zoom,1/Zoom);

    public Address Touch(Vector2 local)
    {
        if(!Pane.Contains(local))return null;
        float best=float.PositiveInfinity;
        Address pick=null;
        foreach(var item in all)
        {
            float d=(Point(item.at)-local).sqrMagnitude;
            float r=Max(item.detail>=0?7:14,Radius(item));
            if(d<=r*r&&d<best){best=d;pick=item;}
        }
        return pick;
    }

    public float Radius(Address item)=>item.radius*Min(2.55f,Pow(Zoom,.63f));
}
