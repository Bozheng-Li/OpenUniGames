using System;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

#pragma warning disable CS0649
[Serializable]
internal sealed class PictureStory
{
    [Serializable]
    internal sealed class Shot
    {
        public string key, pose;
        public int set;
        public float start,end,field,vertical,roll,delta,rack,blur,light;
        public float[] from, to, tall, tallTo, actor, companion, focus, flight;
        public float size,partner,loop,arc;
        [NonSerialized] public Yeye.Pose mood;

        public static Vector3 At(float[] track,float u)
        {
            var a=V(track[0],track[1],track[2]);
            if(track.Length==3)return a;
            var b=V(track[3],track[4],track[5]);
            if(track.Length==6)return Vector3.LerpUnclamped(a,b,u);
            var c=V(track[6],track[7],track[8]);
            if(track.Length==9)return a*((1-u)*(1-u))+b*(2*u*(1-u))+c*(u*u);
            var d=V(track[9],track[10],track[11]);
            return a*Pow(1-u,3)+b*(3*u*Pow(1-u,2))+c*(3*u*u*(1-u))+d*Pow(u,3);
        }
        public void Check(float when)
        {
            if(Abs(start-when)>.0001f || end<=start || field<=0 || vertical<=0)
                throw new InvalidOperationException("Incomplete camera movement "+key);
            foreach(var a in new[]{from,to}) if(a==null||a.Length<3 || a.Length%3!=0)
                throw new InvalidOperationException("Incomplete camera position "+key);
            mood=Enum.Parse<Yeye.Pose>(pose);
        }
    }
    public Shot[] shots;
    public string[] imprints;
    public float[] impacts;
    public string recipient,poem,paper,date;
    public string title, invitation, stub, program, replay, startWalk, leave, guide, controls, resume, applause, hint;
    public int Find(float time)
    {
        for(int j=0;j<shots.Length;j++)if(time<shots[j].end)return j;
        return shots.Length-1;
    }
    public static PictureStory Load()
    {
        var story=JsonUtility.FromJson<PictureStory>(Resources.Load<TextAsset>("GuideBook/Screenplay").text);
        float time=0;
        foreach(var s in story.shots)
        {
            s.Check(time);
            time=s.end;
        }
        if(time!=90 || story.impacts.Length!=5 || story.imprints.Length!=5)
            throw new InvalidOperationException("Mismatched picture reel");
        return story;
    }
}
#pragma warning restore CS0649

internal sealed partial class ReadingStage
{
    internal PictureStory Movie=>story;
    internal PageFinish Optics=>finish;
    int reelSet=-1;
    byte[] reading;
    int reelLight=-1;
    internal void Rewind()
    {
        if(!printing)return;
        printing=false;
        if(scienceBook)scienceBook.gameObject.SetActive(true);
        if(finish) finish.enabled=false;
        if(theatre)theatre.gameObject.SetActive(false);
        if(page>=0)leaves[page].gameObject.SetActive(true);
        if(newsCopy)newsCopy.gameObject.SetActive(false);
        if(terminalPage)terminalPage.gameObject.SetActive(false);
        reelSet=lightMode=reelLight=-1;
        words=0;
    }

    internal void Cinema(float second,bool text,bool showCredits=true)
    {
        CloseReader();
        if(theatre==null)MakeTheatre();
        if(!printing)
        {
            theatre.gameObject.SetActive(true);
            finish.enabled=true;
            printing=true;
        }
        int index=story.Find(second);
        var shot=story.shots[index];
        bool portrait=lens.aspect<.83f,book=shot.set>=10;
        float elapsed=second-shot.start,raw=Clamp01(elapsed/(shot.end-shot.start));
        float u=Lerp(raw,SmoothStep(0,1,raw),.53f);
        int lighting=book||shot.set>0?3:second>=84?2:second<24?1:0;
        if(shot.set!=reelSet||reelLight!=lighting)
        {
            if(!book)Open(shot.set);
            if(page>=0)leaves[page].gameObject.SetActive(!book);
            desk.gameObject.SetActive(book);
            if(!book&&page>0)
            {
                grid[page].gameObject.SetActive(true);
                if(entrances[page])entrances[page].gameObject.SetActive(true);
            }
            lightMode=-1;
            LightRoom(lighting);
            reelLight=lighting;
            if(book)
            {
                key.transform.rotation=Quaternion.Euler(55,24,0);
                key.color=Dye("ffe3b4");
                key.intensity=1.58f;
                RenderSettings.fogStartDistance=6.3f;
                RenderSettings.fogEndDistance=20;
                RenderSettings.fogColor=Dye("f5c99e");
            }
            reelSet=shot.set;
        }
        bool overrideEye=portrait && shot.tall!=null && shot.tall.Length>=3;
        bool overrideAim=portrait && shot.tallTo!=null && shot.tallTo.Length>=3;
        Vector3 eye=PictureStory.Shot.At(overrideEye?shot.tall:shot.from,u);
        Vector3 aim=PictureStory.Shot.At(overrideAim?shot.tallTo:shot.to,u);
        float fov=portrait?shot.vertical:shot.field;
        if(!portrait && lens.aspect<1.58f)
            fov=2*Rad2Deg*Atan(Tan(fov*Deg2Rad*.5f)*Min(1.44f,1.58f/lens.aspect));
        View(eye,aim,fov+shot.delta*u);
        lens.transform.rotation*=Quaternion.Euler(0,0,shot.roll*(1-2*u));
        reading??=Resources.Load<TextAsset>("GuideBook/ReelSpeech").bytes;
        float syllable=Clamp(second*24,0,reading.Length-1.001f);
        int syllableIndex=FloorToInt(syllable);
        words=Lerp(reading[syllableIndex],reading[syllableIndex+1],syllable-syllableIndex)/255f;
        var actor=shot.size>0?PictureStory.Shot.At(shot.actor,u):default;
        Cat(actor,shot.size,shot.mood,second*7.4f,shot.arc*Sin(PI*u));
        friend.root.gameObject.SetActive(shot.partner>0);
        if(shot.partner>0)
        {
            friend.root.localScale=Vector3.one*shot.partner;
            friend.Act(second<42?Yeye.Pose.Wonder:second<83?Yeye.Pose.Read:Yeye.Pose.Joy);
            friend.Draw(PictureStory.Shot.At(shot.companion,u),lens.transform.rotation,0,0,second*6.3f,false,false);
        }
        if(book)Press(shot.set-10,elapsed,second);
        else
        {
            filming=true;
            device=page switch
            {
                1=>second-27.44f,2=>second-37.62f,4=>second-57.44f,
                5=>second-66.91f,6=>second-76.66f,_=>-1
            };
            if(newsCopy)newsCopy.gameObject.SetActive(false);
            if(terminalPage)terminalPage.gameObject.SetActive(page==6 && second>=77.38f && second<78.4f);
            if(page==6&&terminalPage)
                terminalPage.localScale=V(1,Max(.015f,SmoothStep(0,1,(second-77.38f)*4)),1);
            Move(second);
            if(second>=8&&second<11.15f)
                secondHand.localRotation=Quaternion.Euler(0,-31+(second-8)*10,0);
        }
        SelectVolume(second);
        var focus=shot.focus!=null&&shot.focus.Length>=3?PictureStory.Shot.At(shot.focus,u):aim;
        var focusDistance=Vector3.Dot(focus-eye,lens.transform.forward);
        if(shot.flight!=null&&shot.flight.Length>=6)
        {
            var info=PictureStory.Shot.At(shot.flight,raw);
            var position=lens.ViewportToWorldPoint(info);
            flying.gameObject.SetActive(true);
            flying.position=position;
            float theta=second*4.51f;
            float turn=44*Sin(shot.loop*raw*Deg2Rad)*Min(1,Abs(shot.loop)*.02f);
            flying.rotation=lens.transform.rotation*Quaternion.Euler(6*Sin(theta*.63f),turn+9*Sin(theta*.59f),shot.rack+9*Cos(theta));
            float reach=Max(.1f,shot.flight[2])*Tan(fov*.5f*Deg2Rad);
            flying.localScale=Vector3.one*(reach*shot.light);
            cord.localRotation=Quaternion.Euler(6,12*Sin(theta),25*Sin(theta-1.14f));
            if(shot.light>.38f)focusDistance=info.z;
            else focusDistance=Lerp(focusDistance,info.z,.11f);
            FollowBookmark(shot,raw,fov,theta,reach);
        }
        else
        {
            flying.gameObject.SetActive(false);
            dustRoot.gameObject.SetActive(false);
            if(shot.set==14)Handoff(second-81.52f,fov,ref focusDistance);
        }
        finish.Set(second,Max(.17f,focusDistance),shot.blur,book?1:shot.set!=0?.45f:second>83?-1:.2f,
            text,showCredits);
    }

    void CloseCinema()
    {
        if(theatre==null)return;
        friend?.Dispose();
        foreach(var f in theatre.GetComponentsInChildren<MeshFilter>(true))
            if(f.sharedMesh && f.sharedMesh.name.StartsWith("Cut/"))
                UnityEngine.Object.Destroy(f.sharedMesh);
        if(finish)finish.Release();
    }
}
