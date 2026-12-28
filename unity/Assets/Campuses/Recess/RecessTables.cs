using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static ExploreJournal;

internal sealed partial class RecessGame
{
    static readonly string[] Snacks={"虾饺","烧卖","奶黄包","蛋挞","热茶"};
    static readonly Key[] PadKeys={Key.A,Key.S,Key.D,Key.F};
    static readonly Color[] Pads={Paper.Dye("bb3b25"),Paper.Dye("a45614"),Lagoon,Paper.Dye("52418b")};
    static readonly Rect Water=new(308,147,664,400);
    static Rect Dish(int i) => new(166+i*192,280,180,205);
    static Rect Lane(int i) => new(Water.x+166*i,Water.y,166,Water.height);
    static Rect Pad(int i) => new(292+i*177,286,164,174);
    static int Pitch(BridgeLights b) => b.Index==0?126:97;
    static Rect Tile(BridgeLights b,int i)
    {
        int pitch=Pitch(b);
        return new Rect(Mid+(i%b.Columns-b.Columns*.5f)*pitch,344+(i/b.Columns-b.Rows*.5f)*pitch,pitch,pitch);
    }
    void Line(string value,float y=573,int size=18,float w=750) => Label(value,129,y,w,46,size,Navy);
    void Tip(string value,float y=610,int size=16) => Label(value,129,y,782,31,size,Pencil);
    void Plaque(string text,float x,float y,float width,int size,Color bg)
    {
        var r=new Rect(x-width*.5f,y-22,width,44);
        ui.Tab(r,bg);
        ui.Text(text,r,size,PaperWhite);
    }
    void DrawTea(TeaOrders t)
    {
        bool served=t.Hold>0;
        ui.Tab(new Rect(255,179,771,75),PaperTone);
        Piece(8,299,213,81);
        Label("选 "+t.Items+" 款    ·    共 "+t.Amount+" 元",357,189,260,50,24,TeaRed);
        ui.Box(new Rect(617,192,2,49),Rule);
        var request=t.Required>=0 ? "要有"+Snacks[t.Required] : "任选搭配";
        Label(request,641,194,183,43,20,Navy);
        ui.Box(new Rect(796,192,2,49),Rule);
        Label("已选  "+t.Portions+" 款   "+t.Total+" 元",815,193,202,46,19,t.Total>t.Amount || t.Portions>t.Items ? Seal:Lagoon);
        for (int i=0;i<5;i++)
        {
            var box=Dish(i);
            bool selected=(t.Tray&(1<<i))!=0, recommended=(t.Hint&(1<<i))!=0;
            if (selected || ui.Over(box)) box.y-=8;
            ui.Box(new Rect(box.x+2,box.y+6,box.width,box.height),Alpha(Night,.3f));
            ui.Box(Expand(box,selected?3:1),selected?Warm:Toast);
            ui.Box(box,selected?Lagoon:PaperTone);
            float x=box.center.x;
            Piece(i,x,box.y+83,143);
            if (!Touch)
            {
                ui.Dot(new Vector2(box.x+20,box.y+20),14,selected?PaperTone:Navy);
                Center((i+1).ToString(),box.x+20,box.y+20,27,30,15,selected?Lagoon:PaperWhite);
            }
            if (selected) Center("已选",box.xMax-28,box.y+19,49,29,15,Warm);
            Center(Snacks[i]+"   "+TeaOrders.Prices[i]+" 元",x,box.y+173,170,48,20,selected?PaperWhite:Navy);
            if (recommended) Piece(9,x,box.y+8,41);
        }
        string note=t.Hint!=0 ? "试试带星星的组合" : "每款限一份，点错了可以撤下";
        if (t.Checked) note=t.Missing?"小票上还要一份"+Snacks[t.Required] : t.Portions!=t.Items?
            "款数不对，再数一数" : t.Total<t.Amount?"还少 "+(t.Amount-t.Total)+" 元":"多了 "+(t.Total-t.Amount)+" 元";
        Plaque(served?"出餐成功    +"+t.Due:note,Mid,518,381,18,served?Lagoon:t.Checked?TeaRed:Night);
        Line(Touch?"点选点心，配好后点出餐":"点选点心或按 1 至 5    ·    再选一次撤下",564,18,558);
        Tip("本单 "+t.Due+" 分    /    交错扣 30 分，提示后本单 100 分",605);
        Button(Serve,"出餐"+Shortcut("Enter"),true);
        Button(Help,(t.Hint==0?"看提示":"已标出组合")+Shortcut("H"));
    }

    void DrawBoat(LakeRun b)
    {
        const float boatY=469,speed=124;
        float x=Lane(0).center.x+166*b.Boat;
        ui.Box(Lane(b.Lane),Alpha(PaperWhite,.085f));
        for (int n=0;n<4;n++)
        {
            float cx=Lane(n).center.x;
            if (n==b.Lane) ui.Box(new Rect(cx-78,539,156,5),Warm);
            for (int i=0;i<5;i++)
            {
                float y=166+Repeat(i*75+b.Elapsed*74+n*31,348);
                float drift=cx+Sin(3.5f*n+2.8f*i)*62;
                ui.Box(new Rect(drift-9,y,20,2),Alpha(PaperWhite,.17f));
                ui.Box(new Rect(drift,y+5,14,2),Alpha(PaperWhite,.11f));
            }
            if (!Touch) Center((n+1).ToString(),cx,526,32,27,16,n==b.Lane?Warm:PaperWhite);
        }
        for (int i=0;i<17;i++) ui.Box(new Rect(Water.x+42*i,boatY,17,2),Alpha(PaperWhite,.58f));
        for (int i=b.Passed;i<LakeRun.Lights;i++)
        {
            float y=boatY-(b.Crossing[i]-b.Elapsed)*speed;
            if (y<Water.y) break;
            float size=Min(1,(y-Water.y)/41);
            if (b.Rock[i]>=0) Piece(7,Lane(b.Rock[i]).center.x,y,82*size);
            float lx=Lane(b.Lantern[i]).center.x;
            ui.Dot(new Vector2(lx,y),size*(35+3*Sin(clock*5)),Alpha(Warm,.27f));
            Piece(6,lx,y,size*68);
        }
        for (int i=0;i<5;i++)
        {
            float phase=Repeat(i*.2f+clock*.9f,1),w=17+18*phase;
            float y=boatY+21+phase*32;
            Color foam=Alpha(PaperWhite,.65f*(1-phase));
            ui.Stroke(new Vector2(x-w,y-4),new Vector2(x-9,y+7),2,foam);
            ui.Stroke(new Vector2(x+w,y-4),new Vector2(x+9,y+7),2,foam);
        }
        Piece(5,x,boatY+Sin(clock*5)*2,89);
        if (b.Flash>0) Plaque(b.Change>0?"+50":b.Change<0?b.Change.ToString():"错过",x,boatY-67-(.66f-b.Flash)*26,
            85,18,b.Change>0?Lagoon:Night);
        Plaque("剩余 "+CeilToInt(b.Duration-b.Elapsed)+" 秒",214,203,139,18,Night);
        Plaque("连收  "+b.Chain,1062,203,134,18,Night);
        ui.Box(new Rect(122,550,1036,6),Toast);
        ui.Box(new Rect(122,550,1036*b.Elapsed/b.Duration,6),InkColor);
        Line(Touch?"点水道或左右拖动，接住荷灯":"点水道或按 1 至 4 选航线    ·    A / D 左右移一格",564,19);
        Tip("让船头对准荷灯，在白色虚线处接住它。",605);
        Piece(6,891,599,54);Label("+50",924,578,74,41,22,Lagoon);
        Piece(7,1047,595,64);Label("−20",1085,578,70,41,22,TeaRed);
    }

    void DrawEcho(HallEcho e)
    {
        bool win=e.Hold>0;
        string state=win?"接对了    +"+e.Points:e.Missed?"再看一遍":e.Showing?"看灯记顺序":"轮到你了";
        Plaque(state,Mid,202,254,23,win || !e.Showing?Lagoon:Night);
        for (int i=0;i<e.Length;i++)
        {
            float x=Mid+(i-(e.Length-1)*.5f)*47;
            bool shown=e.Showing && i==e.Beat && e.Light>=0;
            bool done=i<e.Played;
            if (shown || done)
            {
                ui.Dot(new Vector2(x,253),18,PaperWhite);
                Center((e.Pattern[i]+1).ToString(),x,253,38,34,19,Pads[e.Pattern[i]]);
            }
            else
            {
                ui.Dot(new Vector2(x,253),12,!e.Showing && i==e.Played ? Warm:Alpha(PaperTone,.39f));
                ui.Dot(new Vector2(x,253),8,Night);
            }
        }
        for (int i=0;i<4;i++)
        {
            var r=Pad(i);
            bool lit=e.Light==i || win;
            bool hint=e.Guidance==i;
            if (lit || hint) r.y-=6;
            float x=r.center.x;
            ui.Box(new Rect(r.x+3,r.y+7,r.width,r.height),Alpha(Night,.68f));
            ui.Box(Expand(r,lit?4:2),lit || hint?Warm:Pads[i]);
            ui.Box(r,lit?Warm:!e.Showing && ui.Over(r)?Toast:PaperTone);
            if (lit) ui.Dot(new Vector2(x,r.y+63),57,PaperWhite);
            Piece(10+i,x,r.y+61,lit?132:108);
            if (hint) Piece(9,x+56,r.y+19,36);
            ui.Box(new Rect(r.x+6,r.yMax-50,r.width-12,44),Pads[i]);
            Center((i+1)+Shortcut(PadKeys[i].ToString()),x,r.yMax-29,147,44,22,PaperWhite);
        }
        Plaque(e.Guidance>=0 ? "跟着星星按" : "本轮  "+e.Length+" 下    /    "+e.Points+" 分",Mid,508,267,18,Night);
        Line(Touch?"轮到你时，按亮起的顺序点灯":"按亮灯顺序点灯或按 1 至 4    ·    也可用 A S D F",564);
        Tip("不必跟拍。按错或重播一次扣 40 分，本轮最低 100 分。",605);
        if (!e.Showing && !win) Button(Help,"再看一遍"+Shortcut("H"));
    }

    void DrawBridge(BridgeLights b)
    {
        bool lit=b.Hold>0;
        int pitch=Pitch(b);
        var first=Tile(b,b.Entry*b.Columns);
        var last=Tile(b,b.Exit*b.Columns+b.Columns-1);
        void Terminal(Rect tile,int side,bool on)
        {
            float edge=tile.center.x+side*pitch*.5f, y=tile.center.y;
            ui.Box(new Rect(side<0?edge-71:edge,y-8,71,16),on?Warm:Pencil);
            ui.Box(new Rect(side<0?edge-71:edge,y-2,71,4),on?PaperWhite:Night);
            float x=edge+73*side;
            Piece(side<0?15:on?11:13,x,y,82);
            Plaque(side<0?"电源":on?"亮了":"桥灯",x+side*66,y,72,16,on?Lagoon:Night);
        }
        ui.Tab(Expand(new Rect(Tile(b,0).position,new Vector2(b.Columns*pitch,b.Rows*pitch)),9),Night);
        Terminal(first,-1,true); Terminal(last,1,lit);
        for (int i=0;i<b.Size;i++)
        {
            var r=Tile(b,i); var p=r.center;
            bool live=b.Powered(i),flash=b.Last==i && b.Spark>0;
            bool selected=ui.Over(r) || !Touch && focus==i;
            ui.Box(Expand(r,-2),selected?Warm:live?Paper.Dye("4a9184"):Paper.Dye("597a9b"));
            ui.Box(Expand(r,-5),live?Paper.Dye("195958"):Paper.Dye("264562"));
            var wire=live?Warm:Paper.Dye("a4bfc9");
            var filament=live?PaperTone:Paper.Dye("d3e1de");
            for (int j=0;j<4;j++)
            {
                if ((b.Tiles[i]&(1<<j))==0) continue;
                var to=p+Ends[j]*(pitch*.5f);
                ui.Stroke(p,to,23,Night); ui.Stroke(p,to,16,wire); ui.Stroke(p,to,4,filament);
            }
            if (flash) ui.Dot(p,26+(1-b.Spark/.43f)*15,Alpha(Warm,b.Spark));
            ui.Dot(p,16,Night); ui.Dot(p,12,wire); ui.Dot(p,6,live?PaperTone:Night);
        }
        if (lit) Plaque("灯桥接通    +"+b.Points,Mid,346,245,23,Lagoon);
        Line(Touch?"点击旋转灯线，把电源接到桥灯":"点击方块顺时针旋转    ·    也可用方向键选格，空格旋转",564,18);
        Tip("已转 "+b.Turns+" 次    /    "+b.Budget+" 次内满分    ·    本关 "+b.Points+" 分    ·    帮转一次扣 40 分",605);
        Button(Help,"帮转一格"+Shortcut("H"));
    }
    static readonly Vector2[] Ends={Vector2.down,Vector2.right,Vector2.up,Vector2.left};
}
