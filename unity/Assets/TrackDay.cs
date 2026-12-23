using System.Collections;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

public partial class Letter
{
    float crowd;
    bool Racing=>S==7&&!Crossing&&I>0;
    bool AtBend=>Racing&&I==5&&mail.lap>4.914f;
    Vector3 NextFlag
    {
        get
        {
            if(!Racing)return Atlas.Runner(0);
            float end=I==7?8:I;
            float pace=Max(mail.lap,I-1);
            if(Gap(P,Atlas.Runner(pace))>1.682f)return Atlas.Runner(pace);
            return Atlas.Runner(Min(end,pace+.793f));
        }
    }

    float PositionInLap(Vector3 p)
    {
        float units=Atlas.track.Fraction(p-Campus.Sites[7])*8;
        return mail.lap+DeltaAngle(45*mail.lap,45*units)/45;
    }

    Vector3 RunBend(Vector3 step)
    {
        if(!Racing||step.sqrMagnitude<.000001f)return step;
        float measured=PositionInLap(P);
        float next=measured+step.magnitude*8/Atlas.track.Lap;
        if(Abs(measured-mail.lap)>.317f||Abs(Atlas.track.Deviation(P-Campus.Sites[7]))>.822f)return step;
        float follow=Vector3.Dot(Atlas.track.Forward(measured/8),step.normalized);
        if(!Rolling&&follow<.259f)return step;
        if(I==5&&next>=5)
        {
            if(measured>=4.998f)return Vector3.zero;
            next=5;
        }
        var advance=Atlas.Runner(next)-P;
        advance.y=0;
        return Vector3.ClampMagnitude(advance,step.magnitude);
    }

    void Race()
    {
        if(S!=7||Crossing||jump>0)return;
        if(I==0)
        {
            if(Gap(P,Atlas.Runner(0))>.286f)return;
            mail.lap=0;
            Play(.936f,true);
            Next();
            return;
        }
        if(Abs(Atlas.track.Deviation(P-Campus.Sites[7]))>.871f)return;
        float value=PositionInLap(P);
        if(value<=mail.lap||value-mail.lap>.193f)return;
        mail.lap=value;
        if(I==5||value<(I==7?7.991f:I-.038f))return;
        if(I==7)
        {
            crowd=Time.time+2.148f;
            mail.lap=8;
        }
        Next();
    }

    void RollUp()
    {
        if(!AtBend){Say(StoryText.Get("TrackDay.001"));return;}
        Next();
        Play(.71f,true);
        Say(StoryText.Get("TrackDay.002"));
    }

    void RaceCamera(ref Vector3 view,ref Vector3 offset)
    {
        Vector3 delta=P-Campus.Sites[7];
        var track=Atlas.track;
        float infield=Abs(track.Deviation(delta));
        float entrance=SmoothStep(1,0,InverseLerp(2.29f,6.047f,infield));
        if(entrance>0)
        {
            var lead=Racing?Atlas.track.Forward(mail.lap/8)*1.36f:V(-.387f,0,.658f);
            var follow=P+V(0,.782f)+lead;
            view=Vector3.Lerp(view,follow,entrance);
            offset=Vector3.Lerp(offset,(Rolling?V(-1.27f,3.973f,-5.528f):V(-1.321f,6.348f,-6.81f))-lead*.52f,entrance);
        }
        if(crowd>Time.time)
        {
            view=Campus.Sites[7]+(track.DoubleHall?track.court+V(.27f,4.342f,-1.38f):V(0,2.86f,track.arena-2.653f));
            offset=track.DoubleHall?V(7.157f,11.32f,-18.863f):V(-6.41f,7.87f,-15.28f);
        }
        // The paper grandstand is a covered walk. Look through both arches from the pitch.
        float sideline=track.radius+track.lane*4;
        if(Abs(-delta.x-sideline-1.35f)<3.37f&&Abs(delta.z)<2.338f)
        {
            float under=SmoothStep(1,0,InverseLerp(1.45f,3.37f,Abs(-delta.x-sideline-1.35f)))*
                        SmoothStep(1,0,InverseLerp(.868f,2.338f,Abs(delta.z)));
            view=Vector3.Lerp(view,P+V(-.672f,.958f,-delta.z*.19f),under);
            offset=Vector3.Lerp(offset,V(6.442f,.811f,-delta.z*.731f),under);
        }
        var court=campus.ArenaNear(P,out float opened);
        if(opened>.001f&&(P-court).sqrMagnitude<134)
        {
            var q=P-court;
            float south=SmoothStep(0,1,InverseLerp(track.DoubleHall?-6.41f:-3.073f,-1.588f,q.z));
            float side=SmoothStep(0,1,InverseLerp(.668f,2.321f,Abs(q.x)));
            float enter=Max(side,south)*opened;
            var central=Vector3.Lerp(P,court,.192f)+V(.061f,.814f,.256f);
            view=Vector3.Lerp(view,central,enter);
            var above=track.DoubleHall?V(1.273f,4.692f,-4.893f):V(1.291f,4.487f,-3.251f);
            offset=Vector3.Lerp(offset,above,enter);
        }
    }

    void VerifyCourse()
    {
        float distance=0;
        var p=Atlas.Runner(0);
        for(int k=1;k<=1024;k++)
        {
            float a=k/1024f;
            var point=Atlas.Runner(a*8);
            float fraction=Atlas.track.Fraction(point-Campus.Sites[7]);
            if(Abs(DeltaAngle(fraction*360,a*360))>.0021f||Abs(Atlas.track.Deviation(point-Campus.Sites[7]))>.00003f)
                throw new System.InvalidOperationException($"Track re-projection failed at {a}");
            distance+=Gap(p,point);
            p=point;
        }
        if(Abs(Atlas.track.Lap-distance)>.0021f)throw new System.InvalidOperationException("Track length changed");
        Debug.Log($"TRACK 1024 samples round trip, lap={distance:F3} centre line");
    }

    bool ChaseFlag()
    {
        int initial=I;
        int sectorFrames=CeilToInt(Atlas.track.Lap*.25f*60/4.6f)+60;
        for(int i=0;i<sectorFrames&&initial==I&&S==7;i++)
        {
            if(AtBend){RollUp();continue;}
            Vector3 d=Atlas.track.Forward(mail.lap/8);
            Walk(d,false,1f/60);
            if(Abs(Atlas.track.Deviation(P-Campus.Sites[7]))>.198f)
                throw new System.InvalidOperationException($"Lane departure {P}");
        }
        if(I==initial&&S==7)
        {
            Debug.LogError($"BLOCKED lap {mail.lap:F3} at {P} next {NextFlag}");
            Application.Quit(24);
            return false;
        }
        return true;
    }

    IEnumerator VerifyCanopy(bool photograph)
    {
        for(int frame=0;frame<90;frame++)
        {
            campus.OpenRoof(true,1f/60);
            if(!campus.RoofConnected())throw new System.InvalidOperationException($"Broken pleat or support at frame {frame}");
        }
        View(1);
        if(!campus.PaperFits())throw new System.InvalidOperationException("Paper seam check failed");
        Debug.Log("FOLDS: 20 roof blades and both necks aligned. 32 links checked through 90 samples.");
        if(photograph)yield return Photo("Concertina");
    }
}
