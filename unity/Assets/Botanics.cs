using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Campus {
    readonly Transform[] beds=new Transform[12], tapeLeaves=new Transform[Washi];
    readonly Transform[] dials=new Transform[3];
    readonly float[] turns=new float[3];
    Transform drive, pinion, patch, sunrise;
    float clockAngle,bloom,peel,day;

    public Transform hourArm {get;private set;}
    Transform dateWheel, seconds;
    void Clock()
    {
        var dial=Artwork(3);
        clock=dial.Part("Minute");
        hourArm=dial.Part("HourHand");
        drive=dial.Part("HourWheel");
        pinion=dial.Part("Escapement");
        dateWheel=dial.Part("DateWheel");
        seconds=dial.Part("SmallSeconds");
        patch=dial.Part("Scrap");
        for(int j=0;j<beds.Length;j++)
        {
            beds[j]=dial.Part($"Bed{j}");
            float theta=j*PI/6;
            Label(land[3],j==3?StoryText.Get("Botanics.001"):(j==0?12:j).ToString(),1.723f*Sin(theta),j==3?.784f:.73f,
                  1.723f*Cos(theta),j==3?.186f:.234f,j==3?Blue:Ink).localEulerAngles=V(90);
        }
    }

    public void AnimateBotanics(Letter.Mail mail,float dt,float preview=-1,float dialPreview=-1,float peelMark=-1){
        bool snap=dt>=1;
        float mark=preview<0?mail.clock:preview;
        clockAngle=Repeat(MoveTowardsAngle(clockAngle,mark*30,snap?360:dt*235),360);
        hourArm.localRotation=Quaternion.RotateTowards(hourArm.localRotation,Quaternion.Euler(0,mail.hour*30+mark*2.5f,0),snap?360:dt*218);
        dateWheel.localEulerAngles=V(0,15-clockAngle*2,0);
        seconds.localEulerAngles=V(0,-clockAngle*3,0);
        clock.localEulerAngles=drive.localEulerAngles=V(0,clockAngle,0);
        pinion.localEulerAngles=V(0,15-clockAngle*2,0);
        patch.gameObject.SetActive(mail.stage>3||mail.stage==3&&mail.part>0);
        bloom=mail.stage>3&&Abs(DeltaAngle(clockAngle,90))<.01f?Min(2,bloom+(snap?2:dt)):0;
        for(int j=0;j<12;j++){
            int order=(j+9)%12;
            float u=InverseLerp(0,.42f,bloom-order*.088f);
            beds[j].localEulerAngles=V(-SmoothStep(0,49,u)-Sin(PI*u)*13,0,0);
        }
        SunDress(mail,dt,dialPreview,peelMark);
    }

    public bool Bloomed(){
        if(Abs(DeltaAngle(pinion.localEulerAngles.y,-165))>.01f||!patch.gameObject.activeSelf)return false;
        foreach(var bed in beds)if(Abs(DeltaAngle(bed.localEulerAngles.x,-49))>.01f)return false;
        return true;
    }
}
