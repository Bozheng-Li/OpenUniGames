using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class LibraryGate
{
    int Count
    {
        get
        {
            int n=0;
            for(int mask=earned;mask>0;mask>>=1) n+=mask&1;
            return n;
        }
    }

    void Stamps(float x,float y,float size,bool jump)
    {
        for(int i=0;i<5;i++)
        {
            bool found=(earned&(1<<i))!=0;
            var area=new Rect(x+i*(size+7),y,size,size);
            var previous=GUI.matrix;
            GUIUtility.RotateAroundPivot(i%2==0?-3:4,area.center);
            Paint(area,Art(found?new[]{"StampSpring","StampSummer","StampAutumn","StampWinter","StampAutumn"}[i]:"StampBlank"));
            var inner=new Rect(area.center.x-size*.27f,area.center.y-size*.27f,size*.54f,size*.54f);
            Block(inner,found?Verdict:Parchment);
            Line(inner,found?words.stampNames[i]:(i+1).ToString(),size>=68?Head:Body,found?Cream:Saddle);
            GUI.matrix=previous;
            if(jump && TouchDeck.Button(area))Queue("room/"+(i+2));
        }
    }

    void WalkPage()
    {
        Header(words.names[room],words.library+"   /   "+words.floor[room]);
        Key(new Rect(width-Edge-269,Edge,136,KeyHeight),words.fromHere,"listen",Verdict);
        if(!small)
        {
            Key(new Rect(width-Edge-389,Edge,112,KeyHeight),words.hide,"hide");
            Key(new Rect(width-Edge-501,Edge,104,KeyHeight),silent?words.unmute:words.mute,"sound");
            Key(new Rect(width-Edge-683,Edge,174,KeyHeight),poster.invitation,"movie",Pool);
        }
        float y=height*.5f-182;
        float w=small?94:112;
        for(int i=0;i<7;i++)
        {
            bool now=i==room;
            string paper=now?Verdict:Cream;
            var tag=new Rect(width-Edge-w-(now?14:0),y+i*52,w+(now?14:0),46);
            Key(tag,words.route[i],"room/"+i,paper);
            if(now) Block(new Rect(tag.x,tag.y,5,46),Gold);
        }
        if(room==0)Key(new Rect(width-Edge-w,y+7*52,w,46),dark?words.day:words.night,"night",Pool);
        float foot=height-Edge-82;
        float size=small?46:50;
        float left=small?width*.5f-158:Edge;
        float top=small?foot-116:foot;
        Stock(new Rect(left,top,316,82));
        Line(new Rect(left+10,top+3,296,24),words.bookmarks+"   "+Count+" / 5",Tiny,Saddle);
        Stamps(left+17,top+26,size,true);
        float start=small?Edge:360;
        float end=width-Edge;
        float boxWidth=end-start;
        Stock(new Rect(start,foot,boxWidth,82),Blue);
        float mainWidth=small?158:193;
        bool celebrating=announcement>0;
        string prompt=celebrating?words.got[room]:ready?words.quiet:words.guides[room];
        Line(new Rect(start+17,foot+7,boxWidth-mainWidth-46,37),prompt,small?Body:Chapter,
             celebrating?Gold:Cream,TextAnchor.MiddleLeft,small);
        Line(new Rect(start+17,foot+43,boxWidth-mainWidth-46,30),small?words.mapGuide:words.instruction,
            Tiny,Parchment,TextAnchor.MiddleLeft);
        string use=following?words.moving:ready?(room==6 && earned==31?words.viewStamps:words.next):
            player.Close?words.pick[room]:words.primaryLabel;
        Key(new Rect(end-mainWidth-12,foot+14,mainWidth,54),use,"use",Verdict);
        Key(new Rect(Edge,105,136,46),words.room,"notes");
        if(earned==31) Key(new Rect(Edge,159,136,46),words.album,"album",Pool);
        if(small)
        {
            Key(new Rect(Edge,height-Edge-198,120,44),words.hide,"hide");
            Key(new Rect(width-Edge-120,height-Edge-198,120,44),silent?words.unmute:words.mute,"sound");
        }
    }

    void ReaderCard()
    {
        Block(new Rect(0,0,width,height),Blue,.38f);
        float w=Min(650,width-2*Edge);
        float x=(width-w)*.5f,y=height*.5f-184;
        Stock(new Rect(x,y,w,368));
        Paint(new Rect(x+34,y+28,54,54),Art("Marks/Bookmark"));
        Line(new Rect(x+108,y+25,w-136,61),words.names[room],Head,Blue,TextAnchor.MiddleLeft);
        Block(new Rect(x+36,y+94,w-72,2),Ochre);
        Line(new Rect(x+36,y+109,w-72,111),words.notes[room],Chapter,Blue,TextAnchor.MiddleLeft,true);
        Line(new Rect(x+36,y+222,w-72,50),words.guides[room],Body,Pool,TextAnchor.MiddleLeft,true);
        Key(new Rect(x+36,y+289,182,52),words.fromHere,"listen",Pool);
        Key(new Rect(x+w-218,y+289,182,52),words.retake,"notes",Verdict);
    }

    void LastPage(bool reward)
    {
        float w=Min(width-48,682);
        float x=(width-w)*.5f;
        float y=Max(44,height*.147f-55);
        float h=reward?246:178;
        Stock(new Rect(x,y,w,h));
        Block(new Rect(x,y,6,h),Verdict);
        Paint(new Rect(x+21,y+23,73,73),Art(reward?"Marks/Bookmark":"Marks/Cat"));
        Line(new Rect(x+104,y+17,w-122,57),reward?words.complete:words.credit,Cover,Blue,TextAnchor.MiddleLeft);
        Line(new Rect(x+106,y+75,w-124,38),reward?words.reward:words.thank,Chapter,Pool,TextAnchor.MiddleLeft);
        if(reward) Stamps(width*.5f-208,y+137,78,false);
        else Line(new Rect(x+30,y+119,w-60,42),copy.mark,Tiny,Saddle,TextAnchor.MiddleCenter,true);
        float button=(w-16)/3;
        float row=height-116;
        Key(new Rect(width*.5f-136,row-60,272,47),poster.invitation+" · "+poster.title,"movie",Blue);
        Key(new Rect(x,row,button,55),words.home,"return");
        Key(new Rect(x+button+8,row,button,55),words.watchAgain,"again",Pool);
        Key(new Rect(x+2*(button+8),row,button,55),reward?words.nightEnd:words.startPlay,"use",Verdict);
        Block(new Rect(x,row+64,w,35),Blue,.92f);
        Line(new Rect(x,row+64,w,35),words.endControl,Tiny,Cream);
    }
}
