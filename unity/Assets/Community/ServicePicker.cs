using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;
using static CampusDoor;

internal sealed class ServicePicker
{
    enum Page { Catalog, Begin, Setup }
    readonly CampusMode mode;
    readonly List<int> schools=new(), campuses=new(), regionSlots=new();
    readonly MenuText t=MenuText.Text;
    readonly Edition edition=Edition.Text;
    readonly System.Random random=new();
    static readonly Rect Back=new(177,564,161,49), Confirm=new(835,564,267,49), Default=new(388,564,393,49);
    static Rect Region(int i)=>new(178+177*i,172,169,46);
    static Rect School(int i)=>new(178,271+62*i,224,51);
    static Rect Campus(int i)=>new(423,271+62*i,178,51);
    const int PageSize=4;
    static Rect MoreSchools => new(315,228,87,37);
    static Rect MoreCampuses => new(518,228,83,37);
    int SchoolStart => schools.FindIndex(i=>CampusServices.At(i).schoolId==Selected.schoolId)/PageSize*PageSize;
    int CampusStart => campuses.IndexOf(index)/PageSize*PageSize;
    static Rect Begin(int i)=>new(201+451*i,273,420,192);
    static Rect Choice(int row,int i,int count)=>new(392+687f/count*i,229+100*row,687f/count-10,54);
    Page page;
    int index, region, current, row;
    bool blocked;
    bool OneSchool=>regionSlots.Count==CampusServices.Count && schools.Count==1;
    static Rect CampusStrip(int i)=>new(178,237+88*i,322,74);
    CampusServices.Service Selected=>CampusServices.At(index);
    bool Lake=>Selected.scene=="Xiasha";
    internal ExploreDay Day;
    internal int Lens;
    internal bool Sound=true;

    internal ServicePicker(CampusMode mode)
    {
        this.mode=mode;
        int first=CampusServices.InitialSelection;
        if(CampusServices.Active!=null && mode==CampusMode.Explore)
            for(int i=0;i<CampusServices.Count;i++)
                if(CampusServices.At(i).Scope==CampusServices.Scope) first=i;
        Focus(first,false);
    }

    void Focus(int target,bool clear=true)
    {
        index=target;
        region=Selected.region;
        if(clear) CampusServices.ClearNotice();
        blocked=false;
        regionSlots.Clear();schools.Clear();campuses.Clear();
        var seen=new HashSet<string>();
        for(int i=0;i<CampusServices.Count;i++)
        {
            var service=CampusServices.At(i);
            if(service.region!=region)continue;
            regionSlots.Add(i);
            if(seen.Add(service.schoolId))schools.Add(i);
            if(service.schoolId==Selected.schoolId)campuses.Add(i);
        }
    }

    void SetRegion(int id)
    {
        if(region==id)return;
        for(int i=0;i<CampusServices.Count;i++)
            if(CampusServices.At(i).region==id){Focus(i);return;}
    }

    int OpenSelected(bool builtIn=false)
    {
        if(!Selected.Allows(mode)){blocked=true;return Wait;}
        if(!CampusServices.Select(index,builtIn))return Wait;
        if(mode!=CampusMode.Explore)return index;
        page=Page.Begin;
        current=0;
        Day=default;
        Lens=0;
        Sound=true;
        LocalRecords.RestoreOptions(Selected,ref Day,ref Lens,ref Sound);
        return Wait;
    }

    string[] Values(int i) => i==0?t.day:Lake?(i==1?t.seasons:t.skies):(i==1?t.lenses:t.sound);
    int Value(int i)=>i==0?(Day.night?1:0):Lake?(i==1?Day.season:(int)Day.weather):(i==1?Lens:Sound?1:0);
    void Set(int i,int value)
    {
        Day.shuffled=false;
        if(i==0)Day.night=value!=0;
        else if(Lake){if(i==1)Day.season=value;else Day.weather=(ExploreDay.Sky)value;}
        else if(i==1)Lens=value;
        else Sound=value!=0;
    }

    internal int Input(ExploreJournal ui,Keyboard k)
    {
        bool accept=k!=null && (k.enterKey.wasPressedThisFrame||k.eKey.wasPressedThisFrame||k.spaceKey.wasPressedThisFrame);
        if(ui.Hit(Back)||k!=null&&(k.escapeKey.wasPressedThisFrame||k.gKey.wasPressedThisFrame))
        {
            if(page==Page.Catalog)return Cancel;
            page=page==Page.Begin?Page.Catalog:Page.Begin;
            return Wait;
        }
        int dx=k==null?0:(k.aKey.wasPressedThisFrame||k.leftArrowKey.wasPressedThisFrame?-1:
            k.dKey.wasPressedThisFrame||k.rightArrowKey.wasPressedThisFrame?1:0);
        int dy=k==null?0:(k.wKey.wasPressedThisFrame||k.upArrowKey.wasPressedThisFrame?-1:
            k.sKey.wasPressedThisFrame||k.downArrowKey.wasPressedThisFrame||k.tabKey.wasPressedThisFrame?1:0);
        if(page==Page.Catalog)
        {
            if(!OneSchool)
            {
                if(dx!=0)SetRegion(1-region);
                for(int i=0;i<2;i++)if(ui.Hit(Region(i)))SetRegion(i);
            }
            else if(dx!=0)dy=dx;
            if(dy!=0)Focus(regionSlots[(regionSlots.IndexOf(index)+dy+regionSlots.Count)%regionSlots.Count]);
            int a=SchoolStart,b=CampusStart;
            if(OneSchool && campuses.Count==3)
            {
                for(int i=0;i<3;i++)if(ui.Hit(CampusStrip(i))){Focus(campuses[i]);return Wait;}
            }
            else
            {
                if(schools.Count>PageSize && ui.Hit(MoreSchools))
                {Focus(schools[a+PageSize<schools.Count?a+PageSize:0]);return Wait;}
                if(campuses.Count>PageSize && ui.Hit(MoreCampuses))
                {Focus(campuses[b+PageSize<campuses.Count?b+PageSize:0]);return Wait;}
                for(int i=a;i<Math.Min(a+PageSize,schools.Count);i++)
                    if(ui.Hit(School(i-a))){Focus(schools[i]);return Wait;}
                for(int i=b;i<Math.Min(b+PageSize,campuses.Count);i++)
                    if(ui.Hit(Campus(i-b))){Focus(campuses[i]);return Wait;}
            }
            if((blocked || catalogError!=null || CampusServices.Notice!=null || !Selected.Allows(mode)) && ui.Hit(Default))
            { Focus(0);return OpenSelected(true); }
            if(k!=null)for(int i=0;i<Math.Min(9,CampusServices.Count);i++)
                if(k[(Key)((int)Key.Digit1+i)].wasPressedThisFrame){Focus(i);return OpenSelected();}
            return accept||ui.Hit(Confirm)?OpenSelected():Wait;
        }
        if(page==Page.Begin)
        {
            if(dx!=0||dy!=0)current=1-current;
            for(int i=0;i<2;i++)
                if(ui.Hit(Begin(i)) || k!=null&&k[(Key)((int)Key.Digit1+i)].wasPressedThisFrame)
                {current=i;accept=true;}
            if(!accept)return Wait;
            if(current==0){row=0;page=Page.Setup;return Wait;}
            Day.Surprise(random);
            Lens=random.Next(3);
            return index;
        }
        row=(row+dy+3)%3;
        if(dx!=0)Set(row,(Value(row)+Values(row).Length+dx)%Values(row).Length);
        for(int r=0;r<3;r++)
        for(int i=0;i<Values(r).Length;i++)
            if(ui.Hit(Choice(r,i,Values(r).Length))){row=r;Set(r,i);}
        return accept||ui.Hit(Confirm)?index:Wait;
    }

    static void Label(ExploreJournal ui,string text,float x,float y,float w,int size,Color color) =>
        ui.Text(text,new Rect(x,y,w,40),size,color,TextAnchor.MiddleLeft);

    internal void Draw(ExploreJournal ui,string error)
    {
        ui.Dim();
        ui.Box(new Rect(133,74,1030,593),Shadow);
        ui.Tab(new Rect(125,65,1030,593),PaperWhite);
        ui.Box(new Rect(125,65,10,593),Paper.Dye(Paper.Red));
        Label(ui,page==Page.Catalog?edition.service:Selected.Name,178,98,596,30,Navy);
        ui.Text(t.Mode(mode),new Rect(692,95,410,42),21,Teal,TextAnchor.MiddleRight);
        ui.Box(new Rect(178,150,924,2),Fawn);
        ui.Button(page==Page.Catalog && CampusServices.Active==null?t.backMode:t.back,Back);
        if(page==Page.Catalog){Catalog(ui,error);return;}
        Label(ui,t.regions[region]+"    /    "+(page==Page.Begin?t.changes:t.begin[0]),178,163,750,18,Teal);
        if(page==Page.Begin)
        {
            for(int i=0;i<2;i++)
            {
                var area=Begin(i);
                bool hot=i==current || ui.Over(area);
                ui.Box(area,hot?Navy:Wheat);
                ui.Box(new Rect(area.x,area.y,area.width,6),hot?Gold:Rust);
                ui.Text(t.begin[i],new Rect(area.x,area.y+37,area.width,60),32,hot?PaperWhite:Ink);
                ui.Text(t.beginNotes[i],new Rect(area.x,area.y+107,area.width,44),19,hot?Wheat:Navy);
            }
            return;
        }
        for(int r=0;r<3;r++)
        {
            string title=r==0?t.time:Lake?(r==1?t.season:t.weather):(r==1?t.lens:t.audio);
            ui.Box(new Rect(178,214+100*r,924,84),Alpha(Wheat,.29f));
            if(r==row)ui.Box(new Rect(178,214+100*r,6,84),Seal);
            Label(ui,title,205,236+100*r,170,23,Navy);
            var values=Values(r);
            for(int i=0;i<values.Length;i++)ui.Button(values[i],Choice(r,i,values.Length),Value(r)==i,20);
        }
        ui.Button(t.start,Confirm,true,21);
    }

    void CampusList(ExploreJournal ui,CampusServices.Service s)
    {
        Label(ui,s.school,178,173,415,29,Navy);
        Label(ui,t.regions[s.region],416,174,170,18,Teal);
        var player=PlayerProfile.Current;
        ui.Text(player.id+"   /   "+edition.models[(int)player.model],new Rect(571,173,528,42),19,Teal,TextAnchor.MiddleRight);
        for(int i=0;i<campuses.Count;i++)
        {
            var item=CampusServices.At(campuses[i]);
            bool active=campuses[i]==index, open=item.Allows(mode);
            Rect row=CampusStrip(i);
            ui.Tab(row,active?Navy:ui.Over(row)?Wheat:Alpha(Fawn,.37f));
            ui.Box(new Rect(row.x,row.y,7,row.height),active?Gold:Rule);
            Label(ui,item.campus,row.x+25,row.y+17,170,24,active?PaperWhite:Ink);
            ui.Text(open?t.available:t.unavailable,new Rect(row.x+194,row.y+16,113,44),17,active?Wheat:open?Teal:Rust);
        }
        ui.Box(new Rect(534,241,2,248),Rule);
        Label(ui,edition.source,567,231,500,17,Rust);
        Label(ui,s.repository,567,269,536,s.repository.Length>47?14:19,Navy);
        Label(ui,edition.branch+"    "+s.branch,567,319,535,19,Navy);
        Label(ui,edition.pack+"    "+s.path,567,366,532,18,Navy);
        ui.Text(s.maintenance,new Rect(567,418,538,56),s.maintenance.Length>28?13:18,Teal,TextAnchor.MiddleLeft);
        Status(ui,s.Allows(mode));
    }

    void Status(ExploreJournal ui,bool open)
    {
        string status=catalogError ?? CampusServices.Notice ?? (!open?t.unsupported:null);
        ui.Text(status ?? edition.maintain,new Rect(175,500,928,45),18,status==null?Rust:Seal);
        if(status!=null)ui.Button(t.fallback,Default,false,20);
        if(open)ui.Button(t.confirm,Confirm,true,21);
        else ui.Text(t.unavailable,Confirm,20,Rust);
    }

    string catalogError;
    void Catalog(ExploreJournal ui,string error)
    {
        catalogError=error;
        var s=Selected;
        bool open=s.Allows(mode);
        if(OneSchool && campuses.Count==3)
        {
            CampusList(ui,s);
            return;
        }
        if(!OneSchool)for(int i=0;i<2;i++)ui.Button(t.regions[i],Region(i),i==region,19);
        var user=PlayerProfile.Current;
        ui.Text(user.id+"   /   "+edition.models[(int)user.model],new Rect(572,173,528,42),18,Teal,TextAnchor.MiddleRight);
        Label(ui,t.school,178,228,221,17,Rust);
        Label(ui,t.campus,423,228,170,17,Rust);
        int a=SchoolStart,b=CampusStart;
        if(schools.Count>PageSize)ui.Button(t.more,MoreSchools,false,15);
        if(campuses.Count>PageSize)ui.Button(t.more,MoreCampuses,false,15);
        for(int i=a;i<Math.Min(schools.Count,a+PageSize);i++)
        {
            var item=CampusServices.At(schools[i]);
            ui.Button(item.school,School(i-a),item.schoolId==s.schoolId,item.school.Length>10?14:18);
        }
        for(int i=b;i<Math.Min(campuses.Count,b+PageSize);i++)
        {
            var item=CampusServices.At(campuses[i]);
            ui.Button(item.campus+(item.Allows(mode)?"":" · "+t.unavailable),Campus(i-b),campuses[i]==index,item.Allows(mode)?18:15);
        }
        ui.Box(new Rect(625,238,2,254),Rule);
        Label(ui,t.regions[region]+"  /  "+s.school+"  /  "+s.campus,649,227,479,18,Navy);
        Label(ui,edition.source,649,267,449,15,Rust);
        Label(ui,s.repository,649,294,466,s.repository.Length>46?13:17,Navy);
        Label(ui,edition.branch+"    "+s.branch,649,341,465,17,Navy);
        Label(ui,edition.pack+"    "+(string.IsNullOrEmpty(s.path)?edition.builtin:s.path),649,384,465,16,Navy);
        Label(ui,s.maintenance,649,435,478,s.maintenance.Length>29?12:16,Teal);
        Status(ui,open);
    }
}
