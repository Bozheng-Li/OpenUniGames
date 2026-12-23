using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    const float Threshold=3.81f;
    static readonly int[] RoomSign = {0,8,7,3,2,4,5};

    void Portal(Transform set,BookStock s,BookStock glass,float x,float z,float width,int sign,bool open)
    {
        var p=s.At(x,0,z);
        var g=glass.At(x,0,z);
        float h=2.69f;
        float half=width*.5f;
        p.Box(0,3.962f,0,width,1.126f,.227f,Pearl);
        p.Box(0,h,0,width,.097f,.156f,Marine);
        p.Box(0,3.414f,0,width,.096f,.154f,Marine);
        g.Box(0,3.027f,0,width-.117f,.652f,.054f,"a0d3ce");
        for(int j=-1;j<=1;j+=2)
        {
            p.Box(half*j,1.733f,0,.125f,3.494f,.191f,Marine);
            p.Box(1.37f*j,1.7f,0,.089f,3.438f,.137f,Marine);
            float middle=(1.37f+half)*.5f;
            float w=half-1.37f;
            if(w>0)
            {
                g.Box(middle*j,h*.5f,0,w,h,.059f,"a7d5d0");
                p.Box(middle*j,1.336f,-.062f,w,.086f,.042f,Teal);
                p.Box(middle*j,.109f,-.022f,w,.16f,.129f,Pewter);
                p.Box(middle*j,1.712f,0,.043f,3.443f,.106f,Marine);
                for(int k=0;k<3;k++)
                    p.Beam(V((middle-.46f+.17f*k)*j,1.58f,-.063f),V((middle-.067f+.17f*k)*j,2.41f,-.063f),
                           k==0?.043f:.019f,"d6e7db");
            }
            float rot=open?85*j:0;
            var frame=p.At(1.36f*j,0,0,rot);
            g.At(1.36f*j,0,0,rot).Box(-.661f*j,1.329f,0,1.33f,2.623f,.047f,Wave);
            frame.Box(-1.322f*j,1.328f,0,.06f,2.594f,.074f,Marine);
            frame.Box(-1.16f*j,1.11f,-.107f,.051f,.71f,.041f,Birch);
            frame.Box(-.67f*j,.126f,0,1.32f,.12f,.065f,Pewter);
            frame.Box(-.665f*j,1.331f,0,1.33f,.074f,.05f,Teal);
        }
        Plate(set,s,Name(sign),x,3.041f,z-.124f,Min(width-.223f,Max(2.41f,Name(sign).Length*.464f+.57f)),.641f,Accent(page));
    }

    void Lift(Transform set,BookStock s,BookStock metal,int floor)
    {
        var p=s.At(-11.3f,0,-4.53f,-90);
        p.Box(0,2.23f,1.94f,4.91f,4.52f,3.91f,"ded9c8");
        p.Box(0,1.48f,-.061f,3.03f,2.976f,.221f,Marine);
        for(int i=-1;i<=1;i+=2)
        {
            p.Box(.633f*i,1.389f,-.187f,1.237f,2.779f,.114f,"99b2b2");
            p.Box(1.058f*i,1.389f,-.249f,.091f,2.771f,.012f,"b1cccb");
        }
        metal.At(-11.3f,0,-4.53f,-90).Box(1.93f,1.284f,-.087f,.213f,.491f,.151f,Birch);
        p.Box(0,3.291f,-.095f,1.027f,.417f,.176f,Marine);
        Type(set,(floor-1)+"F",V(-11.101f,3.291f,-4.53f),.861f,.349f,Cream,-90);
        p.Box(0,3.899f,-.21f,1.68f,.43f,.1f,Marine);
        Type(set,Name(40),V(-11.022f,3.899f,-4.53f),1.48f,.373f,Cream,-90);
        for(int j=0;j<11;j++)
        {
            float h=.197f*(j+1);
            s.Box(10.08f,h*.5f,j*.431f+.29f,3.16f,h,.436f,Pearl,"c6b394");
            s.Box(10.08f,h,.073f+j*.431f,3.174f,.041f,.095f,Pewter);
            if (j%2==0) s.Box(8.501f,h+.478f,.29f+j*.431f,.058f,.926f,.053f,Marine);
        }
        s.Beam(V(8.501f,1.11f,.284f),V(8.501f,3.171f,4.716f),.106f,Brown);
        Plate(set,s,Name(41),10.19f,3.1f,3.72f,1.69f,.468f);
    }

    void Corridor(Transform set,BookStock s,BookStock glass,BookStock light,BookStock metal,int floor)
    {
        Lift(set,s,metal,floor);
        Portal(set,s,glass,2.61f,Threshold,10.33f,RoomSign[floor],true);
        Pillar(s,metal,-2.691f,Threshold-.09f,floor==2);
        Pillar(s,metal,7.92f,Threshold-.08f,floor==2);
        PlantBox(s,6.546f,Threshold-.522f,1.927f);
        var sign=s.At(-2.691f,0,Threshold-.566f);
        sign.Box(0,2.214f,0,.635f,.712f,.07f,Accent(floor));
        Type(set,(floor-1).ToString(),V(-2.691f,2.219f,Threshold-.609f),.516f,.539f,Cream);
        s.Box(10.027f,2.277f,4.011f,3.971f,4.545f,.237f,Pearl);
        if (floor==2)
        {
            s.Box(-7.291f,2.278f,Threshold,9.116f,4.54f,.224f,Pearl);
            Plate(set,s,Name(8),-5.24f,3.26f,3.59f,3.668f,.892f,Ribbon);
            Counter(set,s,-4.73f,1.24f,20,3,3.55f);
            Counter(set,s,-1.225f,1.24f,18,5,3.252f);
            BookReturn(set,s,1.335f,.751f);
            for(int i=0;i<2;i++)
            {
                var post=s.At(4.64f+i*1.16f,0,1.73f);
                post.Box(0,.613f,0,.218f,1.211f,.731f,Pewter);
                post.Box(0,1.217f,0,.247f,.086f,.783f,Marine);
                post.Box(0,1.264f,-.111f,.164f,.037f,.311f,Jade);
            }
            return;
        }

        if (floor==6)
        {
            Portal(set,s,glass,-5.731f,Threshold,5.48f,6,true);
            s.Box(-10.22f,2.25f,Threshold,3.31f,4.5f,.193f,Pearl);
            for (int k=0;k<3;k++)
            {
                float x=-10.18f+3.21f*k;
                s.Box(x,1.447f,12.49f,2.621f,2.899f,.236f,"97593c");
                s.Box(x,1.38f,12.311f,2.311f,2.67f,.081f,"c28351");
                Plate(set,s,Name(10+k),x,2.938f,12.202f,2.97f,.423f);
            }
            PlantBox(s,-1.72f,2.891f,1.49f);
            return;
        }
        int other=floor==3?9:13;
        Portal(set,s,glass,-7.322f,Threshold,8.54f,other,false);
        if(floor==3) Plate(set,s,Name(13),-4.18f,2.08f,3.595f,1.68f,.463f);
        SeminarTable(set,s,-2.967f,.103f,4+floor,3);
        if(floor==4) SeminarTable(set,s,-3.263f,-3.397f,9,3);
        if(floor==5) SeminarTable(set,s,-4.4f,-4.56f,5,2);
        for(int j=0;j<7;j++)
        {
            float a=-.56f+j*.156f;
            var rail=s.At(-5.39f+Sin(a)*4.411f,0,-4.733f+Cos(a)*2.19f,a*Rad2Deg*.496f);
            rail.Box(0,.54f,0,.052f,1.08f,.063f,Pewter);
            rail.Box(0,1.061f,0,.744f,.093f,.126f,Brown);
            rail.Box(0,.196f,0,.744f,.251f,.132f,Ribbon);
        }
    }
}
