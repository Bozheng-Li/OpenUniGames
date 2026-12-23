using UnityEngine;
using static UnityEngine.Mathf;

internal sealed partial class LibraryGate
{
    PictureStory poster;
    AudioClip guideTrack, soundtrack;
    bool InCinema=>mode==Play.Screening||mode==Play.AfterMovie;

    void CloseMovie()
    {
        if(!stage.Projecting)return;
        stage.Rewind();
        voice.Stop();
        voice.clip=guideTrack;
    }

    void Project(float start,bool hold=false)
    {
        if(!soundtrack)
        {
            soundtrack=Resources.Load<AudioClip>("GuideBook/Score");
            if(!soundtrack)throw new System.InvalidOperationException("Missing picture sound");
            soundtrack.LoadAudioData();
        }
        notes=following=hidden=false;
        paused=hold;
        veil=announcement=waitingForAudio=0;
        mode=Play.Screening;
        seconds=Clamp(start,0,89.9583f);
        room=Rooms[copy.Chapter(seconds)];
        score.Stop();
        paperFX.Stop();
        voice.Stop();
        voice.clip=soundtrack;
        ClearReader();
        HideEmblem();
        stage.Cinema(seconds,captions);
        voice.timeSamples=Clamp(RoundToInt(seconds*soundtrack.frequency),0,soundtrack.samples-1);
        voice.Play();
        if(hold)voice.Pause();
    }

    void MovieFrame()
    {
        if(paused)return;
        // The DSP sample clock stays in sync even as a new 3D set is opened.
        float position=voice.isPlaying?(float)voice.timeSamples/soundtrack.frequency:-1;
        waitingForAudio=position>seconds?0:waitingForAudio+Time.unscaledDeltaTime;
        if(position>=seconds-.1f && position<seconds+2 && waitingForAudio<.3f)
            seconds=Max(seconds,position);
        else seconds+=Time.unscaledDeltaTime;
        if(seconds>=90)
        {
            seconds=90;
            stage.Cinema(89.9583f,false,false);
            voice.Stop();
            mode=Play.AfterMovie;
            return;
        }
        room=Rooms[copy.Chapter(seconds)];
        stage.Cinema(seconds,captions);
    }

    void MovieCommand(string command)
    {
        if(command.StartsWith("film/")&&int.TryParse(command.Substring(5),out int cue)&&cue>=0&&cue<copy.segments.Length)
        {
            Project(copy.segments[cue].start,true);
            return;
        }
        switch(command)
        {
            case "again": Project(0);break;
            case "listen":
                if(mode==Play.AfterMovie)Project(0);
                else Pause();
                break;
            case "guide": ListenAt(0);break;
            case "captions":
                captions=!captions;
                if(mode==Play.Screening)stage.Cinema(seconds,captions);
                break;
            case "ahead":
            case "next":
            case "back":
                int index=poster.Find(seconds)+(command=="back"?-1:1);
                Project(poster.shots[Clamp(index,0,poster.shots.Length-1)].start,paused);
                break;
            case "free":
            case "use": Go(mode==Play.AfterMovie?0:room,seconds>=84);break;
        }
    }
}
