using System;
using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;
using static UnityEngine.Mathf;
using Activity = ScutGuide.Stop;
using Building = ScutGuide.House;

public sealed partial class CampusVisit
{
    static readonly Rect FloorsTag=new(642,75,187,36), BulletinTag=new(842,75,205,36);
    static readonly Rect ActivityTag=new(642,120,405,39);
    static readonly Rect DirectoryBack=new(849,90,117,41), ActivityBack=new(406,481,192,49);
    static readonly Rect ActivityGo=new(620,481,247,49);
    static Rect DirectoryRow(int i) => new(312,172+i*52,656,46);
    Building lastBuilding;
    int lastStorey=-1;
    bool fromBulletin;
    Activity[] Events => sheet.guide.stops;
    string Progress => Data.completed.Count+" / "+Events.Length;

    void ResumeActivity()
    {
        activeEvent=sheet.guide==null || Data.accepted.Count==0 ? null :
            Array.Find(Events,a=>a.key==Data.accepted[^1]);
    }

    static string FloorId(Building b,int i) => b.id+"/"+(i+1);
    void FindActivity()
    {
        var b=room?.house;
        if (b!=null && !b.OnStair(Here))
        {
            int i=b.Floor(Here);
            if (lastBuilding!=b || lastStorey!=i)
            {
                lastBuilding=b;
                lastStorey=i;
                string key=FloorId(b,i);
                if (!Data.floors.Contains(key)) { Data.floors.Add(key); dirty=true; }
            }
        }
        float best=spec.reach*spec.reach;
        foreach (var a in Events)
        {
            if (room==null)
            {
                float d=(Here-a.Board).sqrMagnitude;
                if (d<best) { eventAt=a; best=d; }
            }
            else if (a.building==b && a.AtGoal(Here) && Data.accepted.Contains(a.key))
            {
                eventAt=a;
                return;
            }
        }
    }

    bool DirectoryRequest(Keyboard k,bool click)
    {
        if (sheet.guide==null || voyage.Busy) return false;
        var b=room?.house;
        if (b!=null && (k!=null && k.lKey.wasPressedThisFrame || click && ui.Over(FloorsTag)))
        {
            Turn(Page.Floors);
            choice=b.Floor(Here);
            return true;
        }
        if (b!=null && k!=null && (k.pageUpKey.wasPressedThisFrame || k.pageDownKey.wasPressedThisFrame))
        {
            bool up=k.pageUpKey.wasPressedThisFrame;
            int i=b.Floor(Here);
            if (!b.OnStair(Here) || (up ? Here.y>=b.Aim(i).y-.02f : Here.y<=b.Aim(i).y+.02f)) i+=up?1:-1;
            if ((uint)i<b.Count) SelectFloor(i);
            else Tell(up?"已到最高开放楼层":"这里是一楼");
            return true;
        }
        if (Events.Length>0 && (k!=null && k.kKey.wasPressedThisFrame || click && ui.Over(BulletinTag)))
        {
            Turn(Page.Activities);
            choice=Max(0,Array.IndexOf(Events,eventAt??activeEvent));
            return true;
        }
        if ((eventAt??activeEvent)!=null && (click && ui.Over(ActivityTag) || k!=null && k.qKey.wasPressedThisFrame))
        {
            ShowEvent(eventAt??activeEvent,false);
            return true;
        }
        return false;
    }

    void ShowEvent(Activity a,bool listed)
    {
        selectedEvent=a;
        incorrect=false;
        fromBulletin=listed;
        Turn(Page.Event);
    }

    void SelectFloor(int i)
    {
        var b=room.house;
        if (page!=Page.Walking) Turn(Page.Walking);
        supper.Stop();
        target=null;
        if (!trail.Aim(b.Aim(i))) { Tell(W.blocked); return; }
        Data.bearing=Repeat(room.angle,360);
        dirty=true;
        Tell("前往 "+(i+1)+"F  ·  "+b.names[i]);
    }

    void DirectoryInput(Keyboard k)
    {
        bool levels=page==Page.Floors;
        int count=levels?room.house.Count:Events.Length;
        if (ui.Hit(levels?ScutBack:DirectoryBack) || k!=null && (k.escapeKey.wasPressedThisFrame ||
            (levels?k.lKey:k.kKey).wasPressedThisFrame)) { Turn(Page.Walking); return; }
        int id=-1;
        if (k!=null)
        {
            if (k.upArrowKey.wasPressedThisFrame || k.wKey.wasPressedThisFrame) choice=(choice+count-1)%count;
            if (k.downArrowKey.wasPressedThisFrame || k.sKey.wasPressedThisFrame) choice=(choice+1)%count;
            if (k.enterKey.wasPressedThisFrame || k.eKey.wasPressedThisFrame) id=choice;
        }
        for (int i=0;i<count;i++)
            if (ui.Hit(levels?StoreyRow(i):DirectoryRow(i)) || k!=null && i<9 && k[(Key)((int)Key.Digit1+i)].wasPressedThisFrame) id=i;
        if (id<0) return;
        if (levels) SelectFloor(id);
        else ShowEvent(Events[id],true);
    }

    bool CanFinish(Activity a) => Data.accepted.Contains(a.key) && a.AtGoal(Here) && jump<=0;
    bool CanRead(Activity a) => eventAt==a && room==null && jump<=0;

    void EventInput(Keyboard k)
    {
        var a=selectedEvent;
        bool back=ui.Hit(ActivityBack) || k!=null && k.escapeKey.wasPressedThisFrame;
        bool submit=ui.Hit(ActivityGo) || k!=null && (k.enterKey.wasPressedThisFrame ||
                    k.eKey.wasPressedThisFrame || k.qKey.wasPressedThisFrame);
        if (back || submit && Data.completed.Contains(a.key))
        {
            Turn(fromBulletin?Page.Activities:Page.Walking);
            if (fromBulletin) choice=Array.IndexOf(Events,a);
            return;
        }
        if (CanFinish(a))
        {
            if (!CheckTicket(k,a)) return;
            submit=true;
        }
        if (!submit) return;
        supper.Stop();
        target=null;
        if (CanFinish(a))
        {
            trail.Cancel();
            Data.accepted.Remove(a.key);
            Data.completed.Add(a.key);
            ResumeActivity();
            dirty=true;
            sound.Pick(true);
            Turn(Page.ActivityDone);
            return;
        }
        bool accepted=Data.accepted.Contains(a.key);
        if (accepted || CanRead(a))
        {
            Data.accepted.Remove(a.key);
            Data.accepted.Add(a.key);
            activeEvent=a;
            dirty=true;
            Turn(Page.Walking);
            if (trail.Aim(a.Goal)) Tell(a.hint);
            else Tell(W.blocked);
            return;
        }
        Turn(Page.Walking);
        if (trail.Top(a.Approach(),out var first,true) && trail.Aim(first) ||
            trail.Top(a.Approach(true),out var second,true) && trail.Aim(second)) Tell("到海报前了解「"+a.heading+"」");
        else Tell(W.blocked);
    }

    void DirectoryHud()
    {
        var b=room?.house;
        if (b!=null) ui.Button(TouchDeck.Enabled?"楼层导览":"L   楼层导览",FloorsTag,ui.Over(FloorsTag),16);
        ui.Button((TouchDeck.Enabled?"":"K   ")+"校园活动    "+Progress,BulletinTag,ui.Over(BulletinTag),16);
        var a=eventAt??activeEvent;
        if (a==null) return;
        string verb=CanFinish(a)?"查看纸签":CanRead(a)?"阅读海报":"查看进度";
        ui.Button((TouchDeck.Enabled?"":"Q   ")+verb+"    ·    "+a.title,ActivityTag,eventAt!=null,16);
    }

    string DirectoryHint()
    {
        if (sheet.guide==null || voyage.Riding) return null;
        var b=room?.house;
        if (eventAt!=null && CanFinish(eventAt)) return "找到纸签了，看看周围，再回答一个问题。";
        if (activeEvent!=null && !trail.Moving && b==activeEvent.building) return activeEvent.hint;
        if (b==null) return null;
        if (b.OnStair(Here)) return "在休息平台转身，沿另一段楼梯继续走";
        int i=b.Floor(Here);
        var head=(i+1)+"F    "+b.names[i];
        if (b.Count>1 && (Here-b.OnFlight(0,b.heights[i],0)).sqrMagnitude<12)
            head+=i==0?"    ·    左侧上楼":i+1==b.Count?"    ·    右侧下楼":"    ·    左侧上楼，右侧下楼";
        return head;
    }

    void DirectoryPage()
    {
        if (page==Page.Floors) { ScutFloorPage(); return; }
        ui.Dim();
        ui.Tab(new Rect(275,60,730,594),PaperWhite);
        ui.Box(new Rect(275,60,10,594),Seal);
        ui.Text(sheet.title+"  ·  校园活动     "+Progress,new Rect(313,81,518,54),26,Navy,TextAnchor.MiddleLeft);
        ui.Button("返回",DirectoryBack,false,17);
        ui.Box(new Rect(313,149,652,2),Rule);
        for (int i=0;i<Events.Length;i++)
        {
            Rect r=DirectoryRow(i);
            var a=Events[i];
            bool focus=i==choice, hover=ui.Over(r);
            ui.Box(r,focus?Navy:hover?Wheat:Alpha(Wheat,.35f));
            ui.Box(new Rect(r.x,r.y,5,r.height),focus?Gold:Fawn);
            string name=a.heading+"    ·    "+a.title;
            string state=Data.completed.Contains(a.key)?"已完成":Data.accepted.Contains(a.key)?"进行中":"找海报";
            ui.Text((i+1).ToString(),new Rect(r.x+9,r.y,54,r.height),17,focus?Gold:Rust);
            ui.Text(name,new Rect(r.x+72,r.y,466,r.height),18,focus?PaperWhite:Navy,TextAnchor.MiddleLeft);
            ui.Text(state,new Rect(r.xMax-112,r.y,108,r.height),16,focus?Gold:Teal);
        }
        ui.Text("先读海报，再按线索找到活动地点。完成后可重读小记。",new Rect(313,594,652,40),16,Rust);
    }

    void EventPage()
    {
        var a=selectedEvent;
        if (CanFinish(a)) { TicketPage(a); return; }
        bool done=Data.completed.Contains(a.key), accepted=Data.accepted.Contains(a.key);
        bool here=CanRead(a);
        string action=done?"合上小记":accepted?"继续前往":here?"参加并前往":"步行去海报前";
        string line=done?a.body:accepted || here?a.hint:"在「"+a.place.title+"」附近找一块双面活动立牌，靠近后读一读海报。";
        ui.Dim();
        ui.Tab(new Rect(293,128,694,464),PaperWhite);
        ui.Box(new Rect(293,128,10,464),done?Seal:Teal);
        ui.Text(sheet.title+"    /    "+a.heading,new Rect(345,162,427,40),19,Teal,TextAnchor.MiddleLeft);
        ui.Text(done?"已完成   "+Progress:accepted?"进行中":"社团活动",new Rect(767,162,165,40),17,Seal,TextAnchor.MiddleRight);
        ui.Text(a.title,new Rect(345,214,560,53),30,Navy,TextAnchor.MiddleLeft);
        ui.Box(new Rect(345,283,587,2),Rule);
        CampusStampBook.Write(ui,line,new Rect(345,306,587,38),25,21);
        if (accepted || done || here) ui.Text(a.building.site.title+"  ·  "+a.floor+"F    "+a.building.names[a.floor-1],new Rect(345,405,587,43),16,Rust,TextAnchor.MiddleLeft);
        if (!done) ui.Button(fromBulletin?"返回列表":"稍后再来",ActivityBack);
        ui.Button(action,done?ActivityBack:ActivityGo,true);
    }
}
