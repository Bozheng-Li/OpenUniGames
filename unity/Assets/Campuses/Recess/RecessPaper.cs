using UnityEngine;
using static UnityEngine.Mathf;
using static ExploreJournal;

internal sealed partial class RecessGame
{
    const float Mid=640;
    static readonly Color PaperTone=Paper.Dye("fff7e5"),Toast=Paper.Dye("f3e1c0"),
        Warm=Paper.Dye("ffd266"),Foil=Paper.Dye("d58f41"),Pencil=Paper.Dye("53606a"),
        Lagoon=Paper.Dye("126258"),TeaRed=Paper.Dye("ad3726"),Night=Paper.Dye("172944");
    static readonly Rect Cover=new(116,101,518,518),Close=new(1024,108,120,41),
        Begin=new(690,509,454,61),Go=new(690,579,454,47),
        Continue=new(462,311,356,56),Restart=new(462,379,356,52),Leave=new(462,443,356,52),
        PauseTag=new(1032,76,122,47),Table=new(122,147,1036,400),
        Help=new(939,572,214,54),Serve=new(697,572,222,54);
    // Touch uses the empty day/pause row above the system buttons and thumbstick.
    static Rect Tag => Touch ? new Rect(24,75,202,36) : new Rect(24,161,182,40);
    static readonly int[] Icons={0,5,10,15};
    Rect pin;
    Texture2D pieces,poster,board;
    Color InkColor => card.ink;
    int Icon => Icons[(int)card.game];
    static bool Touch => TouchDeck.Enabled;
    static string Shortcut(string key) => Touch ? "" : "    "+key;

    void LoadArt()
    {
        pieces=Resources.Load<Texture2D>("Recess/Pieces");
        poster=Resources.Load<Texture2D>("Recess/"+card.game);
        board=Resources.Load<Texture2D>("Recess/"+card.game+"Table");
    }
    void Piece(int item,float x,float y,float w)
    {
        ui.Crop(new Rect(x-w*.5f,y-w*.5f,w,w),pieces,
            new Rect(item%4*.25f,.75f-item/4*.25f,.25f,.25f));
    }
    void Label(string text,float x,float y,float w,float h,int size,Color color,TextAnchor align=TextAnchor.MiddleLeft)
        => ui.Text(text,new Rect(x,y,w,h),size,color,align);
    void Center(string text,float x,float y,float w,float h,int size,Color color)
        => Label(text,x-w*.5f,y-h*.5f,w,h,size,color,TextAnchor.MiddleCenter);
    void Button(Rect r,string text,bool main=false,int size=18)
    {
        bool over=ui.Over(r),held=over && ui.Held && r.Contains(ui.Press);
        Color baseColor=main?InkColor:Toast;
        if (held) r.y+=2;
        if (main) ui.Box(new Rect(r.x+1,r.y+4,r.width,r.height),Alpha(InkColor,.27f));
        ui.Box(r,held?Rust:over?Navy:baseColor);
        if (main) ui.Box(new Rect(r.x,r.y,6,r.height),Warm);
        ui.Text(text,r,size,over || main ? PaperWhite : Navy);
    }
    static Rect Expand(Rect r,float amount) => Rect.MinMaxRect(r.xMin-amount,r.yMin-amount,r.xMax+amount,r.yMax+amount);
    void Sheet(Rect r)
    {
        ui.Box(new Rect(r.x+7,r.y+10,r.width,r.height),Alpha(Night,.29f));
        ui.Box(new Rect(r.x+3,r.y+4,r.width,r.height),Fawn);
        ui.Box(r,PaperTone);
        ui.Box(new Rect(r.x,r.y,r.width,6),InkColor);
    }
    void Stars(int points,float x,float y,float size)
    {
        for (int i=0;i<3;i++)
        {
            float p=x+(size+6)*i;
            if (points>=(i==0?350:i==1?700:950)) Piece(9,p,y,size);
            else
            {
                ui.Dot(new Vector2(p,y),size*.32f,Toast);
                ui.Dot(new Vector2(p,y),size*.23f,PaperTone);
            }
        }
    }
    internal void Badge(bool onSite,bool going,Vector3 here,Camera eye)
    {
        pin=default;
        Rect r=Tag;
        bool hot=ui.Over(r) || onSite;
        ui.Tab(r,hot?InkColor:PaperTone);
        ui.Box(new Rect(r.x,r.y,4,r.height),hot?Warm:InkColor);
        Piece(Icon,r.x+28,r.center.y,Min(38,r.height));
        string title=going?"前往小游戏":onSite?card.name:"小游戏";
        Label(title,r.x+52,r.y,r.width-74,r.height,17,hot?PaperWhite:Navy);
        if (!Touch) Center("8",r.xMax-18,r.center.y,24,r.height,16,hot?Warm:Rust);
        if (onSite || Touch || (here-Venue.Door).sqrMagnitude>27*27) return;
        var p=eye.WorldToScreenPoint(Venue.Door+Vector3.up*2.6f);
        if (p.z<=0) return;
        var foot=ui.Local(p);
        if (foot.x is <115 or >975 || foot.y is <229 or >519) return;
        pin=new Rect(foot.x-85,foot.y-18,170,38);
        ui.Tab(pin,ui.Over(pin)?Navy:InkColor);
        Piece(Icon,foot.x-63,foot.y,34);
        Center(card.name+"   8",foot.x+17,foot.y,134,38,16,PaperWhite);
        ui.Dot(new Vector2(foot.x,foot.y+26),4,Warm);
    }

    internal void Draw()
    {
        ui.Dim();
        if (State==Page.Invite || State==Page.Result) { Invitation(); return; }
        Sheet(new Rect(94,49,1092,615));
        Piece(Icon,149,101,53);
        Label(card.name,188,73,228,52,27,Navy);
        string progress=Round is LakeRun trip ? "荷灯  "+trip.Collected+" / 20" :
            (Round is TeaOrders ? "小票" : Round is HallEcho ? "乐句" : "灯桥")+"    "+(Round.Index+1)+" / "+Round.Count;
        Center(progress,475,100,212,45,19,InkColor);
        Center("得分",714,100,62,42,17,Pencil);
        Label(Round.Score.ToString(),752,74,104,50,29,InkColor);
        Label(record.rounds==0 ? "满分  1000" : "最佳  "+record.best,857,80,148,39,17,Pencil,TextAnchor.MiddleRight);
        Button(PauseTag,"暂停"+Shortcut("Esc"),false,16);
        ui.Box(Expand(Table,3),Toast);
        ui.Box(Table,Color.white,board);
        switch (Round)
        {
            case TeaOrders tea: DrawTea(tea); break;
            case LakeRun lake: DrawBoat(lake); break;
            case HallEcho echo: DrawEcho(echo); break;
            case BridgeLights bridge: DrawBridge(bridge); break;
        }
        if (State==Page.Break)
        {
            ui.Dim();
            Sheet(new Rect(416,178,448,365));
            Center("休息一下",Mid,235,380,50,30,Navy);
            Center("这局停在这里，退出后不计分。",Mid,277,396,36,17,Pencil);
            Button(Continue,"继续"+Shortcut("Enter"),true);
            Button(Restart,"重新开局"+Shortcut("R"));
            Button(Leave,"回到校园"+Shortcut("Q"));
        }
    }
    void Invitation()
    {
        bool result=State==Page.Result;
        Sheet(new Rect(94,74,1092,570));
        ui.Box(Expand(Cover,3),Toast);
        ui.Box(Cover,Color.white,poster);
        if (record.onsite)
        {
            var center=new Vector2(557,546);
            float scale=result && here ? 1+.18f*Exp(-8*clock)*Sin(21*clock) : 1;
            ui.Dot(center,61*scale,PaperTone);
            ui.Dot(center,56*scale,InkColor);
            ui.Dot(center,53*scale,PaperTone);
            Piece(Icon,center.x,center.y-13,62*scale);
            Center("到访纪念",center.x,center.y+24,98,29,16,InkColor);
        }
        for (int y=98;y<=612;y+=15) ui.Box(new Rect(660,y,2,8),Rule);
        Label(card.school,691,108,255,41,19,InkColor);
        Button(Close,"返回"+Shortcut("Esc"),false,16);
        Label(card.name,689,160,470,69,42,Navy);
        Piece(Icon,1103,195,72);
        ui.Box(new Rect(691,236,450,2),Rule);
        Label((here?"现场":"地点")+"    /    "+Venue.title,692,246,450,37,18,Rust);
        if (!result)
        {
            Label(card.caption,692,298,457,40,21,Navy);
            Label(card.rule,692,352,457,34,19,Navy);
            Label(card.tip,692,388,457,34,18,Pencil);
            if (record.rounds>0)
            {
                Stars(record.best,710,464,35);
                Label("最佳  "+record.best+"    ·    "+record.rounds+" 局",827,441,318,46,17,InkColor);
            }
            else Label("单人挑战    /    满分 1000",692,442,446,43,17,InkColor);
        }
        else
        {
            Label(Round.Score+" 分",689,291,236,75,40,InkColor);
            Stars(Round.Score,980,331,58);
            string resultLine=failed?"本次成绩未能保存":newBest?"个人新纪录":"个人最佳  "+record.best;
            if (Round is LakeRun lake) resultLine+="    ·    拾灯 "+lake.Collected+"  /  最长连收 "+lake.Longest;
            else if (!failed) resultLine+="    ·    第 "+record.rounds+" 局";
            Label(resultLine,692,369,452,40,18,failed?Seal:InkColor);
            Label(card.reward,692,423,460,50,20,Navy);
        }
        Button(Begin,(result?"再来一局":"开始游戏")+Shortcut("Enter"),true,21);
        if (!here) Button(Go,"步行去"+Venue.title+Shortcut("F"),false,17);
        else Center(record.onsite ? "现场留念    ·    "+Venue.title : "在这里玩完一局，收下到访纪念",917,602,453,41,17,InkColor);
    }
}
