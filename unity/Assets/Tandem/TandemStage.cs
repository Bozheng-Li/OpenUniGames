using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public partial class Letter
{
    Transform theatre,plinth,leftMark,rightMark,passingLetter,mealLeft,mealRight;
    StoryFigure preview;
    TandemArt tableau;
    PaperModel backdrop;
    int shown=-1,lastLine=-1,lastCue=-1;
    bool previewBlue,hot,cold;
    Vector3 storyFocus;
    float storyRange;

    internal void OpenTandem(bool campusStory=false)
    {
        if(!enabled||changingPage||!title||panel||replay)return;
        gameObject.AddComponent<TandemDriver>().Open(this,saveSpace+(campusStory?"Foldbook.Tandem.Walk.1":"Foldbook.Tandem.1"),campusStory);
    }
    internal void DisposeTandem()
    {
        preview?.Dispose();
        preview=null;
        tableau?.Dispose();
        tableau=null;
        if(theatre)
        {
            theatre.gameObject.SetActive(false);
            Destroy(theatre.gameObject);
        }
    }
    Transform StampRing(string tint,string mark)
    {
        var stamp=Group(theatre,title:"Activation point");
        Oval(stamp,0,.021f,0,.89f,.89f,tint,true);
        Oval(stamp,0,.027f,0,.8f,.8f,Cream,true);
        Oval(stamp,0,.033f,0,.723f,.723f,tint,true);
        for(int i=0;i<12;i++)
        {
            float u=i*PI/6;
            Box(stamp,.84f*Sin(u),.039f,.84f*Cos(u),.078f,.012f,.088f,Gold).localEulerAngles=V(0,30*i);
        }
        Label(stamp,mark,0,.049f,.019f,mark.Length==1?.72f:.44f,Cream).localEulerAngles=V(90);
        return stamp;
    }
    void SetScene(TandemBook book,int chapter)
    {
        DisposeTandem();
        shown=chapter;
        theatre=Group(null,0,150,0,"Four chapters");
        var page=book.chapters[Max(0,chapter)];
        backdrop=Instantiate(campus.Artwork(page.backdrop),theatre,false);
        backdrop.transform.localPosition=page.offset;
        backdrop.transform.localScale=Vector3.one*page.scale;
        backdrop.gameObject.SetActive(true);
        if(chapter==1)FarBank();
        if(chapter<0)
        {
            for(int i=0;i<3;i++)Sheet(theatre,i*.13f,-.21f*i-.11f,2,24,18,i==0?"efc584":i==1?Cream:"ce8b57");
            plinth=Group(theatre,1.62f,0,0,"Try a costume");
            for(int i=0;i<6;i++)Oval(plinth,0,-.1f+.024f*i,0,1.67f-.051f*i,1.42f-.051f*i,
                i==5?Cream:i%2==0?Brown:Gold,true);
        }
        else
        {
            tableau=new TandemArt(theatre,campus);
            leftMark=StampRing(book.ink[0],book.flame);
            rightMark=StampRing(book.ink[1],book.water);
            passingLetter=Group(theatre,title:"Relay letter");
            Box(passingLetter,0,0,0,.67f,.43f,.046f,Cream);
            for(int i=-1;i<=1;i+=2)
                Box(passingLetter,.156f*i,.09f,-.028f,.38f,.023f,.01f,Brown).localEulerAngles=V(0,0,i*32);
            Oval(passingLetter,0,0,-.04f,.066f,.066f,Red);
            mealLeft=StampRing(book.ink[0],book.meals[0]);
            mealRight=StampRing(book.ink[1],book.meals[1]);
            mealLeft.localPosition=V(-3,0,-2);
            mealRight.localPosition=V(3,0,-2);
        }
        bool midnight=chapter==1;
        bool fall=chapter==2;
        canopy.SetColor("_High",midnight?inkSky:fall?autumnSky:chapter==3?summerSky:springSky);
        cam.backgroundColor=RenderSettings.fogColor=midnight?snowHaze:fall?autumnHaze:springHaze;
        canopy.SetColor("_Horizon",cam.backgroundColor);
        RenderSettings.fogStartDistance=midnight?19:21;
        RenderSettings.fogEndDistance=midnight?42:45;
        cam.fieldOfView=chapter<0?39:43;
        windowLight.color=midnight?nightLamp:fall?lowSun:stockLight;
        windowLight.intensity=exposure*(midnight?.73f:1);
        windowLight.transform.rotation=windowAxis;
        Shader.SetGlobalFloat("_Evening",midnight?1:0);
        Shader.SetGlobalFloat("_Sunset",fall?1:0);
        Shader.SetGlobalFloat("_InkDepth",0);
        Shader.SetGlobalVector("_Reader",Vector4.zero);
        Shader.SetGlobalVector("_Friend",Vector4.zero);
        for(int i=0;i<beds.Length;i++)
        {
            beds[i].volume=i==0&&midnight?.16f:i==2&&fall?.15f:0;
            beds[i].panStereo=0;
        }
        music.pitch=page.pitch;
        music.volume=.049f;
        storyFocus=V(0,.93f,.1f);
        storyRange=14.7f;
        hot=cold=false;
        lastLine=lastCue=-1;
        PaperAction(turnLeaf);
    }
    void FarBank()
    {
        var bank=Group(theatre,title:"Lakeside steps");
        // Re-seat the arc hall, its forecourt benches and bicycles on the far bank.
        Sheet(bank,0,-.122f,15.7f,38,15.42f,"4c856d");
        Sheet(bank,0,-.019f,15.83f,37.6f,14.92f,"bca87e");
        Sheet(bank,0,.057f,16,37.5f,14.5f,"d4bd92");
        for(int index=-6;index<=6;index++)
        {
            float x=index*2.16f;
            Box(bank,x,.379f,8.86f,.082f,.63f,.079f,Blue);
            Box(bank,x,.759f,8.86f,.146f,.265f,.146f,Gold);
            Box(bank,x,.922f,8.86f,.218f,.077f,.218f,Blue);
            if(index!=6)Box(bank,x+1.08f,.464f,8.86f,2.16f,.041f,.04f,Blue);
            if(Abs(index)<2)continue;
            for(int piece=0;piece<5;piece++)
            {
                float width=.22f+.09f*Sin(index+piece);
                Oval(bank,x+.19f*Sin(piece*7),-.152f,8.12f-.443f*piece,width,.036f,
                    piece%2==0?"e2b45e":"96c4af",true);
            }
        }
    }
    void PreviewTandem(TandemDriver room)
    {
        bool blue=room.Connected&&!room.Hosting||!room.Connected&&!string.IsNullOrWhiteSpace(room.Address);
        if(preview==null||preview.skin!=room.Look||previewBlue!=blue)
        {
            preview?.Dispose();
            preview=new StoryFigure(plinth,campus,room.Look,previewBlue=blue,PlayerProfile.Current.Look&7);
            PaperAction(crease);
        }
        float sway=lowMotion?0:Sin(Time.unscaledTime*1.7f);
        preview.Pose(V(0,.024f),V(sway*.31f,0,-1),0,0,0,0,0,false);
        var centre=theatre.position+V(0,.73f);
        cam.transform.position=centre+V(0,1.64f,-5.31f)*Max(1,1.66f/cam.aspect);
        cam.transform.LookAt(centre);
    }
    void FollowTandem(TandemDriver room,TandemScene state)
    {
        Vector3 mine=room.Hosting?state.fire:state.water;
        Vector3 mid=(state.fire+state.water)*.5f;
        float edge=Max(Abs(state.fire.x),Abs(state.water.x));
        float zoom=1-SmoothStep(0,1,InverseLerp(2.6f,5.6f,edge));
        float shot=(state.waiting||lowMotion)?0:SmoothStep(0,1,InverseLerp(0,room.Book.entryTime,state.time));
        var centre=V(.162f*mid.x+.088f*mine.x,1+.086f*mid.z,.36f+.18f*mid.z);
        float response=lowMotion?1:1-Exp(-Time.deltaTime*5.6f);
        storyFocus=Vector3.Lerp(storyFocus,centre,response);
        float distance=(15.51f-shot*zoom*1.47f)*Max(1,1.52f/cam.aspect);
        storyRange=Lerp(storyRange,distance,response);
        var aim=theatre.position+storyFocus;
        var perspective=V(room.Hosting?-.055f:.055f,.61f,-.79f).normalized;
        cam.transform.position=aim+perspective*storyRange;
        cam.transform.LookAt(aim);
    }
    void ShowStamp(Transform stamp,Vector3 spot,Vector3 position,TandemScene state,float radius)
    {
        stamp.gameObject.SetActive(!state.clear&&!state.waiting);
        stamp.localPosition=spot;
        float size=Vector3.Distance(spot,position)<radius?1.14f:lowMotion?1:1+.032f*Sin(state.time*4);
        stamp.localScale=V(size,1,size);
    }
    void RaiseWings(float finish)
    {
        for(int n=0;n<2;n++)
        {
            string name=n==0?"West":"East";
            float angle=(n==0?1:-1)*30.75f*(1-finish);
            backdrop.Part(name+"Wing").localEulerAngles=V(0,0,angle);
            for(int j=0;j<6;j++)backdrop.Part(name+"Gusset"+j).localEulerAngles=V(0,0,angle*j/6);
            backdrop.Part("Barrier"+name).localEulerAngles=V(0,0,(n==0?-85:85)*finish);
        }
        for(int i=1;i<=5;i++)backdrop.Part("Reveal"+i).localEulerAngles=V(178.52f*finish);
    }
    internal void ShowTandem(TandemDriver room)
    {
        if(room.Adventure && (room.Active || room.Returning))
        {
            WalkWorld(room);
            if(room.Active && !room.Frozen)ShowWalk(room);
            return;
        }
        int chapter=room.Active?room.State.chapter:-1;
        if(!theatre||shown!=chapter)SetScene(room.Book,chapter);
        if(chapter<0){PreviewTandem(room);return;}
        var state=room.State;
        if(room.Frozen)return;
        FollowTandem(room,state);
        if(state.paused)return;
        if(chapter==0)RaiseWings(SmoothStep(0,1,state.exit));
        tableau.Draw(state);
        bool dining=state.clear && state.chapter==room.Book.chapters.Length-1;
        mealLeft.gameObject.SetActive(dining);
        mealRight.gameObject.SetActive(dining);
        passingLetter.gameObject.SetActive(state.handed&&!state.clear);
        if(state.handed)
        {
            var runner=state.chapter==2?state.fire:state.water;
            var anchor=state.chapter==2?state.water:state.fire;
            float u=InverseLerp(.45f,.79f,state.progress);
            passingLetter.localPosition=Vector3.Lerp(anchor,runner,u)+V(0,1.49f+.55f*Sin(u*PI),.11f);
            passingLetter.localRotation=Quaternion.Euler(34,0,15*Sin(state.time*4));
        }
        ShowStamp(leftMark,state.fireGoal,state.fire,state,room.Book.radius);
        ShowStamp(rightMark,state.waterGoal,state.water,state,room.Book.radius);
        if(lastLine!=state.eventId&&state.speech>=0)
        {
            lastLine=state.eventId;
            Play(room.Book.Lines(state)[state.line][0]=='+'?1.06f:1.34f,false,.31f);
        }
        if(lastCue!=state.beat){PaperAction(crease);lastCue=state.beat;}
        if(state.firing&&!hot)Play(.79f,true,.69f);
        if(state.pouring&&!cold)Play(1.63f,true,.62f);
        hot=state.firing;cold=state.pouring;
    }
}
