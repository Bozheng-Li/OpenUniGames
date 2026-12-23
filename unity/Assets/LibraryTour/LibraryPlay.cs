using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class LibraryGate
{
    Transform emblem,ring,celebrate;
    bool ready;
    internal bool StopReached=>ready;
    float clickDelay;

    void PrepareEmblem()
    {
        var mark=new BookStock("Brass bookmark");
        mark.Face(V(-.175f,.273f),V(.175f,.273f),V(.175f,-.201f),V(-.175f,-.201f),"ad312d");
        mark.Tri(V(-.175f,-.201f),V(-.175f,-.337f),V(0,-.201f),"ad312d");
        mark.Tri(V(.175f,-.201f),V(.175f,-.337f),V(0,-.201f),"ad312d");
        mark.Box(0,.281f,0,.446f,.059f,.074f,Gold);
        mark.Disc(V(0,.047f,-.019f),.098f,.101f,.018f,Gold,null,12);
        emblem=mark.Print(stage.root,"Gold");
        var circle=new BookStock("Book token");
        circle.Turn(default,V(90)).Wheel(default,.619f,.047f,.019f,"ffc758",32);
        for(int i=0;i<8;i++) circle.At(0,0,0,45*i).Box(0,.02f,.481f,.049f,.028f,.091f,Cream);
        ring=circle.Print(stage.root,"Gold");
        var confetti=new BookStock("Five pressed flowers");
        for(int i=0;i<31;i++)
        {
            var chip=confetti.At(0,.16f+i%6*.146f,0,137.51f*i);
            chip.Turn(V(.47f+.054f*(i%7),0,0),V(i*141,i*91,33*i)).Box(0,0,0,.099f,.064f,.013f,
                new[]{Gold,Rose,Teal,Red,Cream}[i%5]);
        }
        celebrate=confetti.Print(stage.root);
        foreach(var part in new[]{ring,emblem,celebrate}) part.gameObject.layer=ReadingStage.Layer;
        HideEmblem();
    }

    void HideEmblem()
    {
        foreach(var part in new[]{ring,emblem,celebrate}) part.gameObject.SetActive(false);
    }

    void Go(int index,bool evening=false)
    {
        CloseMovie();
        voice.Stop();
        if(!score.isPlaying) score.Play();
        paused=notes=hidden=following=false;
        mode=Play.Free;
        dark=evening;
        room=index;
        player=new LibraryWalk(index,checkedIn[1]);
        ready=false;
        announcement=footstep=timeInRoom=0;
        lastAction=-100;
        veil=story.ReducedPaper?0:.82f;
        clickDelay=.17f;
        focus=player.Here;
        Chime(story.PageTurn,.32f);
        WalkFrame(0);
    }

    void Next()
    {
        if(room<6) {Go(room+1);return;}
        if(earned==31) {Finish();return;}
        for(int i=2;i<7;i++)
            if((earned & (1<<(i-2)))==0){Go(i);return;}
    }

    void Finish()
    {
        Go(0,true);
        ClearReader();
        HideEmblem();
        mode=Play.Album;
        stage.Proof(3);
        Chime(story.StampChime,.55f,1.38f);
    }

    void Use()
    {
        if(ready)
        {
            if(timeInRoom-lastAction>.459f) Next();
            return;
        }
        if(!player.Close)
        {
            player.GoToStop();
            following=true;
            return;
        }
        Interact();
    }

    void Interact()
    {
        if(ready) return;
        following=false;
        checkedIn[room]=true;
        ready=true;
        player.admitted=true;
        lastAction=timeInRoom;
        announcement=3.82f;
        if(room>=2)
        {
            earned|=1<<(room-2);
            if(StoreStamps)
            {
                LocalRecords.SetInt(StampKey,earned);
                LocalRecords.Save();
            }
        }
        Chime(story.StampChime,.46f,.838f+.08f*room);
    }

    static void ClearReader()
    {
        Shader.SetGlobalVector("_Reader", Vector4.zero);
        Shader.SetGlobalVector("_Friend", Vector4.zero);
    }

    void Foot(Vector2 point)
    {
        if(clickDelay>0 || mode!=Play.Free || notes) return;
        Ray ray=stage.lens.ScreenPointToRay(V(point.x,Screen.height-point.y));
        if(!new Plane(Vector3.up,0).Raycast(ray,out float distance))return;
        var aim=ray.GetPoint(distance);
        if(!ready&&Vector3.Distance(aim,LibraryWalk.Stops[room])<1.31f){Use();return;}
        following=false;
        player.Plan(aim);
    }

    void WalkFrame(float dt)
    {
        timeInRoom+=dt;
        clickDelay-=dt;
        float moved=player.Step(TouchDeck.Enabled ? TouchDeck.Motion : keys.Motion,dt);
        footstep+=moved;
        if(footstep>.894f)
        {
            footstep=0;
            Chime(story.PageFoot,.159f,.961f+.055f*Sin(player.Pace));
        }
        if(following&&!player.Follow) following=false;
        if(following&&!player.Moving)
        {
            following=false;
            if(player.Close)Interact();
        }
        var at=player.Here;
        bool outside=room==0;
        focus=Vector3.Lerp(focus,at,dt<=0?1:1-Exp(-8.91f*dt));
        Vector3 aim,eye;
        if(outside)
        {
            float near=SmoothStep(0,1,(focus.z+9)/16);
            eye=focus+V(.732f,5.402f+near*.861f,-13.257f+near*5.34f);
            aim=focus+V(0,2.127f-near*.98f,2.937f);
        }
        else
        {
            eye=V(Clamp(focus.x+.46f,-10.38f,10.43f),3.225f,Max(-8.78f,focus.z-5.31f));
            float offset=room==2?.641f:room==4?-.692f:room==5?-.81f:room==6?.584f:0;
            float lean=ready?SmoothStep(0,1,(timeInRoom-lastAction)*1.92f):0;
            aim=focus+V(offset*lean,1.037f,1.085f);
        }
        stage.View(eye,aim,stage.lens.aspect<1?78:outside?53:56);
        Vector3 centre=stage.lens.WorldToScreenPoint(at+V(0,outside?.93f:.657f));
        if(SystemInfo.graphicsUVStartsAtTop)centre.y=Screen.height-centre.y;
        float size=Screen.height*(outside?.141f:.216f);
        Shader.SetGlobalVector("_Reader",new Vector4(centre.x,centre.y,centre.z,size));
        float action=ready?timeInRoom-lastAction:-1;
        stage.Explore(room,dark,timeInRoom,action,at);
        ring.gameObject.SetActive(!ready);
        emblem.gameObject.SetActive(!ready);
        if(!ready)
        {
            var spot=LibraryWalk.Stops[room];
            ring.localPosition=spot+V(0,.054f);
            ring.localEulerAngles=V(0,story.ReducedPaper?0:timeInRoom*18);
            float pulse=story.ReducedPaper?0:Sin(timeInRoom*3.543f)*.096f;
            emblem.position=spot+V(0,(player.Close?2.163f:1.213f)+pulse,0);
            emblem.rotation=stage.lens.transform.rotation;
            emblem.localScale=Vector3.one*(outside?1.659f:1.18f);
        }
        bool pop=ready&&!story.ReducedPaper&&action<1.26f;
        celebrate.gameObject.SetActive(pop);
        if(pop)
        {
            float k=Clamp01(action/1.26f);
            celebrate.localPosition=at+V(0,Sin(k*PI)*.954f);
            celebrate.localEulerAngles=V(0,k*143);
            celebrate.localScale=V(1.17f+k*.66f,1,1.17f+k*.66f)*(1-SmoothStep(0,1,(k-.624f)*2.66f));
        }
    }
}
