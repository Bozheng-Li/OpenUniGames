using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using Address=TravelSheet.Address;

public partial class Letter
{
    static readonly System.Lazy<string[]> cachedFolios = new(() => new string[] {StoryText.Get("SchoolMap.001"),StoryText.Get("SchoolMap.002"),StoryText.Get("SchoolMap.003")});
    static string[] Folios => cachedFolios.Value;
    readonly Rect[] printedLabels=new Rect[320];
    readonly Address[] placesInPrint=new Address[320];
    int labelCount;

    Address ChartAt(Vector2 pointer)
    {
        for(int i=labelCount-1;i>=0;i--)
            if(placesInPrint[i]!=null&&printedLabels[i].Contains(pointer))return placesInPrint[i];
        return sheet.Touch(pointer);
    }
    int journalFrame=-1;
    static readonly Rect SheetEdge=new(1,1,844,485);

    void MapGui()
    {
        if(sheet==null)UnfoldMap();
        if(journalFrame!=Time.frameCount)
        {
            journalFrame=Time.frameCount;
            sheet.Animate(Time.unscaledDeltaTime);
        }
        Dim();
        Matrix4x4 prior=GUI.matrix;
        float lift=lowMotion?0:SmoothStep(14,0,Clamp01((Time.unscaledTime-startJournal)*6));
        GUI.matrix=prior*Matrix4x4.Translate(new Vector3(0,lift,0));
        Picture("Binding",0,0,1280,720);
        Face(CampusServices.Active?.campus ?? StoryText.Get("SchoolMap.004"),new Rect(61,59,168,45),23);
        for(int i=0;i<Folios.Length;i++)
            if(Flag(new Rect(259+i*166,61,152,40),Folios[i],leafIndex==i,19))LeafTo(i);
        if(Flag(new Rect(781,61,111,40),StoryText.Get("SchoolMap.005"),false,16))FoldMap();
        switch(leafIndex)
        {
            case 0: ChartAndIndex();break;
            case BookmarksPage: Bookmarks();break;
            case LetterPage: LetterArchive();break;
        }
        GUI.matrix=prior;
    }

    void ChartAndIndex()
    {
        if(Event.current.type==EventType.Repaint)
        {
            Fill(49,114,850,491,"d5b17d");
            GUI.DrawTextureWithTexCoords(new Rect(TravelSheet.Start,TravelSheet.Pane.size),sheet.ground,sheet.Window);
            DrawRoute();
            GUI.BeginGroup(new Rect(TravelSheet.Start,TravelSheet.Pane.size));
            try{LandscapeChart();}
            finally{GUI.EndGroup();}
        }
        for(int i=0;i<sheet.districts.Length;i++)
        {
            var button=new Rect(51+121*i,615,118,35);
            if(Flag(button,(i+1)+"  "+sheet.districts[i].name,sheet.District==i,16,Petrol))MoveSheet(i);
        }
        IndexPage();
    }

    void LandscapeChart()
    {
        var pointer=Event.current.mousePosition;
        var hover=atlasDown?null:sheet.Touch(pointer);
        System.Array.Clear(placesInPrint,0,labelCount);
        labelCount=0;
        foreach(var item in sheet.all)
        {
            var mark=sheet.Point(item.at);
            var slot=SquareAt(mark,sheet.Radius(item));
            if(!slot.Overlaps(TravelSheet.Pane))continue;
            if(item.cut)Plate(slot,item.cut);
            slot.size*=.71f;
            slot.center=mark;
            printedLabels[labelCount++]=slot;
        }
        var current=sheet.Current;
        var here=sheet.Point(P);
        if(!won)printedLabels[labelCount++]=SquareAt(sheet.Point(Goal),12);
        printedLabels[labelCount++]=SquareAt(here+new Vector2(-5,-15),18);
        if(paired)printedLabels[labelCount++]=SquareAt(sheet.Point(other.pos)+new Vector2(-5,-15),18);
        printedLabels[labelCount++]=new Rect(767,7,76,68);
        printedLabels[labelCount++]=new Rect(8,7,247,26);
        MarkPlace(hover,true,true);
        if(current!=hover)MarkPlace(current,true,false);
        if((sheet.Whole||sheet.District==6)&&sheet.Zoom<2.48f)
        {
            Region(-221,176,StoryText.Get("SchoolMap.006"));
            Region(-164,176,StoryText.Get("SchoolMap.007"));
            Region(55,182,StoryText.Get("SchoolMap.008"));
        }
        foreach(var item in sheet.Open.items)
            if(item!=current&&item!=hover && (item.detail<0 || sheet.Zoom>=2.48f ||
               Atlas.details[item.detail].number==0 && item.id is "Mingyue" or "Liushui" or "Graduate"))
                MarkPlace(item,false,false);
        foreach(var street in sheet.lanes)
        {
            if(street.vertical&&sheet.Zoom<1.74f)continue;
            if(street.id==StoryText.Get("SchoolMap.009")&&street.x>0&&sheet.Whole)continue;
            var p=sheet.Point(new Vector2(street.x,street.z));
            bool wide=!street.vertical;
            var bounds=new Rect(0,0,wide?street.id.Length*13+11:19,wide?19:street.id.Length*16+6);
            bounds.center=p;
            if(!FreeSlot(bounds))continue;
            Plate(bounds,Texture2D.whiteTexture,Cream,.85f);
            Write(street.mark,bounds.x,bounds.y-1,bounds.width,bounds.height+2,13,Buckram);
        }
        if(sheet.Zoom>2.05f)
            foreach(var item in sheet.all)
                if(item!=hover&&item!=current&&System.Array.IndexOf(sheet.Open.items,item)<0)MarkPlace(item,false,false,true);
        if(!won)
        {
            var aim=sheet.Point(Goal);
            if((aim-here).sqrMagnitude<755)
            {
                var offset=aim+new Vector2(17,-18);
                Leader(aim,offset,Buckram);
                aim=offset;
            }
            Plate(SquareAt(aim,12+Sin(Time.unscaledTime*5)*1.24f),Print("Goal"));
        }
        if(paired)Pin(sheet.Point(other.pos),!box.Hosting);
        Pin(here,paired&&!box.Hosting);
        Picture("North",776,14,51,51);
        Write(StoryText.Get("SchoolMap.010"),772,1,59,17,14);
        string legend=sheet.Whole?StoryText.Get("SchoolMap.011"):StoryText.Get("SchoolMap.012");
        Face(legend,new Rect(15,8,282,25),14,Buckram);
    }

    void Region(float x,float z,string name)
    {
        var origin=sheet.Point(new Vector2(x,z));
        var r=new Rect(0,0,69,22);
        for(int step=0;step<7;step++)
        {
            r.center=origin+Vector2.up*((step+1)/2*13*(step%2==0?-1:1));
            if(!FreeSlot(r))continue;
            Plate(r,Texture2D.whiteTexture,Petrol,.95f);
            Write(name,r.x,r.y,r.width,r.height,15,Cream);
            break;
        }
    }

    void Pin(Vector2 p,bool jade)
    {
        if(!TravelSheet.Pane.Overlaps(SquareAt(p,18)))return;
        var label=p+new Vector2(-5,-15);
        Leader(p,label,jade?Petrol:Berry);
        Plate(SquareAt(label,17.4f),Print(jade?"Marks/Jade":"Marks/Cat"));
    }

    void Leader(Vector2 p,Vector2 label,string tint)
    {
        if((label-p).sqrMagnitude<1)return;
        float turn=p.y+(label.y-p.y)*.52f;
        Fill(p.x-1,Min(turn,p.y),2,Abs(turn-p.y)+1,tint);
        Fill(Min(label.x,p.x)-1,turn-1,Abs(label.x-p.x)+2,2,tint);
        Fill(label.x-1,Min(turn,label.y),2,Abs(turn-label.y)+1,tint);
    }

    void RouteInk(Vector2 a,Vector2 b,float thickness,string tint)
    {
        var d=b-a;
        float lo=0,hi=1;
        if(!Within(a.x,d.x,TravelSheet.Pane.width)||!Within(a.y,d.y,TravelSheet.Pane.height))return;
        Stroke(TravelSheet.Start+a+lo*d,TravelSheet.Start+a+hi*d,thickness,tint);

        bool Within(float start,float span,float end)
        {
            if(Abs(span)<.001f)return start>=2&&start<=end-2;
            float first=(2-start)/span,last=(end-2-start)/span;
            lo=Max(lo,Min(first,last));
            hi=Min(hi,Max(first,last));
            return hi>lo;
        }
    }

    void DrawRoute()
    {
        for(int i=0;i<Atlas.road.Length;i++)
        {
            var walk=Atlas.road[i];
            var line=walk.points;
            bool fixedFold=i<mail.bridges;
            if(fixedFold||Crossing&&i==S-1)
            {
                for(int j=1;j<line.Length;j++)
                {
                    var a=sheet.Point(line[j-1]);
                    var b=sheet.Point(line[j]);
                    RouteInk(a,b,fixedFold?2.67f:3.31f,fixedFold?"d57e52":"e79020");
                }
            }
            var pin=sheet.Point(walk.centre);
            float radius=Min(sheet.Metre*1.64f,10);
            if(pin.x<radius*1.4f||pin.y<radius*1.4f||pin.x>TravelSheet.Pane.width-radius*1.4f||pin.y>TravelSheet.Pane.height-radius*1.4f)continue;
            pin+=TravelSheet.Start;
            var prior=AtAngle(pin,-Atan2(walk.axis.z,walk.axis.x)*Rad2Deg);
            Fill(pin.x-radius-1,pin.y-radius*.72f-1,radius*2+2,radius*1.44f+2,fixedFold?Buckram:Dull);
            Fill(pin.x-radius,pin.y-radius*.72f,radius*2,radius*1.44f,fixedFold?"f2a46f":Cream);
            for(int j=-1;j<=1;j++)Fill(pin.x+radius*j*.63f-.5f,pin.y-radius*.72f,1,radius*1.44f,fixedFold?Buckram:Dull);
            GUI.matrix=prior;
        }
        var prev=sheet.Point(P);
        foreach(var q in path)
        {
            var next=sheet.Point(q);
            RouteInk(prev,next,3,Petrol);
            prev=next;
        }
    }

    bool FreeSlot(Rect r,bool force=false)
    {
        if(!SheetEdge.Contains(r.min)||!SheetEdge.Contains(r.max))return false;
        if(!force)
            for(int j=0;j<labelCount;j++)
                if(printedLabels[j].Overlaps(r))return false;
        if(labelCount>=printedLabels.Length)return false;
        printedLabels[labelCount++]=r;
        return true;
    }

    void MarkPlace(Address item,bool important,bool hover,bool neighbour=false)
    {
        if(item==null)return;
        var pt=sheet.Point(item.at);
        if(!SheetEdge.Contains(pt))return;
        string label=important?item.name:item.shortName;
        float radius=sheet.Radius(item);
        int size=important?16:14;
        float w=12;
        foreach(char letter in label)w+=letter>255?size:letter==' '?size*.3f:size*.68f;
        var rect=new Rect(0,0,w,important?25:21);
        int tries=neighbour?4:important?26:20;
        for(int j=0;j<tries;j++)
        {
            float x=radius+w*.5f;
            float y=radius+rect.height*.5f;
            int s=j%2==0?1:-1;
            rect.center=pt+(j switch{
                0 or 1=>new Vector2(0,s*y),
                2 or 3=>new Vector2(s*x,0),
                4 or 5=>new Vector2(s*w*.33f,y),
                6 or 7=>new Vector2(s*w*.33f,-y),
                8 or 9=>new Vector2(s*x,y*.62f),
                10 or 11=>new Vector2(s*x,-y*.62f),
                12 or 13=>new Vector2(0,s*(y+23)),
                14 or 15=>new Vector2(s*(x+13),0),
                16 or 17=>new Vector2(s*x,y+6),
                18 or 19=>new Vector2(s*x,-y-6),
                20 or 21=>new Vector2(s*w*.5f,-y-29),
                22 or 23=>new Vector2(s*w*.5f,y+29),
                _=>new Vector2(0,s*y)});
            rect.x=Clamp(rect.x,3,TravelSheet.Pane.width-w-3);
            if(j==25)rect.y=Clamp(rect.y,3,TravelSheet.Pane.height-rect.height-3);
            if(!FreeSlot(rect,j==25))continue;
            placesInPrint[labelCount-1]=item;
            if(!important&&j>=4)Leader(pt,rect.center,Buckram);
            string stain=important?hover?Petrol:Berry:Cream;
            if(important)
            {
                var below=rect;
                below.position+=new Vector2(2,2);
                Plate(below,Texture2D.whiteTexture,Buckram,.51f);
                Leader(pt,rect.center,stain);
            }
            Plate(rect,Texture2D.whiteTexture,stain,important?1:.93f);
            Write(label,rect.x,rect.y,rect.width,rect.height,size,important?Cream:Blue);
            return;
        }
    }
}
