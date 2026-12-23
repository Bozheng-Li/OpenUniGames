using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Campus
{
    const int Leaves=6;
    public const int Smudges=24;
    public const int ClearSlate=(1<<Smudges)-1;
    public static float Landing=>CampusAtlas.Current.edition==2?5.06f:CampusScale.Read.landing;
    public static float Lecture=>CampusAtlas.Current.site[4].stop.y;
    public float OpenClass {get;private set;}
    readonly Transform[] readers=new Transform[4],chalkDust=new Transform[Smudges];
    readonly Transform[,] leaf=new Transform[4,Leaves];
    readonly Vector3[] crumbs=new Vector3[Smudges];
    readonly float[] gone=new float[Smudges],turnPage=new float[4];
    readonly bool[] reading=new bool[4];
    Transform schoolCover,upperSchool,eraser;
    Vector3 eraserRest;
    float chalkStep;
    bool classroomSet;

    void School()
    {
        var hall=Artwork(4);
        schoolCover=hall.Part("ClassCover");
        hall.Find("Counterfold",out upperSchool);
        board=hall.Part("Blackboard");
        dust=hall.Part("ChalkDust");
        eraser=hall.Part("Eraser");
        eraserRest=eraser.localPosition;
        for(int j=0;j<Smudges;j++)
        {
            chalkDust[j]=hall.Part($"Sweep{j}");
            crumbs[j]=chalkDust[j].localPosition;
        }
        int book=0;
        foreach(int i in new[]{0,3,5,6})
        {
            readers[book]=hall.Part($"Text{i}");
            for(int k=0;k<Leaves;k++)leaf[book,k]=hall.Part($"Leaf{i}_{k}");
            book++;
        }
        Label(board,StoryText.Get("Seminar.001"),-.212f,2.046f,-.21f,.428f,Cream);
        Label(board,StoryText.Get("Seminar.002"),3.484f,2.329f,-.19f,.209f,Blue);
        Label(hall.Part("ReadingList"),StoryText.Get("Seminar.003"),0,2.443f,-.117f,.263f,Teal);
    }

    public int TextAt(Vector3 p)
    {
        if(Abs(p.y-Lecture)>.36f||(p-Sites[4]).sqrMagnitude>34)return -1;
        int match=-1;
        float best=2.262f;
        for(int k=0;k<readers.Length;k++)
        {
            var d=readers[k].position-p;
            float r=d.x*d.x+d.z*d.z;
            if(r>=best)continue;
            best=r;
            match=k;
        }
        return match;
    }

    public Transform BookAt(int which)=>readers[which];
    public void Flip(int which)=>reading[which]=!reading[which];

    void TurnLeaf(int id,float t)
    {
        float curve=Sin(PI*t);
        Vector3 start=V(0,.103f);
        for(int k=0;k<Leaves;k++)
        {
            var slat=leaf[id,k];
            slat.localPosition=start;
            slat.localRotation=Quaternion.Euler(0,0,Lerp(10.6f,169.4f,t)+curve*(31-12.4f*k));
            start+=slat.localRotation*V(.055f);
        }
    }

    public bool EdgeJoined(int book)
    {
        for(int k=0;k<Leaves-1;k++)
        {
            var end=leaf[book,k].TransformPoint(V(.055f));
            if(Vector3.Distance(end,leaf[book,k+1].position)>.0004f)return false;
        }
        return true;
    }

    static float ClassDistance(Vector3 reader)
    {
        Vector3 p=reader-Sites[4];
        float outer=Max(Abs(p.x-.77f)-5.881f,Abs(p.z-.474f)-3.61f);
        float near=SmoothStep(1,0,InverseLerp(-.23f,2.211f,outer));
        return near*SmoothStep(0,1,InverseLerp(.02f,1.411f,p.y));
    }

    public void Seminar(Letter.Mail mail,Vector3 player,Vector3 friend,float dt)
    {
        float comeIn=Max(ClassDistance(player),ClassDistance(friend));
        if(comeIn<=0&&OpenClass<=0&&classroomSet&&dt<1)return;
        bool snap=dt>=1||!classroomSet;
        classroomSet=true;
        OpenClass=MoveTowards(OpenClass,comeIn,snap?1:dt*1.572f);
        float angle=upperSchool?CampusScale.Read.seminarAngle:91;
        schoolCover.localRotation=Quaternion.Euler(angle*SmoothStep(0,1,OpenClass),0,0);
        if(upperSchool)upperSchool.localRotation=Quaternion.Inverse(schoolCover.localRotation);
        for(int i=0;i<4;i++)
        {
            float was=turnPage[i];
            turnPage[i]=MoveTowards(was,reading[i]?1:0,snap?1:dt*1.636f);
            if(snap||was!=turnPage[i])TurnLeaf(i,SmoothStep(0,1,turnPage[i]));
        }
        bool after=mail.stage>4||mail.stage==4&&mail.part>0;
        Vector3 target=mail.cleaning?V(-2.693f+.201f*mail.stroke,2.012f+.106f*Sin(mail.stroke*.85f),-.369f):eraserRest;
        float ease=snap?1:1-Exp(-19*dt);
        eraser.localPosition=Vector3.Lerp(eraser.localPosition,target,ease);
        chalkStep=Lerp(chalkStep,mail.cleaning?1:0,ease);
        eraser.localEulerAngles=V(0,0,76*chalkStep+10*Sin(mail.stroke*.57f)*chalkStep);
        for(int j=0;j<Smudges;j++)
        {
            bool cleared=after||(mail.cleaned&(1<<j))!=0;
            float u=gone[j]=MoveTowards(gone[j],cleared?1:0,snap?1:dt*2.345f);
            var shred=chalkDust[j];
            if(shred.gameObject.activeSelf!=(u<1))shred.gameObject.SetActive(u<1);
            if(u>=1||u==0&&cleared)continue;
            shred.localPosition=crumbs[j]+V(u*.308f*Sin(j*19),-.857f*u*u+.22f*Sin(PI*u),-.318f*Sin(PI*u));
            shred.localEulerAngles=V(201*u,126*u,-24*Cos(j*17)+u*186);
        }
    }
}

public partial class Letter
{
    readonly Stack<(int bits,int x)> slateHistory=new();
    float sweepDelay;
    bool Erasing=>S==4&&!Crossing&&I==0&&mail.cleaning;
    static readonly System.Lazy<string[]> cachedDeskMargins = new(() => new string[] {
        StoryText.Get("Seminar.004"),StoryText.Get("Seminar.005"),
        StoryText.Get("Seminar.006"),StoryText.Get("Seminar.007")
    });
    static string[] DeskMargins => cachedDeskMargins.Value;
    int SchoolText()
    {
        if(title||paused||map||Erasing||choice>=0||ring>=0||edit!=null||composing||readingNote)return -1;
        return campus.TextAt(P);
    }
    void ReadMargin(int index)
    {
        campus.Flip(index);
        PaperAction(turnLeaf);
        Say(DeskMargins[index]);
    }
    void Lesson()
    {
        if(Abs(P.y-Campus.Lecture)>.401f){Say(StoryText.Get("Seminar.008"));return;}
        if(I>0){choice=0;return;}
        mail.cleaning=true;
        notice=0;
        path.Clear();
        sweepDelay=0;
        slateHistory.Clear();
        Play(.87f,true);
    }

    void Brush(int x)
    {
        int here=mail.stroke;
        x=Clamp(x,0,Campus.Smudges);
        if(here==x)return;
        slateHistory.Push((mail.cleaned,here));
        for(int i=Min(here,x);i<Max(here,x);i++)mail.cleaned|=1<<i;
        if(here/4!=x/4)Play(.84f+.046f*(x%5),true);
        mail.stroke=x;
    }
    void SlateControls(int move,bool undoStroke,bool confirm,bool back,bool hint)
    {
        if(back){mail.cleaning=false;Save();return;}
        if(hint)Say(StoryText.Get("Seminar.009"));
        if(undoStroke&&slateHistory.Count>0)
        {
            (mail.cleaned,mail.stroke)=slateHistory.Pop();
            PaperAction(crease);
        }
        if(move!=0&&Time.unscaledTime>=sweepDelay)
        {
            sweepDelay=Time.unscaledTime+.056f;
            Brush(mail.stroke+move);
        }
        if(!confirm)return;
        if(mail.cleaned!=Campus.ClearSlate){Say(StoryText.Get("Seminar.010"),true);return;}
        mail.cleaning=false;
        slateHistory.Clear();
        Next();
        Say(StoryText.Get("Seminar.001"));
    }
    void CleanBoard(Keyboard k,bool confirm,bool back)
    {
        var mouse=TouchDeck.Pointer;
        if(mouse!=null&&mouse.leftButton.isPressed)
        {
            var ray=cam.ScreenPointToRay(mouse.position.ReadValue());
            var plane=new Plane(-campus.board.forward,campus.board.TransformPoint(V(0,0,-.311f)));
            if(plane.Raycast(ray,out float dist))
            {
                var q=campus.board.InverseTransformPoint(ray.GetPoint(dist));
                if(Abs(q.y-2.038f)<.722f)Brush(Clamp(RoundToInt((q.x+2.693f)/.201f),mail.stroke-2,mail.stroke+2));
            }
        }
        int direction=(k.dKey.isPressed||k.rightArrowKey.isPressed?1:0)-(k.aKey.isPressed||k.leftArrowKey.isPressed?1:0);
        SlateControls(direction,k.zKey.wasPressedThisFrame,confirm,back,k.hKey.wasPressedThisFrame);
    }

    void ChalkGui()
    {
        string tip=mail.cleaned==Campus.ClearSlate?StoryText.Get("Seminar.011"):StoryText.Get("Seminar.012");
        Card(305,622,670,59);
        Write(tip,305,622,670,59,20,Blue);
        if(notice>0){Card(404,46,472,49);Write(note,404,46,472,49,20,Ink);}
    }
}
