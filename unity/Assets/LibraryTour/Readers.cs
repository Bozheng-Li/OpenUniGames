using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class ReadingStage
{
    static readonly string[] Shirts={Jade,"ffe8a6",Ribbon,"547699","fba582","899e52","fff5e5","769dbe"};
    static readonly string[] Hair={"3a2833","452c2c","633d31","22283a"};
    readonly List<(Transform root,Transform left,Transform right,Transform head,int number)> steps=new();

    static Transform FaceCut(Transform parent,int n,float y)
    {
        string skin=n%3==1?"f5bc8d":"ffd3a8";
        string hair=Hair[n%Hair.Length];
        var head=new BookStock("Reader • head");
        head.Disc(V(0,.246f,-.201f),.316f,.324f,.381f,skin,hair,12);
        head.Disc(V(0,.319f,-.145f),.365f,.353f,.38f,hair,null,12);
        head.Disc(V(0,.51f,-.22f),.32f,.174f,.38f,hair,null,10);
        head.Beam(V(-.23f,.54f,-.232f),V(n%2==0?.054f:-.209f,.306f,-.232f),.181f,hair,.033f);
        head.Beam(V(.19f,.442f,-.23f),V(.28f,.264f,-.23f),.134f,hair,.03f);
        head.Beam(V(-.049f,.095f,-.216f),V(0,.073f,-.216f),.012f,Brown);
        head.Beam(V(0,.073f,-.216f),V(.05f,.096f,-.216f),.012f,Brown);
        for (int j=-1;j<=1;j+=2)
        {
            head.Disc(V(.306f*j,.192f,-.115f),.064f,.074f,.115f,skin,null,8);
            head.Disc(V(.127f*j,.222f,-.223f),.023f,.043f,.02f,Ink,null,9);
            head.Disc(V(.192f*j,.134f,-.224f),.05f,.023f,.02f,"f29381",null,9);
            if(n%3==0)
            {
                head.Wheel(V(.126f*j,.217f,-.235f),.083f,.012f,.019f,Marine,14);
                head.Box(0,.231f,-.245f,.087f,.013f,.022f,Marine);
            }
            if(n%4==2) head.Beam(V(.285f*j,.371f,-.162f),V(.309f*j,-.054f,-.047f),.119f,hair,.067f);
        }
        if(n%4==1)
        {
            head.Disc(V(.25f,.48f,.101f),.19f,.191f,.219f,hair,null,9);
            head.Beam(V(.275f,.41f,.177f),V(.263f,-.11f,.414f),.21f,hair,.138f);
            head.Box(.282f,.41f,.2f,.181f,.067f,.24f,Ribbon);
        }
        if(n%5==4)
        {
            head.FlatDisc(V(0,.649f),.342f,.289f,.154f,Gold,"db7f35",10);
            head.FlatDisc(V(0,.536f,-.223f),.35f,.22f,.031f,Gold,null,10);
        }
        var joint=head.Print(parent);
        joint.localPosition=V(0,y);
        return joint;
    }

    Transform Visitor(Transform set,int i)
    {
        string shirt=Shirts[i%Shirts.Length];
        var parent=Group(set,title:"Student "+i);
        var coat=new BookStock("Quilted coat");
        coat.Box(0,.824f,0,.446f,.599f,.302f,shirt);
        coat.Box(0,.589f,0,.481f,.092f,.338f,shirt);
        coat.Box(0,1.08f,0,.528f,.148f,.332f,Cream);
        coat.Box(0,.816f,.192f,.393f,.524f,.19f,Paper.Tan,Brown);
        coat.Box(0,.71f,.297f,.313f,.202f,.043f,Shell);
        coat.Box(0,.973f,.314f,.094f,.093f,.032f,Gold);
        for (int j=-1;j<=1;j+=2)
        {
            coat.Box(.155f*j,.94f,-.162f,.04f,.364f,.059f,Brown);
            coat.Beam(V(.245f*j,1.025f),V(.289f*j,.692f,-.106f*j),.115f,shirt);
            coat.Box(.292f*j,.667f,-.106f*j,.119f,.098f,.117f,"ffcd99");
        }
        coat.Print(parent);
        Transform Shoe(int side)
        {
            var joint = new BookStock("Step");
            joint.Box(0,-.248f,0,.146f,.477f,.184f,Marine);
            joint.Box(0,-.51f,-.053f,.169f,.12f,.285f,Cream);
            joint.Box(0,-.46f,0,.159f,.058f,.197f,Blue);
            var leg=joint.Print(parent);
            leg.localPosition=V(side*.114f,.568f);
            return leg;
        }
        steps.Add((parent,Shoe(-1),Shoe(1),FaceCut(parent,i,1.101f),i));
        return parent;
    }

    void Stride(float t)
    {
        foreach (var step in steps)
        {
            if (!step.root.gameObject.activeInHierarchy) continue;
            float gait=t*(4.68f+step.number%3*.23f)+step.number*1.7f;
            float swing=Sin(gait);
            step.left.localEulerAngles=V(23*swing);
            step.right.localEulerAngles=V(-23*swing);
            step.head.localEulerAngles=V(2.5f+Abs(swing)*3.6f,Sin(t*.8f+step.number)*14,0);
        }
    }

    void Sitting(Transform set,float x,float z,int index,float yaw=0,bool desk=true)
    {
        var student=Group(set,x,0,z,"Quiet reader");
        student.localEulerAngles=V(0,yaw);
        var body=new BookStock("Reader • folded jacket and stool");
        string shirt=Shirts[index%Shirts.Length];
        body.Box(0,.477f,.029f,.52f,.092f,.515f,Birch,Brown);
        body.Box(0,.855f,.298f,.521f,.324f,.058f,Birch,"c07842");
        for (int k=-1;k<=1;k+=2)
        {
            body.Box(k*.213f,.522f,.254f,.046f,.98f,.046f,Pewter);
            body.Box(k*.213f,.254f,-.194f,.046f,.495f,.046f,Pewter);
            body.Box(k*.116f,.593f,-.18f,.164f,.157f,.491f,Marine);
            body.Box(k*.116f,.34f,-.364f,.163f,.524f,.165f,Blue);
            body.Box(k*.116f,.094f,-.422f,.184f,.121f,.306f,Cream);
            body.Beam(V(k*.228f,1.062f),V(k*.36f,.913f,-.316f),.127f,shirt);
            body.Beam(V(k*.36f,.913f,-.316f),V(k*.169f,.908f,-.51f),.112f,shirt);
            body.Disc(V(k*.165f,.908f,-.601f),.071f,.069f,.112f,"ffca92",null,8);
        }
        body.Box(0,.875f,0,.458f,.451f,.319f,shirt);
        body.Box(0,1.046f,-.143f,.214f,.148f,.062f,Cream);
        body.Print(student);
        var face=FaceCut(student,index,1.114f);
        readers.Add((face,page,index*.98f));
        if (desk)
        {
            var open=new BookStock("Turning leaf");
            open.Box(.162f,0,0,.323f,.009f,.422f,Cream);
            for (int j=0;j<6;j++) open.Box(.168f,.007f,-.139f+j*.051f,.22f,.004f,.009f,"9f8976");
            var leaf=open.Print(student);
            leaf.localPosition=V(0,.92f,-.733f);
            turning.Add((leaf,page,index*1.717f));
        }
    }

    static void Volume(BookStock s,float x,float y,float z,float yaw,string color,float scale=1)
    {
        var b=s.At(x,y,z,yaw,scale);
        b.Box(0,.05f,0,.325f,.079f,.442f,Pearl);
        b.Box(0,.099f,0,.348f,.023f,.454f,color);
        b.Box(0,.013f,0,.348f,.024f,.454f,color);
        b.Box(-.162f,.06f,0,.033f,.112f,.456f,color);
        b.Box(0,.114f,.069f,.213f,.014f,.076f,Shell);
    }

    void SeminarTable(Transform set,BookStock s,float x,float z,int n,int count=3)
    {
        var table=s.At(x,0,z);
        float width=count*1.31f+.25f;
        table.Box(0,.785f,0,width,.126f,1.18f,"f6ce8c","b86d41");
        table.Box(0,.677f,0,width-.198f,.097f,1.026f,Brown);
        for(int j=-1;j<=1;j+=2)
            for(int k=-1;k<=1;k+=2)
                table.Box(j*(width*.5f-.17f),.347f,k*.453f,.095f,.685f,.101f,"874f38");
        for(int i=0;i<count;i++)
        {
            float a=(i-(count-1)*.5f)*1.304f;
            var b=table.At(a,.851f,.136f);
            b.Box(0,.019f,0,.719f,.034f,.491f,i%2==0?Marine:Ribbon);
            for (int k=-1;k<=1;k+=2)
                b.Turn(V(.172f*k,.043f,0),V(0,0,k*5)).Box(0,0,0,.329f,.032f,.459f,Cream);
            b.FlatDisc(V(-.523f,.276f,-.143f),.081f,.081f,.272f,Marine,i%2==0?Jade:Ribbon,10);
            b.FlatDisc(V(-.523f,.308f,-.143f),.086f,.086f,.055f,Cream,null,10);
            b.Beam(V(.413f,.026f,-.193f),V(.462f,.024f,.111f),.026f,Gold);
            if (i==1 || n%2==0) Volume(b,.439f,.012f,-.324f,22,Ribbon,.65f);
            Sitting(set,x+a,z+.861f,n+i);
        }
    }
}
