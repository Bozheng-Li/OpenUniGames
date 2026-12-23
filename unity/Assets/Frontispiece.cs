using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Campus
{
    public static readonly float PeakAngle=Asin(1.55f/3.16f)*Rad2Deg;
    public readonly Transform[] inscription=new Transform[6];
    public Transform crown;
    Transform blossom,atrium,upperAtrium;
    readonly Transform[] vents=new Transform[4],spray=new Transform[24];
    public const int Ridge=6;
    float skylight,atriumOpen;

    void Pyramid()
    {
        var hall=Artwork(1);
        atrium=hall.Part("AtriumFold");
        hall.Find("AtriumReturn",out upperAtrium);
        crown=hall.Part("Skylight");
        blossom=hall.Part("April");
        for(int i=0;i<4;i++)
        {
            faces[i]=hall.Part($"Pane{i}");
            var pad=hall.Part($"Pad{i}");
            var letter=Label(pad,StoryText.Get("Frontispiece.001")[i].ToString(),0,.059f,.032f,.381f,Cream);
            letter.rotation=Quaternion.Euler(90,0,0);
            vents[i]=hall.Part($"Vane{i}");
        }
        for(int i=0;i<spray.Length;i++)spray[i]=hall.Part($"Fall{i}");
    }

    // The frame is a hard stop. Pulling past it springs the paper back out.
    public static float Slope(float mark)=>PeakAngle-Abs(mark-Ridge)*5.8f;

    public void UpdateSkylight(Letter.Mail page,float preview,Vector3 reader,float t,float dt)
    {
        bool complete=page.stage>1;
        float response=dt>=1?1:1-Exp(-dt*12);
        for(int j=0;j<4;j++)
        {
            float mark=complete||page.stage==1&&j<page.part?Ridge:page.stage==1&&j==page.part?preview:0;
            var target=Quaternion.Euler(Slope(mark),0,0);
            faces[j].localRotation=Quaternion.Slerp(faces[j].localRotation,target,response);
        }
        skylight=MoveTowards(skylight,complete?1:0,dt>=1?1:dt*.81f);
        for(int i=0;i<4;i++)
        {
            float f=SmoothStep(0,1,InverseLerp(i*.08f,i*.08f+.689f,skylight));
            vents[i].localEulerAngles=V(27-99*f);
        }
        // Keep the stem seated on top of the lamp while the vanes open.
        float size=SmoothStep(.111f,1,InverseLerp(.36f,1,skylight));
        blossom.localScale=Vector3.one*size;
        blossom.localPosition=V(0,.179f+.187f*size);
        blossom.localEulerAngles=V(0,t*24);
        // Let the petals ride an updraft above the reader and the lantern.
        // Blend back into the falling spiral beyond the tip of the bamboo.
        Vector3 walker=crown.InverseTransformPoint(reader);
        for(int i=0;i<spray.Length;i++)
        {
            var petal=spray[i];
            if(petal.gameObject.activeSelf!=complete)petal.gameObject.SetActive(complete);
            if(!complete)continue;
            float u=Repeat(t*(.278f+.039f*Cos(i))+i*.481f,1);
            float a=i*2.398f+u*3.37f;
            float r=.588f+Sqrt(u)*(2.391f+.827f*Sin(3*i));
            var pos=V(r*Cos(a),.884f+.889f*Sin(PI*u)-3.132f*u,r*Sin(a));
            var gap=walker-pos;
            float distance=Sqrt(gap.x*gap.x+gap.z*gap.z);
            float drift=1-SmoothStep(0,1,InverseLerp(1.48f,2.57f,distance));
            float air=1-SmoothStep(0,1,InverseLerp(.08f,.77f,gap.y));
            pos.y+=Max(0,gap.y+1.709f)*drift*air;
            petal.localPosition=pos;
            petal.localRotation=Quaternion.Euler(u*452,i*37+t*46,u*172+i*71);
        }
        var site=CampusAtlas.Current.site[1];
        float targetOpen=site.RoomWeight(reader);
        if(upperAtrium)
        {
            var relative=reader-site.origin;
            float steps=Max(Abs(relative.x-4.496f)-2.126f,Abs(relative.z-6.187f)-1.165f);
            targetOpen=Max(targetOpen,SmoothStep(1,0,InverseLerp(.05f,.886f,steps)));
        }
        atriumOpen=MoveTowards(atriumOpen,targetOpen,dt>=1?1:dt*1.35f);
        atrium.localRotation=Quaternion.Euler(72*SmoothStep(0,1,atriumOpen),0,0);
        if(upperAtrium)upperAtrium.localRotation=Quaternion.Inverse(atrium.localRotation);
    }

    public float TipError(int i) => Vector3.Distance(faces[i].TransformPoint(V(0,3.16f)),crown.position);
}

public partial class Letter
{
    readonly Stack<int> prismHistory=new();
    bool drawingPrism,pressAfterTurn;
    Vector2 pullOrigin;
    int pullMark;
    float pullPreview;
    bool AlignPane=>S==1&&!Crossing&&mail.prismOpen;
    float FaceMark=>drawingPrism?pullPreview:mail.prismMark;

    void UnsealPane()
    {
        mail.prismOpen=true;
        pressAfterTurn=false;
        drawingPrism=false;
        prismHistory.Clear();
        path.Clear();
        Say(StoryText.Get("Frontispiece.002"));
    }
    void SetPane(int next)
    {
        next=Clamp(next,0,8);
        if(next==mail.prismMark)return;
        prismHistory.Push(mail.prismMark);
        mail.prismMark=next;
        PaperAction(crease);
        if(next==Campus.Ridge)Play(1.13f+I*.13f);
    }

    void PrismControls(int turn,bool confirm,bool back,bool rewind,bool hint)
    {
        if(back||rewind||turn!=0)pressAfterTurn=false;
        if(back){drawingPrism=mail.prismOpen=false;Save();return;}
        if(rewind&&prismHistory.Count>0)
        {
            mail.prismMark=prismHistory.Pop();
            PaperAction(crease);
        }
        if(hint)Say(mail.prismMark<Campus.Ridge?StoryText.Get("Frontispiece.003"):mail.prismMark>Campus.Ridge?StoryText.Get("Frontispiece.004"):StoryText.Get("Frontispiece.005"));
        if(turn!=0)SetPane(mail.prismMark+turn);
        if(!pressAfterTurn&&!confirm)return;
        if(mail.prismMark!=Campus.Ridge){Say(StoryText.Get("Frontispiece.006"),true);return;}
        if(campus.TipError(I)>.038f)
        {
            pressAfterTurn=true;
            return;
        }
        pressAfterTurn=false;
        drawingPrism=mail.prismOpen=false;
        mail.prismMark=0;
        prismHistory.Clear();
        Confetti();
        Next();
    }

    void GuidePane(Keyboard k,bool e,bool esc)
    {
        var m=TouchDeck.Pointer;
        if(m!=null)
        {
            Vector2 pointer=m.position.ReadValue();
            if(m.leftButton.wasPressedThisFrame)
            {
                var f=campus.faces[I];
                var handle=(Vector2)cam.WorldToScreenPoint(f.TransformPoint(V(0,2.681f)));
                if(Vector2.Distance(pointer,handle)<Screen.height*.283f)
                {
                    pressAfterTurn=false;drawingPrism=true;pullOrigin=pointer;pullMark=mail.prismMark;
                }
            }
            if(drawingPrism)
            {
                var start=(Vector2)cam.WorldToScreenPoint(campus.faces[I].position);
                var axis=((Vector2)cam.WorldToScreenPoint(campus.crown.position)-start).normalized;
                pullPreview=Clamp(pullMark+Vector2.Dot(pointer-pullOrigin,axis)*720f/Screen.height/24f,0,8);
                if(m.leftButton.wasReleasedThisFrame){drawingPrism=false;SetPane(RoundToInt(pullPreview));}
                if(!esc)return;
            }
        }
        int d=(k.upArrowKey.wasPressedThisFrame||k.wKey.wasPressedThisFrame?1:0)-(k.downArrowKey.wasPressedThisFrame||k.sKey.wasPressedThisFrame?1:0);
        PrismControls(d,e,esc,k.zKey.wasPressedThisFrame,k.hKey.wasPressedThisFrame);
    }
    void PaneView(out Vector3 target,out Vector3 offset)
    {
        var side=Cardinal(I);
        target=Campus.Sites[1]+V(0,1.493f)+side*.448f;
        // The north arc has a low canopy over the plaza. Stay on the courtyard side of its lip.
        float rise=4.055f*Max(1,1.58f/cam.aspect);
        offset=I switch
        {
            0=>V(4.996f,rise,2.524f),
            3=>V(-4.978f,rise,2.478f),
            _=>side*3.97f+Vector3.Cross(side,Vector3.up)*4.957f+V(0,rise)
        };
    }
    void PaneGui()
    {
        var f=campus.faces[I];
        var from=Project(f.TransformPoint(V(0,3.16f)));
        var to=Project(campus.crown.position);
        var linked=campus.TipError(I)<.041f;
        if(!linked)Stroke(from,to,2.6f,Gold);
        for(int i=0;i<12;i++)
        {
            float a=i*PI/6;
            var q=to+new Vector2(Cos(a),Sin(a))*18;
            Fill(q.x-2,q.y-2,4,4,linked?Cream:Gold);
        }
        Card(37,42,222,92);
        Write(StoryText.Get("Frontispiece.001")[I]+StoryText.Get("Frontispiece.007")+(I+1)+" / 4",37,47,222,36,21,Blue);
        string angle=Campus.Slope(FaceMark).ToString("0.0")+"°";
        if(FaceMark>Campus.Ridge)angle+="   +"+(FaceMark-Campus.Ridge).ToString("0.#");
        Write(linked?StoryText.Get("Frontispiece.008"):angle,37,86,222,37,18,Red);
        Card(292,606,696,62);
        Write(StoryText.Get("Frontispiece.009"),296,613,688,46,20,Blue);
        if(notice>0)
        {
            Picture("Bubble",395,23,490,81);
            Write(note,401,27,478,60,20,Ink);
        }
    }
}
