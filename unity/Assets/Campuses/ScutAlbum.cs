using System;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static ExploreJournal;
using Exhibit=ScutGuide.Exhibit;

public sealed partial class CampusVisit
{
    // Stay below the history and camera badges and clear of the touch day/night tile.
    static Rect ScutAlbumTab => ScutAlbumBounds(TouchDeck.Enabled);
    static Rect ScutAlbumBounds(bool touch) => new(touch?360:240,161,173,36);
    static readonly Rect ScutAlbumExit=new(1013,74,120,41);
    static readonly Rect ScutShowcase=new(522,194,612,306), ScutAlbumGo=new(915,584,219,47);
    static Rect ScutAlbumRow(int i)=>new(147,147+61*i,336,54);
    static Rect ScutLensButton(int i)=>new(522+78*i,584,70,47);
    Exhibit[] ScutExhibits=>sheet.guide.exhibits;
    Exhibit scutNearbyExhibit;
    ScutMiniature scutPreview;
    bool ScutAtCase=>scutNearbyExhibit!=null && jump<=0 && !voyage.Riding && !voyage.Busy;
    bool ScutCollected(Exhibit e)=>Data.scutMiniatures.Contains(e.key);
    int scutLastExhibit=-1;
    Vector2 scutLastDrag;
    bool scutDragging;
    string ScutAlbumCount=>Data.scutMiniatures.Count+" / "+ScutExhibits.Length;

    void ScutAlbumBadge()
    {
        string label=ScutAtCase?(ScutCollected(scutNearbyExhibit)?"查看纸景":"收录纸景"):"纸景册   "+ScutAlbumCount;
        ui.Button((TouchDeck.Enabled?"":"O   ")+label,ScutAlbumTab,ScutAtCase,16);
    }

    void ScutOpenAlbum()
    {
        if (jump>0 || rising>0) { Tell(pass.wait); return; }
        int index=ScutAtCase?scutNearbyExhibit.order:scutLastExhibit;
        if (index<0) index=Max(0,Array.FindIndex(ScutExhibits,e=>!ScutCollected(e)));
        if (ScutAtCase)
        {
            trail.Cancel();
            target=null;
            if (!ScutCollected(scutNearbyExhibit))
            {
                Data.scutMiniatures.Add(scutNearbyExhibit.key);
                dirty=true;
                sound.Pick(true);
            }
        }
        Turn(Page.ScutAlbum);
        ScutSelectExhibit(index);
    }

    void ScutSelectExhibit(int index)
    {
        scutDragging=false;
        choice=scutLastExhibit=index;
        var e=ScutExhibits[choice];
        if (!ScutCollected(e)) return;
        scutPreview ??= new ScutMiniature();
        scutPreview.Show(halls.Part(e.Pivot));
    }

    void ScutClosePreview()
    {
        scutPreview?.Dispose();
        scutPreview=null;
        scutDragging=false;
    }

    void ScutWalkToExhibit(Exhibit e)
    {
        Turn(Page.Walking);
        target=null;
        if (!trail.Aim(e.Goal)) { Tell(W.blocked); return; }
        Tell("前往 "+e.building.site.Label+"  "+e.level+"F    ·    "+e.title);
    }

    void ScutAlbumInput(Keyboard k, Mouse mouse)
    {
        if (ui.Hit(ScutAlbumExit) || k!=null && (k.escapeKey.wasPressedThisFrame || k.oKey.wasPressedThisFrame))
        { Turn(Page.Walking); return; }
        int index=choice, count=ScutExhibits.Length;
        if (k!=null)
        {
            if (k.upArrowKey.wasPressedThisFrame || k.wKey.wasPressedThisFrame) index=(index+count-1)%count;
            if (k.downArrowKey.wasPressedThisFrame || k.sKey.wasPressedThisFrame) index=(index+1)%count;
        }
        for (int i=0;i<count;i++)
            if (ui.Hit(ScutAlbumRow(i)) || k!=null && k[(Key)((int)Key.Digit1+i)].wasPressedThisFrame) index=i;
        if (index!=choice) { ScutSelectExhibit(index); sound.Turn(); return; }
        var e=ScutExhibits[choice];
        if (ui.Hit(ScutAlbumGo) || k!=null && k.enterKey.wasPressedThisFrame)
        {
            if (e==scutNearbyExhibit) Turn(Page.Walking);
            else ScutWalkToExhibit(e);
            return;
        }
        if (!ScutCollected(e)) return;
        if (ui.Hit(ScutLensButton(4)) || k!=null && k.spaceKey.wasPressedThisFrame) { scutPreview.Reset(); return; }
        float yaw=0, pitch=0, zoom=0;
        if (ui.Held && ScutShowcase.Contains(ui.Press))
        {
            var delta=ui.Cursor-(scutDragging?scutLastDrag:ui.Press);
            yaw=delta.x*.56f;
            pitch=delta.y*.36f;
            scutLastDrag=ui.Cursor;
            scutDragging=true;
        }
        else scutDragging=false;
        if (ui.Over(ScutShowcase) && mouse!=null) zoom=Sign(mouse.scroll.y.ReadValue())*Min(.1f,Abs(mouse.scroll.y.ReadValue())*.1f);
        float dt=Min(Time.unscaledDeltaTime,.05f);
        if (k!=null)
        {
            if (k.aKey.isPressed || k.leftArrowKey.isPressed) yaw-=dt*109;
            if (k.dKey.isPressed || k.rightArrowKey.isPressed) yaw+=dt*109;
            if (k.equalsKey.isPressed || k.numpadPlusKey.isPressed) zoom+=dt;
            if (k.minusKey.isPressed || k.numpadMinusKey.isPressed) zoom-=dt;
        }
        if (ui.Hit(ScutLensButton(0))) yaw-=30;
        if (ui.Hit(ScutLensButton(1))) yaw+=30;
        if (ui.Hit(ScutLensButton(2))) zoom-=.15f;
        if (ui.Hit(ScutLensButton(3))) zoom+=.15f;
        scutPreview.Move(yaw,pitch,zoom);
    }

    void ScutAlbumPage()
    {
        var e=ScutExhibits[choice];
        bool known=ScutCollected(e), complete=ScutExhibits.Length==Data.scutMiniatures.Count;
        ui.Dim();
        ui.Tab(new Rect(108,49,1064,622),PaperWhite);
        ui.Box(new Rect(108,49,10,622),ScutIndigo);
        ui.Text("纸景册",new Rect(146,67,113,50),29,Navy,TextAnchor.MiddleLeft);
        ui.Text(sheet.title,new Rect(277,74,236,41),18,Teal,TextAnchor.MiddleLeft);
        ui.Text((complete?"全册集齐    ":"已收录    ")+ScutAlbumCount,new Rect(711,74,272,41),18,complete?Seal:ScutIndigo,TextAnchor.MiddleRight);
        ui.Button("返回",ScutAlbumExit,false,17);
        ui.Box(new Rect(147,130,987,2),Rule);
        ui.Box(new Rect(501,147,2,484),Rule);
        for (int i=0;i<ScutExhibits.Length;i++)
        {
            var item=ScutExhibits[i];var row=ScutAlbumRow(i);
            bool selected=i==choice, saved=ScutCollected(item);
            ui.Box(row,selected?Navy:ui.Over(row)?Wheat:Alpha(Wheat,.32f));
            ui.Box(new Rect(row.x,row.y,5,row.height),saved?Gold:Rule);
            ui.Text((i+1).ToString("00"),new Rect(row.x+6,row.y,53,54),17,selected?Gold:Rust);
            ui.Text(item.title,new Rect(row.x+64,row.y,178,54),18,selected?PaperWhite:Navy,TextAnchor.MiddleLeft);
            ui.Text(saved?"已收录":item.level+"F",new Rect(row.xMax-86,row.y,77,54),15,selected?Gold:Teal);
        }
        var building=e.building;
        string location=building.site.Label+"    ·    "+e.level+"F    "+building.names[e.level-1];
        ui.Text(location,new Rect(522,142,612,41),19,Navy,TextAnchor.MiddleLeft);
        if (known)
        {
            ui.Box(ScutShowcase,Color.white,scutPreview.Picture);
            CampusStampBook.Write(ui,e.note,new Rect(522,510,612,30),32,18);
            ui.Button("左转",ScutLensButton(0),false,16);
            ui.Button("右转",ScutLensButton(1),false,16);
            ui.Button("缩小",ScutLensButton(2),false,16);
            ui.Button("放大",ScutLensButton(3),false,16);
            ui.Button("复位",ScutLensButton(4),false,16);
        }
        else
        {
            ScutFloorPlan(building,e.level-1,ScutShowcase,e);
            ui.Dot(new Vector2(533,534),7,ScutIndigo);
            ui.Text("紫色标记是纸景展台。走到展台正面，打开纸景册收录。",new Rect(552,510,582,48),18,Ink,TextAnchor.MiddleLeft);
            ui.Text("收录后，随时可以翻回这一页看纸模。",new Rect(522,584,380,47),16,Rust,TextAnchor.MiddleLeft);
        }
        ui.Button(scutNearbyExhibit==e?"回到展台":known?"重访展台":"步行去展台",ScutAlbumGo,true);
        string help=known?(TouchDeck.Enabled?"拖动纸模查看不同角度":"拖动旋转    ·    滚轮缩放    ·    空格复位    ·    数字键翻页"):"跟随路线走进大楼，沿楼梯到达展台所在楼层";
        ui.Text(failed?W.error:help,new Rect(148,636,986,28),14,failed?Seal:Rust);
    }
}
