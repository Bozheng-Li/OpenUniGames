using System;
using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;
using static UnityEngine.Mathf;
using Site = CampusSheet.Site;

// The stamp plate follows the same order as the collectible sites on the plan.
// Only on-foot interaction writes the stamp list. The album is a reader.
internal sealed class CampusStampBook
{
    const int Columns=5, PageSize=Columns*4;
    static readonly Rect Earlier=new(855,53,42,42), Later=new(986,53,42,42);
    int Page => index/PageSize;
    int Pages => (marks.Length+PageSize-1)/PageSize;
    int First => Page*PageSize;
    int Limit => Min(First+PageSize,marks.Length);
    internal static readonly Rect TabRect=new(632,49,228,44);
    static readonly Rect Back=new(1045,53,156,42), Locate=new(892,533,286,47);
    readonly Texture2D plate;
    readonly Site[] marks;
    readonly CampusSheet sheet;
    readonly CampusArchive archive;
    readonly CampusWords w=CampusWords.Text;
    readonly int rows;
    int index;
    internal bool Open { get; private set; }
    Site Current => marks[index];
    Color Dye => sheet.Old ? Seal : Teal;

    internal CampusStampBook(CampusSheet sheet,CampusArchive archive)
    {
        this.sheet=sheet;
        this.archive=archive;
        plate=sheet.Seals;
        marks=Array.FindAll(sheet.sites,s=>s.Collectible);
        rows=(marks.Length+Columns-1)/Columns;
        if (rows==0 || !plate || plate.width*rows!=plate.height*Columns)
            throw new FormatException("Check the stamp plate for "+sheet.name);
    }

    internal void Show(Site selected)
    {
        int match=Array.IndexOf(marks,selected);
        if (match>=0) index=match;
        Open=true;
    }

    internal void Close() => Open=false;

    Rect Slot(int i)
    {
        int visibleRows=(Limit-First+Columns-1)/Columns;
        return new(60+(i%Columns)*155,119+(4-visibleRows)*61+((i-First)/Columns)*122,146,113);
    }

    internal Site Input(ExploreJournal ui, Keyboard k)
    {
        if (ui.Hit(Back) || k!=null && (k.pKey.wasPressedThisFrame || k.escapeKey.wasPressedThisFrame))
        {
            Close();
            return null;
        }
        if (k!=null)
        {
            int delta=0;
            if (k.leftArrowKey.wasPressedThisFrame || k.aKey.wasPressedThisFrame) delta=-1;
            if (k.rightArrowKey.wasPressedThisFrame || k.dKey.wasPressedThisFrame) delta=1;
            if (k.upArrowKey.wasPressedThisFrame || k.wKey.wasPressedThisFrame) delta=-Columns;
            if (k.downArrowKey.wasPressedThisFrame || k.sKey.wasPressedThisFrame) delta=Columns;
            index=(index+delta+marks.Length)%marks.Length;
        }
        if (Pages>1)
        {
            if (ui.Hit(Earlier) || k!=null && k.pageUpKey.wasPressedThisFrame)
                index=((Page+Pages-1)%Pages)*PageSize;
            if (ui.Hit(Later) || k!=null && k.pageDownKey.wasPressedThisFrame)
                index=((Page+1)%Pages)*PageSize;
        }
        for (int i=First;i<Limit;i++)
            if (ui.Hit(Slot(i))) { index=i; break; }
        if (ui.Hit(Locate) || k!=null && (k.enterKey.wasPressedThisFrame || k.eKey.wasPressedThisFrame))
        {
            Close();
            return Current;
        }
        return null;
    }

    internal void PaintTab(ExploreJournal ui) =>
        ui.Button(string.Format(w.sealTab,archive.Count,marks.Length),TabRect,false,17);

    void Print(int i, Rect area, Color color)
    {
        var uv=new Rect((float)(i%Columns)/Columns,1f-(i/Columns+1f)/rows,1f/Columns,1f/rows);
        GUI.color=color;
        GUI.DrawTextureWithTexCoords(area,plate,uv,true);
        GUI.color=Color.white;
    }

    internal void Stamp(Site site, Vector2 point, float t)
    {
        int id=Array.IndexOf(marks,site);
        if (id<0) return;
        float u=Clamp01(t/.16f);
        float side=130+24*(1-u)*(1-u);
        var pos=new Rect(point.x-side*.5f,point.y-side*.5f,side,side);
        Print(id,pos,Alpha(Dye,SmoothStep(.37f,1,u)));
    }

    internal static void Write(ExploreJournal ui, string text, Rect box, int columns, int size)
    {
        // Keep a full stop with the character that precedes it.
        int start=0;
        while(start<text.Length)
        {
            int end=Min(start+columns,text.Length);
            if (end<text.Length && "。！？，、；".IndexOf(text[end])>=0) end--;
            ui.Text(text.Substring(start,end-start),box,size,Ink,TextAnchor.MiddleLeft);
            box.y+=box.height;
            start=end;
        }
    }

    void Index(ExploreJournal ui)
    {
        if (Pages>1)
        {
            ui.Button("‹",Earlier,false,22);
            ui.Button("›",Later,false,22);
            ui.Text((Page+1)+" / "+Pages,new Rect(897,53,89,42),18,Navy);
        }
        for(int i=First;i<Limit;i++)
        {
            var rect=Slot(i);
            bool active=i==index;
            bool held=archive.Has(marks[i].id);
            ui.Box(rect,active?Wheat:ui.Over(rect)?Rule:Paper.Dye("faf1dd"));
            if (active) ui.Box(new Rect(rect.x,rect.y,4,rect.height),Dye);
            var centre=rect.center+Vector2.down*14;
            if (held) Print(i,new Rect(centre.x-39,centre.y-39,78,78),Dye);
            else
            {
                ui.Dot(centre,29,Fawn);
                ui.Dot(centre,27,PaperWhite);
                ui.Text((i+1).ToString("00"),new Rect(centre.x-27,centre.y-22,54,44),18,Rust);
                if (archive.Visited(marks[i].id)) ui.Dot(centre+Vector2.up*17,3,Teal);
            }
            var site=marks[i];
            string label=(site.form=="gate"?site.title:site.Label).Split('·')[0].Trim();
            ui.Text(label,new Rect(rect.x+3,rect.yMax-34,rect.width-6,29),label.Length>8?14:16,active?Navy:Ink);
        }
    }

    internal void Paint(ExploreJournal ui)
    {
        ui.Dim();
        ui.Tab(new Rect(27,29,1226,662),PaperWhite);
        ui.Box(new Rect(27,29,10,662),Dye);
        ui.Text(sheet.title+"   /   "+w.sealBook,new Rect(60,48,541,51),26,Navy,TextAnchor.MiddleLeft);
        string tally=archive.Count+" / "+marks.Length;
        if (archive.Count==marks.Length) tally=w.filled+"    "+tally;
        ui.Text(tally,new Rect(594,50,223,46),22,Dye,TextAnchor.MiddleRight);
        ui.Box(new Rect(848,105,2,498),Rule);
        ui.Button(w.backMap,Back);
        Index(ui);
        bool collected=archive.Has(Current.id);
        string label=string.Format(w.sealNumber,index+1)+"    /    "+sheet.regions[Current.zone];
        ui.Text(label,new Rect(862,117,349,40),16,Dye);
        Print(index,new Rect(949,161,172,172),Alpha(Dye,collected?1:.21f));
        ui.Text(Current.title,new Rect(855,346,361,42),Current.title.Length>14?18:21,Navy);
        ui.Box(new Rect(889,396,295,1),Rule);
        Write(ui,collected?Current.note:Current.Open?w.seekInside:w.seek,new Rect(892,411,295,31),16,17);
        ui.Button(w.locate,Locate,true);
        ui.Box(new Rect(57,611,1143,1),Rule);
        ui.Text(w.sealKeys,new Rect(57,618,1143,50),18,Rust);
    }
}
