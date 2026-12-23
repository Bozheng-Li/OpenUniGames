using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;

public partial class Letter
{
    readonly Vector2[] goldChain=new Vector2[9];
    float wheelAngle,paperSpeed;
    int wheelFrame=-1;

    void Card(float x,float y,float w,float h,string col=Cream)
    {
        if(Event.current.type!=EventType.Repaint)return;
        string press=w>4.91f*h?"Slip":w>1.97f*h?"CardStock":"Petition";
        Picture(press,x+3,y+5,w,h,"71422b",.78f);
        Picture(press,x+1,y+2,w,h,"e4b16c");
        Picture(press,x,y,w,h,col);
    }

    bool Button(string line,float x,float y,float w,float h,bool hot=false)=>
        Flag(new Rect(x,y,w,h),line,hot,18,Blue);

    void PracticeSheet()
    {
        if(wheelFrame!=Time.frameCount)
        {
            wheelFrame=Time.frameCount;
            wheelAngle=lowMotion?45*ring:SmoothDampAngle(wheelAngle,45*ring,ref paperSpeed,.061f,1160,
                Min(Time.unscaledDeltaTime,.06f));
        }
        Dim(.304f);
        float x=640+Sin(Time.time*55)*shake*(lowMotion?0:16);
        Picture("Wheel",x-224,131,448,448);
        var horizontal=AtAngle(new Vector2(x,72),-1.3f);
        Card(x-194,37,388,77);
        Picture("Marks/Bone",x-165,47,56,56);
        Face(StoryText.Get("FoldingDesk.001")+Names[S],new Rect(x-96,47,268,56),23);
        GUI.matrix=horizontal;
        for(int j=0;j<8;j++)
        {
            float turn=wheelAngle+j*45;
            var prev=AtAngle(new Vector2(x,355),turn);
            Picture(j==0?"Valley":"Ridge",x-70,158,140,103);
            GUI.matrix=prev;
        }
        var arrow=AtAngle(new Vector2(x,136),90);
        Picture("Marks/Arrow",x-22,114,44,44);
        GUI.matrix=arrow;
        Write(StoryText.Get("FoldingDesk.002"),x-65,294,130,30,16,Buckram);
        Write(CeilToInt(foldTimer)+StoryText.Get("FoldingDesk.003"),x-82,321,164,57,32);
        for(int i=-1;i<=1;i++)
            Picture(i+1<miss?"RedPin":"Tack",x-10+i*28,386,20,20);
        if(notice>0)
        {
            Picture("Bubble",786,224,323,80);
            Write(note,795,228,305,54,17,Red);
        }
        string instruction=ring==0?StoryText.Get("FoldingDesk.004"):StoryText.Get("FoldingDesk.005");
        Picture("Band",407,562,472,45,Buckram,.73f);
        Picture("Band",404,558,472,45,Blue);
        Write(instruction,404,558,472,45,19,Cream);
        if(paired)
        {
            Card(406,628,468,51);
            Write(StoryText.Get("FoldingDesk.006"),406,628,468,51,19);
            return;
        }
        if(TouchDeck.Enabled)return;
        if(Flag(new Rect(351,627,155,49),StoryText.Get("FoldingDesk.007")))RingKey(-1,false);
        if(Flag(new Rect(776,627,155,49),StoryText.Get("FoldingDesk.008")))RingKey(1,false);
        if(Flag(new Rect(526,627,230,49),StoryText.Get("FoldingDesk.009"),true,20,ring==0?Petrol:Blue))RingKey(0,true);
    }

    void LetterChoices()
    {
        Dim(.4f);
        Card(326,118,632,490);
        int season=S==4?0:1;
        var prev=AtAngle(new Vector2(391,134),-9);
        Picture("TapeStrip",338,120,106,29);
        GUI.matrix=prev;
        Picture("Marks/Pen",404,159,55,55);
        Face(Notes[S],new Rect(480,158,442,57),25);
        Fill(390,230,508,1,"d6bc89");
        for(int i=0;i<3;i++)
        {
            var hit=new Rect(383,255+i*77,517,56);
            string line=Lines[season][i];
            if(!paired)
            {
                if(!Flag(hit,line,choice==i,20))continue;
                choice=i;
                Paste();
                return;
            }
            if(choice==i)Plate(hit,Print("Band"),Blue);
            Write(line,hit.x,hit.y,hit.width,hit.height,20,choice==i?Cream:Ink);
        }
        Fill(390,516,508,1,"d6bc89");
        Write(StoryText.Get("FoldingDesk.010"),370,529,552,51,18,Buckram);
    }

    void Profile()
    {
        if(Event.current.type!=EventType.Repaint)return;
        Card(939,29,312,199);
        Face(StoryText.Get("FoldingDesk.011"),new Rect(963,43,123,30),19);
        Face(StoryText.Get("FoldingDesk.012"),new Rect(1088,43,138,30),15,Buckram,TextAnchor.MiddleRight);
        var lo=Vector2.zero;
        var hi=Vector2.zero;
        for(int i=1;i<edit.joints.Length;i++)
        {
            float angle=edit.pattern[i-1]*PI/4;
            var q=goldChain[i]=goldChain[i-1]+new Vector2(Cos(angle),Sin(angle))*edit.Length;
            var p=edit.joints[i];
            lo=Vector2.Min(lo,Vector2.Min(p,q));
            hi=Vector2.Max(hi,Vector2.Max(p,q));
        }
        var mid=(lo+hi)*.5f;
        float s=Min(224/Max(.1f,hi.x-lo.x),84/Max(.1f,hi.y-lo.y));
        Vector2 Plot(Vector2 joint)=>new(1095+(joint.x-mid.x)*s,128-(joint.y-mid.y)*s);
        var origin=Plot(Vector2.zero);
        Fill(970,origin.y,244,1,"cba579");
        for(int i=1;i<edit.joints.Length;i++)
        {
            var target=Plot(goldChain[i]);
            Stroke(Plot(goldChain[i-1]),target,9,Gold);
            Plate(SquareAt(target,7.2f),Print("Tack"));
        }
        for(int i=1;i<edit.joints.Length;i++)
        {
            var end=Plot(edit.joints[i]);
            bool ready=(edit.joints[i]-goldChain[i]).sqrMagnitude<.0005f;
            Stroke(Plot(edit.joints[i-1]),end,3.65f,i==edit.selected+1?Berry:Blue);
            Plate(SquareAt(end,6.3f),Print(ready?"GreenPin":"InkPin"));
        }
        Plate(SquareAt(origin,5),Print("InkPin"));
        int count=edit.fold.Length;
        float column=254f/count;
        for(int i=0;i<count;i++)
        {
            int degrees=RoundToInt(edit.Preview(i,edit.drag)*45);
            bool active=i==edit.selected;
            float start=968+column*i;
            if(active)Picture("Stub",start,182,column,30,Blue);
            Write(degrees+"°",start,182,column,30,16,active?Cream:Buckram);
        }
    }

    void FoldGui()
    {
        Profile();
        string title=edit.Linked?StoryText.Get("FoldingDesk.013"):StoryText.Get("FoldingDesk.014");
        Card(27,29,315,104);
        Picture("Marks/Clip",48,49,59,59);
        Face(StoryText.Get("FoldingDesk.015")+S.ToString("00")+StoryText.Get("FoldingDesk.016")+title,new Rect(115,46,222,33),19);
        Face(StoryText.Get("FoldingDesk.017"),new Rect(115,78,205,29),16,Buckram);
        if(edit.Linked)
        {
            Card(27,147,315,92);
            Face(edit.Legend,new Rect(53,158,271,31),16,Petrol);
            Face(StoryText.Get("FoldingDesk.018"),new Rect(53,190,269,31),16,Buckram);
        }
        if(notice>0)
        {
            Picture("Bubble",407,24,467,76);
            Write(note,424,25,432,57,19,Berry);
        }
        for(int j=0;j<edit.fold.Length;j++)
        {
            var at=Project(edit.Handle(j));
            bool chosen=edit.selected==j;
            float r=chosen?24.5f:19.7f;
            Plate(SquareAt(at,r),Print(chosen?"RedPin":"InkPin"));
            Write((j+1).ToString(),at.x-r,at.y-r-2,2*r,2*r,chosen?19:16,Cream);
        }
        bool aligned=edit.Aligned();
        string status=aligned?StoryText.Get("FoldingDesk.019"):
            string.Format(StoryText.Get("FoldingDesk.020"), edit.selected+1, edit.fold.Length);
        Picture("Band",977,241,246,41,Buckram,.7f);
        Picture("Band",974,238,246,41,aligned?Petrol:Blue);
        Write(status,974,238,246,41,17,Cream);
        if(TouchDeck.Enabled)
        {
            // The thumb controls already handle every fold action.
            if(paired)
            {
                Card(289,582,702,104);
                Write(StoryText.Get("FoldingDesk.021"),289,595,702,40,19,Blue);
                Write(StoryText.Get("FoldingDesk.022"),289,640,702,31,17,Buckram);
            }
            else
            {
                Picture("Caption",289,608,702,49,Cream);
                Write(StoryText.Get("FoldingDesk.023"),289,608,702,49,18,Blue);
            }
            return;
        }
        if(paired)
        {
            Card(218,590,844,100);
            Write(StoryText.Get("FoldingDesk.021"),218,601,844,41,19,Blue);
            Write(StoryText.Get("FoldingDesk.022"),218,644,844,31,17,Buckram);
            return;
        }
        Picture("Caption",240,578,800,48,Cream);
        Write(StoryText.Get("FoldingDesk.023"),240,578,800,48,18,Blue);
        if(Flag(new Rect(207,641,138,45),StoryText.Get("FoldingDesk.024")))Revert();
        if(Flag(new Rect(360,641,142,45),StoryText.Get("FoldingDesk.025")))
        {
            int h=edit.Hint();
            Say(h==0?StoryText.Get("FoldingDesk.026"):h==1?StoryText.Get("FoldingDesk.027"):StoryText.Get("FoldingDesk.028"));
        }
        if(Flag(new Rect(516,641,151,45),StoryText.Get("FoldingDesk.029")))Rotate(1);
        if(Flag(new Rect(681,641,151,45),StoryText.Get("FoldingDesk.030")))Rotate(-1);
        if(Flag(new Rect(849,641,212,45),StoryText.Get("FoldingDesk.031"),true,19,aligned?Petrol:Blue))Bind();
    }
}
