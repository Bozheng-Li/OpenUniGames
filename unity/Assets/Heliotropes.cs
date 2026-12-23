using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static Paper;
using static UnityEngine.Mathf;

public sealed partial class Campus
{
    public const int Washi=18;
    const float Span=.111f;
    const float HalfTurn=.632f;
    static readonly float Radius=Span*.5f/Sin(HalfTurn*.5f);
    readonly Transform[] followers=new Transform[3],petalsOfSun=new Transform[24],moth=new Transform[7];
    readonly Transform[,] plates=new Transform[3,8],fins=new Transform[3,8],elytra=new Transform[7,2];
    Transform spool,binding;
    Vector3 fromPin,rack;
    Quaternion tilt;
    float lifted;
    bool awakeField;
    public Transform Plant(int row,int index)=>sunHeads[row,index];
    public Transform Handle(int row)=>dials[row];
    public Transform Tab=>tapeLeaves[Washi-1];
    public float SunTravel=>day;
    public float TapeTravel=>peel;
    public float NorthError(int row)=>Abs(DeltaAngle(turns[row],0));

    void Sunflowers()
    {
        var field=Artwork(6);
        binding=field.Part("Stuck");
        spool=field.Part("Spool");
        sunrise=field.Part("Solstice");
        fromPin=binding.localPosition;
        tilt=binding.localRotation;
        rack=field.Part("RepairRack").localPosition+V(0,.224f,Radius);
        for(int row=0;row<3;row++)
        {
            dials[row]=field.Part($"Compass{row}");
            followers[row]=field.Part($"Follower{row}");
            for(int k=0;k<8;k++)
            {
                fins[row,k]=field.Part($"Fin{row}_{k}");
                plates[row,k]=field.Part($"Face{row}_{k}");
                sunHeads[row,k]=field.Part($"Disc{row}_{k}");
            }
        }
        for(int i=0;i<Washi;i++)tapeLeaves[i]=field.Part($"Tape{i}");
        for(int i=0;i<petalsOfSun.Length;i++)petalsOfSun[i]=field.Part($"Sunray{i}");
        for(int i=0;i<moth.Length;i++)
        {
            moth[i]=field.Part($"Moth{i}");
            for(int j=0;j<2;j++)elytra[i,j]=field.Part($"Moth{i}_{j*2-1}");
        }
    }

    void WindStrip(float value,float lift)
    {
        // Accumulate the true segment chords. The inner edge reaches the smallest radius.
        var tangent=Vector3.zero;
        float start=Washi*(1-value);
        float angle=0;
        for(int i=0;i<Washi;i++)
        {
            float t=Clamp01(i+1-start);
            float half=HalfTurn*(1+(i-9)*.008f)*.5f*t;
            float curl=angle+half;
            if(i==Washi-1)curl+=.617f*(1-t);
            var cut=tapeLeaves[i];
            cut.localPosition=tangent;
            cut.localRotation=Quaternion.Euler(0,Rad2Deg*curl,0);
            tangent+=cut.localRotation*V(Span);
            angle+=half*2;
        }
        spool.localPosition=V(start*Span,0,-Radius);
        spool.localEulerAngles=V(0,angle*Rad2Deg,0);
        float release=SmoothStep(0,1,lift);
        binding.localPosition=Vector3.Lerp(fromPin,rack,release)+V(.331f,1.045f,-.572f)*Sin(PI*lift);
        binding.localRotation=Quaternion.Slerp(tilt,Quaternion.identity,release)*Quaternion.Euler(0,360*release,0);
    }

    void SunDress(Letter.Mail mail,float dt,float dialPreview,float peelMark)
    {
        bool snap=dt>=1||!awakeField;
        awakeField=true;
        bool complete=mail.stage>6;
        if(!snap&&(mail.pos-Sites[6]).sqrMagnitude>29*29&&(complete?day>=1:day<=0))return;
        day=MoveTowards(day,complete?1:0,snap?1:dt*.545f);
        float tick=Time.time;
        for(int row=0;row<3;row++)
        {
            var mark=dialPreview>=0&&mail.stage==6&&row==(mail.part>1?mail.part-1:mail.part)?dialPreview:mail.sun[row];
            turns[row]=MoveTowardsAngle(turns[row],mark*90,snap?360:dt*288);
            Quaternion facing=Quaternion.Euler(0,0,turns[row]);
            dials[row].localRotation=facing;
            followers[row].localEulerAngles=V(0,0,17-2*turns[row]);
            float raise=SmoothStep(0,1,InverseLerp(.196f+(2-row)*.183f,.57f+(2-row)*.183f,day));
            for(int j=0;j<8;j++)
            {
                var support=plates[row,j];
                float phase=tick*1.467f+support.localPosition.x*.756f+row*1.11f;
                float intensity=mail.stage==6&&mail.turning?.196f:1;
                float wind=Sin(phase)*intensity;
                support.localRotation=Quaternion.Euler(Lerp(-18,22,raise)+4.67f*wind,5.7f*intensity*Cos(phase),0);
                sunHeads[row,j].localRotation=facing;
                fins[row,j].localRotation=Quaternion.Euler(-169*raise,0,0);
            }
        }
        bool released=complete||mail.stage==6&&mail.part>1;
        float pull=released?1:peelMark<0?(float)mail.rolled/Washi:peelMark;
        float old=peel,was=lifted;
        peel=MoveTowards(peel,pull,snap?1:dt*1.82f);
        lifted=MoveTowards(lifted,released&&peel>=1?1:0,snap?1:dt*1.319f);
        if(snap||old!=peel||was!=lifted)WindStrip(peel,lifted);
        sunrise.localEulerAngles=V(Lerp(88,0,SmoothStep(0,1,InverseLerp(.011f,.652f,day))));
        for(int i=0;i<petalsOfSun.Length;i++)
        {
            float u=SmoothStep(0,1,InverseLerp(.204f+(i%4)*.043f,.727f+(i%4)*.061f,day));
            petalsOfSun[i].localEulerAngles=V(151*(1-u)-8*Sin(PI*u));
        }
        for(int i=0;i<moth.Length;i++)
        {
            float t=tick*.571f+1.243f*i;
            moth[i].localPosition=V(Sin(t)*4.046f,2.236f+.396f*Sin(t*3.11f)+.237f*Cos(i+t),3.731f*Cos(t*.678f+i));
            moth[i].localEulerAngles=V(6*Sin(t),t*Rad2Deg+31*i,Sin(t*3)*23);
            for(int j=0;j<2;j++)elytra[i,j].localEulerAngles=V(0,0,(2*j-1)*(31+41*Sin(t*28.38f)));
        }
    }

    public bool TapeJoined()
    {
        for(int i=0;i<Washi-1;i++)
        {
            Vector3 end=tapeLeaves[i].TransformPoint(V(Span));
            if(Vector3.Distance(end,tapeLeaves[i+1].position)>.0002f)return false;
        }
        return true;
    }
    public bool SunAligned()
    {
        for(int j=0;j<3;j++)
        {
            if(Vector3.Dot(dials[j].up,Vector3.up)<.999f)return false;
            for(int k=0;k<8;k++)if(Vector3.Dot(sunHeads[j,k].up,plates[j,k].up)<.999f)return false;
        }
        if(!TapeJoined()||peel<.999f||lifted<.999f)return false;
        foreach(var strip in tapeLeaves)
            if(Vector3.Distance(strip.position,spool.position)>.262f)return false;
        foreach(var ray in petalsOfSun)if(Quaternion.Angle(ray.localRotation,Quaternion.identity)>.01f)return false;
        return day==1&&Vector3.Dot(sunrise.up,Vector3.up)>.999f;
    }
}

public partial class Letter
{
    readonly Stack<int> rotationHistory=new();
    bool pullWashi,turningDisc;
    float wheelPreview,stripPreview,sunTime,pullThreshold;
    Vector2 handStart;
    int dialStart;
    bool Gardening=>S==6&&!Crossing&&mail.turning;
    bool PullTape=>Gardening&&I==1;
    int DialRow=>I>1?I-1:I;
    float FieldAngle=>turningDisc?wheelPreview:-1;
    float StripAngle=>pullWashi?stripPreview:-1;

    void TakeWheel()
    {
        mail.turning=true;
        notice=pullThreshold=0;
        turningDisc=pullWashi=false;
        rotationHistory.Clear();
        path.Clear();
        Play(.814f,true);
    }

    int WheelMark=>PullTape?mail.rolled:mail.sun[DialRow];
    void SetWheel(int x,bool remember=true)
    {
        int next=PullTape?Clamp(x,0,Campus.Washi):(x+8)%4;
        if(WheelMark==next)return;
        if(remember)rotationHistory.Push(WheelMark);
        if(PullTape)
        {
            mail.rolled=next;
            if(next%3==0)Play(.71f+next*.033f,true);
        }
        else
        {
            mail.sun[DialRow]=next;
            PaperAction(crease);
        }
    }
    void AdjustField(int notch,int hold,bool confirm,bool back,bool undoMark,bool hint)
    {
        if(back)
        {
            pullWashi=turningDisc=mail.turning=false;
            Save();
            return;
        }
        if(hint)Say(PullTape?StoryText.Get("Heliotropes.001"):WheelMark==0?StoryText.Get("Heliotropes.002"):StoryText.Get("Heliotropes.003"));
        if(undoMark&&rotationHistory.Count>0)SetWheel(rotationHistory.Pop(),false);
        if(PullTape)
        {
            if(hold!=0&&Time.unscaledTime>=pullThreshold)
            {
                pullThreshold=Time.unscaledTime+.071f;
                SetWheel(WheelMark-hold);
            }
        }
        else if(notch!=0)SetWheel(WheelMark-notch);
        if(!confirm)return;
        bool tape=PullTape;
        if(tape?WheelMark!=Campus.Washi:WheelMark!=0)
        {
            Say(tape?StoryText.Get("Heliotropes.004"):StoryText.Get("Heliotropes.005"),true);
            return;
        }
        if(tape?campus.TapeTravel<.97f:campus.NorthError(DialRow)>2.5f)return;
        bool jam=I==0;
        if(jam)mail.sun[1]=3;
        if(I==3)sunTime=Time.time+2.123f;
        rotationHistory.Clear();
        mail.turning=turningDisc=pullWashi=false;
        Next();
        if(jam)Say(StoryText.Get("Heliotropes.006"));
        else if(tape)Say(StoryText.Get("Heliotropes.007"));
    }
    void GuideFlower(Keyboard k,bool confirm,bool back)
    {
        var mouse=TouchDeck.Pointer;
        if(mouse!=null)
        {
            Vector2 at=mouse.position.ReadValue();
            if(mouse.leftButton.wasPressedThisFrame)
            {
                var handle=PullTape?campus.Tab.position:campus.Handle(DialRow).position;
                if(Vector2.Distance(at,cam.WorldToScreenPoint(handle))<Screen.height*(PullTape?.27f:.41f))
                {
                    pullWashi=PullTape;
                    turningDisc=!pullWashi;
                    dialStart=WheelMark;
                    handStart=at;
                }
            }
            if(pullWashi||turningDisc)
            {
                if(pullWashi)stripPreview=Clamp01((float)dialStart/Campus.Washi+(handStart.x-at.x)*2.242f/Screen.height);
                if(turningDisc)
                {
                    Vector2 anchor=cam.WorldToScreenPoint(campus.Handle(DialRow).position);
                    float alpha=Vector2.SignedAngle(handStart-anchor,at-anchor);
                    wheelPreview=Repeat(dialStart+alpha/90,4);
                }
                if(!mouse.leftButton.isPressed)
                {
                    SetWheel(pullWashi?RoundToInt(Campus.Washi*stripPreview):RoundToInt(wheelPreview));
                    pullWashi=turningDisc=false;
                }
                if(!back)return;
            }
        }
        int press=(k.dKey.wasPressedThisFrame||k.rightArrowKey.wasPressedThisFrame?1:0)-(k.aKey.wasPressedThisFrame||k.leftArrowKey.wasPressedThisFrame?1:0);
        int hold=(k.dKey.isPressed||k.rightArrowKey.isPressed?1:0)-(k.aKey.isPressed||k.leftArrowKey.isPressed?1:0);
        AdjustField(press,hold,confirm,back,k.zKey.wasPressedThisFrame,k.hKey.wasPressedThisFrame);
    }
    void FieldView(out Vector3 view,out Vector3 offset)
    {
        if(!Gardening)
        {
            view=Campus.Sites[6]+V(0,2.467f,2.034f);
            offset=V(-2.1f,2.94f,-8.373f);
            return;
        }
        view=Campus.Sites[6]+(PullTape?V(1.089f,1.499f,-.448f):V(-1.415f,1.214f+DialRow*.076f,-2.171f+DialRow*2));
        offset=PullTape?V(-1.3f,.429f,-2.037f):V(2.354f,1.141f,-2.914f);
    }

    void FieldGui()
    {
        Card(34,33,236,60);
        Write(PullTape?StoryText.Get("Heliotropes.008"):string.Format(StoryText.Get("Heliotropes.009"), DialRow+1),34,33,236,60,21,Blue);
        Card(219,622,842,62);
        string controls=PullTape?StoryText.Get("Heliotropes.010"):StoryText.Get("Heliotropes.011");
        Write(controls+StoryText.Get("Heliotropes.012"),219,622,842,62,20,Blue);
        if(notice>0){Card(354,38,572,52);Write(note,354,38,572,52,21,Ink);}
    }
}
