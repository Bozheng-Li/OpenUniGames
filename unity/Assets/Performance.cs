using System;
using System.Collections;
using UnityEngine;
using static Paper;
using static Campus;
using Gesture=Yeye.Pose;

public partial class Letter
{
    Gesture CatGesture(bool mine)
    {
        if(rehearsal)return showing;
        if(!mine&&hands==Hands.Together)return Gesture.Hand;
        if(mine&&(readingNote||openedCard>=0||bookOpen||map&&read>=0))return Gesture.Read;
        if(mine&&(composing||choice>=0))return Gesture.Write;
        if(afloat||ride>0)return Gesture.Sail;
        if(edit!=null||ring>=0||layingKeel)return Gesture.Bone;
        if(Patching||Mending)return Gesture.Peel;
        if(holdingDial||Gardening||AlignPane||Erasing)return Gesture.Push;
        if(paired&&hands==Hands.Together)return Gesture.Hand;
        if(burst>.061f)return Gesture.Joy;
        if(shake>0)return Gesture.Tilt;
        if(title||!won&&((S==0&&I==0&&P.z> -3.4f)||(S==9&&!Crossing&&Gap(P,Goal)<2.1f)))return Gesture.Wonder;
        return Gesture.Stroll;
    }

    Quaternion FaceObserver(Vector3 feet,float thin)
    {
        var angles=cam.transform.eulerAngles;
        var from=feet-cam.transform.position;
        if(from.x*from.x+from.z*from.z<.002f)return cam.transform.rotation;
        float heading=Mathf.Atan2(from.x,from.z)*Mathf.Rad2Deg;
        angles.y=Mathf.LerpAngle(angles.y,heading,.81f+.19f*thin);
        return Quaternion.Euler(angles);
    }

    float TuckAt(Vector3 at)
    {
        floors.Clearance(at,1.04f,out var closest,out _);
        if(closest==Vector3.zero)return 0;
        return Mathf.SmoothStep(1,0,Mathf.InverseLerp(.39f,1.04f,closest.magnitude));
    }

    void Perform(Yeye hero,bool mine,Vector3 at,float air,float thin,float gait,bool impact)
    {
        if(rehearsal)return;
        var motion=CatGesture(mine);
        hero.Act(motion);
        if(motion==Gesture.Hand)
            hero.Offer(Vector3.Dot((mine?other.pos:P)-at,cam.transform.right));
        hero.Draw(at,FaceObserver(at,thin),air,thin,gait,Rolling,impact,TuckAt(at));
    }

    bool rehearsal;
    Gesture showing;
    float height,edge;
    bool rollPose;

    void CloseView()
    {
        if(!rehearsal)
        {
            cat.Draw(P,FaceObserver(P,side),Air,side,stride,Rolling,flash>0,TuckAt(P));
            return;
        }
        cat.Act(showing);
        cat.Draw(P,FaceObserver(P,edge),height,edge,stride,rollPose,flash>0);
        if(companion!=null)
        {
            companion.Act(showing);
            var pal=P+cam.transform.right*1.83f;
            companion.Draw(pal,FaceObserver(pal,edge),height,edge,stride,rollPose,flash>0);
        }
    }

    IEnumerator InspectActors()
    {
        LastSeason();
        P=Sites[0]+V(2.3f,.029f,-3.631f);
        View(1);
        rehearsal=true;
        companion=new Yeye(true);
        var centre=P+V(.915f,.844f);
        foreach(var motion in new[]{Gesture.Stroll,Gesture.Wonder,Gesture.Tilt,Gesture.Joy,Gesture.Stretch,
                    Gesture.Tie,Gesture.Bone,Gesture.Peel,Gesture.Push,Gesture.Sail,Gesture.Read,Gesture.Write,Gesture.Hand})
        {
            showing=motion;
            yield return Study("Cast-"+motion,centre+V(0,.581f,-3.53f),centre,33);
        }
        showing=Gesture.Stroll;
        for(int j=0;j<=8;j++)
        {
            edge=j/8f;
            yield return Study("Cast-Turn"+j,centre+V(.14f,.315f,-3.481f),centre,33);
            if(!cat.CheckPose()||!companion.CheckPose())throw new InvalidOperationException($"Profile {j}");
        }
        edge=0;
        for(int j=0;j<=10;j++)
        {
            height=JumpHeight(.76f*(1-j/10f));
            flash=j==10?.14f:0;
            yield return Study($"Cast-Jump{j:00}",centre+V(-.26f,.879f,-4.421f),centre+V(0,.508f),43);
        }
        rollPose=true;
        for(int j=0;j<6;j++)
        {
            yield return Study($"Cast-Spool{j}",centre+V(.12f,.56f,-3.34f),centre-V(0,.113f),34);
            if(cat.Scroll>.999f)break;
        }
        yield return new WaitForSeconds(.52f);
        yield return Study("Cast-Scroll",centre+V(0,.56f,-2.86f),centre-V(0,.29f),33);
        Debug.Log("CUTOUT 2 cats, 13 gestures, 8 intervals turning, 11 airborne samples");
        rehearsal=false;
    }
}
