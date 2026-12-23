using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class LibraryGate
{
    void FilmTicket(float x,float y)
    {
        var area=new Rect(x,y,300,80);
        bool hover=area.Contains(Event.current.mousePosition);
        var last=GUI.matrix;
        GUIUtility.RotateAroundPivot(1.07f,area.center);
        Stock(area,hover?Pool:Verdict);
        Block(new Rect(x+5,y+5,290,1),Ochre);
        Block(new Rect(x+5,y+74,290,1),Ochre);
        for(int j=0;j<8;j++)Block(new Rect(x+234,y+8+j*8,2,4),Parchment,.74f);
        Block(new Rect(x+14,y+17,53,44),Blue);
        for(int j=0;j<6;j++)
        {
            Block(new Rect(x+18+j*8,y+20,5,4),Cream);
            Block(new Rect(x+18+j*8,y+54,5,4),Cream);
        }
        for(int j=0;j<17;j++)
            Block(new Rect(x+34+j,y+28+j*.62f,1.1f,21-j*1.24f),Parchment);
        Line(new Rect(x+77,y+7,155,35),poster.invitation,24,Cream,TextAnchor.MiddleLeft);
        Line(new Rect(x+78,y+41,155,26),poster.stub,Tiny,Parchment,TextAnchor.MiddleLeft);
        Block(new Rect(x+248,y+17,36,42),Parchment);
        Line(new Rect(x+248,y+16,36,42),"›",Chapter,Verdict);
        if(TouchDeck.Button(area))Queue("movie");
        GUI.matrix=last;
    }

    void ProjectionPage()
    {
        bool end=mode==Play.AfterMovie;
        if(!end&&!paused)
        {
            if(captions)
            {
                var line=copy.segments[copy.Chapter(seconds)];
                Block(new Rect(36,height-101,width-72,72),Blue,.88f);
                Line(new Rect(54,height-98,width-108,66),line.narration,Body,Cream,TextAnchor.MiddleCenter,true);
            }
            var e=Event.current;
            if(TouchDeck.Enabled)
            {
                if(TouchDeck.Button(new Rect(0,0,width,height)))Queue("listen");
            }
            else if(e.type==EventType.MouseDown&&e.button==0)
            {
                Queue("listen");
                e.Use();
            }
            return;
        }
        Block(new Rect(0,0,width,height),Blue,end?.12f:.42f);
        float w=Min(750,width-54), x=(width-w)*.5f;
        float y=end?Max(44,height*.106f):height*.5f-178;
        float h=end?158:323;
        Stock(new Rect(x,y,w,h));
        Block(new Rect(x,y,7,h),Verdict);
        Paint(new Rect(x+26,y+19,75,75),Art("Marks/Bookmark"));
        Line(new Rect(x+118,y+19,w-236,46),end?poster.applause:poster.title,Cover,Blue,TextAnchor.MiddleLeft);
        Line(new Rect(x+120,y+68,w-142,32),end?words.credit+" · "+words.library:poster.invitation+"  /  "+poster.program,
            Chapter,Pool,TextAnchor.MiddleLeft);
        if(end)
        {
            Block(new Rect(x+28,y+104,w-56,2),Ochre);
            Line(new Rect(x+18,y+110,w-36,43),copy.mark,Tiny,Saddle,TextAnchor.MiddleCenter,true);
        }
        else
        {
            Line(new Rect(x+w-166,y+32,140,30),Timestamp(seconds)+" / 01:30",Body,Saddle,TextAnchor.MiddleRight);
            float left=x+26, span=w-52;
            for(int j=0;j<copy.segments.Length;j++)
            {
                var chapter=copy.segments[j];
                var r=new Rect(left+span*chapter.start/90,y+118,span*(chapter.end-chapter.start)/90-3,30);
                bool now=seconds>=chapter.start && seconds<chapter.end;
                Block(r,now?Verdict:seconds>=chapter.end?Pool:Blue);
                if(now)Block(new Rect(r.x,r.yMax-4,r.width*InverseLerp(chapter.start,chapter.end,seconds),4),Gold);
                Line(r,(j+1).ToString("00"),Tiny,Cream);
                if(TouchDeck.Button(r))Queue("film/"+j);
            }
            float cw=(span-24)/4;
            Key(new Rect(left,y+162,cw,40),words.back,"back",Pool);
            Key(new Rect(left+cw+8,y+162,cw,40),words.forward,"ahead",Pool);
            Key(new Rect(left+2*(cw+8),y+162,cw,40),words.spoken+"  "+(captions?words.on:words.off),"captions",Blue);
            Key(new Rect(left+3*(cw+8),y+162,cw,40),silent?words.unmute:words.mute,"sound",Blue);
            Line(new Rect(left,y+211,span,28),poster.controls,Tiny,Saddle);
        }
        float bx=x+(end?0:26);
        float bw=(w-24-(end?0:52))/4;
        float by=end?height-103:y+251;
        Key(new Rect(bx,by,bw,49),end?poster.replay:poster.resume,"listen",Verdict,Chapter);
        Key(new Rect(bx+bw+8,by,bw,49),poster.startWalk,"free",Pool);
        Key(new Rect(bx+2*(bw+8),by,bw,49),poster.guide,"guide",Blue);
        Key(new Rect(bx+3*(bw+8),by,bw,49),poster.leave,"return");
    }
}
