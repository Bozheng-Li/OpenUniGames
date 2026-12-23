using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class ReadingStage
{
    static void Terminal(BookStock s,float x,float y,float z,bool back,int variant)
    {
        var screen=s.At(x,y,z,back?180:0);
        screen.Box(0,.023f,0,.382f,.043f,.226f,Pewter);
        screen.Box(0,.221f,0,.077f,.41f,.08f,Blue);
        var frame=screen.Turn(V(0,.409f,0),V(-6));
        frame.Box(0,0,0,.744f,.484f,.073f,"192736");
        frame.Box(0,.012f,-.042f,.672f,.398f,.02f,variant%2==0?Teal:"35628a");
        frame.Box(0,.162f,-.056f,.646f,.034f,.011f,Cream);
        for(int i=0;i<4;i++)
            frame.Box(-.167f,.09f-i*.057f,-.056f,.191f-i*.023f,.022f,.011f,i==1?Gold:"89cdd4");
        frame.Box(.141f,-.013f,-.056f,.232f,.225f,.01f,"c7ebdf");
        for (int j=0;j<3;j++)
            frame.Box(.103f+.031f*j,.023f-j*.04f,-.067f,.102f,.022f,.01f,Teal);
        screen.Box(0,.036f,-.326f,.553f,.036f,.186f,Pewter);
        for(int i=0;i<3;i++) screen.Box(0,.059f,-.273f-i*.055f,.497f,.009f,.031f,"adc0be");
        screen.FlatDisc(V(.386f,.049f,-.309f),.067f,.104f,.041f,Blue);
    }

    void Counter(Transform set,BookStock s,float x,float z,int sign,int seed,float width=3.71f)
    {
        var p=s.At(x,0,z);
        p.Box(0,.53f,0,width,1.07f,.961f,Birch,"a76444");
        for(int i=0;i<8;i++)
            p.Box(width*((i+.5f)/8f-.5f),.53f,-.486f,width/8-.018f,.88f,.046f,i%2==0?"c48955":"ce8b51");
        p.Box(0,1.051f,0,width+.193f,.117f,1.18f,"ffebbf",Shell);
        p.Box(0,.124f,-.525f,width,.099f,.06f,Brown);
        Plate(set,s,Name(sign),x,.628f,z-.533f,Min(width-.27f,2.1f),.454f,Accent(page));
        Terminal(p,.577f,1.121f,-.063f,true,2);
        Volume(p,-.388f,1.129f,-.22f,13,Marine);
        Volume(p,-.382f,1.233f,-.236f,-9,Ribbon);
        p.FlatDisc(V(1.21f,1.328f,-.214f),.146f,.146f,.209f,Cream,Teal);
        Leaves(p,1.21f,1.328f,-.214f,.52f,seed);
        var clerk=Visitor(set,seed);
        clerk.localPosition=V(x-.49f,.023f,z+.8f);
        clerk.localEulerAngles=V(0,-12);
    }

    void Lobby(Transform set,BookStock s,BookStock glass,BookStock light,BookStock metal)
    {
        for (int k=-1;k<=1;k+=2)
        {
            Pillar(s,metal,k*4.145f,.2f);
            Pillar(s,metal,k*5.057f,6.93f);
            PlantBox(s,k*3.03f,-.43f,1.35f);
            PlantBox(s,k*5.145f,.06f,1.64f);
            PlantBox(s,k*6.91f,6.13f,2.36f);
            s.Box(k*4.14f,3.399f,.194f,.791f,.276f,.81f,Marine);
            s.Box(k*4.14f,3.531f,.194f,.821f,.038f,.834f,Birch);
        }
        for(int j=-8;j<=8;j++)
        {
            float a=j*8f;
            float x=8.7f*Sin(a*Deg2Rad),z=1.64f+8.7f*Cos(a*Deg2Rad);
            var frame=s.At(x,0,z,a);
            var g=glass.At(x,0,z,a);
            frame.Box(0,4.072f,0,1.296f,.81f,.617f,Pearl);
            frame.Box(0,3.693f,-.325f,1.248f,.132f,.139f,Birch);
            frame.Box(-.611f,1.881f,0,.053f,3.76f,.084f,Pewter);
            frame.Box(0,2.901f,0,1.262f,.052f,.094f,Marine);
            if (Abs(j)>1)
            {
                g.Box(0,1.87f,0,1.214f,3.702f,.036f,Wave);
                frame.Box(0,1.348f,-.051f,1.226f,.061f,.018f,Jade);
            }
            light.At(x,0,z,a).FlatDisc(V(0,3.684f),.123f,.124f,.05f,"fff1bc");
        }
        Counter(set,s,3.09f,4.865f,21,8,4.41f);
        var cabinets=s.At(-3.871f,0,4.83f);
        cabinets.Box(0,1.225f,0,4.6f,2.412f,.62f,Marine);
        for(int i=0;i<8;i++)
            for(int row=0;row<4;row++)
            {
                float u=(i-3.5f)*.558f,v=row*.556f+.366f;
                cabinets.Box(u,v,-.33f,.543f,.528f,.123f,(i+row)%4==1?"79a7b4":"aecbc7");
                cabinets.Box(u,v+.15f,-.405f,.2f,.061f,.017f,Cream);
                cabinets.Box(u+.181f,v-.034f,-.413f,.064f,.125f,.028f,Blue);
            }
        Plate(set,s,Name(22),-3.87f,2.584f,4.41f,2.36f,.53f);
        Plate(set,s,Name(8),0,3.209f,9.92f,3.04f,.639f);
        for (int j=-2;j<2;j++)
        {
            float x=(j+.5f)*1.284f;
            var p=s.At(x,0,0);
            p.Box(0,.53f,0,.279f,1.069f,1.521f,"c2d1cd","8a9da4");
            p.Box(0,1.103f,0,.293f,.102f,1.563f,Marine);
            p.Box(0,.61f,-.77f,.194f,.732f,.057f,"cdd9d7");
            p.Box(0,.132f,0,.309f,.152f,1.556f,Pewter);
            p.Box(0,1.161f,-.466f,.218f,.04f,.351f,Jade);
            p.Box(0,1.287f,.261f,.06f,.292f,.069f,Pewter);
            p.Box(0,1.419f,.246f,.271f,.328f,.067f,Blue);
            p.Box(0,1.432f,.205f,.215f,.241f,.016f,Teal);
            p.Disc(V(0,1.45f,.194f),.041f,.044f,.022f,Cream,null,9);
            if(j!=-1&&j!=0)
            {
                p.Disc(V(0,.798f,-.805f),.077f,.077f,.021f,"66c369");
                continue;
            }
            var lightCut=new BookStock("Admission light");
            lightCut.Disc(default,.074f,.074f,.024f,"64e785");
            var pass=lightCut.Print(set,"Lamplight");
            pass.localPosition=V(x,.798f,-.803f);
            signals.Add(pass);
            var vane=new BookStock("Tap and enter");
            float d=j<0?1:-1;
            vane.Box(.211f*d,.611f,0,.411f,.549f,.064f,"9acdc9");
            vane.Box(.211f*d,.893f,0,.415f,.041f,.071f,Teal);
            var gate=vane.Print(set);
            gate.localPosition=V(x+.133f*d,0,-.183f);
            wings.Add(gate);
        }
        student=Visitor(set,1);
        var id=new BookStock("Campus card");
        id.Box(0,0,0,.337f,.028f,.212f,Cream,Shell);
        id.Box(.049f,.017f,-.056f,.211f,.006f,.039f,Teal);
        id.FlatDisc(V(-.095f,.018f,.025f),.043f,.053f,.009f,Marine);
        visitingCard=id.Print(set);
    }

    void BookReturn(Transform set,BookStock s,float x,float z)
    {
        var p=s.At(x,0,z);
        p.Box(0,.693f,0,1.057f,1.383f,.676f,"ece2cc","eae6d7");
        p.Box(0,1.587f,.111f,.959f,.729f,.351f,Marine);
        p.Box(0,1.629f,-.074f,.819f,.474f,.038f,Teal);
        for(int j=0;j<3;j++)
        {
            p.Box(0,1.749f-j*.095f,-.099f,.617f-j*.11f,.041f,.025f,Cream);
            p.Box(-.179f+j*.174f,1.454f,-.099f,.13f,.047f,.024f,Gold);
        }
        p.Box(0,1.095f,-.277f,1.11f,.082f,.962f,Pewter);
        p.Box(0,1.126f,-.376f,.911f,.025f,.719f,"b5d2cc");
        p.Box(0,.34f,-.352f,.794f,.091f,.037f,Blue);
        Plate(set,s,Name(19),x,.731f,z-.371f,1.26f,.326f);
        var borrowed=new BookStock("Return slot");
        Volume(borrowed,0,0,0,-5,Ribbon,1.34f);
        checkout=borrowed.Print(set);
        checkout.localPosition=V(x,1.149f,z-.617f);
    }
}
