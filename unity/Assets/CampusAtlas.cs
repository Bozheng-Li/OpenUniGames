using System;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

/// <summary>Shared geography. Example: CampusAtlas.Current.site[(int)Landmark.Library].Entrance.</summary>
[Serializable]
public sealed class CampusAtlas
{
    public enum Landmark { FlightGate, Assembly, InkLake, FlowerClock, TeachingB, PigeonCourt, SunField, FieldHouse, GinkgoWalk, Innovation, Library }
    [Serializable]
    public sealed class Site
    {
        public string id;
        public Vector3 origin, stop, entry, door, room, volume, letter, disc;
        public Vector3[] margin;
        public int season;
        public float yaw;
        public Vector3 Orient(Vector3 p)=>yaw==0?p:Quaternion.Euler(0,yaw,0)*p;
        public Vector3 Local(Vector3 world)=>yaw==0?world-origin:Quaternion.Euler(0,-yaw,0)*(world-origin);
        public Vector3 At(Vector3 local)=>origin+Orient(local);
        public Vector3 Entrance => origin + door;
        public Vector3 Waypoint => origin + stop;
        public float RoomWeight(Vector3 p)
        {
            if (volume.y <= 0) return 0;
            var d = p - origin - room;
            return SmoothStep(1, 0, Clamp01(Max(Abs(d.x)-volume.x, Abs(d.z)-volume.z)/volume.y));
        }
    }

    [Serializable]
    public sealed class Pathway
    {
        public float width;
        public string name,grade;
        public Vector3[] points;
    }

    [Serializable]
    public sealed class Shortcut
    {
        public int start,end;
        public Vector3[] via;
    }

    [Serializable]
    public sealed class Road
    {
        public Vector3 centre, axis;
        public string name;
        public Vector3[] points,lead,link;
        public int Bank {get;private set;}
        public float width, length,channel;
        public int[] fold;
        public Crease.Link[] coupling;
        public int patch;
        public float notch;
        public float Span { get; private set; }
        public Vector3 Side => V(axis.z,0,-axis.x);
        public Vector3 Start => centre - axis * (Span * .5f);
        public Vector3 End => centre + axis * (Span * .5f);
        public Vector3 Repair => Start - axis * (notch+.565f);
        public void Check()
        {
            if (points == null || points.Length < 2 || length <= 0 || width < 3 || channel<3 || axis.sqrMagnitude < .99f || fold == null)
                throw new FormatException("Incomplete campus route");
            if(coupling==null||patch is <0 or >3||fold.Length is <2 or >4)
                throw new FormatException("Invalid paper linkage");
            foreach(var link in coupling)
                if(link.driver<0||link.driver>=link.follower||link.follower>=fold.Length||Abs(link.sign)!=1)
                    throw new FormatException("Invalid joint orientation");
            axis.Normalize();
            lead??=Array.Empty<Vector3>();
            link??=Array.Empty<Vector3>();
            Bank=-1;
            for(int i=0;i<points.Length-1;++i)
            {
                var a=points[i]-centre;
                var b=points[i+1]-centre;
                if(Vector3.Dot(a,axis)>0||Vector3.Dot(b,axis)<0)continue;
                if(Abs(Vector3.Dot(a,Side))>.127f||Abs(Vector3.Dot(b,Side))>.127f)continue;
                Bank=i;
                break;
            }
            if(Bank<0)throw new FormatException("Missing landing at "+centre);
            Span = 0;
            float height = 0;
            foreach (var pitch in fold)
            {
                Span += length * Cos(pitch * PI / 4);
                height += length * Sin(pitch * PI / 4);
            }
            if (Abs(height) > .001f || Span < 1) throw new FormatException("Inconsistent landing height");
        }
    }

    [Serializable]
    public sealed class Track
    {
        public float straight, radius, lane, arena;
        public float blade,brace,chord,stations;
        public Vector3 court,annex,primaryRadius,secondaryRadius;
        public Vector3[] hallPath;
        public bool DoubleHall=>blade>0;
        public bool north;
        Vector3 Local(Vector3 point)=>north?V(point.z,point.y,-point.x):point;
        Vector3 World(Vector3 point)=>north?V(-point.z,point.y,point.x):point;
        public float Lap => 2 * (straight + PI * radius);

        public Vector3 At(float fraction,float offset=0)=>World(Course(fraction,offset));
        Vector3 Course(float fraction, float lane)
        {
            float r = radius + lane;
            float arc = PI*r, half = straight/2;
            float d = Repeat(fraction,1)*2*(straight+arc);
            if (d <= half) return V(d,0,-r);
            d -= half;
            if (d <= arc) return V(half+r*Sin(d/r),0,-r*Cos(d/r));
            d -= arc;
            if (d <= straight) return V(half-d,0,r);
            d -= straight;
            if (d <= arc) return V(-half-r*Sin(d/r),0,r*Cos(d/r));
            return V(d-arc-half,0,-r);
        }
        public float Fraction(Vector3 point)
        {
            point=Local(point);
            float half=straight*.5f;
            float metres;
            if(point.x>half)
                metres=half+Atan2(point.x-half,-point.z)*radius;
            else if(point.x< -half)
                metres=half+PI*radius+straight+Atan2(-point.x-half,point.z)*radius;
            else metres=point.z>=0?Lap*.5f-point.x:point.x;
            return Repeat(metres/Lap,1);
        }

        public Vector3 Forward(float fraction)=>(At(fraction+.001f)-At(fraction-.001f)).normalized;

        public float Deviation(Vector3 p)
        {
            p=Local(p);
            float dx = Max(Abs(p.x)-straight/2, 0);
            return Sqrt(dx*dx+p.z*p.z)-radius;
        }
    }

    [Serializable]
    public sealed class Place
    {
        public string id,label,verticalText,note;
        public string @object;
        public float width,depth,angle,signWidth,verticalHeight;
        public int floors;
        public Vector3 origin,sign,visit,door,approach;
        public string[] features;
        public Vector3 Front=>origin+approach;
        public Vector3 Threshold=>origin+door;
        public Vector3 Interior=>origin+visit;

        public float OpenAmount(Vector3 p)
        {
            if(angle==0)return 0;
            Vector3 q=p-origin;
            // The building may wrap a court. Only the reception hall has a moving lid.
            bool residence=id is "Jinsha" or "Qianjiang";
            float widthRoom=residence?6.82f:width*.5f;
            float front=residence?door.z:Min(door.z,-depth*.5f);
            float back=residence?8.761f:depth*.5f;
            float overhang=Max(Abs(q.x)-widthRoom,Max(front-q.z,q.z-back));
            float doorway=Abs(q.x-door.x);
            float room=1-SmoothStep(0,1,InverseLerp(-.46f,1.41f,overhang));
            float enter=1-SmoothStep(0,1,InverseLerp(.75f,2.31f,Max(door.z-q.z,q.z-back)));
            float aisle=1-SmoothStep(0,1,InverseLerp(.87f,3.18f,doorway));
            return Max(room,enter*aisle);
        }
    }

    [Serializable]
    public sealed class Detail
    {
        public string id,label;
        public Vector3 centre,front;
        public float width,depth;
        public int sector,number;
    }
    [Serializable]
    public sealed class Water
    {
        public string id;
        public Vector3[] bank;
    }
    public Water[] waters;
    public Detail[] details;
    public Place[] places;
    public Site[] site,support;
    public Road[] road;
    public Pathway[] side;
    public Shortcut[] shortcuts;
    public int[] echo;
    public Track track;
    public int[] shards;
    public Vector3[] boundary,pond,ginkgo,motto;
    public int edition;
    [NonSerialized] public Vector3[] centres;
    static CampusAtlas loaded,editionTwo,editionThree;
    public static CampusAtlas Second=>editionTwo??=Read("WanderingAtlas");
    public static void Open(string name)
    {
        loaded = Read();
    }
    public static CampusAtlas Current => loaded ??= Read();

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    static void Release() => loaded = editionTwo = editionThree = null;

    static CampusAtlas Read(string resource="CampusAtlas")
    {
        var data = JsonUtility.FromJson<CampusAtlas>(Resources.Load<TextAsset>(resource).text);
        if (data.echo.Length!=10||data.side.Length==0||data.shortcuts.Length!=2||data.site.Length != 11 || data.road.Length != 11 || data.shards.Length != 4 || data.boundary.Length < 3 || data.ginkgo.Length != 5 || data.motto.Length != 4)
            throw new FormatException("Incomplete campus atlas");
        data.places??=Array.Empty<Place>();
        data.details??=Array.Empty<Detail>();
        data.waters??=Array.Empty<Water>();
        data.centres = new Vector3[data.site.Length];
        for (int i=0; i<data.site.Length; ++i)
        {
            if (data.site[i].id != ((Landmark)i).ToString()) throw new FormatException("Unknown campus bookmark");
            data.road[i].Check();
            data.centres[i] = data.site[i].origin;
        }
        foreach(var pt in data.pond)
        {
            data.shoreX=Max(data.shoreX,Abs(pt.x));
            data.shoreZ=Max(data.shoreZ,Abs(pt.z));
        }
        return data;
    }

    float shoreX,shoreZ;

    public bool Contains(Vector3 p)=>Inside(p,boundary);
    public bool Wet(Vector3 p)
    {
        var d=p-centres[(int)Landmark.InkLake];
        return Abs(d.x)<=shoreX&&Abs(d.z)<=shoreZ&&Inside(d,pond);
    }

    // Both travellers use the same landing, surveyed water polygon and dry deck.
    // The story opens the pontoon after sailing. The lantern walk starts with it open.
    internal bool Pontoon(Vector3 p,out float height)
    {
        var d=p-centres[(int)Landmark.InkLake];
        height=.252f;
        return Abs(d.x)<=1.153f&&Abs(d.z)<3.582f;
    }

    internal bool Shoreline(Vector3 p,bool deck,ref float height)
    {
        if(deck)return true;
        if(Wet(p))return false;
        var d=p-centres[(int)Landmark.InkLake];
        if(Abs(d.x)<7.66f&&Abs(d.z)<4.87f)
            height=Abs(d.x)<1.4f&&Abs(d.z)>3.167f?.218f:.098f;
        return true;
    }
    static bool Inside(Vector3 p,Vector3[] boundary)
    {
        bool inside = false;
        var a = boundary[^1];
        foreach (var b in boundary)
        {
            if ((a.z > p.z) != (b.z > p.z) && p.x < a.x+(p.z-a.z)*(b.x-a.x)/(b.z-a.z)) inside = !inside;
            a = b;
        }
        return inside;
    }

    public int Nearest(Vector3 p)
    {
        int best = 0;
        float distance = float.MaxValue;
        for (int i=0; i<centres.Length; ++i)
        {
            float metric = (p-centres[i]).sqrMagnitude;
            if (metric >= distance) continue;
            best = i;
            distance = metric;
        }
        return best;
    }

    public Vector3 Leaf(int index) => centres[8] + ginkgo[index];
    public Vector3 Runner(float progress) => centres[7] + track.At(progress / 8f);
    public bool AtSlit(Vector3 position)
    {
        var d = position - site[0].room - centres[0];
        return Abs(d.z)<.39f && Abs(d.x)<.36f;
    }

    static readonly Vector3[] Former = { V(), V(0,0,18), V(0,0,36), V(0,0,54), V(18,0,54),
        V(36,0,54), V(36,0,72), V(36,0,90), V(18,0,90), V(0,0,90), V(0,0,72) };

    public Vector3 Migrate(Vector3 p,int sourceEdition=0)
    {
        if(sourceEdition>=edition)return p;
        if(sourceEdition==3)
        {
            var old=editionThree??=Read("AlbumThree");
            foreach(var building in old.places)
            {
                var q=p-building.origin;
                if(Abs(q.x)>building.width*.5f+.83f || Abs(q.z)>building.depth*.5f+2.24f)continue;
                foreach(var next in places)
                    if(next.id==building.id)return next.origin+q;
            }
            Vector3 offset=p-old.centres[2];
            if(Abs(offset.x)<9.18f&&Abs(offset.z)<5.68f)return centres[2]+offset;
            for(int i=0;i<old.road.Length;i++)
            {
                var route=old.road[i];
                if(route.centre==road[i].centre)continue;
                var d=p-route.centre;
                if(Abs(Vector3.Dot(d,route.axis))<=route.Span*.5f+1.86f &&
                   Abs(Vector3.Dot(d,route.Side))<=route.channel*.5f)return road[i].centre+d;
            }
            return p;
        }
        if(sourceEdition==2)return Transfer(p,Second);
        return MigrateOriginal(p);
    }

    Vector3 Transfer(Vector3 p,CampusAtlas previous)
    {
        // Anchors are ordered by distance to the actual fold, not by nearest classroom.
        for(int i=0;i<road.Length;i++)
        {
            var old=previous.road[i];
            Vector3 from=p-old.centre;
            float longway=Vector3.Dot(from,old.axis),across=Vector3.Dot(from,old.Side);
            if(Abs(longway)>old.Span*.5f+1.62f||Abs(across)>old.channel*.5f)continue;
            var next=road[i];
            return next.centre+next.axis*(longway*next.Span/old.Span)+next.Side*across+Vector3.up*p.y;
        }
        int k=previous.Nearest(p);
        var delta=p-previous.centres[k];
        if(k==7&&Abs(previous.track.Deviation(delta))<1.46f)
        {
            float lap=previous.track.Fraction(delta);
            return centres[k]+track.At(lap,previous.track.Deviation(delta));
        }
        if(k==7&&delta.z>7)
        {
            if(track.DoubleHall&&delta.x< -5.6f)
                delta+=track.annex-(previous.site[k].room+V(-9.611f,0,2.166f));
            else delta+=site[k].room-previous.site[k].room;
        }
        if(k==9&&Max(Abs(delta.x),Abs(delta.z-4.4f))<=9.54f)
            return site[k].At(previous.site[k].Local(p));
        if(k==4&&delta.y>1.62f)delta.y+=site[k].stop.y-previous.site[k].stop.y;
        if(Max(Abs(delta.x),Abs(delta.z))<=8.6f||k==7)return centres[k]+delta;
        float best=float.MaxValue;
        Vector3 target=site[k].Waypoint;
        for(int j=0;j<road.Length;j++)
        {
            var old=previous.road[j].points;
            for(int n=1;n<old.Length;n++)
            {
                Vector3 line=old[n]-old[n-1];
                float t=Clamp01(Vector3.Dot(p-old[n-1],line)/Max(.001f,line.sqrMagnitude));
                var q=old[n-1]+line*t;
                float score=(q-p).sqrMagnitude;
                if(score>=best)continue;
                best=score;
                target=PointAlong(road[j].points,ProgressAlong(old,n,t));
            }
        }
        return target;
    }

    static float ProgressAlong(Vector3[] points,int edge,float t)
    {
        float before=0,total=0;
        for(int i=1;i<points.Length;i++)
        {
            float d=Vector3.Distance(points[i-1],points[i]);
            if(i<=edge)before+=d*(i==edge?t:1);
            total+=d;
        }
        return before/Max(.001f,total);
    }

    static Vector3 PointAlong(Vector3[] points,float portion)
    {
        float left=0;
        for(int i=1;i<points.Length;i++)left+=Vector3.Distance(points[i-1],points[i]);
        left*=portion;
        for(int i=1;i<points.Length;i++)
        {
            float d=Vector3.Distance(points[i-1],points[i]);
            if(left<=d)return Vector3.Lerp(points[i-1],points[i],left/Max(.001f,d));
            left-=d;
        }
        return points[^1];
    }

    Vector3 MigrateOriginal(Vector3 p)
    {
        int nearest = 0;
        for (int k=1;k<Former.Length;k++)
            if ((p-Former[k]).sqrMagnitude < (p-Former[nearest]).sqrMagnitude) nearest=k;
        var local=p-Former[nearest];
        if (Max(Abs(local.x),Abs(local.z)) < 6)
        {
            if (nearest == 8) local.x = -local.x;
            if (nearest == 9) local=site[9].Orient(local);
            if (nearest == 7 && local.sqrMagnitude > 5) local=track.At(Repeat(Atan2(local.z,local.x)/(2*PI)+.25f,1));
            return centres[nearest]+local;
        }
        for(int k=0;k<Former.Length;k++)
        {
            var axis=(Former[Campus.End(k)]-Former[k]).normalized;
            var vector=p-Former[k];
            float z=Vector3.Dot(vector,axis);
            float x=Vector3.Dot(vector,V(axis.z,0,-axis.x));
            if(z<5.9f||z>12.1f||Abs(x)>1.6f)continue;
            var route=road[k];
            return route.centre+route.axis*(z-9)+route.Side*x;
        }
        return site[nearest].Waypoint;
    }
}
