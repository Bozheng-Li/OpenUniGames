using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Yeye
{
    const float Pleat=.144f;
    const float Spine=1.871f;
    Vector3 previousPosition;
    bool initialized,flashing;
    float gaze,speed,lean,landing,rollAngle,tailLag,quiet,stroke;
    float moodTime,expression,rollBlend;
    Pose action;
    float cueUntil;
    Pose cue;

    public float Scroll=>rollBlend;
    public void Cue(Pose gesture,float duration)
    {
        cueUntil=Time.time+duration;
        cue=gesture;
    }

    public void Act(Pose next)
    {
        if(Time.time<cueUntil&&next is Pose.Stroll or Pose.Wonder or Pose.Tilt)next=cue;
        if(next==action)return;
        action=next;
        moodTime=0;
    }

    static float Ease(float rate,float dt)=>1-Exp(-rate*dt);

    static Vector3 Wrap(Vector3 q,float curl,float k)
    {
        q.y+=q.x*q.x*.501f*curl;
        if(k<.0002f)return q;
        float a=q.x*k,z=q.z;
        float half=Sin(.5f*a);
        q.x=Sin(a)*(1/k-z);
        q.z=2*half*half/k+Cos(a)*z;
        return q;
    }

    void Bend(float curl,float k,float flap,float depthFactor)
    {
        surface.SetMatrix(FromWorld,card.worldToLocalMatrix);
        surface.SetMatrix(ToWorld,card.localToWorldMatrix);
        surface.SetVector(Arc,new Vector4(curl,k,flap,depthFactor));
        surface.SetFloat(Coil,rollBlend);
        foreach(var layer in layers)layer.SetPropertyBlock(surface);
        // These appendages already follow curved attachment points. Fold them
        // once more only while the entire card winds onto its horizontal axis.
        surface.SetVector(Arc,Vector4.zero);
        foreach(var layer in loose)layer.SetPropertyBlock(surface);
    }

    void AnimateScarf(float dt,float curl,float k,float flat,float t,float adjust,float tuck)
    {
        var hinge=Wrap(knot.localPosition+V(0,0,.056f),curl,k);
        for(int j=0;j<scarf.Length;j++)
        {
            float angle=-22-7*j+Sin(t*.61f-j*.84f)*(6+11*speed)+speed*21-curl*(j*21+2);
            angle+=adjust*(28-6*j)+lean*.39f;
            wave[j]=Lerp(wave[j],angle,Ease(24-j*3,dt));
            var panel=scarf[j];
            panel.localPosition=hinge;
            panel.localRotation=Quaternion.Euler(0,flat*(j%2==0?13:-13),Lerp(wave[j],-83-j*4,tuck));
            hinge+=panel.localRotation*V(Pleat);
        }
    }

    static float Beat(float time,float start,float duration)
    {
        float f=Clamp01((time-start)/duration);
        return Sin(f*PI)*Sin(f*PI);
    }

    public void Draw(Vector3 p,Quaternion q,float jump,float side,float stride,bool cylinder,bool flash,float tuck=0)
    {
        float dt=Min(.06f,Time.deltaTime);
        var travel=initialized?p-previousPosition:Vector3.zero;
        if(travel.sqrMagnitude>1)travel=Vector3.zero;
        initialized=true;
        previousPosition=p;
        travel.y=0;
        float moving=Clamp01(travel.magnitude/Max(.001f,dt*4.6f));
        float now=Time.time+phase;
        float t=now*PI*2/.8f;
        if(flash&&!flashing)landing=.21f;
        flashing=flash;
        landing=Max(0,landing-dt);
        float press=landing>0?Sin((.21f-landing)*PI*7.2f)*landing*.86f:0;
        float curl=Clamp01(jump/1.24f);
        float flat=1-side;
        float k=curl*flat*Spine;
        speed=Lerp(speed,moving,Ease(moving>speed?16:10,dt));
        float direction=Vector3.Dot(q*Vector3.right,travel.normalized);
        if(stride>0)stroke=stride;
        quiet=moving>.05f||curl>.01f||action!=Pose.Stroll?0:quiet+dt;
        float pause=Repeat(quiet+phase*.53f,18.4f);
        float glance=Beat(pause,2.5f,1.8f)-Beat(pause,4.72f,1.47f);
        gaze=Lerp(gaze,moving>.05f?direction:glance,Ease(13,dt));
        lean=Lerp(lean,-direction*moving*7.2f,Ease(9,dt));
        moodTime+=dt;
        float stretch=action==Pose.Stretch?1:Beat(pause,7.2f,2.15f);
        float tie=action==Pose.Tie?1:Beat(pause,13.37f,1.54f);
        float breathing=Sin(now*3.1f)*.5f+.5f;
        float bob=speed*(1-curl)*(.038f+.028f*Cos(2*stroke));
        float seated=action is Pose.Read or Pose.Sail?1:0;
        float pitch=DeltaAngle(0,q.eulerAngles.x);
        float incline=Clamp(pitch*.36f,0,22);
        if(pitch>51)incline=Lerp(incline,pitch-17,InverseLerp(51,79,pitch));
        float drag=Sin(stroke)*speed*2.6f;
        rollBlend=MoveTowards(rollBlend,cylinder?1:0,dt*2.53f);
        float wind=SmoothStep(0,1,rollBlend);
        root.position=p;
        body.rotation=Quaternion.Euler((1-wind)*incline,q.eulerAngles.y,0);
        body.localPosition=V(0,jump+(1-wind)*(bob+.008f*breathing-.162f*seated));
        float sway=flat*(lean+drag+(.46f+stretch*3.4f)*Sin(t*.396f))*(1-curl);
        float turn=-gaze*13f*flat;
        float pageStep=Sin(stroke*2)*speed*flat*(1-curl);
        turn+=pageStep*5;
        card.localRotation=Quaternion.Euler(0,Lerp(90*side+turn,-66,wind),sway*(1-wind));
        card.localScale=V(1+press*.58f-stretch*.046f,1-press+stretch*.097f+.009f*breathing,1-.22f*side);
        bool wound=rollBlend>=.981f;
        SetShown(card,!wound);
        SetShown(roll,wound);
        if(wound)
        {
            rollAngle=Repeat(rollAngle+travel.magnitude*Rad2Deg/.428f,360);
            roll.localRotation=Quaternion.Euler(0,24,rollAngle+84*(1-rollBlend));
        }
        shadow.localScale=V(Lerp(.5f,.15f,side)*(1-curl*.35f),.21f*(1-curl*.31f),1);
        SetShown(glint,flash&&side<.8f);
        glint.localScale=V(.55f+1.1f*Clamp01(1-landing/.21f),.057f*Clamp01(landing/.16f),.023f);
        if(wound)return;
        // Hang the scarf down and fold the tail forward as a wall approaches.
        // The same hinge chain stays attached in the library and on the boat.
        tuck *= flat * (1-wind);
        AnimateScarf(dt,curl,k,flat,t,tie,tuck);
        float tailAngle=(12+speed*9)*Sin(t*.4f)-39*curl+lean*1.39f-16*seated;
        tailLag=Lerp(tailLag,tailAngle,Ease(10,dt));
        tail.localRotation=Quaternion.Euler(0,Lerp(26.8f*curl*flat,77,tuck),Lerp(tailLag,-42,tuck));
        tail.localPosition=Wrap(V(-.25f,.33f,.032f),curl,k);
        Expression(dt,curl,k,flat,stretch,tie,now,seated,press);
        Bend(curl,k,Sin(t)*flat+pageStep*.55f,flat);
    }

    static void SetShown(Transform joint,bool visible)
    {
        if(joint.gameObject.activeSelf!=visible)joint.gameObject.SetActive(visible);
    }

    public bool CheckPose()
    {
        for(int j=1;j<scarf.Length;j++)
            if(Vector3.Distance(scarf[j-1].TransformPoint(V(Pleat)),scarf[j].position)>.0005f)
                return false;
        if(card.gameObject.activeSelf&&Abs(card.localEulerAngles.y-90)<.01f)
        {
            var right=body.right;
            float lo=float.MaxValue,hi=float.MinValue;
            foreach(var part in card.GetComponentsInChildren<MeshFilter>())
            {
                if(!part.GetComponent<MeshRenderer>().enabled)continue;
                foreach(var v in part.sharedMesh.vertices)
                {
                    float x=Vector3.Dot(part.transform.TransformPoint(v)-body.position,right);
                    lo=Min(lo,x);
                    hi=Max(hi,x);
                }
            }
            return hi-lo<.102f;
        }
        return true;
    }
}
