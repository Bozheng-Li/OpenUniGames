using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;

public partial class Letter
{
    static bool signedIn;
    FlyleafText leaf;
    XiashaPopup campusBook;
    Font titleHand;
    AudioClip imprint,slipDrop;
    float elapsedLeaf;
    int ignoreThrough=-1;
    bool clearStart;

    void BindFlyleaf()
    {
        leaf=FlyleafText.Read();
        if(replay)return;
        titleHand=Application.platform==RuntimePlatform.OSXPlayer || Application.platform==RuntimePlatform.OSXEditor ? Font.CreateDynamicFontFromOSFont(new[]{"Songti SC","STSong","SimSun","Microsoft YaHei","Noto Serif CJK SC","PingFang SC"},64) : font;
        if(!titleHand)titleHand=font;
        if(!coverOnly && !signedIn && !CampusDoor.Entering && !PlayerProfile.Valid(PlayerProfile.Current.id)) coverPage=CoverPage.Welcome;
    }

    void OpenFlyleaf()
    {
        if(!title||campusBook!=null)return;
        signedIn=true;
        if(coverOnly){ReplayCover();return;}
        coverPage=CoverPage.Start;
        optionFocus=menuFocus=0;
        elapsedLeaf=0;
        clearStart=true;
        if(!imprint)
        {
            imprint=PrintSound("Letterpress",.24f,(t,l,m,h)=>
                Exp(-27*t)*(.31f*Sin(2*PI*132*t)+m*.7f)+h*Pulse(t,.071f,.018f)*.19f);
            slipDrop=PrintSound("Falling ticket",.15f,(t,l,m,h)=>
                (m+.1f*h)*Pulse(t,.038f,.021f)+.15f*Sin(2*PI*447*t)*Exp(-32*t));
        }
        campusBook=new XiashaPopup(leaf.opening,lowMotion);
        music.Pause();
        gestures.Stop();
        foreach(var bed in beds)bed.Pause();
        cam.enabled=false;
    }

    bool ReadOpening()
    {
        if(campusBook==null)return Time.frameCount<=ignoreThrough;
        var mouse=TouchDeck.Pointer;
        var keyboard=TouchDeck.Keys;
        bool skip=keyboard!=null&&keyboard.anyKey.wasPressedThisFrame||
                  mouse!=null&&(mouse.leftButton.wasPressedThisFrame||mouse.rightButton.wasPressedThisFrame||
                                mouse.middleButton.wasPressedThisFrame);
        if(!UnityEngine.Rendering.SplashScreen.isFinished)return true;
        var at=leaf.opening;
        if(skip||elapsedLeaf>=at.Duration(lowMotion))
        {
            campusBook.Dispose();
            campusBook=null;
            gestures.Stop();
            music.UnPause();
            foreach(var bed in beds)bed.UnPause();
            cam.enabled=true;
            ignoreThrough=Time.frameCount;
            View(1);
            if(firstBinding)OpenIdentity();
            return true;
        }
        float prior=elapsedLeaf;
        if(!clearStart)elapsedLeaf+=Min(.067f,Time.deltaTime);
        clearStart=false;
        campusBook.Frame(elapsedLeaf);
        if(campusBook.Turn>0)cam.enabled=true;
        if(!effects)return true;
        void Cue(float atTime,AudioClip sample,float loudness)
        {
            if(prior<atTime && elapsedLeaf>=atTime)gestures.PlayOneShot(sample,loudness);
        }
        if(lowMotion)
        {
            Cue(.06f,rustle,.29f);
            Cue(at.shortFold,slipDrop,.2f);
        }
        else
        {
            Cue(at.rest,turnLeaf,.24f);
            Cue(at.wings,crease,.21f);
            Cue(at.hall,turnLeaf,.17f);
            Cue(at.lake,crease,.17f);
            Cue(at.name,slipDrop,.16f);
            Cue(at.press,imprint,.25f);
            for(int i=0;i<4;i++)Cue(at.cards+.17f+at.interval*i,slipDrop,.19f);
            Cue(at.finish+at.hold,turnLeaf,.23f);
        }
        return true;
    }

    void BookType(string line,Rect box,int size,string tint,TextAnchor align=TextAnchor.MiddleCenter)
    {
        var saved=text.font;
        text.font=titleHand;
        Face(line,box,size,tint,align);
        text.font=saved;
    }

    void FlyleafInk()
    {
        if(Event.current.type!=EventType.Repaint)return;
        var at=leaf.opening;
        float t=elapsedLeaf;
        if(t<(lowMotion?at.shortFold:at.name))return;
        if(lowMotion)t=at.finish+at.hold;
        float turn=campusBook.Turn;
        var saved=GUI.matrix;
        float edge=Cos(turn*104.4f*Deg2Rad);
        if(edge<=.01f)return;
        GUI.matrix=saved*Matrix4x4.Translate(V(106,0))*Matrix4x4.Scale(V(edge,1,1))*Matrix4x4.Translate(V(-106,0));
        float set=SmoothStep(1,0,(t-at.name)/.25f);
        BookType(Edition.Text.title,new Rect(131,266-11*set,484,84),43,Blue);
        Picture("Marks/Bookmark",321,121,106,106);
        Face(Edition.Text.invitation,new Rect(131,351,484,42),23,Petrol,TextAnchor.MiddleCenter);
        if(t>=at.press)
        {
            Stroke(new Vector2(211,417),new Vector2(535,417),2,BrassInk);
            Face(Edition.Text.dedication,new Rect(129,444,488,51),21,Berry,TextAnchor.MiddleCenter);
        }
        Face(leaf.place,new Rect(127,566,490,36),leaf.place.Length>34?13:leaf.place.Length>28?15:17,Petrol,TextAnchor.MiddleCenter);
        GUI.matrix=saved;
    }
    const string BrassInk="bc8936";
}
