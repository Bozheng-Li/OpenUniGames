using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Campus
{
    // The diagonals were cut into Word1 in Blender. Row and column vectors retain
    // their length and dot product throughout this Miura fold, even across the ink.
    sealed class InkSheet
    {
        readonly Mesh mesh;
        readonly Vector3[] fresh,creased;
        public InkSheet(Transform t)
        {
            mesh=t.GetComponent<MeshFilter>().mesh;
            mesh.MarkDynamic();
            fresh=mesh.vertices;
            creased=new Vector3[fresh.Length];
        }
        public void Dispose()
        {
            if(mesh)UnityEngine.Object.Destroy(mesh);
        }
        static float Zig(float a)=>1-Abs(Repeat(a,2)-1);
        public void Bend(int mode,float close)
        {
            float rad=close*Deg2Rad*(mode==0?-152:57);
            float c=Cos(rad),s=Sin(rad);
            float dy=mode==1?Sqrt(1-Pow(.103f/.324f*s/c,2)):1;
            for(int j=0;j<fresh.Length;j++)
            {
                var a=fresh[j];
                if(mode==0&&a.y>.122f)
                {
                    float b=a.y-.122f;
                    a=V(a.x,.122f+c*b-s*a.z,s*b+c*a.z);
                }
                if(mode==1)
                {
                    float shift=(Zig(a.y/.324f)-.5f)*.103f;
                    float x=a.x-shift;
                    a=V(c*x+shift/c,dy*a.y,a.z-.238f*Zig(x/.238f)*s);
                }
                creased[j]=a;
            }
            mesh.vertices=creased;
            mesh.RecalculateNormals();
            mesh.RecalculateBounds();
        }
    }

    const int Rime=16;
    const float FlakeWidth=1.664f/Rime;
    readonly InkSheet[] folded=new InkSheet[2];
    public readonly Transform[] words=new Transform[4];
    readonly Transform[] snowPaper=new Transform[Rime];
    readonly float[] action={-1,-1,-1,-1};
    Transform fastener,snowroll;
    Vector3 pinHome,iceHome;

    void PrepareWords(PaperModel mark)
    {
        for(int i=0;i<words.Length;i++)
        {
            words[i]=mark.Part($"Word{i}");
            if(i<2)folded[i]=new InkSheet(words[i]);
        }
        pinHome=(fastener=mark.Part("Pin")).localPosition;
        iceHome=(snowroll=mark.Part("Rime")).localPosition;
        for(int i=0;i<Rime;i++)snowPaper[i]=mark.Part($"Hail{i}");
    }
    public void ReleaseWords()
    {
        foreach(var sheet in folded)sheet?.Dispose();
    }

    void TurnPin(float position)
    {
        float clear=SmoothStep(0,1,InverseLerp(.81f,1,position));
        fastener.localRotation=Quaternion.AngleAxis((1-position)*-90,Vector3.forward);
        fastener.localPosition=pinHome+V(-1.279f*clear,-1.289f*clear,-.271f*position);
        words[2].localRotation=Quaternion.Euler(0,0,-4.901f*(1-position));
    }
    void StripSnow(float position)
    {
        float clear=SmoothStep(0,1,InverseLerp(.849f,1,position));
        snowroll.localPosition=iceHome+V(.761f*clear,-.946f*clear,-.029f*position);
        snowroll.localRotation=Quaternion.Euler(0,0,-90*clear);
        float span=Clamp01(position/.882f);
        var end=Vector3.zero;
        for(int k=0;k<Rime;k++)
        {
            var flap=snowPaper[k];
            float wound=Max(0,span*Rime-(Rime-1-k));
            // Each chord keeps its length. Radius increases with the stock thickness.
            float arc=32.721f*wound+.591f*wound*wound;
            flap.localPosition=end;
            flap.localRotation=Quaternion.Euler(0,arc,0);
            end+=flap.localRotation*V(FlakeWidth);
        }
    }
    public void ArrangeWords(int count,float seal,float dt)
    {
        for(int j=0;j<4;j++)
        {
            float target=j<count?1:j==count?seal:0;
            if(action[j]==target)continue;
            float q=action[j]=dt>=1||action[j]<0?target:MoveTowards(action[j],target,dt*(j==3?1.297f:2.97f));
            if(j<2)folded[j].Bend(j,1-q);
            if(j==2)TurnPin(q);
            if(j==3)StripSnow(q);
        }
    }
    public bool CheckSky()
    {
        for(int i=0;i<Rime-1;i++)
            if(Vector3.Distance(snowPaper[i].TransformPoint(V(FlakeWidth)),snowPaper[i+1].position)>.00005f)return false;
        for(int i=0;i<4;i++)
            if(Abs(words[i].localScale.y-1)>.0001f)return false;
        return true;
    }
}

public partial class Letter
{
    static readonly string[] RedSeals={"1","2","3","4"};
    static readonly System.Lazy<string[]> cachedTags = new(() => new string[] {StoryText.Get("Embossing.001"),StoryText.Get("Embossing.002"),StoryText.Get("Embossing.003"),StoryText.Get("Embossing.004")});
    static string[] Tags => cachedTags.Value;
    static readonly System.Lazy<string[]> cachedEngrave = new(() => new string[] {StoryText.Get("Embossing.005"),StoryText.Get("Embossing.006"),StoryText.Get("Embossing.007"),StoryText.Get("Embossing.008")});
    static string[] Engrave => cachedEngrave.Value;
    const int Strokes=16;
    bool Mending=>S==9&&!Crossing&&mail.emboss;
    int EndStop=>I switch{1=>4,2=>2,_=>Strokes};
    float SealProgress=>pullingWord?displayWord:Clamp01(mail.pull/(float)EndStop);
    bool pullingWord;
    float displayWord;
    int touchMark;
    Vector2 lifted;
    readonly Stack<int> sealUndo=new(18);

    void TakeCard()
    {
        if(I==0&&Air<.29f||I==1&&side<.97f)
        {
            Say(I==0?StoryText.Get("Embossing.009"):StoryText.Get("Embossing.010"),true);
            return;
        }
        mail.pull=I==2?Clamp(mail.gear,0,2):0;
        mail.emboss=true;
        jump=0;
        path.Clear();
        sealUndo.Clear();
        pullingWord=false;
        Play(.917f,true);
        notice=0;
    }

    void PutMark(int n)
    {
        n=Clamp(n,0,EndStop);
        if(n==mail.pull)return;
        sealUndo.Push(mail.pull);
        mail.pull=n;
        if(I==2)mail.gear=n;
        if(I<3||n%3==1)Play(.842f+n*.022f,true,.263f);
    }

    int SideOfIron=>mail.pull%2==0?-1:1;
    void RepairWord(int press,int h,int v,bool mark,bool back,bool undoWord,bool help)
    {
        if(back)
        {
            pullingWord=mail.emboss=false;
            if(I==2)mail.gear=0;
            mail.pull=0;
            return;
        }
        if(undoWord)
        {
            if(sealUndo.Count>0)mail.pull=sealUndo.Pop();
            if(I==2)mail.gear=mail.pull;
            Play(.783f,true);
            return;
        }
        if(help)
        {
            Say(I==1?SideOfIron<0?StoryText.Get("Embossing.011"):StoryText.Get("Embossing.012"):Engrave[I]);
            return;
        }
        if(I==0&&v!=0)PutMark(mail.pull+v);
        if(I==1&&press!=0&&mail.pull<EndStop)
        {
            if(press==SideOfIron)PutMark(mail.pull+1);
            else Say(StoryText.Get("Embossing.013"),true);
        }
        if(I==2&&press!=0)PutMark(mail.pull+press);
        if(I==3&&h!=0)PutMark(mail.pull-h);
        if(!mark)return;
        if(mail.pull!=EndStop)
        {
            Say(Engrave[I]+StoryText.Get("Embossing.014"),true);
            return;
        }
        int stage=I;
        pullingWord=mail.emboss=false;
        mail.pull=0;
        if(stage==3)flyUp=Time.time+3.458f;
        Next();
        if(stage<3)
        {
            Confetti();
            Say(RedSeals[stage]+StoryText.Get("Embossing.015"));
        }
    }

    float repeatEmboss;
    void GuideWord(Keyboard k,bool mark,bool back)
    {
        var mouse=TouchDeck.Pointer;
        if(mouse!=null&&!back)
        {
            Vector2 at=mouse.position.ReadValue();
            var centre=(Vector2)cam.WorldToScreenPoint(campus.words[I].position);
            if(mouse.leftButton.wasPressedThisFrame&&Vector2.Distance(at,centre)<Screen.height*.418f)
            {
                if(I==1)
                {
                    RepairWord(at.x<centre.x?-1:1,0,0,false,false,false,false);
                    return;
                }
                pullingWord=true;
                lifted=at;
                touchMark=mail.pull;
            }
            if(pullingWord)
            {
                Vector2 travel=(at-lifted)/Screen.height;
                if(I==2)
                {
                    Vector2 dial=cam.WorldToScreenPoint(campus.words[2].TransformPoint(V(.592f,.432f,-.19f)));
                    float rotation=Vector2.SignedAngle(lifted-dial,at-dial);
                    displayWord=Clamp01(touchMark*.5f+rotation/90);
                }
                else displayWord=Clamp01(touchMark/(float)Strokes+(I==0?travel.y:-travel.x)*2.68f);
                if(!mouse.leftButton.isPressed)
                {
                    PutMark(RoundToInt(displayWord*EndStop));
                    pullingWord=false;
                }
                return;
            }
        }
        int press=(k.dKey.wasPressedThisFrame||k.rightArrowKey.wasPressedThisFrame?1:0)-
                  (k.aKey.wasPressedThisFrame||k.leftArrowKey.wasPressedThisFrame?1:0);
        int h=(k.dKey.isPressed||k.rightArrowKey.isPressed?1:0)-(k.aKey.isPressed||k.leftArrowKey.isPressed?1:0);
        int v=(k.wKey.isPressed||k.upArrowKey.isPressed?1:0)-(k.sKey.isPressed||k.downArrowKey.isPressed?1:0);
        if(Time.time<repeatEmboss)h=v=0;
        if(h!=0||v!=0)repeatEmboss=Time.time+.038f;
        RepairWord(press,h,v,mark,back,k.zKey.wasPressedThisFrame,k.hKey.wasPressedThisFrame);
    }

    void SealGui()
    {
        Card(68,55,271,62);
        Write(RedSeals[I]+"   ·   "+Tags[I],68,55,271,62,20,Blue);
        string keys=I switch
        {
            0=>StoryText.Get("Embossing.016"),
            1=>mail.pull<EndStop?(SideOfIron<0?StoryText.Get("Embossing.017"):StoryText.Get("Embossing.018")):StoryText.Get("Embossing.019"),
            2=>StoryText.Get("Embossing.020"),
            _=>StoryText.Get("Embossing.021")
        };
        Card(207,620,866,58);
        Write(keys+StoryText.Get("Embossing.022"),207,620,866,58,20,Blue);
        if(notice>0){Card(400,61,479,52);Write(note,400,61,479,52,20,Ink);}
    }
}
