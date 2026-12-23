using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;
using static UnityEngine.Rendering.ShadowCastingMode;

internal sealed partial class ReadingStage
{
    const float Ceiling=4.52f;
    readonly Transform[] grid = new Transform[7];
    readonly Transform[] entrances = new Transform[7];
    readonly List<(Transform hinge,int leaf,float beat)> readers=new();
    readonly List<(Transform hinge,int leaf,float beat)> turning=new();
    readonly List<Transform> wings=new();
    readonly List<Transform> signals=new();
    Transform student, visitingCard, checkout, copySheet, scienceBook, mouseHand;
    float device = -1;
    bool filming;

    partial void BindInside(Transform set,int floor)
    {
        var shell=new BookStock("Paper interior • "+floor);
        var panes=new BookStock("Transparent partition");
        var light=new BookStock("Daylight");
        var tile=new BookStock("Suspended tiles");
        var hardware=new BookStock("Brushed fittings");
        House(set,shell,panes,tile,light,hardware,floor);
        if (floor==1) Lobby(set,shell,panes,light,hardware);
        else
        {
            var doorway=entrances[floor]=Group(set,title:"Retractable foyer");
            var frames=new BookStock("Foyer • "+floor);
            var windows=new BookStock("Foyer glazing • "+floor);
            var trim=new BookStock("Foyer fittings • "+floor);
            Corridor(doorway,frames,windows,light,trim,floor);
            frames.Print(doorway);
            windows.Print(doorway,"Tracing").GetComponent<MeshRenderer>().shadowCastingMode=Off;
            trim.Print(doorway,"Gold");
            Stacks(set,shell,light,hardware,floor);
        }
        if(floor==4) MakeNews(set);
        if(floor==6) MakeScreen(set);
        shell.Print(set);
        if(floor==1)
            panes.Print(set,"Tracing").GetComponent<MeshRenderer>().shadowCastingMode=Off;
        var lamps=light.Print(set,"Lamplight");
        lamps.GetComponent<MeshRenderer>().shadowCastingMode=Off;
        hardware.Print(set,"Gold");
        grid[floor]=tile.Print(set);
        grid[floor].GetComponent<MeshRenderer>().shadowCastingMode=Off;
    }
    static string Accent(int floor) => floor switch
    {
        1 => Ribbon, 2 => "a55c34", 3 => "347e79", 4 => "ae4b45", 5 => "295677", _ => "2b7084"
    };

    static void Plate(Transform root,BookStock wall,string text,float x,float y,float z,float width,
                      float height=.52f,string color=Marine)
    {
        wall.Box(x,y,z,width,height,.105f,color);
        wall.Box(x,y-.5f*height+.024f,z-.056f,width,.041f,.037f,Birch);
        for (int s=-1;s<=1;s+=2)
            wall.Disc(V(x+s*(width*.5f-.097f),y+.009f,z-.061f),.027f,.027f,.025f,Gold,null,8);
        Type(root,text,V(x,y+.012f,z-.065f),width-.33f,.77f*height,Cream);
    }

    static void Pillar(BookStock wall,BookStock metal,float x,float z,bool round=true)
    {
        if (round)
        {
            wall.FlatDisc(V(x,Ceiling,z),.362f,.362f,Ceiling,Cream,Pearl,24);
            wall.FlatDisc(V(x,.32f,z),.388f,.388f,.315f,Pewter,Marine,24);
            wall.FlatDisc(V(x,Ceiling-.04f,z),.47f,.47f,.181f,Pearl,Shell,24);
            metal.FlatDisc(V(x,.369f,z),.38f,.38f,.057f,Birch,null,24);
        }
        else
        {
            wall.Box(x,Ceiling*.5f,z,.76f,Ceiling,.76f,"e8e6d7");
            wall.Box(x,.123f,z,.84f,.243f,.84f,Pewter);
            for (int j=1;j<5;j++) wall.Box(x,j*.907f,z,.77f,.016f,.77f,"c9c6b8");
            metal.Box(x,.27f,z,.811f,.041f,.813f,Birch);
        }
    }

    static void Leaves(BookStock bed,float x,float y,float z,float size,int seed)
    {
        var plant=bed.At(x,y,z,seed*42,size);
        for (int i=0;i<10;i++)
        {
            var leaf=plant.At(0,0,0,i*137.52f);
            float reach=.33f-.023f*i, h=.25f+i*.056f;
            Vector3 tip=V(0,h,reach);
            Vector3 mid=V(0,h*.83f,reach*.44f);
            var a=V(-.124f,h*.635f,reach*.65f);
            var b=V(.124f,h*.635f,reach*.65f);
            leaf.Tri(default,a,mid,Pine);
            leaf.Tri(mid,a,tip,Leaf);
            leaf.Tri(default,mid,b,Leaf);
            leaf.Tri(mid,tip,b,i%2==0?"85b856":"5ca15b");
        }
    }

    static void PlantBox(BookStock s,float x,float z,float length)
    {
        var p=s.At(x,0,z);
        p.Box(0,.324f,0,length,.651f,.64f,Pine,"a56044");
        p.Box(0,.652f,0,length+.065f,.068f,.71f,"634539","cd8c5e");
        p.Box(0,.065f,0,length+.051f,.126f,.66f,"7f4636");
        for (float u=.16f;u<length;u+=.24f)
            Leaves(p,u-length*.5f,.671f,.087f*Sin(5*u),.73f+.16f*Sin(u*17),(int)(u*12));
    }

    static void House(Transform set,BookStock s,BookStock panes,BookStock tiles,
                      BookStock light,BookStock metal,int floor)
    {
        string band=Accent(floor);
        s.Box(0,-.144f,4,24,.246f,26,"bfb6a7");
        for(int i=-12;i<12;i++)
            for(int j=-9;j<17;j++)
            {
                float x=i+.5f,z=j+.5f;
                string tile=(i+j)%2==0?"efeade":"ece5d8";
                s.Box(x,-.032f,z,.991f,.064f,.991f,tile);
                tiles.Box(x,Ceiling+.031f,z,.981f,.062f,.982f,"ffffff","d7c5b0");
                if ((i+12)%4==1 && (j+12)%3==0)
                {
                    tiles.Box(x,Ceiling-.014f,z,.912f,.052f,.916f,Pewter);
                    tiles.Box(x,Ceiling-.053f,z,.821f,.028f,.83f,"ffffef");
                    for (int k=-2;k<=2;k++) tiles.Box(x+k*.16f,Ceiling-.073f,z,.012f,.022f,.821f,Pearl);
                }
            }
        tiles.Box(0,Ceiling+.195f,4,24,.17f,26,"c4b7a7");
        s.Box(0,2.28f,16.56f,24,4.64f,.23f,"e9ded0");
        s.Box(0,2.2f,-9.13f,24,4.6f,.25f,"e9dfce");
        for (int side=-1;side<=1;side+=2)
        {
            s.Box(side*11.989f,2.22f,4,.22f,4.65f,26,Cream,Pearl);
            s.Box(side*11.832f,.137f,4,.106f,.258f,26,Pewter);
            s.Box(side*1.44f,.006f,2,.071f,.012f,21.9f,band);
            metal.Box(side*1.544f,.006f,2,.026f,.011f,21.9f,Birch);
            s.Box(side*7.22f,.006f,-1.74f,8.96f,.012f,.054f,band);
            for(int j=0;j<6;j++)
            {
                float z=-6.94f+3.8f*j;
                var ws=s.At(11.809f*side,0,z,90*side);
                var gl=light.At(11.809f*side,0,z,90*side);
                Window(ws,gl,3.46f);
                Curtain(ws,-1.58f);
                Curtain(ws,1.58f);
            }
            Pillar(s,metal,side*8.91f,7.53f);
            Pillar(s,metal,side<0 && floor==3 ? -10.73f : side*6.07f,-2.1f,floor<3);
            Pillar(s,metal,side*8.763f,13.9f,floor<3);
        }
        for(int j=-3;j<=3;j++)
        {
            var ws=s.At(j*3.24f,0,16.4f);
            var gl=light.At(j*3.24f,0,16.4f);
            Window(ws,gl,3.068f);
            Curtain(ws,-1.48f);
            Curtain(ws,1.48f);
        }
        s.Box(0,.103f,16.219f,24,.21f,.13f,Pewter);
    }

    static void Window(BookStock s,BookStock sky,float width)
    {
        s.Box(0,2.39f,0,width,3.41f,.115f,Marine);
        s.Box(0,.735f,-.17f,width+.101f,.112f,.55f,Shell);
        sky.Box(0,2.39f,-.071f,width-.123f,3.24f,.039f,"acdee1");
        sky.Box(0,1.33f,-.102f,width-.13f,1.07f,.03f,"a9c980");
        for(int i=0;i<6;i++)
        {
            float x=-width*.38f+i*.15f*width;
            sky.Disc(V(x,1.75f+Sin(12*x)*.28f,-.146f),.394f,.397f,.031f,i%2==0?"86ba84":"8ec4a1");
        }
        s.Box(0,3.36f,-.177f,width,.054f,.063f,Marine);
        for(int j=-1;j<=1;j++) s.Box(j*width*.252f,2.4f,-.17f,.049f,3.28f,.062f,Marine);
    }

    static void Curtain(BookStock wall,float x)
    {
        for (int i=-2;i<=2;i++)
        {
            var pleat=wall.At(x+i*.088f,0,-.295f,i%2==0?35:-35);
            pleat.Box(0,2.38f,0,.129f,3.86f,.061f,i%2==0?"ffc858":"dfa144");
        }
        wall.Box(x,1.66f,-.369f,.482f,.069f,.067f,"b67237");
    }
}
