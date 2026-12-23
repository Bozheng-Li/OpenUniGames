using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Campus
{
    readonly Transform[] bows=new Transform[2],gunwales=new Transform[2],oar=new Transform[2],foam=new Transform[2];
    readonly Transform[] pontoon=new Transform[24];
    readonly float[] rise=new float[2];
    readonly Mesh[] gores=new Mesh[4];
    readonly Vector3[][] seams=new Vector3[4][];
    Transform dock,prowMark;
    float reach;
    Vector3 lastBoat;
    float lastBend=-1;
    public bool ReadyToBoard=>rise[0]>.96f&&rise[1]>.96f;

    void BindSkiff(PaperModel lake)
    {
        boat=lake.Part("Skiff");
        prowMark=lake.Part("KeelEmblem");
        dock=lake.Part("ReturnDeck");
        for(int i=0;i<pontoon.Length;i++)pontoon[i]=lake.Part($"Pontoon{i}");
        for(int i=0;i<2;i++)
        {
            int s=2*i-1;
            bows[i]=lake.Part($"Bow{s}");
            gunwales[i]=lake.Part($"Gunwale{s}");
            oar[i]=lake.Part($"Oar{s}");
            foam[i]=lake.Part($"SkiffWake{s}");
            for(int k=0;k<2;k++)
            {
                int j=i*2+k;
                var mesh=gores[j]=new Mesh{name=$"Bellows {j}"};
                mesh.MarkDynamic();
                mesh.vertices=seams[j]=new Vector3[8];
                mesh.uv=new Vector2[]{new(0,0),new(1,0),new(.62f,.35f),new(0,.6f),new(0,0),new(1,0),new(.62f,.35f),new(0,.6f)};
                mesh.triangles=new[]{0,1,2,0,2,3,4,6,5,4,7,6,0,5,1,0,4,5,1,6,2,1,5,6,2,7,3,2,6,7,3,4,0,3,7,4};
                Shape(boat,mesh,k==0?"ffe7af":Cream,V());
            }
        }
    }

    void Gore(int i,int k,float tight)
    {
        int j=2*i+k,s=i*2-1,v=k*2-1;
        var sheet=seams[j];
        sheet[0]=V(s*1.38f,.02f,v*.48f);
        sheet[1]=bows[i].localPosition+bows[i].localRotation*V(s*1.058f);
        sheet[3]=gunwales[k].localPosition+gunwales[k].localRotation*V(s*1.633f,0,v*.541f);
        sheet[2]=Vector3.Lerp(sheet[1],sheet[3],.57f)+V(.045f*s,tight*.114f,.18f*v*tight);
        for(int n=0;n<4;n++)sheet[n+4]=sheet[n]-V(0,.028f,v*.006f);
        var mesh=gores[j];
        mesh.vertices=sheet;
        mesh.RecalculateBounds();
        mesh.RecalculateNormals();
    }

    public void Sail(Vector3 position,float port,float starboard,int paddling,bool moving,bool landed,float dt)
    {
        float time=Time.time;
        float before=reach;
        reach=MoveTowards(reach,landed?1:0,dt>=1?1:dt*.546f);
        if(before!=reach||dt>=1)
        {
            dock.gameObject.SetActive(reach>.001f);
            for(int j=0;j<pontoon.Length;j++)
            {
                var plank=pontoon[j];
                float f=SmoothStep(0,1,InverseLerp(.73f*j/23,.73f*j/23+.267f,reach));
                plank.localPosition=V(0,(f-1)*.241f,(j-11.5f)*.292f);
                plank.localEulerAngles=V(86*(1-f));
            }
        }
        if(landed)position=V(3.956f,0,1.756f);
        float slide=SmoothStep(0,1,Clamp01(reach*2.46f));
        if(landed)position=Vector3.Lerp(V(0,0,2.684f),position,slide);
        position.y=.214f+.012f*Sin(time*2.35f);
        boat.localPosition=position;
        boat.localRotation=Quaternion.Euler(.85f*Sin(time*1.62f),-4.1f*slide,moving?1.73f*Sin(time*3.6f):.56f*Sin(time));
        float bend=0;
        for(int i=0;i<2;i++)
        {
            float value=rise[i]=MoveTowards(rise[i],i==0?port:starboard,dt>=1?3:dt*1.683f);
            bows[i].localEulerAngles=V(0,0,(i*2-1)*36*value);
            bend+=value*.5f;
            bool stroke=moving&&(paddling&(1<<i))!=0;
            oar[i].gameObject.SetActive(moving);
            foam[i].gameObject.SetActive(moving);
            float a=stroke?Sin(time*5.72f):0;
            oar[i].localRotation=Quaternion.Euler(0,(i*2-1)*a*29,(1-2*i)*(19+a*7));
        }
        if(Abs(lastBend-bend)>.0001f||lastBoat.x!=rise[0]||lastBoat.y!=rise[1])
        {
            lastBend=bend;
            lastBoat=V(rise[0],rise[1]);
            prowMark.localPosition=V(0,.068f+.104f*bend,-.488f);
            for(int k=0;k<2;k++)gunwales[k].localEulerAngles=V((1-2*k)*64*bend);
            for(int i=0;i<2;i++)for(int k=0;k<2;k++)Gore(i,k,bend);
        }
    }
}

public partial class Letter
{
    const int BoatGoal=4;
    bool layingKeel,catchBow;
    int pickedBow,dragOrigin;
    float grabY,previewBow;
    readonly Stack<(int side,int angle)> boatHistory=new();
    int BoatAngle(int i)=>i==0?mail.portFold:mail.starboardFold;
    void SetBow(int i,int step,bool remember=true)
    {
        step=Clamp(step,0,6);
        if(step==BoatAngle(i))return;
        if(remember)boatHistory.Push((i,BoatAngle(i)));
        if(i==0)mail.portFold=step;else mail.starboardFold=step;
        PaperAction(crease);
        if(step==BoatGoal)Play(i==0?1.13f:1.36f);
    }
    void UndoBow()
    {
        if(boatHistory.Count==0)return;
        var saved=boatHistory.Pop();
        pickedBow=saved.side;
        SetBow(pickedBow,saved.angle,false);
    }

    void FloatSkiff()
    {
        if(BoatAngle(0)!=BoatGoal||BoatAngle(1)!=BoatGoal)
        {
            Say(StoryText.Get("Skiff.001"),true);
            return;
        }
        if(!campus.ReadyToBoard)return;
        layingKeel=false;
        boatHistory.Clear();
        ride=1;
        drift=false;
        path.Clear();
        Play(.88f,true);
        Confetti();
    }
    void HoldBow()
    {
        if(jump>.01f)return;
        layingKeel=true;
        path.Clear();
        pickedBow=mail.portFold==BoatGoal?1:0;
        catchBow=false;
        Say(StoryText.Get("Skiff.002"));
    }
    void FoldSkiff(Keyboard k,bool ok,bool back)
    {
        if(back){layingKeel=catchBow=false;Save();return;}
        var m=TouchDeck.Pointer;
        if(m!=null)
        {
            var at=m.position.ReadValue();
            if(m.leftButton.wasPressedThisFrame)
            {
                for(int i=0;i<2;i++)
                {
                    var a=cam.WorldToScreenPoint(campus.boat.TransformPoint(V((i*2-1)*2.083f,.306f)));
                    if(Vector2.Distance(at,a)>113*Screen.height/720f)continue;
                    pickedBow=i;catchBow=true;grabY=at.y;
                    dragOrigin=BoatAngle(i);
                }
            }
            if(catchBow)
            {
                previewBow=Clamp(dragOrigin+(at.y-grabY)*720f/Screen.height/38f,0,6);
                if(m.leftButton.wasReleasedThisFrame){catchBow=false;SetBow(pickedBow,RoundToInt(previewBow));}
                return;
            }
        }
        if(k.aKey.wasPressedThisFrame||k.leftArrowKey.wasPressedThisFrame)pickedBow=0;
        if(k.dKey.wasPressedThisFrame||k.rightArrowKey.wasPressedThisFrame)pickedBow=1;
        int step=(k.wKey.wasPressedThisFrame||k.upArrowKey.wasPressedThisFrame?1:0)-(k.sKey.wasPressedThisFrame||k.downArrowKey.wasPressedThisFrame?1:0);
        SetBow(pickedBow,BoatAngle(pickedBow)+step);
        if(k.zKey.wasPressedThisFrame)UndoBow();
        if(k.hKey.wasPressedThisFrame)Say(BoatAngle(pickedBow)>BoatGoal?StoryText.Get("Skiff.003"):StoryText.Get("Skiff.004"));
        if(ok)FloatSkiff();
    }
    void ShowBoat(float dt)
    {
        bool sailing=S==2&&ride>0;
        var offset=P-Campus.Sites[2];
        float mid=paired?(P.x+other.pos.x)*.5f-Campus.Sites[2].x:offset.x;
        Vector3 at=S!=2||I==0?V(0,0,-2.864f):V();
        if(sailing)at=V(mid,0,Clamp(offset.z,-2.869f,2.93f));
        float Bow(int i)
        {
            if(S>2||S==2&&(I>0||sailing))return 1;
            if(paired)return (boarding&(1<<i))!=0?1:0;
            return (catchBow&&pickedBow==i?previewBow:BoatAngle(i))/BoatGoal;
        }
        campus.Sail(at,Bow(0),Bow(1),paired?oars:BothOars,sailing,S>2,dt);
    }
    void BoatMarks()
    {
        for(int i=0;i<2;i++)
        {
            float fraction=catchBow&&pickedBow==i?previewBow:BoatAngle(i);
            int dir=i*2-1;
            for(int j=0;j<=6;j++)
            {
                float a=j*9*Deg2Rad;
                Vector3 mark=campus.boat.TransformPoint(V(dir*(1.38f+Cos(a)*1.19f),.027f+Sin(a)*1.19f));
                var q=Project(mark);
                float radius=j==BoatGoal?8:j==RoundToInt(fraction)?6:2.5f;
                Fill(q.x-radius,q.y-radius,radius*2,radius*2,j==BoatGoal?Gold:j==RoundToInt(fraction)?Red:Blue);
            }
            var label=Project(campus.boat.TransformPoint(V(2.44f*dir,1.27f)));
            Card(label.x-59,label.y-19,118,38,i==pickedBow?"ffeab1":Cream);
            Write((i==0?StoryText.Get("Skiff.005"):StoryText.Get("Skiff.006"))+RoundToInt(9*fraction)+"°",label.x-58,label.y-19,116,38,18,Blue);
        }
        Card(246,609,788,61);
        Write(StoryText.Get("Skiff.007"),248,619,784,41,21,Blue);
        if(notice>0)Write(note,335,51,610,52,22,Ink);
    }
}
