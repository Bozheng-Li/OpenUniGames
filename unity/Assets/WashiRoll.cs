using System;
using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static Paper;
using static UnityEngine.Mathf;

public sealed partial class Campus
{
    public const int Ribs=24;
    public const float TapeWidth=3.672f;
    const float Rib=TapeWidth/Ribs;
    readonly Roller[] rollers=new Roller[3];

    sealed class Roller
    {
        readonly Transform[] leaves=new Transform[Ribs];
        readonly Transform core;
        public readonly Transform stencil;
        float length=-1;
        float release=-1;

        public Roller(PaperModel book,int id)
        {
            stencil=book.Part($"Bindery{id}");
            core=book.Part($"Spool{id}");
            for(int i=0;i<Ribs;i++)leaves[i]=book.Part($"Ribbon{id}_{i}");
        }

        public void Place(float desired,bool pressed,float dt)
        {
            float next=dt>=1?desired:MoveTowards(length,desired,dt*47);
            float lift=pressed&&next>=Ribs?1:0;
            lift=dt>=1?lift:MoveTowards(release,lift,dt*1.66f);
            if(length==next&&release==lift)return;
            length=next;
            release=lift;
            const float baseY=.059f;
            // The unwound length advances rightwards. The remainder sits on concentric layers of the drum.
            var head=V(-TapeWidth*.5f,baseY,0);
            float angle=0;
            for(int i=0;i<Ribs;i++)
            {
                float radius=.237f+.0028f*(Ribs-i);
                float arc=2*Asin(Rib/(2*radius))*Clamp01(i+1-length);
                var t=leaves[i];
                t.localPosition=head;
                t.localRotation=Quaternion.Euler(0,0,(angle+arc*.5f)*Rad2Deg);
                head+=t.localRotation*V(Rib);
                angle+=arc;
            }
            float f=SmoothStep(0,1,release);
            core.localPosition=V((length-Ribs*.5f)*Rib,baseY+.237f+.0028f*(Ribs-length),0)
                +V(.718f*f,1.012f*Sin(PI*f)-.961f*f,-.879f*f);
            core.localRotation=Quaternion.Euler(132*f,0,angle*Rad2Deg-214*f);
            if(core.gameObject.activeSelf==(f>=1))core.gameObject.SetActive(f<1);
        }

        public bool Linked()
        {
            for(int i=1;i<Ribs;i++)
                if((leaves[i-1].TransformPoint(V(Rib))-leaves[i].position).sqrMagnitude>.000001f)return false;
            if(length<Ribs)return true;
            return (leaves[^1].TransformPoint(V(Rib))-stencil.TransformPoint(V(TapeWidth*.5f,.059f))).sqrMagnitude<.000001f;
        }
    }

    public void WashiBench(Letter.Mail mail,float dt)
    {
        for(int i=0;i<rollers.Length;i++)
        {
            bool done=mail.repairs>i;
            float value=done?Ribs:i==mail.repairs?mail.adhesion:0;
            rollers[i].Place(value,done,dt);
        }
    }

    public bool TrueSeam(int index)=>rollers[index].Linked();
    public Transform BedOfPatch(int index)=>rollers[index].stencil;
}

public partial class Letter
{
    bool Patching=>mail.patching&&Tear;
    readonly Stack<int> lengths=new();
    bool holdingTape;
    float scrollTape;
    float lastCurl;
    const int LastRib=Campus.Ribs;
    int RightPull=>mail.repairs==1?-1:1;

    void GripTape()
    {
        path.Clear();
        mail.patching=true;
        lengths.Clear();
        notice=scrollTape=0;
        Play(1.18f,true);
    }

    void Unroll(int amount)
    {
        int at=Clamp(amount,0,LastRib);
        if(at==mail.adhesion)return;
        lengths.Push(mail.adhesion);
        mail.adhesion=at;
        if(Time.unscaledTime>lastCurl)
        {
            PaperAction(crease);
            lastCurl=Time.unscaledTime+.121f;
        }
    }

    void PressTape(int axis,bool press,bool back,bool rewind,bool hint,float dt)
    {
        if(back)
        {
            mail.patching=holdingTape=false;
            Save();
            return;
        }
        if(hint)Say(RightPull>0?StoryText.Get("WashiRoll.001"):StoryText.Get("WashiRoll.002"));
        if(rewind&&lengths.Count>0)
        {
            mail.adhesion=lengths.Pop();
            Play(.83f,true);
        }
        if(axis==0)scrollTape=0;
        else
        {
            scrollTape+=axis*RightPull*dt*22.2f;
            if(Abs(scrollTape)>=1)
            {
                int move=(int)scrollTape;
                Unroll(mail.adhesion+move);
                scrollTape-=move;
            }
        }
        if(!press)return;
        if(mail.adhesion!=LastRib)
        {
            Say(StoryText.Get("WashiRoll.003"),true);
            return;
        }
        mail.patching=holdingTape=false;
        mail.repairs++;
        mail.adhesion=0;
        lengths.Clear();
        Confetti();
        Say(StoryText.Get("WashiRoll.004"));
        Save();
    }

    void LayTape(Keyboard k,bool press,bool back,float dt)
    {
        var m=TouchDeck.Pointer;
        if(m!=null)
        {
            var table=campus.BedOfPatch(mail.repairs);
            var ray=cam.ScreenPointToRay(m.position.ReadValue());
            if(m.leftButton.wasReleasedThisFrame)holdingTape=false;
            if(new Plane(table.up,table.position).Raycast(ray,out float distance))
            {
                var local=table.InverseTransformPoint(ray.GetPoint(distance));
                if(m.leftButton.wasPressedThisFrame&&Abs(local.z)<.873f&&Abs(local.x)<2.35f)holdingTape=true;
                if(holdingTape)Unroll(RoundToInt(LastRib*(.5f+local.x/Campus.TapeWidth)));
            }
        }
        int axis=(k.dKey.isPressed||k.rightArrowKey.isPressed?1:0)-(k.aKey.isPressed||k.leftArrowKey.isPressed?1:0);
        PressTape(axis,press,back,k.zKey.wasPressedThisFrame,k.hKey.wasPressedThisFrame,dt);
    }

    void TapeGui()
    {
        Card(372,28,536,65);
        Write(StoryText.Get("WashiRoll.005")+StoryText.Get("WashiRoll.006")[mail.repairs]+"    "+mail.adhesion+" / "+LastRib,372,31,536,56,23,Blue);
        string direction=RightPull>0?StoryText.Get("WashiRoll.007"):StoryText.Get("WashiRoll.008");
        Card(290,616,700,68);
        Write(notice>0?note:direction+(paired?"":StoryText.Get("WashiRoll.009"))+StoryText.Get("WashiRoll.010"),290,622,700,54,19,Blue);
    }

    IEnumerator CheckPatch()
    {
        int k=mail.repairs;
        int length=mail.adhesion;
        Unroll(length+1);
        PressTape(0,false,false,true,false,0);
        if(mail.adhesion!=length)throw new InvalidOperationException("Washi undo failed");
        PressTape(0,true,false,false,false,0);
        if(!Patching||mail.repairs!=k)throw new InvalidOperationException("Torn paper accepted");
        for(int j=1;j<=LastRib;j++)
        {
            Unroll(j);
            for(int f=0;f<4;f++)
            {
                campus.WashiBench(mail,1f/60);
                if(!campus.TrueSeam(k))throw new InvalidOperationException($"Tape split {k}.{j}");
            }
            if(j==11&&albumDirectory!=null)yield return Photo($"{S:00}-Patch");
        }
        PressTape(0,true,false,false,false,0);
        if(Patching||mail.repairs!=k+1)throw new InvalidOperationException("The edges did not stay pressed");
        Debug.Log($"REPAIRED {k+1} with {LastRib} joined pieces, undo and incomplete press");
    }
}
