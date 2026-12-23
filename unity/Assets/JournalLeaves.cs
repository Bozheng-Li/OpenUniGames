using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;
using Address=TravelSheet.Address;

public partial class Letter
{
    bool Collected(Address mark)=>mark.detail<0&&(mark.side>=0?(mail.visits&(1L<<mark.side))!=0:mark.site<S);

    void IndexPage()
    {
        Face(sheet.Open.name,new Rect(944,61,168,38),24);
        if(Flag(new Rect(1122,62,44,35),"‹",false,25))MoveSheet(sheet.District-1);
        if(Flag(new Rect(1172,62,44,35),"›",false,25))MoveSheet(sheet.District+1);
        Face(sheet.Open.caption,new Rect(941,113,288,33),14,Buckram);
        var list=sheet.Open.items;
        const int rows=11;
        int count=(list.Length+rows-1)/rows;
        int group=Max(0,System.Array.IndexOf(list,sheet.Current))/rows;
        int first=group*rows;
        float step=Min(37,(count>1?268f:300f)/Min(rows,list.Length));
        if(count>1)
        {
            int requested=group;
            if(Flag(new Rect(944,418,77,31),StoryText.Get("JournalLeaves.001"),false,14,Petrol))requested=(group+count-1)%count;
            if(Flag(new Rect(1143,418,77,31),StoryText.Get("JournalLeaves.002"),false,14,Petrol))requested=(group+1)%count;
            Write((group+1)+" / "+count,1022,418,120,31,15,Buckram);
            if(requested!=group)sheet.Choose(list[requested*rows],true);
        }
        for(int i=first;i<Min(first+rows,list.Length);i++)
        {
            var place=list[i];
            var r=new Rect(942,149+(i-first)*step,279,step-1);
            bool current=place==sheet.Current;
            bool hover=r.Contains(Event.current.mousePosition);
            bool visited=Collected(place);
            if(current||hover)Plate(r,Texture2D.whiteTexture,hover?Season[0]:Ghost);
            if(current)Fill(r.x,r.y,4,r.height,Red);
            string code=sheet.District==0?(i+1).ToString("00"):place.detail>=0?StoryText.Get("JournalLeaves.003"):visited?StoryText.Get("JournalLeaves.004"):"·";
            Write(code,r.x+6,r.y,29,r.height,15,visited?Berry:Dull);
            Face(place.name,new Rect(r.x+38,r.y,r.width-64,r.height),16,current?Berry:Blue);
            if(visited)Picture("Paw",r.x+248,r.y+(r.height-21)/2,21,21);
            if(Hit(r)){sheet.Choose(place,place==sheet.Current);messageUntil=0;}
        }
        var mark=sheet.Current;
        string aid=paired?StoryText.Get("JournalLeaves.005"):Available(mark)?StoryText.Get("JournalLeaves.006"):StoryText.Get("JournalLeaves.007");
        Fill(945,455,269,1,"d6b788");
        if(mark.cut)Plate(new Rect(939,462,68,68),mark.cut);
        int offset=mark.cut?1009:945;
        var note=MapNotice??mark.caption;
        Face(mark.shortName,new Rect(offset,463,1223-offset,34),18,Petrol);
        float distance=Gap(P,mark.arrival);
        Face(distance<.8f?StoryText.Get("JournalLeaves.008"):string.Format(StoryText.Get("JournalLeaves.009"), CeilToInt(distance*13/(4.6f*PI))),new Rect(offset,494,1220-offset,27),15,Buckram);
        Face(note,new Rect(946,530,268,49),15,MapNotice==null?Blue:Berry,TextAnchor.UpperLeft,true);
        if(Flag(new Rect(944,581,272,36),aid,true,17))StartMappedWalk(mark);
        if(Flag(new Rect(944,623,won?257:119,30),StoryText.Get("JournalLeaves.010"),false,15))LocateReader();
        if(!won&&Flag(new Rect(1073,623,128,30),StoryText.Get("JournalLeaves.011"),false,15))LocateFold();
    }

    void Bookmarks()
    {
        Face(StoryText.Get("JournalLeaves.012"),new Rect(72,118,425,43),26);
        Face(string.Format(StoryText.Get("JournalLeaves.013"), S),new Rect(630,119,228,42),18,Buckram,TextAnchor.MiddleRight);
        for(int i=0;i<12;i++)
        {
            int mark=i==11?0:i;
            int season=i<=3?0:i<=6?1:i<=8?2:3;
            var item=sheet[Atlas.site[mark].id];
            Rect strip=new(66+411*(i/6),178+(i%6)*70,388,62);
            bool selected=i==read,hover=strip.Contains(Event.current.mousePosition);
            if(selected||hover)Plate(strip,Texture2D.whiteTexture,selected?Season[season]:Ghost);
            Fill(strip.x,strip.y+4,5,strip.height-8,i>=S?"e0ca9e":selected?Red:Petrol);
            Write((i+1).ToString("00"),strip.x+5,strip.y,49,strip.height,19,i<S?Berry:Dull);
            Texture2D stamp=item.cut?item.cut:sheet["TwinHalls"].cut;
            Plate(new Rect(strip.x+51,strip.y+2,58,58),stamp,null,i<S?1:.48f);
            Face(Names[i],new Rect(strip.x+124,strip.y,255,strip.height),20,i<S?Blue:Dull);
            if(i<S)Picture("Paw",strip.x+339,strip.y+13,35,35);
            if(Hit(strip)){read=i;messageUntil=0;}
        }
        Face(StoryText.Get("JournalLeaves.014"),new Rect(72,610,711,39),17,Buckram);
        if(read<0)read=Clamp(S-1,0,11);
        int chapter=read==11?0:read;
        var info=sheet[Atlas.site[chapter].id];
        var cut=info.cut?info.cut:sheet["TwinHalls"].cut;
        Face(StoryText.Get("JournalLeaves.015")+(read+1).ToString("00")+StoryText.Get("JournalLeaves.016"),new Rect(945,58,237,41),23);
        Plate(new Rect(956,135,246,246),cut,null,read<S?1:.55f);
        Face(Names[read],new Rect(943,385,277,42),22,Blue,TextAnchor.MiddleCenter);
        Face(MapNotice??(read<S?Notes[read]:info.caption),new Rect(955,440,254,89),19,Buckram,TextAnchor.UpperCenter,true);
        if(read<S&&!paired&&!InTransit)
        {
            if(Flag(new Rect(954,557,244,46),StoryText.Get("JournalLeaves.017"),true))BookmarkWalk();
        }
        else Write(read>=S?StoryText.Get("JournalLeaves.018"):paired?StoryText.Get("JournalLeaves.019"):StoryText.Get("JournalLeaves.020"),945,552,271,57,17,Petrol);
        if(Flag(new Rect(954,613,244,35),StoryText.Get("JournalLeaves.021"),false,16))
        {
            LeafTo(0);
            sheet.Switch(0);
            sheet.Choose(info,true);
        }
    }

    void LetterArchive()
    {
        Face(StoryText.Get("JournalLeaves.022"),new Rect(220,148,506,54),32,Blue,TextAnchor.MiddleCenter);
        for(int j=0;j<4;j++)
        {
            var p=new Vector2(147+j%2*650,216+j/2*292);
            Ticket(j,p,69,j<Stamps,j%2==0?-5:4);
        }
        for(int i=0;i<6;i++)Fill(235,267+49*i,478,1,"d7c6a5");
        Face(StoryText.Get("JournalLeaves.023"),new Rect(240,219,441,48),20,Buckram);
        Face(mail.first<0?StoryText.Get("JournalLeaves.024"):Lines[0][mail.first],new Rect(255,269,467,47),22,mail.first<0?Buckram:Blue);
        Face(mail.last<0?StoryText.Get("JournalLeaves.025"):Lines[1][mail.last],new Rect(255,318,467,47),22,mail.last<0?Buckram:Blue);
        Face(won?Notes[11]:"",new Rect(255,368,467,47),21,Berry);
        Face(paired?StoryText.Get("JournalLeaves.026"):StoryText.Get("JournalLeaves.027"),new Rect(345,416,288,47),19,Buckram,TextAnchor.MiddleRight);
        Picture("Paw",638,417,42,42);
        for(int i=0;i<4;i++)
        {
            Rect card=new(321+i*75,477,54,67);
            Fill(card.x+3,card.y+3,54,67,"caa36c");
            Fill(card.x,card.y,54,67,i<Cards?Season[i]:Ghost);
            Write(i<Cards?"1234"[i].ToString():"·",card.x,card.y,54,67,27,Blue);
        }
        Face(string.Format(StoryText.Get("JournalLeaves.028"), Stamps, Cards, Scraps, 3-mail.repairs, mail.moves),new Rect(81,566,777,35),17,Petrol,TextAnchor.MiddleCenter);
        if(won&&Flag(new Rect(349,608,239,41),StoryText.Get("JournalLeaves.029"),true))ReadLetter();
        if(won&&(!paired||box.Hosting)&&!replay)
        {
            bool ready=renewUntil>Time.unscaledTime;
            if(Flag(new Rect(653,611,226,37),ready?StoryText.Get("JournalLeaves.030"):StoryText.Get("JournalLeaves.031"),ready,16,Berry))
            {
                if(ready)KeepAndRestart(paired);
                else renewUntil=Time.unscaledTime+4;
            }
        }
        Face(paired?StoryText.Get("JournalLeaves.032"):StoryText.Get("JournalLeaves.033"),new Rect(945,60,251,39),24);
        if(paired)
        {
            if(mail.flowerSeal)
            {
                Picture("StampSpring",1012,142,137,137);
                Face(string.Format(StoryText.Get("JournalLeaves.034"), MeetingHour, MeetingTick*5),new Rect(938,290,291,44),19,Berry,TextAnchor.MiddleCenter);
            }
            if(HasPostcard)
            {
                if(Flag(new Rect(962,409,237,44),StoryText.Get("JournalLeaves.035"),true))
                {
                    lastNote=replay?lastNote:LocalRecords.GetString(LocalNoteKey);
                    readingNote=true;
                    arrived=Time.unscaledTime-1;
                }
            }
            else Face(StoryText.Get("JournalLeaves.036"),new Rect(966,399,228,104),20,Petrol,TextAnchor.UpperCenter,true);
            Face(StoryText.Get("JournalLeaves.037"),new Rect(948,547,265,44),17,Buckram,TextAnchor.MiddleCenter);
            return;
        }
        for(int i=0;i<4;i++)
        {
            float y=151+i*86;
            var block=new Rect(942,y,276,67);
            if(memoryRow==i||block.Contains(Event.current.mousePosition))Plate(block,Texture2D.whiteTexture,Season[i]);
            Ticket(i,new Vector2(976,y+34),27,Found(i));
            Face(Found(i)?Titles[i]:(StoryText.Get("JournalLeaves.038")[i]+StoryText.Get("JournalLeaves.039")),new Rect(1014,y+5,205,32),18);
            Face(Found(i)?StoryText.Get("JournalLeaves.040"):StoryText.Get("JournalLeaves.041"),new Rect(1014,y+33,199,30),15,Buckram);
            if(Hit(block))MarginPage(i);
        }
        Face(Found(memoryRow)?Margins[memoryRow]:Clues[memoryRow],new Rect(956,508,249,87),18,Blue,TextAnchor.UpperLeft,true);
        Face(StoryText.Get("JournalLeaves.042"),new Rect(951,602,246,42),16,Buckram);
    }
}
