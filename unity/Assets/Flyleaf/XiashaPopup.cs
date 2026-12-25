using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

// A miniature pop-up book, seen straight down over the spine. Each row of cuts
// rotates about its own baseline and retains the full length of the paper.
internal sealed class XiashaPopup
{
    const string Brass="d9a657", Milk="fff7dd", Cedar="42766a", Edge="f2d2a0", Glass="326180";
    readonly PopupStock paper=new();
    readonly Transform book,right,table;
    readonly Camera eye;
    readonly FlyleafText.Timing cue;
    readonly List<(Transform axis,float start,float duration,float angle)> pieces=new();
    readonly bool shortForm;
    internal Transform Left {get;}
    internal Transform Gate {get;}
    internal float Turn {get;private set;}

    internal XiashaPopup(FlyleafText.Timing timing,bool reduced)
    {
        cue=timing;
        shortForm=reduced;
        eye=paper.Camera();
        var mat=paper.Stamp(paper.root,"Linen",0,0,-51);
        mat.Rect("ead7b6",-3200,-1600,6400,3200,0);
        table=mat.Seal();
        book=Group(paper.root,0,0,0,"Centre fold");
        Left=Page(-1);
        right=Page(1);
        Gate=FlightGate();
        Hall();
        InkLake();
        Garden();
        Frame(0);
    }

    Transform Page(int sign)
    {
        var page=paper.Stamp(book,sign<0?"Verso":"Recto",0,0,sign>0?4:0);
        float x=sign<0?-534:0;
        page.ReverseInk=true;
        page.Rect("b77f4d",x,-308,534,611,-5,3);
        page.Rect(Edge,x,-305,534,609,-2,2.8f);
        if(sign>0)
        {
            page.Rect("e0b77e",x,-306,534,610,-8.3f,1);
            page.Rect("fcf0d3",x,-304,533,608,-9.5f,.9f);
            page.Rect(Cream,x,-301,531,605,-10.6f,.9f);
        }
        page.Rect(Cream,x,-302,534,606,0,2);
        for(int i=0;i<12;i++)
        {
            string tone=new[]{"dfbb91","ead0a8","f2dcba","f9e8c6","faedce","fff3db"}[i/2];
            page.Rect(tone,sign>0?i*2:-2-i*2,-301,2,604,.55f,.4f);
        }
        for(int i=0;i<28;i++)page.Rect(Brass,sign*13-1,-284+21*i,1.4f,8,1.2f,.7f);
        var sheet=page.Seal();
        paper.Cast(sheet,table,"c2a078",1);
        return sheet;
    }

    void Hinge(PopupStock.Cutouts part,float start,float duration,float angle,bool cast=true)
    {
        var axis=part.Seal();
        pieces.Add((axis,start,duration,angle));
        if(cast)paper.Cast(axis,right,"dfbe92",1.3f);
    }

    Transform FlightGate()
    {
        var foot=paper.Stamp(right,"South steps",266,-205,5);
        for(int j=0;j<4;j++)
        {
            float r=139-j*6;
            foot.Rect(j%2==0?"cca271":Milk,-r,9*j,r*2,10,j*.9f);
            foot.Rect(Milk,-r,9*j+3,r*2,7,j*.9f+.5f);
        }
        Hinge(foot,cue.wings,.72f,-20);
        var plinth=paper.Stamp(right,"Gate wall",266,-174,21);
        plinth.Rect("ac6341",-65,0,130,89,0,5);
        plinth.Rect(Edge,-63,4,126,88,2);
        plinth.Rect(Milk,-60,9,120,75,4);
        plinth.Rect("d49754",-58,15,116,2,5);
        plinth.Rect("e3bd77",-56,57,112,2,5);
        plinth.Cut(Milk,7,3,-65,72,-53,119,0,110,53,119,65,72);
        plinth.Line(Brass,-53,119,0,110,2.7f,8);
        plinth.Line(Brass,0,110,53,119,2.7f,8);
        for(int j=-5;j<=5;j++)plinth.Rect("e7c999",j*10,74,1.4f,35+Abs(j),8);
        Hinge(plinth,cue.wings,.77f,-17);
        foreach(int s in new[]{-1,1})
        {
            var wing=paper.Stamp(right,"Wing "+s,266+s*55,-174,19);
            wing.Rect(Blue,s*133-4,5,9,66,0,3);
            wing.Rect(Glass,s*88-4,6,8,76,0,3);
            wing.Rect(Brass,s*117-25,7,50,4,3);
            for(int j=0;j<5;j++)wing.Rect(Cedar,s*(96+j*10)-1,10,2,39,2);
            wing.Cut("b4653b",4,4,0,55,s*44,65,s*155,34,s*174,48,0,119);
            wing.Cut(Milk,7,3,0,60,s*40,70,s*157,39,s*174,51,0,119);
            for(int j=0;j<=15;j++)
            {
                float u=j/16f;
                wing.Line(j%2==0?"dfb882":"eacb9c",s*168*u,117-65*u,s*(9+143*u),62+8*Sin(u*PI)-21*u,2,9);
            }
            wing.Line(Brass,0,119,s*174,51,3.4f,10);
            wing.Oval(Brass,0,66,6,6,12);
            wing.Oval(Blue,0,66,2.8f,2.8f,13);
            Hinge(wing,cue.wings+(s>0?.185f:.04f),.98f,-19);
        }
        return plinth.pivot;
    }

    void Hall()
    {
        var sun=paper.Stamp(right,"Amber sun",363,140,6);
        sun.Oval("f4b441",0,61,63,63,0,48);
        sun.Oval("facc58",-3,65,58,58,2,48);
        for(int i=0;i<4;i++)sun.Rect("ffe485",-44+i*16,34+i*14,77-i*6,2.6f,3);
        Hinge(sun,cue.hall+.12f,.91f,-9);
        for(int i=0;i<13;i++)
        {
            float u=(i-6)/6f;
            float x=262+(i-6)*24;
            float height=143-28*(1-u*u);
            var pane=paper.Stamp(right,"Arc bay "+i,x,51-18*u*u,16+7*u*u);
            pane.Rect("997548",-13,0,26,height,0,3);
            pane.Rect(Milk,-12,0,24,height,1);
            pane.Rect(Glass,-11,22,22,height-28,2);
            pane.Rect("497e96",-10,24,13,height-31,2.4f);
            for(int j=0;j<7;j++)
            {
                float y=22+j*(height-24)/7;
                pane.Rect(j==0?Edge:Milk,-12.5f,y,25,3,3);
                pane.Rect("a9cad0",-7,y+4,1.2f,7,3);
                pane.Rect("a9cad0",2,y+4,1.2f,7,3);
            }
            pane.Rect(Edge,-13,height-2,26,3,6);
            pane.Rect(Cream,-13,height+12,26,5,5);
            pane.Rect(Milk,-10,height,4,15,4);
            pane.Rect(Milk,2,height,3,15,4);
            pane.Rect(Blue,-7,0,14,19,5);
            if(i==0||i==12)pane.Rect(Milk,i==0?-14:3,0,12,height+18,7);
            Hinge(pane,cue.hall+.055f*i,.74f,-18+5*u*u);
        }
        var prism=paper.Stamp(right,"Skylight",263,25,35);
        prism.Cut("348c96",0,2,-57,0,0,59,54,0);
        prism.Cut("70c8bf",1,1,-56,0,0,59,-10,0);
        for(int j=-2;j<=2;j++)prism.Line(Milk,j*27,0,0,59,1.7f,3);
        for(int j=1;j<=3;j++)prism.Rect(Milk,-56+14*j,j*14,112-28*j,1.8f,3);
        Hinge(prism,cue.hall+.72f,.67f,-11);
    }

    void InkLake()
    {
        var water=paper.Stamp(right,"Cellophane cove",270,-107,9);
        string[] hues={"82bfb2","cde8ce","4faaa8","6ccabd","329caa"};
        for(int j=0;j<hues.Length;j++)
        {
            var rim=new float[144];
            for(int i=0;i<72;i++)
            {
                float a=2*PI*i/72f;
                float r=1+.073f*Cos(3*a)+.064f*Sin(5*a+.082f*j)+.021f*Cos(8*a);
                rim[2*i]=(187-7*j)*r*Cos(a);
                rim[2*i+1]=118+(118-7*j)*r*Sin(a);
            }
            water.Cut(hues[j],2.4f*j,2.3f,rim);
        }
        for(int i=0;i<27;i++)
            water.Rect(i%3==0?Milk:"b1ece1",Sin(i*8)*118-9,55+(i*43)%110,8+13*(1+Sin(i*4)),2.3f,11);
        Hinge(water,cue.lake,.93f,-56);
        var skiff=paper.Stamp(right,"Letter skiff",286,-51,138);
        skiff.Cut("bd492a",1,3,-47,15,-26,0,30,0,48,16);
        skiff.Cut(Milk,3,1.6f,-48,18,24,4,45,17);
        skiff.Cut(Edge,4,1,-48,18,-23,3,27,4);
        skiff.Cut(Milk,6,1,0,12,-29,16,-4,41);
        skiff.Cut(Gold,5,1,0,12,25,17,-4,41);
        Hinge(skiff,cue.lake+.66f,.55f,-12,false);
        var shade=paper.Stamp(right,"Keel",288,-53,131);
        shade.Oval("218091",0,0,37,4,0);
        Hinge(shade,cue.lake+.64f,.4f,-15,false);
    }

    void Garden()
    {
        for(int i=0;i<14;i++)
        {
            int side=i%2==0?-1:1;
            int k=i/2;
            float x=266+side*(k switch {0=>192,1=>157,2=>137,3=>181,4=>210,5=>205,_=>176});
            float y=k switch{0=>33,1=>21,2=>7,3=>-51,4=>-112,5=>-176,_=>-195};
            float r=k switch{0=>36,1=>29,2=>19,3=>33,4=>26,5=>29,_=>17};
            var tree=paper.Stamp(right,"Paper grove",x,y,49+k*5);
            tree.Rect(Brown,-3,0,6,r*2,1);
            string front=i%3==0?"e5923d":i%3==1?"478573":"9ba843";
            string light=i%3==0?"ffc453":i%3==1?"78b299":"d7cf53";
            tree.Cut(front,3,2,0,r*.8f,-r,1.78f*r,-.69f*r,2.63f*r,0,r*3.25f,.87f*r,r*2.4f,r,1.72f*r);
            tree.Cut(light,4,1,0,r*.8f,-r,1.78f*r,-.69f*r,2.63f*r,0,r*3.25f);
            tree.Line(Milk,0,r*.93f,0,r*2.9f,1.7f,5);
            tree.Line(Milk,0,r*1.6f,-r*.6f,r*2.05f,1.6f,5);
            tree.Line(Milk,0,r*2,r*.63f,r*2.29f,1.6f,5);
            Hinge(tree,cue.lake+.11f+.043f*i,.63f,-16-(i%3)*4);
        }
        for(int j=0;j<3;j++)
        {
            var gull=paper.Stamp(right,"Folded pigeon",111+44*j,198+Sin(j*2)*20,24);
            gull.Cut(Blue,3,1.7f,-21,12,0,5,17,18,-1,-2);
            gull.Cut("54858f",5,1,0,5,17,18,5,0);
            Hinge(gull,cue.lake+.41f+.1f*j,.63f,-21);
        }
    }

    internal void Frame(float t)
    {
        eye.orthographicSize=Max(360,640/eye.aspect);
        float open=SmoothStep(0,1,shortForm?t/cue.shortFold:(t-cue.rest)/cue.open);
        Turn=shortForm?0:SmoothStep(0,1,(t-cue.finish-cue.hold)/cue.turn);
        float angle=180*(1-open);
        right.localRotation=Quaternion.Euler(0,angle,0);
        book.localPosition=V(267*(1-open)-534*(1-Cos(Turn*PI*.58f)),0,-534*Sin(Turn*PI*.58f));
        book.localRotation=Quaternion.Euler(0,Turn*104.4f,0);
        foreach(var (axis,start,duration,finalAngle) in pieces)
        {
            float f=shortForm?1:SmoothStep(0,1,(t-start)/duration);
            axis.gameObject.SetActive(f>0 && open>.49f);
            float rise=shortForm?1:Clamp01((t-start)/duration);
            float turn=rise<.44f ? SmoothStep(0,1,rise/.44f) :
                1+.21f*Sin((rise-.44f)*PI*7.14f)*Pow((1-rise)/.56f,2);
            axis.localRotation=Quaternion.Euler(LerpUnclamped(90,finalAngle,turn),0,0);
        }
        if(Turn>0)
        {
            eye.clearFlags=CameraClearFlags.Depth;
            table.gameObject.SetActive(false);
        }
        paper.Project();
    }

    internal void Dispose()=>paper.Dispose();
}
