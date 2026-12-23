using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;

/// <summary>Continuous zoom per lens. The orbit is local to each player, including on a shared walk.</summary>
public sealed class BookLens
{
    static readonly System.Lazy<string[]> cachedNames = new(() => new string[] {StoryText.Get("LensRig.001"),StoryText.Get("LensRig.002"),StoryText.Get("LensRig.003")});
    static string[] Names => cachedNames.Value;
    static readonly float[] Bases={1,2.05f,.583f};
    static readonly float[] Nearest={.58f,1.21f,.374f};
    static readonly float[] Farthest={1.52f,3.21f,.955f};
    readonly float[] wheel={1,1,1};
    float requestedYaw, requestedPitch, pitch;
    public float Yaw {get;private set;}
    public float Size {get;private set;}=1;
    public int Mode {get;private set;}
    public string Label=>Names[Mode];
    public float Zoom => Bases[Mode]*wheel[Mode];
    public float ShowUntil {get;private set;}

    public void Turn(int step)
    {
        Mode=(Mode+step+3)%3;
        ShowUntil=Time.unscaledTime+1.5f;
    }

    public void Roll(float delta)
    {
        if(Abs(delta)<.0001f)return;
        // UniformAcrossAllPlatforms emits signed ticks and fractional trackpad deltas.
        float amount=Abs(delta)>=100?delta/120:delta;
        wheel[Mode]=Clamp(Zoom*Exp(-.111f*Clamp(amount,-6,6)),Nearest[Mode],Farthest[Mode])/Bases[Mode];
        ShowUntil=Time.unscaledTime+1.06f;
    }

    public void Capture(Keyboard keys, Mouse mouse)
    {
        if(keys!=null&&keys.vKey.wasPressedThisFrame)Turn(1);
        if(mouse==null)return;
        Roll(mouse.scroll.ReadValue().y);
        if(mouse.rightButton.isPressed)
        {
            Vector2 motion=mouse.delta.ReadValue()*(720f/Max(280,Screen.height));
            requestedYaw=Repeat(requestedYaw+.238f*motion.x+180,360)-180;
            requestedPitch=Clamp(requestedPitch-.172f*motion.y,-49,48);
        }
        if(mouse.middleButton.wasPressedThisFrame)
        {
            requestedYaw=requestedPitch=0;
            wheel[Mode]=1;
            ShowUntil=Time.unscaledTime+1.06f;
        }
    }

    public void Advance(float dt)
    {
        float follow=dt>=1?1:1-Exp(-dt/.145f);
        Size=Lerp(Size,Zoom,follow);
        Yaw=LerpAngle(Yaw,requestedYaw,dt>=1?1:1-Exp(-dt/.096f));
        pitch=Lerp(pitch,requestedPitch,follow);
    }

    public Vector3 Adjust(Vector3 offset,float inside)
    {
        float distance=offset.magnitude;
        float heading=Atan2(-offset.x,-offset.z)*Rad2Deg;
        float tilt=Asin(Clamp(offset.y/Max(.1f,distance),-1,1))*Rad2Deg;
        float weight=Lerp(Size,1+(Size-1)*(Size<1?.76f:.46f),inside);
        float range=Clamp(distance*weight,Lerp(3.06f,2.57f,inside),Lerp(26.7f,7.34f,inside));
        float rise=Clamp((weight-1)*17,-10,11);
        tilt=Clamp(tilt+rise+pitch,6,72);
        return Quaternion.Euler(tilt,heading+Yaw,0)*Vector3.back*range;
    }
}

/// <summary>Both walkers use the same hinged arm. Each keeps its own damping history.</summary>
internal sealed class PaperBoom
{
    RaycastHit[] screenHits = new RaycastHit[48];
    float raised, freeReach=40, shoulder;
    internal float Lift => raised;
    internal float Reach => freeReach;

    internal void Reset()
    {
        raised=shoulder=0;
        freeReach=40;
    }

    // Query the entire boom after the follow step, not just the near plane at the desired pose.
    float Uncovered(Campus campus,Vector3 start,Vector3 boom)
    {
        float reach=boom.magnitude;
        if(reach<.03f)return reach;
        int count;
        while ((count=Physics.SphereCastNonAlloc(start,.128f,boom/reach,screenHits,reach,
                   Physics.DefaultRaycastLayers,QueryTriggerInteraction.Ignore))==screenHits.Length)
            System.Array.Resize(ref screenHits,screenHits.Length*2);
        for(int i=0;i<count;i++)
        {
            var hit=screenHits[i];
            if(hit.distance>=reach||!hit.collider.TryGetComponent<PaperVolume>(out var v))continue;
            if(v.purpose == PaperVolume.Use.Crease)continue;
            reach=Min(reach,Max(.24f,hit.distance-.12f));
        }
        return campus.VisibleReach(start,boom.normalized,reach);
    }

    static Vector3 LiftArm(Vector3 aim,float angle,float margin=12)
    {
        Vector3 axis=Vector3.Cross(aim,Vector3.up).normalized;
        return Quaternion.AngleAxis(Min(angle,Max(0,Vector3.Angle(aim,Vector3.up)-margin)),axis)*aim;
    }

    // Keep the short inspection lens at eye level beside desks and along
    // the balustrade. Test the entire arc before easing to either shoulder.
    Vector3 AtShoulder(Campus campus, Vector3 pivot, Vector3 ray, float dt)
    {
        float reach=Uncovered(campus,pivot,ray);
        float target=0;
        if (reach<2.43f)
        {
            float score=reach;
            float sign=shoulder<0?-1:1;
            for (int i=1;i<=5;i++)
            for (int j=0;j<2;j++)
            {
                float side=i*(j==0?sign:-sign)*18;
                var back=Quaternion.Euler(0,side,0)*ray;
                float clear=Uncovered(campus,pivot,back);
                float cost=Abs(side)*.006f+Abs(side-shoulder)*.0026f;
                float value=Min(2.96f,clear)-cost*Lerp(.27f,1,InverseLerp(.72f,1.88f,reach));
                if (value<=score+.06f) continue;
                target=side;
                score=value;
            }
        }
        shoulder=Lerp(shoulder,target,dt>=1?1:1-Exp(-dt*9));
        var direction=Quaternion.Euler(0,shoulder,0)*ray;
        if (Uncovered(campus,pivot,direction)<1.45f)
        {
            var alternate=Quaternion.Euler(0,target,0)*ray;
            if (Uncovered(campus,pivot,alternate)>1.75f)
            {
                shoulder=target;
                return alternate;
            }
        }
        return direction;
    }

    internal void Resolve(Campus campus,ref Vector3 next,Vector3 pivot,ref Vector3 look,float dt,bool inspect=false)
    {
        Vector3 ray=next-pivot;
        if(inspect) ray=AtShoulder(campus,pivot,ray,dt);
        else shoulder=0;
        var orbit=ray;
        float wish=ray.magnitude;
        float dist=Uncovered(campus,pivot,ray), lift=0;
        if(dist<wish-.04f&&(dist<(inspect?1.96f:4.28f)||wish>9.37f))
        {
            // In a narrow court retain a street-level line of sight if the cat fits comfortably.
            float target=Min(wish,Max(6.16f,wish*.79f));
            float score=Min(dist,target);
            for(int i=1;i<=4;i++)
            {
                float probe=i*12;
                float candidate=Uncovered(campus,pivot,LiftArm(ray,probe));
                float value=Min(candidate,target)-i*.193f-i*i*.187f*InverseLerp(2.51f,4.11f,dist);
                if(value<score+.17f)continue;
                score=value;
                lift=probe;
                dist=candidate;
                if(dist>=wish-.03f)break;
            }
        }
        raised=dt>=1?lift:MoveTowards(raised,lift,dt*(lift>raised?134:51));
        ray=LiftArm(ray,raised);
        float limit=Uncovered(campus,pivot,ray);
        freeReach=dt>=1||limit<freeReach?limit:Lerp(freeReach,limit,1-Exp(-dt/.27f));
        // At a wall the arm hinges up before the page is allowed to cross the lens.
        if(freeReach<(inspect?1.73f:2.582f)&&wish>2.58f)
        {
            // Climb just above the obstruction. A full top view is reserved
            // for the narrowest folds where no lower framing clears the paper.
            float wanted=inspect?1.79f:2.68f;
            Vector3 shortArm=orbit.normalized*Min(wish,3.93f);
            for (int tilt=9;tilt<=90;tilt+=3)
            {
                Vector3 candidate=LiftArm(shortArm,tilt,2.25f);
                float safe=Uncovered(campus,pivot,candidate);
                if(safe>freeReach)
                {
                    ray=candidate;
                    freeReach=safe;
                }
                if(safe>=wanted) break;
            }
        }
        next=pivot+ray.normalized*Min(ray.magnitude,freeReach);
        look=Vector3.Lerp(pivot,look,SmoothStep(0,1,InverseLerp(2.43f,5.33f,freeReach)));
    }
}

public partial class Letter
{
    readonly BookLens sights = new();
    readonly PaperBoom following = new();
    bool WalkingView=>!title&&ring<0&&edit==null&&!Patching&&!Mending&&!Erasing&&!Gardening&&
        !holdingDial&&!AtClock&&!Blooming&&!AlignPane&&!layingKeel&&crowd<=Time.time&&sunTime<=Time.time&&flyUp<=Time.time;
    bool LensInput=>WalkingView&&!paused&&!map&&!bookOpen&&!readingNote&&!composing&&choice<0&&openedCard<0;
    Vector3 WalkHeading(Vector3 axes)
    {
        if(!LensInput||ride>0)return axes;
        float target=Cos(sights.Yaw*Deg2Rad)>=0?0:180;
        float heading=LerpAngle(sights.Yaw,target,GateChannel(P));
        return Quaternion.Euler(0,heading,0)*axes;
    }

    void ComposeWalk(float dt,ref Vector3 view,ref Vector3 offset)
    {
        var pivot=P+V(0,.81f+.48f*Air);
        var hall=campus.ArenaNear(P,out float insideHall);
        if((P-hall).sqrMagnitude>134)insideHall=0;
        var lab=CampusAtlas.Current.site[9].Local(P);
        float labView=Abs(lab.x)<9&&lab.z>2&&lab.z<13?campus.Laboratory:0;
        float interior=Max(RoomBlend(P),Max(insideHall,labView));
        if(visit!=null)interior=Max(interior,visit.info.OpenAmount(P));
        float lead=Clamp(sights.Size,.31f,1.11f);
        if(Abs(DeltaAngle(0,sights.Yaw))>8)
            lead*=Lerp(1,.44f,InverseLerp(8,76,Abs(DeltaAngle(0,sights.Yaw))));
        view=Vector3.LerpUnclamped(pivot,view,lead);
        view.y+=Min(1,lead)*Air*.53f;
        offset=sights.Adjust(offset,interior);
        ViewSlit(ref view,ref offset);
        if(!paired)return;
        var together=other.pos-P;
        float distance=together.magnitude;
        float share=SmoothStep(1,0,InverseLerp(6.01f,10.93f,distance))*(1-interior*.69f);
        view+=together*(share*.39f);
        offset*=1+Min(.427f,Max(0,distance-1.9f)*.117f)*share;
    }

    void SettleCamera(float dt,Vector3 view,Vector3 offset)
    {
        bool walk=WalkingView;
        if(walk)ComposeWalk(dt,ref view,ref offset);
        float blend=dt>=1?1:1-Exp(-dt*8);
        var pivot=P+V(0,.819f+.49f*Air);
        look=Vector3.Lerp(look,view,blend);
        Vector3 next=Vector3.Lerp(cam.transform.position,view+offset,blend);
        if(walk)
        {
            // Prevent feedback from the corrected pose into the unconstrained orbit.
            float zoomGain=dt>=1?1:1-Exp(-dt*9.1f);
            if(dt>=1||!hadBoom) rawBoom=next;
            rawBoom=Vector3.Lerp(rawBoom,view+offset,zoomGain);
            next=rawBoom;
            ClearEave(ref next);
            following.Resolve(campus,ref next,pivot,ref look,dt);
            float allowance=Clamp((next-pivot).magnitude*.198f,.31f,2.18f);
            look=pivot+Vector3.ClampMagnitude(look-pivot,allowance);
        }
        else
        {
            following.Reset();
        }
        hadBoom=walk;
        cam.transform.position=next;
        cam.transform.LookAt(look);
    }

    bool hadBoom;
    Vector3 rawBoom;
    void LensBadge()
    {
        if(!LensInput||sights.ShowUntil<Time.unscaledTime)return;
        if(TouchDeck.Enabled)
        {
            Fill(487,111,306,42,Cream);
            Write(sights.Label+"    "+sights.Zoom.ToString("0.00")+StoryText.Get("LensRig.004"),487,111,306,42,17,Blue);
            return;
        }
        Picture("Band",1014,539,240,42,Cream);
        Picture("Marks/MouseZoom",1034,544,32,32);
        Write(sights.Label+"    "+sights.Zoom.ToString("0.00")+StoryText.Get("LensRig.004"),1056,539,186,42,17,Blue);
    }
}
