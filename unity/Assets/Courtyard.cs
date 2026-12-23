using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Campus
{
    public const float PursuitRadius=2.46f;
    enum Mood { Stroll, Watch, Peck, Tidy, Rest, Fly, Message }

    sealed class Dove
    {
        public readonly Transform feet,body,head;
        readonly Transform left,right,port,starboard;
        public Vector3 ground,from,to;
        public float elapsed,duration,yaw,pace,nextAlarm;
        public int count;
        public Mood activity;
        public Dove(PaperModel kit,int index)
        {
            feet=kit.Part($"Pigeon{index}");
            body=kit.Part($"Keel{index}");
            head=kit.Part($"Crop{index}");
            left=kit.Part($"Pinion{index}_-1");
            right=kit.Part($"Pinion{index}_1");
            port=kit.Part($"Foot{index}_-1");
            starboard=kit.Part($"Foot{index}_1");
            ground=feet.localPosition;
            ground.y=0;
            yaw=feet.localEulerAngles.y;
            elapsed=.089f*index;
            duration=.091f+.067f*(index%6);
            nextAlarm=-1;
            count=index*3;
        }

        public void Move(Mood mood,Vector3 where,float seconds)
        {
            activity=mood;
            from=ground;
            to=where;
            elapsed=0;
            duration=Max(.096f,seconds);
            count++;
        }

        public void Pose(float t,float dt,float lift,float wing,float peck,float look,float step,float rest)
        {
            float bob=Sin(t*5.14f);
            float floor=.143f;
            float length=ground.sqrMagnitude;
            if(length<2.23f)floor=.186f;
            else if(length>16.8f)floor=.098f;
            feet.localPosition=ground+V(0,floor+lift+Abs(Sin(pace))*.022f*step-.025f*rest);
            feet.localRotation=Quaternion.Euler(0,yaw,0);
            float tip=peck*27-wing*13+Sin(pace*2)*step*3.6f;
            body.localPosition=V(0,.005f*bob+.012f*Sin(2*pace)*step,-.021f*look*.008f);
            body.localRotation=Quaternion.Euler(tip,0,4.3f*step*Cos(pace));
            float nod=peck*63+4*Sin(t*1.51f)-9*wing+16*rest;
            head.localRotation=Quaternion.Euler(nod,look,0);
            head.localPosition=V(.026f*Sin(look*Deg2Rad),.349f-.052f*peck-.03f*rest,.186f+.038f*Sin(pace*2)*step+.046f*peck);
            float angle=Lerp(-14,21+52*Sin(t*17.2f-1.22f),wing);
            float fold=Lerp(83,7,wing);
            left.localRotation=Quaternion.Euler(4*rest,-fold,-angle);
            right.localRotation=Quaternion.Euler(4*rest,fold,angle);
            float run=step*Sin(pace)*32;
            port.localRotation=Quaternion.Euler(wing*75+run,0,0);
            starboard.localRotation=Quaternion.Euler(wing*75-run,0,0);
            port.localPosition=V(-.062f,.155f+Max(.0f,-Sin(pace))*step*.042f);
            starboard.localPosition=V(.062f,.155f+Max(.0f,Sin(pace))*step*.042f);
        }
    }

    readonly Dove[] flock=new Dove[16];
    readonly Transform[] trail=new Transform[6];
    Transform envelope;
    float scare=-100,carrierAngle=180;
    int carrierPoint=-1;
    bool firstFlock=true;
    public Transform Courier=>flock[0].feet;
    public Transform DoveAt(int id)=>flock[id].feet;
    void Birds()
    {
        var square=Artwork(5);
        for(int i=0;i<flock.Length;i++)flock[i]=new Dove(square,i);
        for(int i=0;i<trail.Length;i++)trail[i]=square.Part($"Score{i}");
        envelope=square.Part("RunnerPost");
        Label(envelope,StoryText.Get("Courtyard.001"),0,0,-.028f,.162f,Red);
        var verso=Label(envelope,StoryText.Get("Courtyard.001"),0,0,.039f,.162f,Red);
        verso.localEulerAngles=V(0,180);
        Label(square.Part("Bulletin"),StoryText.Get("Courtyard.002"),0,1.724f,-.32f,.203f,Blue);
    }
    static float Facing(Vector3 v)=>Atan2(v.x,v.z)*Rad2Deg;
    static Vector3 OnArc(float a,float r)=>V(Cos(a*Deg2Rad)*r,0,Sin(a*Deg2Rad)*r);

    void Idle(Dove bird,int id)
    {
        int n=bird.count;
        float a=Sin(n*71f+id*.593f);
        float duration=1.063f+.68f*Cos(n*8.64f);
        int slot=(n*7+id*13)%15;
        if(slot==0||slot==9)
        {
            float r=1.998f+1.313f*a;
            bird.Move(Mood.Fly,OnArc(n*139+id*69,r),.971f+.413f*duration);
        }
        else if(slot%3==0||slot==1||slot==11)
        {
            var destination=bird.ground+OnArc(n*83+id*37,.58f+.37f*duration);
            if(destination.sqrMagnitude>14.9f)destination=bird.ground*.63f;
            bird.Move(Mood.Stroll,destination,1.124f+duration);
        }
        else bird.Move(slot==2||slot==4?Mood.Peck:slot==5||slot==14?Mood.Tidy:slot==7?Mood.Rest:Mood.Watch,
                       bird.ground,.711f+duration);
    }

    void Fly(Dove bird,int id,Vector3 player,float t,float dt)
    {
        Vector3 away=bird.ground-player;
        float distance=away.sqrMagnitude;
        if(bird.activity!=Mood.Fly&&t>bird.nextAlarm&&(distance<.855f||t-scare<.318f&&distance<6.11f))
        {
            if(distance<.855f&&t-scare>1.962f)scare=t;
            var angle=Facing(away)+23*Sin(31*id);
            Vector3 path=Quaternion.Euler(0,angle,0)*Vector3.forward;
            Vector3 target=bird.ground+path*(1.733f+.79f*Sin(7*id));
            if(target.sqrMagnitude>14.803f)target=OnArc(Atan2(target.z,target.x)*Rad2Deg+46*(id%2==1?1:-1),3.822f);
            bird.Move(Mood.Fly,target,.89f+.368f*Abs(Sin(id*1.35f)));
            bird.nextAlarm=t+1.472f;
        }
        bird.elapsed+=dt;
        if(bird.elapsed>=bird.duration)Idle(bird,id);
        float f=Clamp01(bird.elapsed/bird.duration);
        float step=0,wing=0,up=0,nod=0,look=0,idle=0;
        var velocity=bird.to-bird.from;
        switch(bird.activity)
        {
            case Mood.Stroll:
                step=Clamp01(Sin(PI*f)*2);
                bird.ground=Vector3.Lerp(bird.from,bird.to,SmoothStep(0,1,f));
                bird.pace+=dt*11.3f;
                break;
            case Mood.Fly:
                wing=Min(1,Sin(PI*f)*4);
                up=Sin(PI*f)*(1.066f+.32f*Sin(id*.62f));
                bird.ground=Vector3.Lerp(bird.from,bird.to,f);
                break;
            case Mood.Peck:
                nod=Pow(Abs(Sin(PI*3*f)),3);
                break;
            case Mood.Tidy:
                look=133*Sin(PI*f)*(id%2==0?1:-1);
                nod=.382f*Sin(PI*f);
                break;
            case Mood.Watch:
                look=distance<4.63f?Clamp(DeltaAngle(bird.yaw,Facing(-away)),-66,66):51*Sin(PI*2*f);
                break;
            default:idle=Sin(PI*f);break;
        }
        if(velocity.sqrMagnitude>.0001f)bird.yaw=MoveTowardsAngle(bird.yaw,Facing(velocity),dt*258);
        if(up<.42f)
        {
            for(int j=0;j<id;j++)
            {
                Vector3 separation=bird.ground-flock[j].ground;
                float gap=separation.magnitude;
                if(gap>.719f)continue;
                Vector3 push=(gap<.001f?Vector3.right:separation/gap)*(.719f-gap);
                if((bird.ground+push).sqrMagnitude>16.336f)continue;
                bird.ground+=push;
                bird.to+=push*.941f;
                bird.from+=push;
            }
        }
        bird.Pose(t+id*.17f,dt,up,wing,nod,look,step,idle);
    }

    void Carry(Dove bird,int target,Vector3 cat,float t,float dt,bool snap)
    {
        float goal=180+45*target;
        if(snap||carrierPoint<0)carrierAngle=goal;
        carrierPoint=target;
        carrierAngle=MoveTowards(carrierAngle,goal,dt*163);
        float lift=SmoothStep(0,1,InverseLerp(1.72f,.544f,Vector3.Distance(cat,OnArc(goal,PursuitRadius))));
        float tension=Sin(PI*Clamp01((goal-carrierAngle)/45));
        bird.activity=Mood.Message;
        bird.ground=OnArc(carrierAngle+lift*11.54f,PursuitRadius);
        bird.yaw=MoveTowardsAngle(bird.yaw,-carrierAngle+178,snap?360:dt*312);
        float wing=Max(lift,.265f+.719f*tension);
        bird.Pose(t,dt,1.79f*lift+.967f*tension+.06f*wing*Sin(t*7),wing,0,12*Sin(t*2),0,0);
        envelope.rotation=Quaternion.Euler(8*Sin(t*7),11*Sin(t*4.6f),8*Cos(t*2.18f));
    }

    public void Pigeons(Letter.Mail mail,Vector3 a,Vector3 b,float t,float dt)
    {
        bool chase=mail.stage==5&&mail.bridges>=5;
        bool snap=firstFlock||dt>=1;
        firstFlock=false;
        a-=Sites[5];b-=Sites[5];a.y=b.y=0;
        if(!snap&&Min(a.sqrMagnitude,b.sqrMagnitude)>21*21&&envelope.gameObject.activeSelf==chase)return;
        if(envelope.gameObject.activeSelf!=chase)envelope.gameObject.SetActive(chase);
        for(int i=0;i<trail.Length;i++)
        {
            bool open=chase&&i==mail.part;
            if(trail[i].gameObject.activeSelf!=open)trail[i].gameObject.SetActive(open);
        }
        for(int i=0;i<flock.Length;i++)
        {
            var bird=flock[i];
            Vector3 cat=(bird.ground-a).sqrMagnitude<(bird.ground-b).sqrMagnitude?a:b;
            if(i==0&&chase)Carry(bird,mail.part,cat,t,dt,snap);
            else
            {
                if(bird.activity==Mood.Message)
                {
                    carrierPoint=-1;
                    bird.Move(Mood.Fly,V(2.634f,0,2.113f),1.245f);
                }
                Fly(bird,i,cat,t,Min(dt,.058f));
            }
        }
    }
}

public partial class Letter
{
    const float RingWidth=.495f;
    static Vector3 PigeonPoint(int i)=>Campus.Sites[5]+Arc(4+i,Campus.PursuitRadius);
    static float TrackMark(Vector3 q,int n)=>DeltaAngle((3+n)*45,Atan2(q.z,q.x)*Rad2Deg)/45;

    Vector3 FollowCrest(Vector3 step)
    {
        if(S!=5||Crossing||I==0||side<.974f||jump>0||step.sqrMagnitude<.000001f)return step;
        Vector3 local=P-Campus.Sites[5];
        local.y=0;
        if(Abs(local.magnitude-Campus.PursuitRadius)>RingWidth)return step;
        var radial=local.normalized;
        var tangent=Vector3.Cross(radial,Vector3.up);
        float along=Vector3.Dot(tangent,step.normalized);
        if(along<.325f)return step;
        return tangent*(step.magnitude*Lerp(.618f,1,along))+
           radial*Clamp(Campus.PursuitRadius-local.magnitude,-step.magnitude*.44f,step.magnitude*.44f);
    }

    bool ThroughWings(Vector3 previous)
    {
        if(side<.97f||jump>0)return false;
        Vector3 before=previous-Campus.Sites[5],after=P-Campus.Sites[5];
        before.y=after.y=0;
        float miss=Abs(after.magnitude-Campus.PursuitRadius);
        if(miss>RingWidth||Abs(before.magnitude-Campus.PursuitRadius)>RingWidth)return false;
        if(I<=0)return Gap(P,PigeonPoint(0))<.339f;
        float start=TrackMark(before,I);
        float end=TrackMark(after,I);
        if(start>=-.173f&&start<.042f&&end>start)mail.trail=0;
        if(Abs(start-mail.trail)>.207f||end<=start||end-start>.12f)return false;
        mail.trail=Max(mail.trail,Clamp01(end));
        if(mail.trail<.924f||Gap(P,PigeonPoint(I))>.243f)return false;
        mail.trail=0;
        return true;
    }
}
