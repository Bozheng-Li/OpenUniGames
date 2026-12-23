using UnityEngine;
using UnityEngine.InputSystem;
using static Paper;
using static Campus;
using static UnityEngine.Mathf;

public partial class Letter
{
    float inking=-5;
    int pasted=-1;
    static readonly System.Lazy<string[]> cachedPostage = new(() => new string[] {StoryText.Get("TravelTags.001"),StoryText.Get("TravelTags.002"),StoryText.Get("TravelTags.003"),StoryText.Get("TravelTags.004")});
    static string[] Postage => cachedPostage.Value;
    static readonly System.Lazy<string[]> cachedLocality = new(() => new string[] { StoryText.Get("TravelTags.005"), StoryText.Get("TravelTags.005"), StoryText.Get("TravelTags.006"), StoryText.Get("TravelTags.007"), StoryText.Get("TravelTags.008"), StoryText.Get("TravelTags.009"),
        StoryText.Get("TravelTags.010"), StoryText.Get("TravelTags.011"), StoryText.Get("TravelTags.012"), StoryText.Get("TravelTags.013"), StoryText.Get("TravelTags.014") });
    static string[] Locality => cachedLocality.Value;

    void Inking(int before)
    {
        if(Stamps!=before+1)return;
        inking=Time.unscaledTime;
        pasted=before;
        (asGuest?companion:cat)?.Cue(Yeye.Pose.Joy,1.4f);
    }

    void Hud()
    {
        var front=visit??neighbour;
        string place=front!=null?front.info.label:won?Locality[zone]:Names[zone];
        if(won && front==null)
        {
            float nearest=3.4f;
            foreach(var stop in Atlas.details)
            {
                float gap=Gap(P,stop.front);
                if(gap>=nearest)continue;
                nearest=gap;
                place=stop.label;
            }
        }
        float w=Max(225,Min(371,80+20*place.Length));
        Picture("PlaceTag",20,19,w,78);
        var was=AtAngle(new Vector2(119,24),-6);
        Picture("TapeStrip",61,15,94,18);
        GUI.matrix=was;
        Face((CampusServices.Active?.campus ?? StoryText.Get("TravelTags.015"))+"   /   "+(zone+1).ToString("00"),new Rect(45,31,w-43,23),14,Buckram);
        Face(place,new Rect(45,52,w-47,32),20);
        EnvelopeTag();
        if(!won||notice>0)
        {
            string line=notice>0?note:AtClock?StoryText.Get("TravelTags.016"):
                paired&&ride>0?StoryText.Get("TravelTags.017"):
                NeedPrints?StoryText.Get("TravelTags.018"):
                Crossing?StoryText.Get("TravelTags.019"):
                S==0?I==1?StoryText.Get("TravelTags.020"):P.z< -3.45f?Notes[0]:
                P.z< -2.56f?StoryText.Get("TravelTags.021"):StoryText.Get("TravelTags.022"):Notes[zone];
            float width=Clamp(19*line.Length+49,217,617);
            float h=line.Length>29?107:70;
            Picture("Bubble",640-width/2,21,width,h);
            Face(line,new Rect(651-width/2,22,width-24,h*.774f),18,Ink,TextAnchor.MiddleCenter,true);
        }
        string goal=TaskText();
        float d=Gap(P,Goal);
        bool guide=ride<=0&&!won&&d>1.03f&&exhibit==null&&path.Count==0;
        float band=Min(1097,Max(302,goal.Length*20+(guide?176:81)));
        if(TouchDeck.Enabled)band=Min(band,702);
        float y=showControls?594:639;
        Picture("Band",643-band/2,y+5,band,48,Buckram,.76f);
        Picture("Band",640-band/2,y,band,48,Blue);
        if(guide)
        {
            var delta=Quaternion.Euler(0,-cam.transform.eulerAngles.y,0)*(Goal-P);
            Vector2 pivot=new(693-band/2,y+24);
            var old=AtAngle(pivot,-Atan2(delta.z,delta.x)*Rad2Deg);
            Plate(SquareAt(pivot,17.4f),Print("Marks/Arrow"));
            GUI.matrix=old;
            Write(d.ToString("0.0"),pivot.x+14,y,59,48,17,Gold);
        }
        float available=band-(guide?97:0);
        if(TouchDeck.Enabled && goal.Length*19+16>available)
            Face(goal,new Rect(640-band/2+(guide?93:0),y,available,48),16,Cream,TextAnchor.MiddleCenter,true);
        else Write(goal,640-band/2+(guide?93:0),y,available,48,19,Cream);
        EdgeHint();
        LensBadge();
        if(showControls)
        {
            float x=TouchDeck.Enabled?289:128;
            float width=TouchDeck.Enabled?702:1020;
            Picture("Caption",x+2,662,width,39,Buckram,.77f);
            Picture("Caption",x,659,width,39,Cream);
            Write(StoryText.Get("TravelTags.023"),x+12,659,width-20,39,16);
        }
    }

    PocketMap storyMap;
    void EnvelopeTag()
    {
        var bounds=new Rect(1070,19,190,119);
        bool over=bounds.Contains(Event.current.mousePosition);
        Plate(bounds,Print("Pocket"),over?Season[1]:null);
        Write(StoryText.Get("TravelTags.024"),1111,46,107,32,19,Blue);
        Write(StoryText.Get("TravelTags.025"),1112,77,106,24,14,Buckram);
        float elapsed=Time.unscaledTime-inking;
        for(int i=0;i<4;i++)
        {
            var finish=new Vector2(1098+134*(i%2),47+62*(i/2));
            bool sticking=i==pasted&&elapsed<1.9f&&!lowMotion;
            float angle=i%2==0?-5:4;
            Ticket(i,finish,21,i<Stamps&&!sticking,angle);
            if(!sticking)continue;
            float press=SmoothStep(0,1,InverseLerp(0,.26f,elapsed));
            float slip=SmoothStep(0,1,InverseLerp(1.21f,1.9f,elapsed));
            Vector2 pivot=Vector2.Lerp(new Vector2(1128,258),finish,slip);
            pivot.x-=Sin(PI*slip)*54;
            if(slip<.15f)
            {
                Picture("Stub",1041,343,174,40,Blue);
                Write(Postage[i],1041,343,174,40,19,Cream);
            }
            Ticket(i,pivot,Lerp(32+48*press,21,slip),true,Lerp(26,angle,press));
        }
        if (Event.current.type==EventType.Repaint)
        {
            storyMap??=new PocketMap();
            var ui=ServiceJournal;
            ui.Read(TouchDeck.Pointer);
            ui.Begin();
            try { storyMap.Draw(ui,P,cam.transform.eulerAngles.y,won?null:Goal,true); }
            finally { ui.End(); }
        }
        if((Hit(bounds)||Hit(PocketMap.StoryWindow))&&ride==0&&ring<0&&!AtClock)UnfoldMap();
    }
}
