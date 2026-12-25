using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public partial class Letter
{
    GUIStyle invitationType;
    internal void TandemGui(TandemDriver room)
    {
        if(!font)return;
        var before=GUI.matrix;
        text??=new GUIStyle(GUI.skin.label){font=font,alignment=TextAnchor.MiddleCenter,wordWrap=false};
        scale=PaperViewport.Scale;
        ox=PaperViewport.Offset.x;oy=PaperViewport.Offset.y;
        GUI.matrix=Matrix4x4.TRS(V(ox,oy),Quaternion.identity,V(scale,scale,1));
        if(room.Adventure&&room.Active)JourneyHud(room);
        else if(!room.Active)TandemLobby(room);
        else if(room.Frozen)
        {
            Dim(.24f);
            Card(386,316,508,82);
            Write(room.Book.frozen,386,316,508,82,22,Blue);
        }
        else if(room.State.paused||room.State.finished)TandemPause(room);
        else if(room.State.waiting)TandemReady(room);
        else StoryHud(room);
        GUI.matrix=before;
    }
    void TandemLobby(TandemDriver room)
    {
        var book=room.Book;
        Picture("Flyleaf",28,34,617,650);
        Picture("TapeStrip",425,47,145,28);
        Picture("Marks/Duo",105,98,58,58);
        Face(room.Adventure?room.Story.title:book.title,new Rect(178,89,182,65),36,Blue);
        Face(book.subtitle,new Rect(367,100,213,45),17,Buckram);
        Face(room.Adventure?room.Story.tagline:book.lobby,new Rect(100,167,500,40),17,Petrol);
        Fill(103,218,451,1,"d7be92");
        if(!room.Connected)
        {
            if(room.Record.chapter>0)
            {
                if(Flag(new Rect(102,236,50,44),"‹"))room.Select(-1);
                if(Flag(new Rect(505,236,50,44),"›"))room.Select(1);
                Face(book.refresh,new Rect(338,207,168,26),14,Dull,TextAnchor.MiddleRight);
            }
            Write(room.Adventure?room.Story.stops[room.Chapter*2].title:book.chapters[room.Chapter].title,158,236,344,44,22,Blue);
            if(!TouchDeck.Enabled&&Flag(new Rect(100,289,211,52),book.shared,true,18,Blue)){room.SitTogether();return;}
            if(Flag(TouchDeck.Enabled?new Rect(100,289,455,52):new Rect(320,289,235,52),book.host,true,17,book.ink[0]))room.Seat(true);
            Face(book.joinHint,new Rect(105,351,448,36),16,Buckram);
            InvitationField(room,false,new Rect(102,390,356,45));
            if(Flag(new Rect(461,390,94,45),book.paste,false,16))room.Paste();
            if(Flag(new Rect(100,447,455,52),book.join,true,19,book.ink[1]))room.Seat(false);
        }
        else if(room.Hosting)
        {
            Face(book.invitation,new Rect(101,247,450,49),19,Blue,TextAnchor.MiddleCenter);
            InvitationField(room,true,new Rect(103,310,449,53));
            if(Flag(new Rect(102,382,453,50),book.clipboard,true,19,Petrol))room.Copy(false);
            if(Flag(new Rect(102,446,453,50),book.pinned))room.Copy(true);
        }
        else Write(book.connecting,90,259,478,112,22,Petrol);
        bool warning=room.Warning.Length>0;
        Face(warning?room.Warning:room.Adventure?room.Story.lan:book.saved,new Rect(102,508,453,52),16,warning?Berry:Buckram,TextAnchor.MiddleCenter,true);
        if(Flag(new Rect(189,568,284,48),room.Connected&&!room.Returning?book.close:book.withdraw))room.Back();
        Card(723,492,445,118);
        Write(PlayerProfile.Current.id+"   /   "+book.identity,731,499,427,37,17,Buckram);
        DressRow(room,777,541);
    }
    void InvitationField(TandemDriver room,bool readOnly,Rect r)
    {
        invitationType??=new GUIStyle(GUI.skin.textField)
        {
            font=font,fontSize=17,alignment=TextAnchor.MiddleCenter,wordWrap=false,
            normal={textColor=Dye(Blue),background=Texture2D.whiteTexture},
            focused={textColor=Dye(Blue),background=Texture2D.whiteTexture},
            hover={textColor=Dye(Blue),background=Texture2D.whiteTexture}
        };
        string current=readOnly?(room.Address.Length==0?room.Invitation:room.Address):room.Address;
        string entry=TouchEntry.Field("Invite",r,current,64,invitationType,readOnly:readOnly);
        if(!readOnly)room.Address=entry;
    }
    void DressRow(TandemDriver room,float x,float y)
    {
        if(Flag(new Rect(x,y,85,45),room.Book.rotate))room.Dress(-1);
        Write(room.Book.looks[room.Look],x+84,y,166,45,22,Blue);
        if(Flag(new Rect(x+252,y,85,45),room.Book.paper))room.Dress(1);
    }
    void TandemPause(TandemDriver room)
    {
        var book=room.Book;
        bool end=room.State.finished;
        Dim(.43f);
        Card(337,170,606,379);
        Picture("Marks/Duo",614,197,52,52);
        Write(end?book.title:book.pause,354,259,572,55,26,Blue);
        Write(end?book.end:room.Local?book.deskTogether:room.Pad?book.padControls:book.hints,355,313,570,40,end?18:14,Buckram);
        if(end)Face(room.SaveFault?book.saveFault:book.endings[room.State.ending],new Rect(358,353,564,58),17,Petrol,TextAnchor.MiddleCenter,true);
        if(!end&&Flag(new Rect(467,363,346,49),book.resume,true))room.SwitchPause=true;
        if(end&&room.State.leafTaken)Picture("Marks/Leaf",707,200,44,44);
        if(Flag(new Rect(467,428,346,49),end&&!room.Pad?book.withdraw:book.goHome,end))room.Back();
    }
    void TandemReady(TandemDriver room)
    {
        var book=room.Book;
        var s=room.State;
        Card(353,30,574,93);
        Write(book.chapters[s.chapter].title,379,39,522,38,24,Blue);
        Write(book.connect,378,78,524,32,16,Buckram);
        if(!room.Hosting&&Flag(new Rect(1001,47,243,48),room.NoPad?book.noPad:
            room.Pad?book.keyboardHint:book.padHint,true,16,Petrol))room.PadToggle();
        Badge(room,true);
        Badge(room,false);
        if(room.Local)
        {
            Card(142,549,996,131);
            Write(book.deskReady,173,559,934,49,20,Blue);
            Write(book.deskFire,159,609,463,43,17,Berry);
            Write(book.deskWater,623,609,491,43,17,Petrol);
            return;
        }
        Card(242,577,796,112);
        bool mine=room.OwnReady;
        if(mine)Write(book.wait,277,626,338,46,21,Blue);
        else DressRow(room,279,624);
        string role=room.Hosting?book.fireRole:book.waterRole;
        Write(role,261,584,758,39,18,room.Hosting?Berry:Petrol);
        if(Flag(new Rect(683,623,317,47),mine?book.unready:book.ready,true,18,room.Hosting?Berry:Petrol))
            room.MarkReady=true;
    }
    void Badge(TandemDriver room,bool ember)
    {
        var s=room.State;var book=room.Book;
        Vector3 p=ember?s.fire:s.water;
        Vector2 mark=Project(theatre.position+p+V(0,(ember?s.fireAir:s.waterAir)+1.83f));
        bool me=room.Hosting==ember;
        int look=ember?s.fireSkin:s.waterSkin;
        string name=room.Local?(ember?book.flame:book.water):me?book.thisPlayer:book.looks[look];
        int vote=ember?s.fireVote:s.waterVote;
        if(s.clear&&vote>=0)name=book.meals[vote];
        if(s.waiting)name=book.looks[look]+"  ·  "+((ember?s.fireReady:s.waterReady)?book.agreement:book.begin);
        float w=s.waiting?155:me?56:76;
        float x=mark.x-w/2,y=mark.y-27;
        if(s.waiting)x+=ember?-25:25;
        Picture("Stub",x,y,w,30,book.ink[ember?0:1]);
        Write(name,x,y,w,30,15,Cream);
    }
    void StoryHud(TandemDriver room)
    {
        var book=room.Book;var s=room.State;var page=book.chapters[s.chapter];
        bool mine=room.Hosting;
        bool hurt=s.fireHurt>0||s.waterHurt>0;
        string pen=book.ink[mine?0:1];
        Card(26,26,263,86);
        Face(page.title,new Rect(47,33,227,37),20,Blue);
        Face(room.Local?book.deskTogether:mine?book.fireName:book.waterName,new Rect(47,69,222,32),17,pen);
        float progress=s.progress;
        string instruction;
        if(s.clear)
        {
            instruction=s.chapter==book.chapters.Length-1&&s.exit>=1?book.choose:page.change;
            progress=s.exit;
        }
        else if(hurt)
        {
            bool me=(s.fireHurt>0)==mine;
            string care=Max(s.fireHurt,s.waterHurt) switch{1=>book.wave,2=>book.dry,_=>book.fall};
            instruction=(room.Local?(s.fireHurt>0?book.water:book.flame)+" · "+book.rescue:me?book.injured:book.rescue+" "+care)+"    "+CeilToInt(s.remaining);
            progress=s.rescue;
            pen=Berry;
        }
        else
        {
            var beat=page.beats[s.beat];
            string left=beat.ember,right=beat.bowl;
            if(s.handed)
            {
                left=s.chapter==2?book.received:book.anchor;
                right=s.chapter==2?book.anchor:book.received;
            }
            instruction=room.Local ? book.flame+" · "+left+"     /     "+book.water+" · "+right : beat.heading+"    /    "+(mine?left:right);
        }
        Card(331,25,618,79);
        Write(instruction,347,31,586,45,instruction.Length>30?16:19,Blue);
        Fill(367,79,546,6,"dfc5a2");
        if(progress>0)Fill(367,79,546*progress,6,pen);
        if(s.primed>0&&s.primed<1)Fill(367,89,546*s.primed,3,Gold);
        if(room.SaveFault||s.far||s.danger>.01f)
        {
            Card(985,26,266,79);
            if(room.SaveFault)Face(book.saveFault,new Rect(1003,31,230,67),15,Berry,TextAnchor.MiddleCenter,true);
            else if(s.danger>.01f)
            {
                var beat=page.beats[s.beat];
                float limit=s.chapter==1?book.sprayAt:1;
                float remain=Max(0,beat.attack*(limit-s.danger));
                string signal=book.alerts[s.chapter]+(remain>0?"    "+CeilToInt(remain):"");
                Write(signal,1000,36,236,35,17,Berry);
                Fill(1013,79,208,6,"dfc5a2");Fill(1013,79,208*Clamp01(s.danger/limit),6,Red);
            }
            else Write(book.far,985,28,266,75,18,Berry);
        }
        Badge(room,true);
        Badge(room,false);
        if(s.speech>=0)DialogueStrip(room);
        if(s.clear&&s.exit>=1)
        {
            bool collect=s.chapter==2&&!s.leafTaken;
            if(s.chapter==2)
            {
                Card(340,645,281,53);
                Write(collect?book.leaf:book.treasured,341,646,279,50,17,Blue);
            }
            string next=room.OwnReady?book.wait:s.chapter==book.chapters.Length-1?book.after:book.complete;
            if(room.Local)
            {
                float x=s.chapter==2?634:442;
                Card(x,645,397,53);
                Write(book.deskTurn,x,646,397,50,17,Blue);
            }
            else if(Flag(new Rect(s.chapter==2?634:483,645,314,53),next,true,18,Petrol))room.MarkReady=true;
        }
        else if(showControls)
        {
            if(room.Local)
            {
                Card(136,646,1008,52);
                Write(book.deskFire,144,649,486,46,16,Berry);
                Write(book.deskWater,630,649,504,46,16,Petrol);
            }
            else
            {
                Card(257,646,766,52);
                Write(room.Pad?book.padControls:book.hints,263,649,754,46,16,Blue);
            }
        }
        if(s.retry>0)
        {
            Dim(.29f);
            Card(351,290,578,124);
            Write(book.recovery,361,307,558,42,23,Blue);
            Write(book.retry,361,350,558,42,17,Buckram);
        }
    }
    void DialogueStrip(TandemDriver room)
    {
        var book=room.Book;var s=room.State;
        string line=book.Lines(s)[s.line];
        bool ember=line[0]=='+';
        string name=book.looks[ember?s.fireSkin:s.waterSkin];
        if(s.fireSkin==s.waterSkin)name=ember?book.fireName:book.waterName;
        Picture("Band",253,578,773,61,Cream);
        Picture("Stub",273,589,101,39,book.ink[ember?0:1]);
        Write(name,274,589,99,39,17,Cream);
        Face(line.Substring(1),new Rect(390,584,510,48),19,Blue);
        if(Flag(new Rect(899,589,104,39),book.skip,false,14))room.Skip=true;
    }
}
