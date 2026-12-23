using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class LibraryGate
{
    const string Verdict="b5392c", Saddle="754932", Ochre="e6bb74", Pool="205d61", Parchment="fff4db";
    const int Tiny=16, Body=18, Chapter=22, Head=28, Cover=38;
    const float Edge=24, KeyHeight=44, Gap=8;
    readonly Dictionary<string,Texture2D> cuts=new();
    GUIStyle type;
    float width,height;
    bool small;

    Texture2D Art(string name)
    {
        if(!cuts.TryGetValue(name,out var tex))
            cuts.Add(name,tex=Resources.Load<Texture2D>("Stationery/"+name));
        return tex;
    }

    static void Paint(Rect rect,Texture2D image,string ink=null,float alpha=1)
    {
        if(Event.current.type!=EventType.Repaint || !image)return;
        Color white=GUI.color;
        var tint=ink==null?Color.white:Dye(ink);
        tint.a=alpha;
        GUI.color=tint;
        GUI.DrawTexture(rect,image);
        GUI.color=white;
    }
    static void Block(Rect r,string dye,float opacity=1)=>Paint(r,Texture2D.whiteTexture,dye,opacity);

    void Line(Rect r,string phrase,int size=Body,string dye=Blue,TextAnchor where=TextAnchor.MiddleCenter,bool wrap=false)
    {
        if(Event.current.type!=EventType.Repaint || string.IsNullOrEmpty(phrase))return;
        type.fontSize=size;
        type.alignment=where;
        type.wordWrap=wrap;
        type.normal.textColor=Dye(dye);
        GUI.Label(r,phrase,type);
    }

    void Stock(Rect box,string shade=Cream)
    {
        Block(new Rect(box.x+2,box.y+3,box.width,box.height),Saddle,.34f);
        Block(box,shade);
        if(shade==Cream)Paint(box,Art("CardStock"),null,.72f);
    }

    bool Key(Rect area,string text,string code,string color=Cream,int size=Body)
    {
        bool hot=area.Contains(Event.current.mousePosition);
        string paper=hot?(color==Verdict?Pool:Verdict):color;
        Stock(area,paper);
        if(hot) Block(new Rect(area.x,area.yMax-3,area.width,3),Gold);
        Line(area,text,size,paper==Cream?Blue:Cream);
        bool pressed=TouchDeck.Button(area);
        if(pressed)Queue(code);
        return pressed;
    }

    void CoverTicket()
    {
        float x=width-Edge-300,y=height-169;
        float filmY=y-94;
        FilmTicket(x,filmY);
        var area=new Rect(x,y,300,80);
        bool hover=area.Contains(Event.current.mousePosition);
        var last=GUI.matrix;
        GUIUtility.RotateAroundPivot(-1.4f,area.center);
        Stock(area);
        Block(new Rect(x,y,6,80),Verdict);
        Paint(new Rect(x+14,y+9,62,62),Art("Marks/Cat"));
        Line(new Rect(x+85,y+7,186,34),words.feature,Head,hover?Verdict:Blue,TextAnchor.MiddleLeft);
        Line(new Rect(x+86,y+40,171,29),words.badge,Tiny,Pool,TextAnchor.MiddleLeft);
        Block(new Rect(x+248,y+17,36,42),hover?Pool:Verdict);
        Line(new Rect(x+248,y+16,36,42),"›",Chapter,Cream);
        if(TouchDeck.Button(area))Queue("visit");
        GUI.matrix=last;
        if(failedUntil>Time.unscaledTime)
        {
            Stock(new Rect(x,filmY-48,300,44),Blue);
            Line(new Rect(x,filmY-48,300,44),words.againDoor,Body,Cream);
        }
    }

    void OnGUI()
    {
        if(!story||!font||mode==Play.Campus&&!CanOpen)return;
        type??=new GUIStyle(GUI.skin.label)
        {
            font=font,padding=new RectOffset(),margin=new RectOffset(),
            alignment=TextAnchor.MiddleCenter,clipping=TextClipping.Clip,richText=false
        };
        var previous=GUI.matrix;
        int order=GUI.depth;
        GUI.depth=-880;
        Rect safe=Screen.safeArea;
        if (safe.width<=0||safe.height<=0) safe=new Rect(0,0,Screen.width,Screen.height);
        float pixel=Min(safe.width/1280f,safe.height/720f);
        small=safe.width/safe.height<1.204f;
        if(small)pixel=Min(safe.width/680f,safe.height/750f);
        width=safe.width/pixel;
        height=safe.height/pixel;
        float oy=Screen.height-safe.yMax;
        GUI.matrix=Matrix4x4.TRS(V(safe.x,oy),Quaternion.identity,V(pixel,pixel,1));
        try
        {
            if(mode==Play.Campus) { if(!TouchDeck.Enabled)CoverTicket();return; }
            if(InCinema) { ProjectionPage();return; }
            if(mode==Play.Album||mode==Play.Last) { LastPage(mode==Play.Album);return; }
            if(hidden)
            {
                if(TouchDeck.Enabled)
                {
                    if(TouchDeck.Button(new Rect(0,0,width,height)))Queue("hide");
                }
                else if(Event.current.type==EventType.MouseDown){Queue("hide");Event.current.Use();}
                return;
            }
            if(mode==Play.Voice) VoicePage();
            else if(notes) ReaderCard();
            else
            {
                WalkPage();
                var e=Event.current;
                if(!TouchDeck.Enabled && e.type==EventType.MouseDown&&e.button==0 && e.mousePosition.y>106 &&
                   e.mousePosition.y<height-134 && e.mousePosition.x<width-135)
                {
                    Foot(new Vector2(safe.x+e.mousePosition.x*pixel,oy+e.mousePosition.y*pixel));
                    e.Use();
                }
            }
            if(veil>0) Block(new Rect(0,0,width,height),Parchment,veil*.91f);
        }
        finally {GUI.matrix=previous;GUI.depth=order;}
    }

    void Header(string heading,string tag)
    {
        float w=small?296:342;
        Stock(new Rect(Edge,Edge,w,64));
        Block(new Rect(Edge,Edge,5,64),Verdict);
        Paint(new Rect(Edge+13,Edge+6,51,51),Art("Marks/Cat"));
        Line(new Rect(Edge+73,Edge+6,w-78,22),tag,Tiny,Pool,TextAnchor.MiddleLeft);
        Line(new Rect(Edge+72,Edge+25,w-77,34),heading,Chapter,Blue,TextAnchor.MiddleLeft);
        Key(new Rect(width-Edge-125,Edge,125,KeyHeight),words.home,"return");
    }

    static string Timestamp(float s) => $"{FloorToInt(s/60):00}:{FloorToInt(s)%60:00}";

    void VoicePage()
    {
        Header(words.headings[voiceMark],words.badge+"   /   "+(voiceMark+1).ToString("00")+"    "+Timestamp(seconds));
        float right=width-Edge-125-Gap;
        Key(new Rect(right-136,Edge,136,KeyHeight),words.startPlay,"free",Verdict);
        if(!small)
        {
            Key(new Rect(right-264,Edge,120,KeyHeight),words.hide,"hide");
            Key(new Rect(right-392,Edge,120,KeyHeight),silent?words.unmute:words.mute,"sound");
            Key(new Rect(right-574,Edge,174,KeyHeight),poster.invitation,"movie",Pool);
        }
        var line=copy.segments[voiceMark];
        if(captions)
        {
            int fontSize=small?Chapter:Head;
            float max=width-Edge*2;
            float span=Min(max,Max(312,line.narration.Length*fontSize+66));
            float h=span>=max-1 ? 94:58;
            float y=height-h-(small?174:113);
            Stock(new Rect((width-span)/2,y,span,h),Blue);
            Block(new Rect((width-span)/2,y,6,h),Ochre);
            Line(new Rect((width-span)/2+15,y+2,span-30,h-4),line.narration,fontSize,Cream,TextAnchor.MiddleCenter,true);
        }
        float trackY=height-Edge-KeyHeight;
        bool extra=small;
        float trackX=extra?Edge:Edge+140;
        float spanTrack=(width-trackX-(extra?Edge:Edge+158))/10;
        for(int i=0;i<10;i++)
        {
            var area=new Rect(trackX+i*spanTrack,trackY,spanTrack-4,KeyHeight);
            string ink=i==voiceMark?Verdict:i<voiceMark?Pool:Blue;
            if(area.Contains(Event.current.mousePosition))ink=Verdict;
            Block(area,ink,.955f);
            Line(area,(i+1).ToString("00"),Body,Cream);
            if(i==voiceMark)
            {
                float u=InverseLerp(line.start,line.end,seconds);
                Block(new Rect(area.x,area.yMax-5,area.width*u,5),Gold);
            }
            if(TouchDeck.Button(area))Queue("mark/"+i);
        }
        float row=extra?trackY-KeyHeight-Gap:trackY;
        Key(new Rect(Edge,row,132,KeyHeight),paused?words.resume:words.pause,"listen",Blue,Chapter);
        Key(new Rect(width-Edge-154,row,154,KeyHeight),words.spoken+"  "+(captions?words.on:words.off),"captions");
        if(extra)
        {
            Key(new Rect(Edge+140,row,128,KeyHeight),words.hide,"hide");
            Key(new Rect(Edge+276,row,128,KeyHeight),silent?words.unmute:words.mute,"sound");
        }
        if(paused && !extra)
        {
            var r=new Rect(width*.5f-274,101,548,41);
            Block(r,Blue,.94f);
            Line(r,words.tourhelp,Tiny,Cream);
        }
    }
}
