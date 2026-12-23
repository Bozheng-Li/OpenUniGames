using UnityEngine;
using UnityEngine.InputSystem;
using System.Collections.Generic;
using static UnityEngine.Mathf;
using static Paper;

public partial class Letter {
    const int MeetingHour=8, MeetingTick=3;
    const float DialReach=.68f;
    bool AtClock=>paired&&S==3&&!Crossing&&I==1;
    bool MinutePlayer=>box.Hosting&&!asGuest;
    static Vector3 DialPoint(bool minutes)=>Campus.Sites[3]+V(minutes?-1.46f:1.46f,0,-1.12f);
    static bool InDial(Vector3 pos,float lift,bool minutes)=>lift<=0&&Gap(pos,DialPoint(minutes))<=DialReach;
    bool AlignedTime=>mail.clock==MeetingTick&&mail.hour==MeetingHour;
    Transform minutePad,hourPad;
    string ClockHint(){
        string hint=MinutePlayer?string.Format(StoryText.Get("FlowerTime.001"), MeetingHour):string.Format(StoryText.Get("FlowerTime.002"), MeetingTick*5);
        return hint+string.Format(StoryText.Get("FlowerTime.003"), (mail.hour==0?12:mail.hour), mail.clock*5);
    }
    void TurnDial(){
        if(!InDial(P,jump,MinutePlayer)){Say(StoryText.Get("FlowerTime.004"));return;}
        if(MinutePlayer)mail.clock=(mail.clock+1)%12;
        else mail.hour=(mail.hour+1)%12;
        Play(MinutePlayer?1.24f:.88f);
    }
    void CheckFlowerTime(){
        if(!AtClock||!AlignedTime||!InDial(P,jump,true)||!InDial(other.pos,other.jump,false))return;
        mail.flowerSeal=true;flowerTime=Time.time+1.959f;
        Next();Say(string.Format(StoryText.Get("FlowerTime.005"), MeetingHour, MeetingTick*5));
    }
    void ShowFlowerTime(float dt)
    {
        if(!minutePad)
        {
            if(!AtClock)return;
            minutePad=PrintAt(DialPoint(true)+V(0,.738f),Orange);
            hourPad=PrintAt(DialPoint(false)+V(0,.738f),Teal);
        }
        minutePad.gameObject.SetActive(AtClock&&!title);
        hourPad.gameObject.SetActive(AtClock&&!title);
    }

    readonly Stack<int> clockHistory=new();
    float dialPreview, flowerTime;
    bool holdingDial,dragDial;
    bool Blooming=>Time.time<flowerTime;

    void WindClock()
    {
        if(!paired)mail.hour=MeetingHour;
        Next();
        if(!paired)HoldDial();
    }

    void HoldDial()
    {
        holdingDial=true;
        clockHistory.Clear();
        path.Clear();
        notice=0;
        Play(.81f,true);
    }

    void MoveHand(int next)
    {
        next=(next+12)%12;
        if(mail.clock==next)return;
        clockHistory.Push(mail.clock);
        mail.clock=next;
        Play(.838f+.042f*next);
    }

    void CommitTime(bool rewind,bool confirm)
    {
        if(rewind&&clockHistory.Count>0)
        {
            mail.clock=clockHistory.Pop();
            Play(.73f,true);
        }
        if(!confirm)return;
        if(mail.clock!=MeetingTick){Say(StoryText.Get("FlowerTime.006"),true);return;}
        mail.hour=MeetingHour;
        holdingDial=dragDial=false;
        flowerTime=Time.time+1.959f;
        clockHistory.Clear();
        Next();
    }

    void GuideDial(Keyboard k,bool confirm,bool back)
    {
        if(back){holdingDial=dragDial=false;Save();return;}
        if(k.hKey.wasPressedThisFrame)Say(StoryText.Get("FlowerTime.007"));
        var m=TouchDeck.Pointer;
        if(m!=null)
        {
            var centre=campus.clock.position;
            var ray=cam.ScreenPointToRay(m.position.ReadValue());
            if(new Plane(Vector3.up,centre).Raycast(ray,out float range))
            {
                Vector3 p=ray.GetPoint(range)-centre;
                if(m.leftButton.wasPressedThisFrame&&p.magnitude<3.8f)
                {
                    dragDial=true;
                    dialPreview=mail.clock;
                }
                if(dragDial&&p.sqrMagnitude>.21f)dialPreview=Repeat(Atan2(p.x,p.z)*6/PI,12);
            }
            if(dragDial&&!m.leftButton.isPressed)
            {
                dragDial=false;
                MoveHand(RoundToInt(dialPreview));
            }
            if(dragDial)return;
        }
        if(k.dKey.wasPressedThisFrame||k.rightArrowKey.wasPressedThisFrame)MoveHand(mail.clock+1);
        if(k.aKey.wasPressedThisFrame||k.leftArrowKey.wasPressedThisFrame)MoveHand(mail.clock-1);
        CommitTime(k.zKey.wasPressedThisFrame,confirm);
    }

    void ClockGui()
    {
        int mark=RoundToInt(dragDial?dialPreview:mail.clock)%12;
        Card(42,36,197,97);
        Write(StoryText.Get("FlowerTime.008"),42,43,197,31,18,Ink);
        Write($"{MeetingHour:00}   ·   {mark*5:00}",42,72,197,46,26,mark==MeetingTick?Red:Blue);
        if(notice>0){Card(431,27,418,54);Write(note,431,27,418,54,21,Ink);}
        Card(290,637,700,54);
        Write(StoryText.Get("FlowerTime.009"),290,637,700,54,19,Blue);
    }

}
