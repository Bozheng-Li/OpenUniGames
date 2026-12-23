using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Yeye
{
    int reaching;

    // The live connector follows the offered paw. Both players can stand on either side.
    public void Offer(float horizontal)
    {
        if(Abs(horizontal)<.125f)return;
        int hand=horizontal>0?0:1;
        if(hand==reaching)return;
        reaching=hand;
        int sign=hand==0?1:-1;
        thread.SetParent(leftRight[hand].arm,false);
        thread.localPosition=V(.089f*sign,-.19f,-.024f);
        thread.localRotation=Quaternion.Euler(0,0,-61*sign);
        thread.localScale=V(sign,1,1);
    }

    void Expression(float dt,float curl,float k,float flat,float stretch,float tie,float now,
                    float sit,float press)
    {
        float joy=action==Pose.Joy?1:curl*.72f;
        float think=action==Pose.Tilt?1:0;
        float sky=action==Pose.Wonder?1:0;
        float tuck=action==Pose.Read?1:0;
        float beat=Sin(moodTime*7.49f);
        bool usingTool=flat>.794f&&curl<.044f;
        bool reading=usingTool&&action==Pose.Read;
        bool linking=usingTool&&action==Pose.Hand;
        SetShown(folder,usingTool&&action==Pose.Bone);
        SetShown(pencil,usingTool&&action==Pose.Write);
        SetShown(book,reading);
        SetShown(thread,linking);
        if(reading)
        {
            float turn=Repeat(moodTime,4.36f);
            float f=SmoothStep(0,1,InverseLerp(1.69f,2.41f,turn))*
                    SmoothStep(1,0,InverseLerp(3.26f,3.97f,turn));
            page.localRotation=pageHome*Quaternion.Euler(0,-164*f,0);
            book.localRotation=Quaternion.Euler(-14+2.7f*Sin(now*2.4f),0,0);
            cover.localRotation=coverHome*Quaternion.Euler(0,-2.57f*Sin(now*2.1f),0);
        }
        expression=Lerp(expression,joy,Ease(13,dt));
        float blink=Clamp(Abs(Repeat(now,3.89f)-1.62f)*13,.051f,1);
        blink=Min(blink,Clamp(Abs(Repeat(now,11.67f)-1.88f)*14,.051f,1));
        blink=Max(.051f,blink*(1-stretch*.81f-.26f*expression)-press*4.219f);
        float tilt=think*.89f+tie*.57f+gaze*.27f;
        face.localRotation=Quaternion.Euler((12*sky-7*tuck+4.7f*expression)*flat,-gaze*5*flat,
                                            tilt*7+1.4f*Sin(now*2.81f));
        float smile=Max(expression,sky*.58f);
        mouth.localScale=V(1,1-.156f*smile,1);
        lip.localScale=V(1,1+1.54f*smile+think*.7f,1);
        float gait=Sin(stroke)*speed*(1-curl)*(1-sit);
        for(int i=0;i<2;i++)
        {
            var limb=leftRight[i];
            int s=i==0?1:-1;
            float headFlick=13*Beat(Repeat(now+i*.514f,4.21f),2.491f,.4f);
            float lift=s*(7*smile-4*tuck+headFlick+7*stretch-3.2f*gait)-tilt*6;
            limb.lift=Lerp(limb.lift,lift,Ease(15,dt));
            limb.ear.localRotation=Quaternion.Euler(flat*curl*(6+s*7),0,limb.lift);
            limb.eye.localPosition=limb.pupil+V(.034f*gaze-.027f*tie,.023f*sky-.021f*tuck-.008f*tie);
            limb.eye.localScale=V(1+.094f*sky,blink*(1+.11f*sky),1);
            limb.brow.localPosition=limb.arch+V(0,tilt*s*.021f+smile*.011f+.027f*sky);
            limb.brow.localRotation=Quaternion.Euler(0,0,-9*s*smile+tilt*7);
            limb.paw.localPosition=Wrap(limb.ankle,curl,k)+V(0,.037f*Abs(gait));
            limb.paw.localRotation=Quaternion.Euler(flat*(-s*gait*54+curl*57+sit*72),0,
                                                   s*(curl*16+sit*7)+gait*9);
            float x=s*gait*21;
            float z=25*curl+stretch*133+4.2f*Sin(now*3.21f+i*.24f)-s*gait*18;
            if(tie>0&&i==0){x-=tie*25;z=Lerp(z,-162,tie);}
            switch(action)
            {
                case Pose.Bone: if(i==1){z=42+18*beat;x=3;}break;
                case Pose.Read: x=67;z=-60;break;
                case Pose.Write: if(i==0){z=36+9*Sin(moodTime*13.74f);x=5;}break;
                case Pose.Joy: z=109+5*s+13*beat;break;
                case Pose.Wonder: z=19+4*s;break;
                case Pose.Tilt: z=i==1?-86:19;x=i==1?42:3;break;
                case Pose.Push: z=-31+s*8*beat;x=51+24*beat;break;
                case Pose.Peel: z=i==0?-17:16+74*Sin(moodTime*2.94f);x=34;break;
                case Pose.Sail: x=38+27*beat;z=14+17*Cos(moodTime*7.49f);break;
                case Pose.Hand: if(i==reaching){x=0;z=61;}break;
            }
            limb.arm.localRotation=Quaternion.Euler(x*flat,0,z*s);
        }
    }
}
