using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    // A physical book with five hinged spreads. All dimensions are in set space.
    const string Scarlet="c5292d", Gilt="f8c670", Lake="235363", Cloud="fff5d6", Caramel="c78245";
    const float LineZ=-1.244f;
    Transform theatre, desk, flying, cord, die, twinkles, turningLeaf;
    readonly Transform[] tableaux=new Transform[5], seals=new Transform[5];
    readonly List<(int spread,Transform node,Vector3 offset,float delay)> folds=new();
    Yeye friend;
    PictureStory story;
    PageFinish finish;
    bool printing;
    internal bool Projecting=>printing;

    void MakeTheatre()
    {
        story=PictureStory.Load();
        finish=lens.gameObject.AddComponent<PageFinish>();
        finish.Install(story);
        theatre=Group(root,title:"See you on the next page");
        desk=Group(theatre,title:"The letterpress");
        friend=new Yeye(true);
        friend.root.SetParent(theatre,false);
        friend.root.gameObject.SetActive(false);
        MakeCard();
        Inlay();
        MakeTable();
        MakeBook();
        MakeMarks();
        for(int i=0;i<5;i++)tableaux[i]=Group(desk,title:"Spread "+(i+1));
        FirstLoan(); MoonPoem(); NewsFlash(); Planetarium(); SmallLibrary();
        Bind(theatre);
    }

    static void Printed(Transform parent,string word,Vector3 point,float w,float h,string dye)
    {
        var type=Type(parent,word,point,w,h,dye);
        type.localRotation=Quaternion.Euler(90,0,0);
    }

    static void Starlet(BookStock s,Vector3 at,float radius,string ink)
    {
        for(int i=0;i<4;i++)
        {
            var ray=s.Turn(at,V(0,0,90*i));
            ray.Tri(V(-radius*.23f),V(0,radius),V(radius*.23f),ink);
        }
    }

    // The gold dial on the ribbon echoes the dial in the courtyard.
    void MakeCard()
    {
        flying=Group(theatre,title:"Pass it on");
        var paper=new BookStock("Vermilion book ribbon");
        var foil=new BookStock("Folded gold border");
        paper.Box(0,0,0,.667f,1.924f,.033f,"b1262e","7b2532");
        paper.Box(0,.021f,-.022f,.622f,1.819f,.019f,Scarlet);
        for(int side=-1;side<=1;side+=2)
        {
            float x=side*.3335f;
            paper.Panel(V(0,-.934f,-.02f),V(x,-.934f,-.02f),V(x,-1.24f,-.02f),V(0,-.965f,-.02f),V(0,0,.034f),Scarlet,Plum);
            foil.Box(side*.285f,0,-.037f,.012f,1.736f,.011f,Gilt);
            foil.Beam(V(0,-.803f,-.04f),V(side*.295f,-1.053f,-.04f),.014f,Gilt);
            for(int j=0;j<24;j++) paper.Box(side*.258f,.764f-j*.062f,-.037f,.008f,.023f,.008f,"f47f5e");
        }
        foil.Box(0,.87f,-.036f,.577f,.018f,.015f,Gilt);
        foil.Wheel(V(0,.655f,-.049f),.155f,.019f,.015f,Gilt,32);
        for(int j=0;j<12;j++)foil.Turn(V(0,.655f,-.061f),V(0,0,j*30)).Box(0,.105f,0,.012f,.032f,.009f,Cloud);
        foil.Beam(V(0,.655f,-.066f),V(-.057f,.699f,-.066f),.017f,Gilt);
        foil.Beam(V(0,.655f,-.066f),V(.072f,.721f,-.066f),.016f,Gilt);
        string text=story.recipient;
        for(int i=0;i<text.Length;i++) Type(flying,text[i].ToString(),V(0,.359f-i*.199f,-.063f),.187f,.178f,Cloud);
        paper.Print(flying);
        foil.Print(flying,"Gold");
        cord=Group(flying,0,.959f,0,"Braided thread");
        var knot=new BookStock("Silk tassel");
        knot.Wheel(V(0,.063f,0),.094f,.019f,.016f,Caramel,16);
        knot.Disc(V(0,.18f,-.018f),.047f,.061f,.049f,Gilt);
        for(int j=-3;j<=3;j++)knot.Beam(V(0,.164f,0),V(j*.045f,.456f-.011f*Abs(j),j*.013f),.027f,
            j==0?Gold:j%2==0?Scarlet:"ea5943",.016f);
        knot.Print(cord);
    }

    void MakeTable()
    {
        var timber=new BookStock("Walnut writing desk");
        for(int j=-12;j<=12;j++)
        {
            float z=j*.513f;
            timber.Box(0,-.47f,z,24,.23f,.512f,j%3==0?"925338":"a6623f","773c2f");
            for(int n=0;n<5;n++)timber.Box(Sin(j*47+n)*5.7f,-.349f,z-.213f+.096f*n,2.6f+.61f*n,.007f,.005f,"b77848");
        }
        timber.Box(0,-.33f,.044f,7.861f,.039f,5.118f,"273d46");
        timber.Box(0,-.307f,.044f,7.759f,.019f,5.044f,"234f52");
        for(int k=-1;k<=1;k+=2)
        {
            timber.Box(k*3.795f,-.294f,.044f,.016f,.013f,4.87f,Caramel);
            timber.Box(0,-.294f,.044f+k*2.431f,7.607f,.013f,.019f,Caramel);
        }
        for(int n=0;n<4;n++)
        {
            var block=timber.At(-4.44f+n*.057f,-.265f+n*.249f,.52f,9*n-19);
            string ink=new[]{Marine,Plum,Pine,Birch}[n];
            block.Box(0,0,0,1.91f,.253f,2.68f,ink);
            block.Box(.057f,0,-.019f,1.89f,.182f,2.703f,Pearl);
            block.Box(0,.14f,-.641f,.914f,.014f,.023f,Gold);
        }
        var pencil=timber.At(3.361f,-.212f,-1.021f,12);
        pencil.Beam(V(0,0,-1),V(0,0,.97f),.109f,"efac37");
        pencil.Beam(V(0,0,-1),V(0,0,-1.248f),.111f,Shell,.023f);
        pencil.Beam(V(0,0,-1.24f),V(0,0,-1.31f),.034f,Ink,.008f);
        pencil.Box(0,0,.95f,.12f,.12f,.16f,Marine);
        pencil.Box(0,0,1.104f,.103f,.103f,.17f,"e47f73");
        // A second, defocused row of desks and the library's yellow curtains.
        timber.Box(0,-2.427f,6,62,.12f,36,Pearl);
        timber.Box(0,3,12,31,14,.45f,Marine);
        for(int i=-6;i<=6;i++)
        {
            var window=timber.At(i*2.162f,0,11.56f);
            window.Box(0,3,0,2.018f,11,.14f,"b9e1e1");
            window.Box(0,.482f,-.121f,2,.05f,.034f,SaddleInk);
            window.Box(0,3.17f,-.121f,2,.05f,.034f,SaddleInk);
            window.Box(0,-.641f,-.093f,2.01f,1.7f,.061f,"99b376");
            if(i%3==1 || i%3==-1)
                for(int c=0;c<7;c++) window.Box(-.93f+c*.085f,3,-.33f+c%2*.1f,.114f,10,.153f,c%2==0?"df9541":"ffd899");
        }
        for(int j=0;j<17;j++)
        {
            float x=Sin(j*24.6f)*8.4f;
            timber.Beam(V(x,-.7f,7.3f),V(x,2.46f,7.44f),.035f,Pine);
            timber.Disc(V(x,1.4f+j%5*.204f,7.15f),.51f,.62f,.035f,j%2==0?Jade:Pine,null,7);
        }
        for(int k=0;k<4;k++)
        {
            var at=timber.At(3.87f,-.294f,1.848f,90*k);
            at.Box(0,.433f,0,.849f,.869f,.837f,"39746b");
            at.Box(0,.878f,0,.893f,.091f,.887f,"bb874c");
            at.Beam(V(0,.846f),V(.19f,1.41f+.12f*k,.07f),.047f,Pine);
            at.Disc(V(.213f,1.581f+.12f*k,.057f),.237f,.408f,.035f,Jade,null,7);
        }
        timber.Print(desk);
    }
    const string SaddleInk="735136";

    void MakeBook()
    {
        var s=new BookStock("Sewn clothbound album");
        for(int k=-1;k<=1;k+=2)
        {
            s.Box(k*1.379f,-.236f,0,2.726f,.127f,4.214f,"9c3134","6b2832");
            s.Box(k*1.382f,-.107f,0,2.612f,.181f,4.018f,"ebc48d","dbc098");
            for(int j=0;j<8;j++)
                s.Box(k*1.379f,-.179f+.024f*j,-.011f*(j%2),2.602f+.007f*(j%4),.015f,4.019f+j%3*.008f,j%2==0?Pearl:"ffe9ba");
            s.Box(k*1.379f,.009f,0,2.63f,.029f,4.039f,"fff0d0");
            s.Box(k*2.55f,.029f,0,.013f,.01f,3.727f,"ba935d");
            for(int j=-1;j<=1;j+=2)
            {
                s.Box(k*1.341f,.03f,j*1.858f,2.433f,.014f,.012f,"bb9359");
                s.Box(k*2.53f,.033f,j*1.824f,.156f,.016f,.061f,Gilt);
            }
            for(int n=0;n<6;n++)s.Box(k*1.915f,.031f,1.58f-n*.106f,.83f-.09f*(n%3),.01f,.018f,"d9b47f");
        }
        s.Box(0,-.122f,0,.189f,.274f,4.102f,"b38253");
        s.Box(0,.021f,0,.139f,.021f,4.042f,"edd1a3");
        s.Box(0,.036f,0,.023f,.012f,3.976f,"bb8650");
        for(int i=0;i<10;i++)s.Box(0,.045f,1.835f-i*.408f,.159f,.015f,.019f,"d68956");
        s.Print(desk);
        var leaf=new BookStock("Turning leaf");
        for(int j=0;j<18;j++)
        {
            float a=j*.145f,b=(j+1)*.145f,ya=Sin(j*PI/18)*.243f,yb=Sin((j+1)*PI/18)*.243f;
            leaf.Panel(V(a,ya,-1.968f),V(a,ya,1.968f),V(b,yb,1.968f),V(b,yb,-1.968f),V(0,-.024f),"f8e0b9","e1aa6c");
        }
        turningLeaf=leaf.Print(desk);
        turningLeaf.localPosition=V(0,.055f,0);
    }
}
