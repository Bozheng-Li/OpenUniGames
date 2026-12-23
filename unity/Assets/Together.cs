using System;
using UnityEngine;
using static Paper;

public partial class Letter {
    enum Hands { Free, Orange, Jade, Together }
    Hands hands;
    float offerLeft;
    const float Reach=2.2f, Release=3.2f, PadRadius=.44f;
    static readonly Vector3 OrangePrint=V(2.3f,0,-3.6f), JadePrint=V(1.3f,0,-3.6f);
    bool NeedPrints=>paired&&S==0&&I==0&&!mail.printed;
    Vector3 MyPrint=>box.Hosting?OrangePrint:JadePrint;
    Transform orangePrint,jadePrint,thread;
    readonly Transform[] ribbon=new Transform[10];
    static bool Stamped(Vector3 position,float jump,Vector3 pad)=>jump<=0&&Gap(position,pad)<=PadRadius;

    void TogetherStep(Keys local,float dt){
        if(NeedPrints&&Stamped(P,jump,OrangePrint)&&Stamped(other.pos,other.jump,JadePrint)){
            mail.printed=true;Say(StoryText.Get("Together.001"));Confetti();Save();
        }
        float gap=Gap(P,other.pos);
        if(won||ride>0||edit!=null||ring>=0||choice>=0||gap>Release||local.meet||remote.meet){hands=Hands.Free;return;}
        if(hands==Hands.Together){
            if(local.hand||remote.hand)hands=Hands.Free;
            return;
        }
        if(gap>Reach){hands=Hands.Free;return;}
        if(hands!=Hands.Free&&(offerLeft-=dt)<=0)hands=Hands.Free;
        if(hands==Hands.Orange&&remote.hand||hands==Hands.Jade&&local.hand||local.hand&&remote.hand){
            hands=Hands.Together;Play(1.3f);return;
        }
        if(local.hand||remote.hand){
            var from=local.hand?Hands.Orange:Hands.Jade;
            hands=hands==from?Hands.Free:from;offerLeft=8;
        }
    }
    string HandHint(){
        if(hands==Hands.Together)return StoryText.Get("Together.002");
        if(hands==Hands.Free)return Gap(P,other.pos)<=Reach?StoryText.Get("Together.003"):StoryText.Get("Together.004");
        return (hands==Hands.Orange)==box.Hosting?StoryText.Get("Together.005"):StoryText.Get("Together.006");
    }
    Transform PrintAt(Vector3 point,string tint){
        var root=Group(transform);root.position=point;
        Oval(root,0,.07f,0,.48f,.48f,tint,true);
        Oval(root,0,.078f,0,.39f,.39f,Cream,true);
        Oval(root,0,.085f,-.09f,.19f,.14f,tint,true);
        for(int i=-1;i<=1;i++)Oval(root,.16f*i,.086f,.16f-.05f*Mathf.Abs(i),.066f,.087f,tint,true);
        return root;
    }
    void DrawTogether(Vector3 buddy){
        if(!orangePrint){
            orangePrint=PrintAt(OrangePrint,Orange);jadePrint=PrintAt(JadePrint,Teal);
            thread=Group(transform);
            for(int i=0;i<ribbon.Length;i++)ribbon[i]=Box(thread,0,0,0,1,1,1,i==5?Gold:Red);
        }
        orangePrint.gameObject.SetActive(NeedPrints&&!title);jadePrint.gameObject.SetActive(NeedPrints&&!title);
        if(NeedPrints){
            orangePrint.localScale=Vector3.one*(Stamped(box.Hosting?P:other.pos,box.Hosting?jump:other.jump,OrangePrint)?1.15f:1);
            jadePrint.localScale=Vector3.one*(Stamped(box.Hosting?other.pos:P,box.Hosting?other.jump:jump,JadePrint)?1.15f:1);
        }
        thread.gameObject.SetActive(!title&&hands==Hands.Together);
        if(!thread.gameObject.activeSelf)return;
        var a=cat.Paw;var b=companion.Paw;
        var previous=a;
        float sag=.22f*Mathf.Clamp01(1-Gap(a,b)/Release);
        for(int i=0;i<ribbon.Length;i++){
            float t=(i+1f)/ribbon.Length;
            var end=Vector3.Lerp(a,b,t)-Vector3.up*(4*t*(1-t)*sag);
            var segment=ribbon[i];segment.position=(previous+end)*.5f;
            segment.forward=end-previous;segment.localScale=V(.04f,.052f,Vector3.Distance(previous,end)+.01f);previous=end;
        }
    }
    void RecordPair(){
        mail.hasPartner=true;mail.partner=other.pos;

    }
    void RestorePair(){
        if(mail.hasPartner)other.pos=mail.partner;
        RestoreFolds();
    }
}
