using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public partial class Letter
{
    const string Berry="af3326",Petrol="226369",Buckram="864c34",Ghost="f6e5c2",Dull="836145";
    static readonly string[] SeasonsInInk={"StampSpring","StampSummer","StampAutumn","StampWinter"};
    readonly Dictionary<string,Texture2D> scraps=new();
    Texture2D Print(string name)
    {
        if(scraps.TryGetValue(name,out var print))return print;
        print=Resources.Load<Texture2D>("Stationery/"+name);
        if(!print)throw new InvalidOperationException("Missing stationery "+name);
        scraps.Add(name,print);
        return print;
    }

    static void Plate(Rect where,Texture2D image,string tint=null,float alpha=1)
    {
        if(Event.current.type!=EventType.Repaint||!image)return;
        Color paper=tint==null?Color.white:Dye(tint);
        paper.a*=alpha;
        GUI.color=paper;
        GUI.DrawTexture(where,image);
        GUI.color=Color.white;
    }

    static Rect SquareAt(Vector2 p,float r)=>new(p.x-r,p.y-r,r*2,r*2);
    void Picture(string name,float x,float y,float w,float h,string tint=null,float alpha=1)=>
        Plate(new Rect(x,y,w,h),Print(name),tint,alpha);

    void Dim(float weight=.52f)
    {
        var saved=GUI.matrix;
        GUI.matrix=Matrix4x4.identity;
        Plate(new Rect(-1,-1,Screen.width+2,Screen.height+2),Texture2D.whiteTexture,Blue,weight);
        GUI.matrix=saved;
    }

    void Face(string line,Rect frame,int size=18,string pigment=Blue,TextAnchor alignment=TextAnchor.MiddleLeft,bool wrap=false)
    {
        if(Event.current.type!=EventType.Repaint)return;
        text.fontSize=size;
        text.normal.textColor=Dye(pigment);
        text.alignment=alignment;
        text.wordWrap=wrap;
        GUI.Label(frame,line,text);
        text.alignment=TextAnchor.MiddleCenter;
        text.wordWrap=false;
    }

    static bool Hit(Rect area)=>TouchDeck.Button(area);

    bool Flag(Rect where,string line,bool chosen=false,int fontSize=18,string pigment=Blue)
    {
        bool over=where.Contains(Event.current.mousePosition);
        bool hold=over&&GUIUtility.hotControl!=0;
        string file=where.width>185?"Band":"Stub";
        if(chosen||over)
        {
            var behind=where;
            behind.position+=new Vector2(2,3);
            Plate(behind,Print(file),Buckram,.5f);
        }
        string tint=hold?Ink:over?Berry:chosen?pigment:Ghost;
        Plate(where,Print(file),tint);
        Write(line,where.x,where.y,where.width,where.height,fontSize,over||chosen?Cream:Blue);
        return Hit(where);
    }

    static Matrix4x4 AtAngle(Vector2 centre,float degrees)
    {
        var previous=GUI.matrix;
        GUI.matrix=previous*Matrix4x4.Translate(centre)*Matrix4x4.Rotate(Quaternion.Euler(0,0,degrees))*Matrix4x4.Translate(-centre);
        return previous;
    }

    void Ticket(int season,Vector2 centre,float radius,bool earned,float angle=0)
    {
        var prior=AtAngle(centre,angle);
        Plate(SquareAt(centre,radius),Print(earned?SeasonsInInk[season]:"StampBlank"));
        if(!earned)Write(StoryText.Get("Stationery.001")[season].ToString(),centre.x-radius,centre.y-radius,2*radius,2*radius,RoundToInt(radius*.78f),Buckram);
        GUI.matrix=prior;
    }
}
