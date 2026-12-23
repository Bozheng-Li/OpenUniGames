using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;
using static UnityEngine.Mathf;
using static Paper;

[DisallowMultipleComponent, DefaultExecutionOrder(175)]
internal sealed partial class LibraryGate : MonoBehaviour
{
    internal enum Play { Campus, Voice, Free, Last, Album, Screening, AfterMovie }
    static readonly int[] Rooms = {0,0,0,1,2,3,4,5,6,0};
    static readonly int[] Cues = {0,3,4,5,6,7,8};
    readonly Queue<string> requests=new();
    readonly bool[] checkedIn=new bool[7];
    Letter story;
    ExploreMode walk;
    LibraryHost host;
    ReadingStage stage;
    LibraryScript copy;
    LibraryWords words;
    LibraryKeys keys;
    LibraryWalk player;
    AudioSource voice, score, paperFX;
    Play mode;
    float seconds, timeInRoom, lastAction, footstep, veil, announcement;
    int room, voiceMark;
    float failedUntil;
    bool paused, hidden, captions=true, notes, dark, silent, quitting, following;
    Vector3 focus;
    int earned;
    string StampKey=>story.ExploreProfile+"Foldbook.Library.FiveLeaves.1";
    bool StoreStamps=>!Application.isBatchMode && (!Flag("-library-check") || story.ExploreProfile.Length>0);
    float waitingForAudio;
    bool IsTour=>mode==Play.Voice;
    bool CanOpen => story && (story.ByLibrary || walk&&walk.VisitingStacks);
    internal Play Mode=>mode;
    internal int Room=>room;
    internal int Earned=>earned;
    internal float Position=>seconds;
    internal bool Paused=>paused;
    internal ReadingStage Set=>stage;

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    static void Listen()
    {
        SceneManager.sceneLoaded-=Connect;
        SceneManager.sceneLoaded+=Connect;
    }

    static void Connect(Scene scene,LoadSceneMode mode)
    {
        if (scene.name!="Xiasha" || Flag("-library-print") || Flag("-foldtest")) return;
        foreach(var root in scene.GetRootGameObjects())
            if(root.TryGetComponent<Letter>(out _)&&!root.TryGetComponent<LibraryGate>(out _))
                root.AddComponent<LibraryGate>();
    }

    static bool Flag(string name)=>Array.IndexOf(Environment.GetCommandLineArgs(),name)>=0;
    internal static bool Near(Vector3 at)
    {
        at.y=0;
        return Vector3.Distance(at,Campus.Sites[10])<10.2f || Vector3.Distance(at,Campus.Sites[3])<5.47f;
    }

    void Awake()
    {
        story=GetComponent<Letter>();
        poster=PictureStory.Load();
        keys=new LibraryKeys(Queue);
        words=JsonUtility.FromJson<LibraryWords>(Resources.Load<TextAsset>("GuideBook/Journal").text);
        copy=LibraryScript.Read();
        earned=StoreStamps ? LocalRecords.GetInt(StampKey,0)&31 : 0;
    }

    void Start()
    {
        walk=GetComponent<ExploreMode>();
        story.BindLibraryName(copy.signs[0]);
    }
    internal void Queue(string command) => requests.Enqueue(command);

    void Update()
    {
        while(requests.Count>0) Command(requests.Dequeue());
        if(mode==Play.Campus)return;
        float ratio=(float)Screen.width/Max(1,Screen.height);
        if(Abs(stage.lens.aspect-ratio)>.0001f)stage.lens.aspect=ratio;
        float dt=Min(.067f,Time.unscaledDeltaTime);
        veil=Max(0,veil-dt*3.6f);
        announcement=Max(0,announcement-dt);
        if(mode==Play.Screening)
        {
            MovieFrame();
            return;
        }
        if(IsTour)
        {
            if(paused) return;
            float sound=voice.isPlaying ? (float)voice.timeSamples/voice.clip.frequency : -1;
            waitingForAudio=sound>seconds?0:waitingForAudio+Time.unscaledDeltaTime;
            if(sound>=0 && sound>=seconds-.45f && sound<seconds+1.8f && waitingForAudio<.25f) seconds=Max(seconds,sound);
            else seconds+=Time.unscaledDeltaTime;
            if(seconds>=90)
            {
                seconds=90;
                stage.Film(89.9583f);
                voice.Stop();
                mode=Play.Last;
                hidden=false;
                return;
            }
            voiceMark=copy.Chapter(seconds);
            room=Rooms[voiceMark];
            stage.Film(seconds);
        }
        else if(mode==Play.Free && !notes) WalkFrame(dt);
    }

    void OnApplicationFocus(bool inFront)
    {
        if(!inFront && (IsTour || mode==Play.Screening) && !paused && !Application.isBatchMode && !Flag("-library-check"))
            Pause();
    }

    void Enter(bool premiere=false)
    {
        if(mode!=Play.Campus) return;
        try
        {
            host=new LibraryHost(story,walk);
            if(stage==null)
            {
                stage=new ReadingStage(copy);
                voice=Speaker("Reading room","Score",.62f);
                guideTrack=voice.clip;
                score=Speaker("Library walk","Score",.56f);
                score.loop=true;
                paperFX=Speaker("Folds",null,1);
                PrepareEmblem();
            }
            stage.root.gameObject.SetActive(true);
            stage.lens.enabled=true;
            stage.lens.aspect=(float)Screen.width/Max(Screen.height,1);
            keys.Focus(true);
            if(premiere)Project(0);
            else ListenAt(0);
        }
        catch (Exception failure)
        {
            Release();
            Debug.LogException(failure);
            stage?.Dispose();
            stage=null;
            failedUntil=Time.unscaledTime+5;
        }
    }

    AudioSource Speaker(string label,string name,float level)
    {
        var src=Group(stage.root,title:label).gameObject.AddComponent<AudioSource>();
        src.playOnAwake=false;
        src.ignoreListenerPause=true;
        src.spatialBlend=0;
        src.volume=level;
        if (name!=null)
        {
            src.clip=Resources.Load<AudioClip>("GuideBook/"+name);
            if(!src.clip)throw new InvalidOperationException("Missing library audio "+name);
            src.clip.LoadAudioData();
        }
        return src;
    }

    void ListenAt(float start)
    {
        CloseMovie();
        notes=hidden=paused=false;
        mode=Play.Voice;
        waitingForAudio=0;
        seconds=Clamp(start,0,89.958f);
        voiceMark=copy.Chapter(seconds);
        room=Rooms[voiceMark];
        score.Stop();
        voice.Stop();
        voice.timeSamples=Clamp(RoundToInt(seconds*voice.clip.frequency),0,voice.clip.samples-1);
        ClearReader();
        HideEmblem();
        stage.Film(seconds);
        voice.Play();
    }

    void Pause()
    {
        paused=!paused;
        if(paused)voice.Pause();
        else voice.UnPause();
    }

    void Command(string key)
    {
        if((key=="visit" || key=="movie") && mode==Play.Campus)
        {
            if(CanOpen) Enter(key=="movie");
            return;
        }
        if(mode==Play.Campus) return;
        if (key=="return")
        {
            if (notes) { notes=false;return; }
            if (hidden) { hidden=false;return; }
            Release();
            return;
        }
        if(key=="sound")
        {
            silent=!silent; voice.mute=score.mute=paperFX.mute=silent;
            return;
        }
        if(key=="movie"){Project(0);return;}
        if(InCinema){MovieCommand(key);return;}
        if(key=="hide" && (IsTour || mode==Play.Free)){hidden=!hidden;return;}
        if(key=="again"){ListenAt(0);return;}
        if(key=="captions"){captions=!captions;return;}
        if(key=="free"){Go(IsTour?room:0,mode==Play.Last || seconds>=84);return;}
        if(key.Length==1 && key[0]>='0' && key[0]<='5')
        {
            int level=key[0]-'0';
            Go(level>1?level+1:level);
            return;
        }
        if(key=="first"){Go(2);return;}
        if(key.StartsWith("room/") && int.TryParse(key.Substring(5),out int leaf) && leaf>=0 && leaf<=6)
        {
            Go(leaf);return;
        }
        if(key.StartsWith("mark/") && int.TryParse(key.Substring(5),out int mark) && mark>=0 && mark<10)
        {
            ListenAt(copy.segments[mark].start);return;
        }
        if(IsTour)
        {
            switch(key)
            {
                case "listen": Pause();break;
                case "use": Go(room,seconds>=84);break;
                case "back": ListenAt(copy.segments[Max(0,voiceMark-1)].start);break;
                case "next":
                case "ahead": ListenAt(copy.segments[Min(9,voiceMark+1)].start);break;
            }
            return;
        }
        if(mode==Play.Last || mode==Play.Album)
        {
            if(key=="listen")ListenAt(0);
            if(key=="use" ||key=="next") Go(0,mode==Play.Album);
            return;
        }
        switch(key)
        {
            case "listen": ListenAt(copy.segments[dark&&room==0?9:Cues[room]].start);break;
            case "use": if(notes)notes=false;else Use();break;
            case "next": Next();break;
            case "night": if(room==0){dark=!dark;Chime(story.PageTurn,.32f);}break;
            case "notes": notes=!notes;break;
            case "album": if(earned==31)Finish();break;
        }
    }

    void Chime(AudioClip clip,float gain,float pitch=1)
    {
        if(!clip)return;
        paperFX.pitch=pitch;
        paperFX.PlayOneShot(clip,gain);
    }

    void Release()
    {
        stage?.CloseReader();
        requests.Clear();
        if(stage!=null)
        {
            CloseMovie();
            stage.lens.enabled=false;
            if(voice)voice.Stop();
            if(score)score.Stop();
            if(paperFX)paperFX.Stop();
            stage.root.gameObject.SetActive(false);
        }
        keys?.Focus(false);
        host?.Dispose();
        host=null;
        mode=Play.Campus;
        hidden=notes=paused=false;
    }

    void OnApplicationQuit()=>quitting=true;

    void OnDestroy()
    {
        if(host!=null && !quitting) Release();
        if(stage!=null) foreach(var part in new[]{ring,emblem,celebrate})
            if(part) Destroy(part.GetComponent<MeshFilter>().sharedMesh);
        keys?.Dispose();
        stage?.Dispose();
    }
}
