using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static ExploreJournal;
using Platform=ScutGuide.Platform;

public sealed partial class CampusVisit
{
    static readonly Rect ScutShuttleBack=new(975,92,106,42), ScutShuttleGo=new(829,540,252,50);
    static Rect ScutStopRow(int i)=>new(635,174+69*i,446,59);
    Platform[] ScutPlatforms=>sheet.guide.platforms;
    Platform scutBoarding, scutNearestStop;
    float scutDeparted, scutJourney;
    bool ScutOnShuttle=>scutJourney>0;

    void ScutFindPlatform()
    {
        scutBoarding=scutNearestStop=null;
        if (room!=null || voyage.Riding || sheet.guide==null) return;
        float best=float.PositiveInfinity;
        foreach (var stop in ScutPlatforms)
        {
            float d=(stop.point-Here).sqrMagnitude;
            if (d>=best) continue;
            best=d;
            scutNearestStop=stop;
        }
        if (scutNearestStop!=null && scutNearestStop.At(Here)) scutBoarding=scutNearestStop;
    }

    void ScutOpenShuttle()
    {
        if (jump>0 || rising>0) { Tell(pass.wait); return; }
        Turn(Page.ScutShuttle);
        choice=scutNearestStop.index;
    }

    void ScutShuttleInput(Keyboard k)
    {
        bool confirm=k!=null && k.enterKey.wasPressedThisFrame || ui.Hit(ScutShuttleGo);
        bool close=ui.Hit(ScutShuttleBack) || k!=null && (k.escapeKey.wasPressedThisFrame || k.digit7Key.wasPressedThisFrame);
        if (ScutOnShuttle)
        {
            if (Time.unscaledTime-scutDeparted<scutJourney && !confirm && !close) return;
            var stop=ScutPlatforms[choice];
            scutJourney=0;
            trail.Land(stop.point);
            Data.bearing=stop.bearing;
            dirty=true;
            Frame(Vector3.zero,1);
            Turn(Page.Walking);
            Save();
            Tell(stop.title+"站到了    ·    "+(TouchDeck.Enabled?"点站名":"按 7")+"可步行去"+stop.destination.title);
            return;
        }
        if (close) { Turn(Page.Walking); return; }
        int count=ScutPlatforms.Length, next=choice;
        if (k!=null)
        {
            if (k.upArrowKey.wasPressedThisFrame || k.wKey.wasPressedThisFrame) next=(choice+count-1)%count;
            if (k.downArrowKey.wasPressedThisFrame || k.sKey.wasPressedThisFrame) next=(choice+1)%count;
        }
        for (int i=0;i<count;i++)
            if (ui.Hit(ScutStopRow(i)) || k!=null && k[(Key)((int)Key.Digit1+i)].wasPressedThisFrame) next=i;
        if (choice!=next) { choice=next; sound.Turn(); }
        if (!confirm) return;
        var to=ScutPlatforms[choice];
        target=null;
        if (scutBoarding!=null && to!=scutBoarding)
        {
            // The itinerary is an illustrated transfer. No player or collision
            // body traverses the straight lines between stops on the map.
            trail.Cancel();
            scutDeparted=Time.unscaledTime;
            scutJourney=.87f+.37f*Abs(to.index-scutBoarding.index);
            sound.Turn();
            return;
        }
        Turn(Page.Walking);
        if (!trail.Aim(to==scutBoarding?to.destination.Door:to.point)) { Tell(W.blocked); return; }
        if (to==scutBoarding) target=to.destination;
        Tell(to==scutBoarding?"步行去"+target.title:"步行去"+to.title+"站    ·    到站后"+(TouchDeck.Enabled?"点站名":"按 7")+"选站乘车");
    }

    void ScutShuttlePage()
    {
        var to=ScutPlatforms[choice];
        ui.Dim();
        ui.Tab(new Rect(164,66,952,588),PaperWhite);
        ui.Box(new Rect(164,66,10,588),Teal);
        ui.Text("校园巴士",new Rect(204,86,157,54),29,Navy,TextAnchor.MiddleLeft);
        ui.Text(sheet.title+"    ·    校内环线",new Rect(371,92,459,42),18,Teal,TextAnchor.MiddleLeft);
        if (!ScutOnShuttle) ui.Button("返回",ScutShuttleBack,false,17);
        ui.Box(new Rect(204,150,877,2),Rule);
        var area=new Rect(204,174,395,416);
        ui.Box(area,Alpha(Wheat,.37f));
        var world=sheet.border.Bounds;
        float scale=Min((area.width-34)/world.size.x,(area.height-34)/world.size.z);
        var print=new Vector2(world.size.x,world.size.z)*scale;
        ui.Box(new Rect(area.center-print*.5f,print),Color.white,ink);
        Vector2 Mark(Vector3 p)=>PocketMap.Project(p,world.center,area,scale);
        ui.Dot(Mark(Here),7,PaperWhite);
        ui.Dot(Mark(Here),5,Seal);
        var first=ScutStopRow(0).center;
        var last=ScutStopRow(ScutPlatforms.Length-1).center;
        ui.Stroke(new Vector2(632,first.y),new Vector2(632,last.y),4,Teal);
        foreach (var stop in ScutPlatforms)
        {
            int i=stop.index;
            var at=Mark(stop.point);
            bool focus=to==stop, current=stop==scutBoarding;
            var row=ScutStopRow(i);
            var paper=focus?Navy:ui.Over(row)&&!ScutOnShuttle?Wheat:Alpha(Wheat,.33f);
            ui.Box(row,paper);
            var color=current?Seal:focus?Navy:Teal;
            ui.Dot(at,focus?17:13,PaperWhite);
            ui.Dot(at,focus?15:11,color);
            ui.Text((i+1).ToString(),new Rect(at.x-12,at.y-12,24,24),focus?17:14,PaperWhite);
            ui.Dot(new Vector2(632,row.center.y),11,PaperWhite);
            ui.Dot(new Vector2(632,row.center.y),8,current?Seal:focus?Gold:Teal);
            ui.Text((i+1).ToString("00"),new Rect(649,row.y,41,59),16,focus?Gold:Rust);
            ui.Text(stop.title+"站",new Rect(701,row.y,141,59),19,focus?PaperWhite:Navy,TextAnchor.MiddleLeft);
            ui.Text(stop.destination.title,new Rect(846,row.y,221,59),15,focus?PaperWhite:Teal,TextAnchor.MiddleRight);
        }
        string status,action,hint;
        if (ScutOnShuttle)
        {
            float t=SmoothStep(0,1,(Time.unscaledTime-scutDeparted)/scutJourney);
            float y=Lerp(ScutStopRow(scutBoarding.index).center.y,ScutStopRow(choice).center.y,t);
            ui.Tab(new Rect(611,y-13,42,25),Gold);
            for(int j=0;j<3;j++)ui.Box(new Rect(615+j*12,y-9,10,10),Navy);
            for(int j=0;j<2;j++)ui.Dot(new Vector2(620+j*23,y+12),4,Navy);
            status="开往"+to.title+"站";
            action="直接到站";
            hint=scutBoarding.title+"站出发    ·    下车后可以步行去"+to.destination.title;
        }
        else
        {
            status=scutBoarding==null?"最近的站点    "+scutNearestStop.title+"站":"当前站    "+scutBoarding.title+"站";
            action=scutBoarding==null?"步行去"+to.title+"站":to==scutBoarding?"步行去附近地标":"乘车去"+to.title+"站";
            hint=(TouchDeck.Enabled?"点选站名":"数字键选站，回车确认")+"    ·    "+(scutBoarding==null?"先走到候车亭，再选目的站乘车。":"选其他站可乘车，选本站可步行去右侧地标。");
        }
        ui.Text(status,new Rect(627,540,199,50),17,Teal,TextAnchor.MiddleLeft);
        ui.Button(action,ScutShuttleGo,true,18);
        ui.Text(hint,new Rect(204,601,877,39),16,Rust);
    }
}
