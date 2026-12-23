using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    static void Hand(BookStock cut,float length,float w,string dye)
    {
        cut.Beam(V(0,0,-.65f),V(0,0,length-.32f),w,dye,w*.8f);
        cut.Beam(V(0,0,length-.33f),V(0,0,length+.08f),w*1.6f,dye,.012f);
    }

    static void Bloom(BookStock paper,float x,float y,float z,float r,string ink)
    {
        for (int i=0;i<5;i++)
        {
            var f=paper.At(x,y,z,i*72,r);
            f.Tri(default,V(-.46f,.29f,.62f),V(0,.32f,1),ink);
            f.Tri(default,V(0,.32f,1),V(.46f,.29f,.62f),ink);
        }
        paper.FlatDisc(V(x,y+.21f*r,z),r*.325f,r*.325f,r*.18f,Gold,null,6);
    }

    void Courtyard(Transform set,BookStock s,BookStock gold,BookStock l)
    {
        s.Box(0,-.83f,4,51,1.58f,28,"e5dcc8","d6b898");
        for (int j=0;j<52;j++)
        {
            float z= -9.72f+j*.53f;
            s.Box(0,-.029f,z,51,.058f,.499f,j%2==0?"eeebdc":"e2ddce");
            s.Box(0,-.024f,z+.265f,51,.05f,.034f,"beb7aa");
            if (j%4<2) s.Box(0,.001f,z-.21f,51,.009f,j%4==0?.163f:.074f,j%4==0?"93a3a4":"899999");
            for (int i=-9;i<=9;i++)
                s.Box(i*2.76f+j%2*1.38f,.001f,z,.012f,.003f,.48f,"ccc6b6");
        }
        for (int i=0;i<12;i++)
        {
            float y = -.137f*(i+1);
            float z = -10.138f-i*.494f;
            s.Box(0,y-.1f,z,46+i*.34f,.195f,.5f,Pearl,"c9bba9");
            s.Box(0,y-.016f,z-.2f,46+i*.34f,.037f,.089f,Cream);
            if (i%3==0) for (int k=-1;k<=1;k+=2)
                l.Box(k*10.3f,y-.07f,z-.252f,2.3f,.039f,.017f,Cream);
        }
        for (int k=-1;k<=1;k+=2)
        {
            var a=V(k*12,.47f,-9.91f);
            var b=V(k*12,-1.177f,-15.87f);
            s.Beam(a,b,.69f,Pearl);
            s.Beam(a+V(0,.37f),b+V(0,.37f),.187f,Pewter);
            gold.Beam(a+V(0,.475f),b+V(0,.475f),.04f,Birch);
        }
        s.Box(0,-1.884f,-26.02f,54,.461f,20.38f,"eddfc6","a87c59");
        for (int i=0;i<9;i++)
        {
            float x = 9.6f+.3f*i;
            s.Box(-x,-1.639f,-26,.102f,.028f,20.3f,"a9a896");
            s.Box(x,-1.639f,-26,.102f,.028f,20.3f,"a9a896");
        }
        var clock = s.At(0,0,ClockZ);
        var trim = gold.At(0,0,ClockZ);
        var light = l.At(0,0,ClockZ);
        clock.FlatDisc(V(0,.315f),4.14f,4.14f,.34f,"578344",Pine,72);
        trim.FlatDisc(V(0,.147f),4.16f,4.16f,.064f,"d5ac66",null,72);
        clock.FlatDisc(V(0,.402f),3.651f,3.651f,.113f,"313e49","526634",72);
        clock.FlatDisc(V(0,.42f),2.02f,2.02f,.02f,"4e8448",null,48);
        for (int i=0;i<84;i++)
        {
            float a= i*360f/84;
            var p = clock.At(0,0,0,a);
            p.FlatDisc(V(0,.38f+.036f*Sin(i*2.45f),3.89f),.226f,.28f,.16f,
                i%3==1?"89ad49":"729c48","46733c",8);
            Bloom(p,0,.405f,3.835f,.125f,i%4==0?Cream:i%3==0?Gold:Ribbon);
            if (i%7!=0) Bloom(p,0,.419f,2.88f,.156f,i%2==0?"683954":"893552");
            if (i%7!=0) Bloom(p,0,.42f,3.33f,.158f,i%3==0?"81384f":"552e49");
        }
        for(int j=0;j<60;j++)
        {
            var mark=light.At(0,0,0,j*6);
            if(j%5==0)
            {
                mark.Box(0,.466f,2.76f,j%15==0?.34f:.23f,.103f,1.28f,Cream,"d4c5a7");
                if(j%15==0) trim.At(0,0,0,j*6).Box(0,.525f,2.76f,.056f,.024f,1.12f,Birch);
            }
            else mark.Box(0,.445f,3.48f,.046f,.039f,.129f,"d4b599");
        }
        Hand(trim.At(0,.609f,0,306),2.39f,.22f,Gold);
        var hand = new BookStock("Minute");
        Hand(hand,3.362f,.157f,Gold);
        minuteHand = hand.Print(set,"Gold");
        minuteHand.localPosition=V(0,.81f,ClockZ);
        var tick = new BookStock("Second");
        Hand(tick,3.42f,.072f,"ff402b");
        tick.FlatDisc(V(0,.05f,-.757f),.185f,.185f,.088f,Red);
        secondHand = tick.Print(set);
        secondHand.localPosition=V(0,.955f,ClockZ);
        trim.FlatDisc(V(0,1.04f),.19f,.19f,.54f,Gold);
        light.FlatDisc(V(0,1.077f),.108f,.108f,.058f,Cream);
    }

    static void Lamp(BookStock s,BookStock light,BookStock trim,float x,float y,float z,float scale=1)
    {
        var p=s.At(x,y,z,0,scale);
        var l=light.At(x,y,z,0,scale);
        var t=trim.At(x,y,z,0,scale);
        p.FlatDisc(V(0,.31f),.265f,.265f,.31f,Marine,null,8);
        p.Beam(V(0,.28f),V(0,3.13f),.14f,Marine,.108f);
        p.Box(0,2.81f,0,.64f,.134f,.648f,Marine);
        l.Box(0,3.2f,0,.509f,.682f,.506f,"ffe19f");
        for (int j=0;j<4;++j)
        {
            var side=p.At(0,0,0,j*90);
            side.Box(.261f,3.21f,-.261f,.047f,.691f,.047f,Blue);
            side.Tri(V(-.481f,3.55f,-.481f),V(0,3.98f,0),V(.481f,3.55f,-.481f),Marine);
        }
        t.Box(0,3.524f,0,.93f,.078f,.932f,Birch);
        p.FlatDisc(V(0,4.028f),.092f,.092f,.139f,Ribbon);
        t.Box(.255f,2.437f,0,.787f,.058f,.052f,Birch);
        p.Face(V(.2f,2.412f),V(.6f,2.412f),V(.6f,1.694f),V(.2f,1.874f),Ribbon);
        t.Beam(V(.244f,2.044f,-.034f),V(.552f,2.185f,-.034f),.055f,Cream);
    }
}
