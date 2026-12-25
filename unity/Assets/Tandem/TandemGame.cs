using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

/// <summary>The only simulation runs on the owner of the lantern. Both hands have the same input surface.</summary>
internal sealed class TandemGame
{
    readonly TandemBook book;
    readonly TandemRecord record;
    readonly string slot;
    TandemScene s;
    public TandemScene Scene=>s;
    public bool SaveFault {get;private set;}
    TandemBook.Chapter Page=>book.chapters[s.chapter];
    TandemBook.Beat Beat=>Page.beats[s.beat];
    float fireJump,waterJump,clock,heat,speechClock,curtain;
    int revision,events;

    static Vector3 Flat(Vector2 p)=>V(p.x,0,p.y);
    Vector3 Spawn(bool fire)=>V((fire?-1:1)*book.spawn.x,0,book.spawn.y);
    public TandemGame(TandemBook book,TandemRecord record,string slot,int chapter,int owner,int guest)
    {
        this.book=book;
        this.record=record;
        this.slot=slot;
        Open(Clamp(chapter,0,record.chapter),owner,guest);
    }

    void Open(int chapter,int owner,int guest,int attempt=0)
    {
        s=new TandemScene{
            chapter=chapter,fire=Spawn(true),water=Spawn(false),fireSkin=owner,waterSkin=guest,
            fireDir=Vector3.forward,waterDir=Vector3.forward,attempt=attempt,waiting=attempt==0,
            speech=-1,leafTaken=record.leaf,unlocked=record.chapter
        };
        fireJump=waterJump=0;
        Next(0);
        if(!s.waiting)Say(9);
        PoseMonster();
    }

    void Next(int beat)
    {
        s.beat=beat;
        s.handed=false;
        s.beatTime=s.progress=s.primed=s.danger=clock=heat=curtain=0;
        s.shield=s.firing=s.pouring=s.firePress=s.waterPress=false;
        s.fireGoal=Flat(Beat.left);
        s.waterGoal=Flat(Beat.right);
        s.epoch=++revision;
        if(!s.waiting&&Beat.cue>=0)Say(Beat.cue);
    }

    void Say(int cue)
    {
        s.speech=cue;
        s.eventId=++events;
        s.line=0;
        speechClock=book.speechTime;
    }
    void Dialogue(float dt,bool skip)
    {
        if(s.speech<0)return;
        if(skip){s.speech=-1;return;}
        if((speechClock-=dt)>0)return;
        speechClock=book.speechTime;
        if(s.line+1<book.Lines(s).Length){s.line++;s.eventId=++events;}
        else s.speech=-1;
    }

    public void Reinvite()
    {
        s.fireReady=s.waterReady=false;
        s.epoch=++revision;
    }
    public void Advance(TandemKeys fire,TandemKeys water,float dt)
    {
        s.fireGear=fire.outfit;
        s.waterGear=water.outfit;
        if(fire.toggle||water.toggle)
        {
            s.paused=!s.paused;
            s.epoch=++revision;
            return;
        }
        if(s.paused)return;
        if(s.waiting)
        {
            if(!s.fireReady)s.fireSkin=fire.skin;
            if(!s.waterReady)s.waterSkin=water.skin;
            if(fire.enter)s.fireReady=!s.fireReady;
            if(water.enter)s.waterReady=!s.waterReady;
            if(!s.fireReady||!s.waterReady)return;
            s.waiting=s.fireReady=s.waterReady=false;
            Next(0);
            return;
        }
        s.time+=dt;
        Dialogue(dt,fire.skip||water.skip);
        if(s.retry>0)
        {
            s.retry=Max(0,s.retry-dt);
            if(s.retry==0)Open(s.chapter,s.fireSkin,s.waterSkin,s.attempt+1);
            return;
        }
        if(s.time<book.entryTime)return;
        bool danger=s.fireHurt!=0||s.waterHurt!=0;
        if(!danger)
        {
            if(fire.meet)s.fire=Meeting(s.water,-1);
            if(water.meet)s.water=Meeting(s.fire,1);
        }
        Walk(fire,ref s.fire,ref s.fireDir,ref s.fireWalk,ref s.fireAir,ref fireJump,s.fireHurt,dt,danger);
        Walk(water,ref s.water,ref s.waterDir,ref s.waterWalk,ref s.waterAir,ref waterJump,s.waterHurt,dt,danger);
        s.far=Vector3.Distance(s.fire,s.water)>book.reunion;
        if(s.clear){After(fire,water,dt);return;}
        if(danger){Rescue(s.fireHurt>0?water:fire,dt);return;}
        if(s.fireAir<=0&&InWater(s.fire)){Hurt(true,3,6);return;}
        if(s.waterAir<=0&&InWater(s.water)){Hurt(false,3,6);return;}
        s.beatTime+=dt;
        clock+=dt;
        bool left=On(s.fire,s.fireGoal,s.fireAir),right=On(s.water,s.waterGoal,s.waterAir);
        s.firing=fire.tool&&s.fireAir<=0;
        s.pouring=water.tool&&s.waterAir<=0;
        s.firePress=fire.hold&&left;
        s.waterPress=water.hold&&right;
        bool flame=s.firing&&left;
        bool pour=s.pouring&&right;
        if(flame||s.firePress)s.fireDir=Vector3.forward;
        if(pour||s.waterPress)s.waterDir=Vector3.forward;
        switch(s.chapter)
        {
            case 0: Gate(left,flame,pour,dt);break;
            case 1: Lake(left,right,flame,pour,dt);break;
            case 2: Ginkgo(flame,pour,dt);break;
            case 3: Field(flame,pour,dt);break;
        }
        PoseMonster();
    }

    bool On(Vector3 position,Vector3 spot,float air)=>air<=0&&Vector3.Distance(position,spot)<=book.radius;
    bool InWater(Vector3 p)=>s.chapter==1&&p.z>book.pier.y&&Abs(p.x)<book.pier.x;
    Vector3 Meeting(Vector3 p,int side)
    {
        Vector3 end=p+Vector3.right*side;
        end.x=Clamp(end.x,-book.bounds.x,book.bounds.x);
        if(InWater(end))end.z=book.pier.y-book.cool;
        return end;
    }
    void Walk(TandemKeys keys,ref Vector3 p,ref Vector3 face,ref float stride,ref float altitude,
        ref float jump,int hurt,float dt,bool emergency)
    {
        if(hurt>0){jump=altitude=stride=0;return;}
        if(keys.jump&&jump<=0)jump=book.jumpDuration;
        jump=Max(0,jump-dt);
        float phase=jump/book.jumpDuration;
        altitude=4*book.jumpHeight*phase*(1-phase);
        var dir=V(keys.x,0,keys.z).normalized;
        if(dir.sqrMagnitude>0)face=dir;
        var step=p+dir*(book.speed*dt);
        step.x=Clamp(step.x,-book.bounds.x,book.bounds.x);
        step.z=Clamp(step.z,book.back,book.bounds.y);
        if((emergency||s.clear)&&InWater(step)&&altitude<=0)
        {
            if(p.z<=book.pier.y||InWater(p))step.z=book.pier.y;
            else step.x=Sign(p.x)*book.pier.x;
        }
        stride=dir.sqrMagnitude==0?0:stride+Vector3.Distance(p,step)*PI;
        p=step;
    }

    void Hurt(bool fire,int type,int cue)
    {
        if(fire)s.fireHurt=type;else s.waterHurt=type;
        s.shield=s.firing=s.pouring=s.firePress=s.waterPress=false;
        s.handed=false;
        s.remaining=book.rescueWindow;
        s.rescue=s.danger=s.progress=0;
        s.epoch=++revision;
        Say(cue);
    }
    void Rescue(TandemKeys helper,float dt)
    {
        s.remaining=Max(0,s.remaining-dt);
        s.rescuing=helper.help&&Vector3.Distance(s.fire,s.water)<book.rescueReach&&
            (s.fireHurt>0?s.waterAir:s.fireAir)<=0;
        s.rescue=MoveTowards(s.rescue,s.rescuing?1:0,dt/book.rescueHold);
        if(s.rescuing)
        {
            s.pouring=s.fireHurt==1;
            s.firing=s.waterHurt==2;
            if(s.fireHurt>0)s.waterDir=(s.fire-s.water).normalized;
            else s.fireDir=(s.water-s.fire).normalized;
        }
        if(s.rescue>=1)
        {
            if(s.fireHurt>0)s.fire=Meeting(s.water,-1);
            else s.water=Meeting(s.fire,1);
            s.fireHurt=s.waterHurt=0;
            s.remaining=s.rescue=0;
            s.rescuing=false;
            Next(s.beat);
            Say(8);
        }
        else if(s.remaining<=0)
        {
            s.retry=book.retryTime;
            s.rescuing=false;
            s.speech=-1;
        }
    }

    void Finish()
    {
        s.clear=true;
        s.fireReady=s.waterReady=s.pouring=s.firing=s.shield=s.firePress=s.waterPress=false;
        s.turn=s.danger=0;
        s.handed=false;
        s.epoch=++revision;
        if(s.chapter==2){s.beat=3;s.fireGoal=s.waterGoal=V(0,0,1);}
        Say(3);
        record.chapter=s.unlocked=Max(record.chapter,Min(book.chapters.Length-1,s.chapter+1));
        record.complete|=s.chapter==book.chapters.Length-1;
        Store();
    }
    void Store()
    {
        try{record.Save(slot);SaveFault=false;}
        catch(PlayerPrefsException){SaveFault=true;}
    }
    void After(TandemKeys fire,TandemKeys water,float dt)
    {
        s.turn+=dt;
        s.exit=Clamp01(s.turn/book.endTime);
        if(s.exit<1)return;
        if(s.chapter==2&&!s.leafTaken&&(fire.enter&&On(s.fire,s.fireGoal,s.fireAir)||
            water.enter&&On(s.water,s.waterGoal,s.waterAir)))
        {
            s.leafTaken=record.leaf=true;
            Store();
            return;
        }
        if(s.chapter==book.chapters.Length-1)
        {
            if(fire.enter && s.fireAir<=0)s.fireVote=s.fire.x<0?0:1;
            if(water.enter && s.waterAir<=0)s.waterVote=s.water.x<0?0:1;
            if(s.fireVote<0||s.waterVote<0)return;
            s.ending=s.fireVote==s.waterVote?s.fireVote:2;
            record.supper=s.ending+1;
            Store();
            s.finished=true;
            return;
        }
        if(fire.enter)s.fireReady=true;
        if(water.enter)s.waterReady=true;
        if(!s.fireReady||!s.waterReady)return;
        Open(s.chapter+1,s.fireSkin,s.waterSkin);
    }

    void PoseMonster()
    {
        s.beast=Flat(Page.monster);
        if(s.chapter==1&&s.beat==0)
        {
            s.beast.x=Lerp(-3.6f,0,s.progress)+Sin(s.time*.97f)*.56f;
            s.beast.z+=Lerp(1.5f,0,s.progress);
        }
        if(s.chapter==3&&s.beat>0)
            s.beast.x=-3.35f*(s.beat==1?SmoothStep(0,1,Clamp01(s.beatTime/book.warm)):
                SmoothStep(1,0,Clamp01(s.beatTime/book.warm)));
    }
    void Hold(bool together,float dt)
    {
        s.progress=MoveTowards(s.progress,together?1:0,dt/(together?Beat.hold:book.fade));
        if(s.progress<1)return;
        if(s.beat+1==Page.beats.Length)Finish();
        else Next(s.beat+1);
    }
    bool Scorch(bool unsafeHeat,float dt)
    {
        heat=MoveTowards(heat,unsafeHeat?1:0,dt/(unsafeHeat?book.charLimit:book.cool));
        s.danger=heat;
        if(heat<1)return false;
        Hurt(true,1,4);
        return true;
    }
    // One player sustains the lamp or stream while the runner carries the other half of the letter.
    void PassLetter(bool lit,bool wet,float dt)
    {
        bool waterLeads=s.chapter==2;
        bool anchor=waterLeads?wet:lit;
        var runner=waterLeads?s.fire:s.water;
        if(!s.handed)
        {
            s.progress=MoveTowards(s.progress,lit&&wet?.5f:0,dt/Beat.hold);
            if(s.progress<.5f)return;
            s.handed=true;
            if(waterLeads)s.fireGoal=Flat(Beat.relay);
            else s.waterGoal=Flat(Beat.relay);
            s.epoch=++revision;
            return;
        }
        if(!anchor)
        {
            s.progress=Max(0,s.progress-dt/book.fade);
            if(s.progress==0)Next(s.beat);
            return;
        }
        float remaining=Vector3.Distance(runner,Flat(Beat.relay));
        float span=Vector3.Distance(Flat(waterLeads?Beat.left:Beat.right),Flat(Beat.relay));
        float target=lit&&wet?1:.5f+.29f*(1-Clamp01(remaining/span));
        s.progress=MoveTowards(s.progress,target,dt/Beat.hold);
        if(s.progress>=1)
        {
            s.handed=false;
            if(s.beat+1==Page.beats.Length)Finish();
            else Next(s.beat+1);
        }
    }
    void Gate(bool left,bool flame,bool pour,float dt)
    {
        switch(s.beat)
        {
            case 0:
                if(!Scorch(flame,dt))Hold(left&&pour&&!s.firing,dt);
                break;
            case 1:
                s.shield=pour;
                if(Beat.handoff)PassLetter(flame,pour,dt);
                else if(!Scorch(flame&&!pour,dt))Hold(flame&&pour,dt);
                break;
            case 2: Hold(s.firePress&&s.waterPress,dt);break;
        }
    }
    void Lake(bool left,bool right,bool flame,bool pour,float dt)
    {
        switch(s.beat)
        {
            case 0:
                s.primed=MoveTowards(s.primed,flame?1:0,dt/book.lightDelay);
                Hold(s.primed>=1&&flame&&pour,dt);
                break;
            case 1:
                // Water keeps falling briefly when the bowl dips. Stepping off the seal still breaks it.
                curtain=pour?book.shieldTime:right?Max(0,curtain-dt):0;
                s.shield=curtain>0;
                s.danger=Clamp01(clock/Beat.attack);
                s.progress=s.danger;
                if(s.danger<book.sprayAt)return;
                if(!s.shield)Hurt(false,2,5);
                else if(!left)Hurt(true,3,6);
                else if(s.danger>=1)Next(s.beat+1);
                break;
            case 2:
                s.primed=MoveTowards(s.primed,pour?1:0,dt/book.wetDelay);
                Hold(s.primed>=1&&flame&&pour,dt);
                break;
            case 3: Hold(s.firePress&&s.waterPress,dt);break;
        }
    }
    void Ginkgo(bool flame,bool pour,float dt)
    {
        s.shield=pour;
        s.danger=Clamp01(clock/Beat.attack);
        if(s.danger>=1)
        {
            if(!pour||s.beat==2&&!flame)
            {
                Hurt(pour||s.beat==0,3,7);
                return;
            }
            clock=0;
        }
        if(s.beat==0)Hold(s.firePress&&pour,dt);
        else if(s.beat==1)
        {
            s.primed=MoveTowards(s.primed,pour?1:0,dt/book.barkDry);
            Hold(s.primed>=1&&flame&&pour,dt);
        }
        else if(Beat.handoff)PassLetter(flame,pour,dt);
        else Hold(flame&&pour,dt);
    }
    void Field(bool flame,bool pour,float dt)
    {
        s.shield=pour;
        s.danger=Clamp01(clock/Beat.attack);
        if(s.danger>=1)
        {
            Hurt(!pour,pour?2:1,pour?5:4);
            return;
        }
        if(s.beat==0)Hold(s.firePress&&pour,dt);
        else if(s.beat==1)
        {
            if(Scorch(flame&&!pour,dt))return;
            s.danger=Max(s.danger,clock/Beat.attack);
            Hold(flame&&pour,dt);
        }
        else Hold(s.firePress&&s.waterPress,dt);
    }
}
