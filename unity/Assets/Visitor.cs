using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using Location=CampusAtlas.Place;

/// <summary>Exterior signage, room hinges and small works handled separately from story puzzles.</summary>
public sealed partial class Campus
{
    public sealed class Interior
    {
        public readonly Location info;
        public readonly int slot;
        readonly Transform lid,back,item,leftTray,rightTray,takeUp,entryFlap;
        float lifted;
        readonly Transform[] beads,strings;
        readonly Vector3[] zero;
        readonly Quaternion winding;
        int clicks;
        readonly Quaternion closed,standing,home;
        readonly Vector3 rest;
        float raised;
        float rotation;
        bool discovered;
        public float Openness=>raised;
        public Vector3 Object=>item?item.position:info.Interior;

        public Interior(PaperModel art, Location place,int index)
        {
            info=place;
            slot=index;
            if(info.angle!=0)lid=art.Part("Reveal");
            if(!art.Find("UpperFold",out back))art.Find("Counterfold",out back);
            art.Find("Exhibit",out item);
            art.Find("PanLeft",out leftTray);
            art.Find("AccessFlap",out entryFlap);
            art.Find("PanRight",out rightTray);
            if(art.Find("ReturnSpool",out takeUp))winding=takeUp.localRotation;
            if(place.id=="Chulan")
            {
                strings=new Transform[7];
                for(int j=0;j<strings.Length;j++)strings[j]=art.Part($"String{j}");
                Label(art.Part("MerchantName"),StoryText.Get("Visitor.001"),0,0,-.016f,.438f,Red);
                Label(art.Part("TaozhuSign"),StoryText.Get("Visitor.002"),0,0,-.008f,.223f,Gold);
            }
            if(place.id=="Economy")
            {
                beads=new Transform[9];
                zero=new Vector3[beads.Length];
                for(int i=0;i<beads.Length;i++)
                {
                    beads[i]=art.Part($"Bead{i}");
                    zero[i]=beads[i].localPosition;
                    if((i&1)==1)beads[i].localPosition=zero[i]+Vector3.up*.092f;
                }
            }
            if(lid)closed=lid.localRotation;
            if(back)standing=back.localRotation;
            if(item){home=item.localRotation;rest=item.localPosition;}
            if(!string.IsNullOrEmpty(info.label)&&info.signWidth>.1f)
            {
                bool mounted=art.Find("Sign",out var anchor);
                Vector3 p=mounted?V():place.sign;
                float body=Min(.345f,info.signWidth/Max(1,info.label.Length)*.86f);
                Label(mounted?anchor:art.transform,info.label,p.x,p.y,p.z-.009f,body,Cream);
            }
            if(art.Find("DedicationEast",out var east))
            {
                Label(east,StoryText.Get("Visitor.003"),0,0,-.035f,.42f,Ink);
                Label(art.Part("DedicationWest"),StoryText.Get("Visitor.004"),0,0,-.035f,.496f,Ink);
            }
            if(art.Find("FacultyName",out var nameplate))
                Label(nameplate,StoryText.Get("Visitor.005"),0,0,-.011f,.378f,Cream);
            if(!string.IsNullOrEmpty(info.verticalText)&&art.Find("VerticalSign",out var tower))
            {
                float span=info.verticalHeight/info.verticalText.Length;
                for(int j=0;j<info.verticalText.Length;j++)
                    Label(tower,info.verticalText[j].ToString(),0,(info.verticalText.Length*.5f-j-.5f)*span,-.008f,Min(.657f,span*.91f),Gold);
            }
        }

        public bool Reachable(Vector3 at)
        {
            var d=at-info.Interior;
            var near=at-Object;
            return Abs(d.y)<1.19f&&(d.x*d.x+d.z*d.z<3.56f||near.x*near.x+near.z*near.z<2.98f&&Abs(near.y)<2.74f);
        }

        public void Play()
        {
            if(rotation>0)return;
            clicks=(clicks+1)%(info.id=="Business"?5:8);
            rotation=1;
        }

        public void Set(Vector3 owner,Vector3 other,float dt,bool visited)
        {
            bool nearby=(owner-info.origin).sqrMagnitude<1369||(other-info.origin).sqrMagnitude<1369;
            if(entryFlap&&(nearby||lifted>0))
            {
                Vector3 at=entryFlap.position;
                float Clearance(Vector3 p)
                {
                    Vector3 v=p-at;
                    return SmoothStep(1,0,InverseLerp(1.3f,2.94f,Abs(v.x)))*
                        SmoothStep(0,1,InverseLerp(-.636f,.839f,v.z))*SmoothStep(1,0,InverseLerp(3.42f,5.57f,v.z));
                }
                float lift=Max(Clearance(owner),Clearance(other));
                if(dt>=1||lifted!=lift)
                {
                    lifted=dt>=1?lift:MoveTowards(lifted,lift,dt*3.94f);
                    entryFlap.localRotation=Quaternion.Euler(94*SmoothStep(0,1,lifted),0,0);
                }
            }
            if(!nearby&&raised==0&&rotation==0){discovered=visited;return;}
            if(lid)
            {
                float amount=Max(info.OpenAmount(owner),info.OpenAmount(other));
                if(dt>=1||amount!=raised)
                {
                    raised=dt>=1?amount:MoveTowards(raised,amount,dt*(amount>raised?1.94f:1.49f));
                    float t=SmoothStep(0,1,raised);
                    float angle=t*info.angle;
                    lid.localRotation=closed*Quaternion.AngleAxis(angle,Vector3.right);
                    if(back)back.localRotation=standing*Quaternion.AngleAxis(-angle,Vector3.right);
                }
            }
            if(!item)return;
            if(visited&&!discovered&&dt<1)Play();
            discovered=visited;
            if(rotation<=0)return;
            rotation=Max(0,rotation-dt*(info.id=="YouthSquare"?.282f:.823f));
            if(info.id=="YouthSquare")
            {
                float u=1-rotation;
                float t=SmoothStep(0,1,u);
                float a=2*PI*t;
                float arcHeight=Sin(PI*t);
                float drift=3.8f*Sin(a);
                var p=V(drift,3.8f*arcHeight,2.11f*(1-Cos(a)));
                var facing=Quaternion.Euler(-28*Cos(PI*t),90-a*Rad2Deg,25*Sin(a));
                item.localPosition=rest+p;
                item.localRotation=Quaternion.Slerp(home,facing,SmoothStep(0,1,Clamp01(arcHeight*4)));
                return;
            }
            if(strings!=null)
            {
                for(int i=0;i<strings.Length;i++)
                {
                    float time=1-rotation-i*.074f;
                    float bend=time<0?0:18*Exp(-time*8)*Sin(time*116)*SmoothStep(0,1,rotation*4);
                    var s=strings[i];
                    s.localPosition=V((i-3)*.053f,.00094f*bend);
                    s.localRotation=Quaternion.AngleAxis(.106f*bend,Vector3.forward);
                }
                return;
            }
            if(beads!=null)
            {
                for(int i=0;i<beads.Length;i++)
                {
                    float run=SmoothStep(0,1,Clamp01(3.27f*(1-rotation)-i*.246f));
                    if(((i+clicks)&1)==0)run=1-run;
                    beads[i].localPosition=zero[i]+Vector3.up*(.092f*run);
                }
                return;
            }
            if(info.id=="Business")
            {
                item.localRotation=home*Quaternion.AngleAxis(72*(clicks-SmoothStep(0,1,rotation)),Vector3.up);
                return;
            }
            float arc=Sin(PI*rotation),swing=Sin(PI*rotation*4)*arc;
            bool reel=info.id is "ForeignLanguages" or "NorthGate" or "Computing" or "Digital" or "Humanities" or "Jinsha" or "Conference";
            float spin=reel?360*SmoothStep(0,1,1-rotation):22*arc+19*swing;
            if(info.id=="MoonBay")spin=45*(clicks-SmoothStep(0,1,rotation));
            if(info.id=="FieldTwo")
                spin=-360*SmoothStep(1,0,rotation)-45*(clicks-SmoothStep(0,1,rotation));
            if(info.id is "SouthSports" or "EastGate")
            {
                float turn=SmoothStep(1,0,rotation);
                if((clicks&1)==0)turn=1-turn;
                item.localRotation=home*Quaternion.AngleAxis(173*turn,Vector3.right);
                return;
            }
            if(info.id=="NorthSports")
            {
                float yaw=45*(clicks-SmoothStep(0,1,rotation))+43*arc+13*swing;
                item.localRotation=home*Quaternion.AngleAxis(yaw,Vector3.up);
                return;
            }
            if(info.id=="TeachingF")
            {
                spin=10*Sin(PI*rotation*3)*arc;
                if(leftTray)leftTray.localRotation=Quaternion.AngleAxis(-spin,Vector3.forward);
                if(rightTray)rightTray.localRotation=Quaternion.AngleAxis(-spin,Vector3.forward);
            }
            if(info.id is "TeachingD" or "TeachingE")spin=(info.id=="TeachingD"?90:45)*(clicks-SmoothStep(0,1,rotation));
            item.localRotation=home*Quaternion.AngleAxis(spin,Vector3.forward);
            if(takeUp)takeUp.localRotation=winding*Quaternion.AngleAxis(spin,Vector3.forward);
            float floatUp=info.id is "TeachingA" or "Design" or "TeachingE"?.44f*arc:0;
            item.localPosition=rest+Vector3.up*floatUp;
        }
    }

    public readonly List<Interior> interiors=new();
    public Interior Neighbour(Vector3 p)
    {
        Interior best=null;
        var atlas=CampusAtlas.Current;
        float range=Min(8,Vector3.Distance(atlas.centres[atlas.Nearest(p)],p)-2.13f);
        foreach(var room in interiors)
        {
            var q=room.info;
            float dist=Max(Abs(q.origin.x-p.x)-q.width*.5f,Abs(q.origin.z-p.z)-q.depth*.5f);
            if(dist>=range)continue;
            best=room;
            range=dist;
        }
        return best;
    }

    public Interior RoomAt(Vector3 p)
    {
        Interior found=null;
        float best=0;
        foreach(var room in interiors)
        {
            float weight=room.info.OpenAmount(p);
            if(weight<=best)continue;
            best=weight;
            found=room;
        }
        return found;
    }

    public Interior ExhibitAt(Vector3 p)
    {
        foreach(var room in interiors)
            if(room.Reachable(p))return room;
        return null;
    }

    void InstallDoors(PaperModel scenery)
    {
        var atlas=CampusAtlas.Current;
        for(int j=0;j<atlas.places.Length;j++)
        {
            var place=atlas.places[j];
            if(!models.TryGetValue(place.id,out var model))continue;
            if((model.transform.position-place.origin).sqrMagnitude>.001f)
                throw new InvalidOperationException($"Location mismatch at {place.id}");
            interiors.Add(new Interior(model,place,j));
        }
        for(int i=0;i<atlas.side.Length+atlas.road.Length;i++)
        {
            if(!scenery.Find($"Street{i}",out var blade))continue;
            var name=i<atlas.road.Length?atlas.road[i].name:atlas.side[i-atlas.road.Length].name;
            Label(blade,name,0,2.055f,-.174f,.309f,Cream);
            var reverse=Group(blade,0,2.055f,-.039f);
            reverse.localRotation=Quaternion.Euler(0,180,0);
            Label(reverse,name,0,0,-.012f,.309f,Blue);
        }
    }
}

public partial class Letter
{
    Campus.Interior visit,neighbour;
    Campus.Interior exhibit;
    void ShowHalls(float dt)
    {
        foreach(var place in campus.interiors)
            place.Set(P,paired?other.pos:P,dt,(mail.visits&(1L<<place.slot))!=0);
        visit=campus.RoomAt(P);
        neighbour=campus.Neighbour(P);
        exhibit=campus.ExhibitAt(P);
    }

    bool LookInside()
    {
        var room=campus.ExhibitAt(P);
        if(room==null)return false;
        long stamp=1L<<room.slot;
        bool first=(mail.visits&stamp)==0;
        room.Play();
        mail.visits|=stamp;
        Say(room.info.note);
        PaperAction(turnLeaf);
        if(first)Save();
        return true;
    }

    void VisitView(ref Vector3 view,ref Vector3 offset)
    {
        if(visit==null)
        {
            if(neighbour?.info.id=="Chulan")
            {
                // Look through the circular opening, then pivot alongside the strings.
                var door=neighbour.info.Threshold;
                var dMoon=P-door;
                float through=SmoothStep(1,0,InverseLerp(.47f,1.49f,Abs(dMoon.x)))*
                    SmoothStep(0,1,InverseLerp(-2.17f,-.11f,dMoon.z))*
                    SmoothStep(1,0,InverseLerp(4.2f,6.4f,dMoon.z));
                float across=SmoothStep(0,1,InverseLerp(1.413f,3.62f,dMoon.z));
                var sight=P+V(.78f*across-.364f*dMoon.x,.913f,.657f-.57f*across);
                var line=V(-.6f*dMoon.x-.959f*across,.794f,-5.44f);
                view=Vector3.Lerp(view,sight,through);
                offset=Vector3.Lerp(offset,line,through);
                return;
            }
            if(neighbour?.info.id=="EastGate")
            {
                Vector3 dGate=P-neighbour.info.origin;
                float align=SmoothStep(1,0,InverseLerp(4,9,Abs(dGate.x)))*
                    SmoothStep(1,0,InverseLerp(2.68f,5.81f,Abs(dGate.z)));
                view=Vector3.Lerp(view,P+V(.97f,1.249f,-dGate.z*.27f),align);
                offset=Vector3.Lerp(offset,V(-6.591f,2.081f,-1.473f),align);
                return;
            }
            if(neighbour==null||neighbour.info.angle<=0)return;
            var spot=neighbour.info;
            var distance=spot.Threshold-P;
            if(distance.z<0||Abs(distance.x)>6)return;
            float reveal=(1-SmoothStep(0,1,InverseLerp(2,6,Abs(distance.x))))*
                SmoothStep(0,1,InverseLerp(1,3.9f,distance.z))*(1-SmoothStep(0,1,InverseLerp(6,11,distance.z)));
            view=Vector3.Lerp(view,P+V(distance.x*.27f,1.78f,1.64f),reveal);
            float aisle=InverseLerp(.6f,2.23f,spot.depth*.5f+spot.door.z);
            offset=Vector3.Lerp(offset,V(-.581f,3.13f-1.19f*aisle,-7.178f),reveal);
            return;
        }
        var place=visit.info;
        float amount=place.OpenAmount(P);
        float upstairs=Clamp01((P.y-place.visit.y)/CampusScale.Read.storey);
        Vector3 d=P-place.origin;
        Vector3 towards=visit.Object-P;
        float close=SmoothStep(1,0,InverseLerp(2.5f,4.42f,towards.magnitude));
        Vector3 lookAt=P+V(Clamp(towards.x,-2,2)*.331f*close,.874f+.37f*upstairs,.36f);
        Vector3 arm=V(-.72f-.114f*d.x,2.45f+upstairs*.92f,-4.993f-.7f*upstairs);
        view=Vector3.Lerp(view,lookAt,amount);
        offset=Vector3.Lerp(offset,arm,amount);
    }
}
