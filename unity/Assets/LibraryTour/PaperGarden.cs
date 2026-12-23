using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    static void Canopy(BookStock tree,float wide,float height,string green,string shade)
    {
        const int segments=11;
        Vector3 Point(int i,float r,float y,float spin=0)
        {
            float a=(i+spin)*2*PI/segments;
            return V(Sin(a)*r*wide,height*(y+.053f*Sin(i*7)),Cos(a)*r*wide);
        }
        for (int j=0;j<segments;++j)
        {
            var a=Point(j,1,0);
            var b=Point(j+1,1,0);
            var c=Point(j,.62f,.55f,.46f);
            var d=Point(j+1,.62f,.55f,.46f);
            var e=Point(j,.75f,-.345f,.23f);
            var f=Point(j+1,.75f,-.345f,.23f);
            tree.Tri(a,c,b,j%2==1?green:shade);
            tree.Tri(b,c,d,green);
            tree.Tri(c,V(0,height*.82f),d,green);
            tree.Face(b,f,e,a,shade);
            tree.Tri(e,f,V(0,-height*.52f),shade);
        }
    }

    static void Tree(BookStock tree,float x,float y,float z,float size,int seed)
    {
        var p=tree.At(x,y,z,seed*131,size);
        p.Beam(default,V(.06f,3.36f),.34f,"8c5941",.13f);
        bool peach = seed%5==0;
        bool golden = seed%4==0;
        string green=peach?"ffaca0":golden?"fbbe52":seed%2==0?"96bb61":"60aa83";
        string shade=peach?"d06463":golden?"d58938":seed%2==0?"508050":"347764";
        for (int i=0;i<3;i++)
        {
            var b=p.At(0,1.28f+i*.37f,0,119*i);
            b.Beam(default,V(1.24f,.97f),.175f,"a16848",.086f);
            b.Beam(V(.82f,.63f),V(1.03f,1.42f,-.34f),.095f,Brown,.043f);
            Canopy(b.At(1.27f,1.325f,0),1.22f,1.09f,green,shade);
        }
        Canopy(p.At(0,4,0),1.82f,1.71f,green,shade);
        for(int j=0;j<13;j++)
        {
            float a=2*PI*j/13;
            var leaf=p.At(Sin(a)*1.669f,4.235f+Sin(j*32)*.18f,Cos(a)*1.669f,j*360f/13);
            leaf.Tri(V(-.257f,.15f),V(.169f,.39f,.126f),V(0,.05f,.218f),golden?Gold:peach?Cream:"b9d368");
        }
    }

    static void Neighbour(BookStock s,BookStock glass,float x,float z,float size,int j)
    {
        float height=4.9f+j%5*1.73f;
        var wall=s.At(x,0,z,j%2==0?-10:8,size);
        var g=glass.At(x,0,z,j%2==0?-10:8,size);
        wall.Box(0,height*.5f-1,0,9.6f,height+2,7.2f,"ddbea0",j%3==0?"dbab81":"e4d8bf");
        wall.Box(0,height,0,10,.26f,7.5f,"c19572",Pearl);
        wall.Box(-1.3f,height+.52f,1.05f,3.3f,.83f,2.11f,Shell,Pearl);
        for (int i=0;i<(int)(height/2.03f);i++)
        {
            wall.Box(0,height-2.016f*(i+1),-3.59f,9.59f,.197f,.47f,Pearl);
            for (int k=-3;k<=3;k++)
            {
                g.Box(k*1.269f,height-1.21f-i*2.016f,-3.632f,.895f,1.046f,.119f,
                    k%2==0?"65949b":"4d7981");
                wall.Box(k*1.269f,height-.994f-i*2.016f,-3.71f,.966f,.053f,.042f,Pearl);
            }
        }
        for(int k=-1;k<=1;k+=2) wall.Box(k*4.271f,height*.5f,-3.666f,.417f,height,.42f,Pearl);
    }

    void Garden(Transform set,BookStock s,BookStock glass,BookStock lamps,BookStock gold)
    {
        var trees=new BookStock("Autumn trees and planted beds");
        s.Box(0,-2.6f,1,159,1.6f,143,"9ab980","6c835c");
        s.Box(-42,-1.769f,1,26,.157f,70,"408c9a",Teal);
        for (int i=0;i<150;i++)
        {
            float x=-42+Sin(i*43.11f)*11.39f,z=Cos(i*3.78f)*32;
            var reflections=i%11==0?lamps:s;
            reflections.Box(x,-1.674f,z,.5f+(i%6)*.41f,.018f,.067f,i%3==0?Wave:"64a7ab");
            if (i%2==0) s.Box(x+.73f,-1.671f,z+.2f,1.19f,.018f,.054f,"75bcc2");
        }
        for (int k=-1;k<=1;k+=2)
        {
            s.Box(k*26,-.91f,3,5.9f,1.75f,29,"a0bc72","c9ae82");
            s.Box(k*23,-.811f,-14,7.75f,1.623f,18,"a0be7b","dac49d");
            for (int j=0;j<6;j++)
            {
                float x=k*(22.7f-.28f*j);
                Tree(trees,x,0,-3-j*2.94f,.91f+(j%3)*.12f,4*j+k+1);
                Tree(trees,k*26.68f,0,-10+j*4.92f,1.33f+.13f*(j%2),j+13);
                Tree(trees,k*14.08f,-1.66f,-20-j*3.25f,1.2f,j+4);
            }
            Lamp(s,lamps,gold,k*10.07f,0,-8.13f);
            Lamp(s,lamps,gold,k*11.97f,0,5.78f,.92f);
            Lamp(s,lamps,gold,k*9.7f,-1.67f,-18.6f,1.15f);
            Lamp(s,lamps,gold,k*18.53f,0,-1.45f);
            var bed=trees.At(k*10,0,6.97f,k*28);
            bed.FlatDisc(V(0,.296f),2.7f,.78f,.26f,Pearl,Birch,32);
            bed.FlatDisc(V(0,.52f),2.55f,.68f,.24f,"759943",Pine,32);
            for(int n=0;n<25;n++)
                Bloom(bed,Sin(n*4.3f)*2.34f,.54f,Cos(n*3.9f)*.26f,.18f,
                      n%4==0?Gold:n%2==0?Cream:Ribbon);
            var bench=s.At(k*12.7f,0,-1.2f,k*77);
            for (int i=-1;i<=1;i++) bench.Box(0,.56f,.222f*i,2.95f,.102f,.19f,"ca7e48");
            for(int i=-1;i<=1;i+=2) bench.Box(i*1.163f,.263f,0,.184f,.526f,.61f,Marine);
        }
        for (int j=0;j<9;j++)
        {
            Neighbour(s,glass,(j-4)*12,34+Cos(j*13.3f)*5.8f,1.04f,j);
            Neighbour(s,glass,(j-4)*14,57+Sin(j*67)*4.57f,1.38f,j+3);
            Tree(trees,(j-4)*5.6f,0,23+Sin(j*7.31f)*2.21f,1.5f,j+1);
            Tree(trees,-55.5f,-1.81f,3.62f*j-20,1.45f,j+6);
            if (j<6) Neighbour(s,glass,35,13*j-30,1.29f,j);
        }
        for (int j=0;j<3;j++)
        {
            var boat=new BookStock("Paper boat");
            boat.Tri(V(-1.81f,.42f),V(0,-.19f,-.39f),V(0,.398f,-.43f),Cream);
            boat.Tri(V(1.81f,.42f),V(0,.398f,-.43f),V(0,-.19f,-.39f),Shell);
            boat.Tri(V(-.91f,.2f),V(0,1.28f),V(.19f,.24f,-.55f),Pearl);
            boat.Tri(V(.91f,.2f),V(.19f,.24f,-.55f),V(0,1.28f),Gold);
            sails.Add(boat.Print(set));
        }
        for(int i=0;i<6;i++)
        {
            var crane=new BookStock("Origami swift");
            for(int side=-1;side<=1;side+=2)
            {
                crane.Tri(V(-.42f,0),V(0,.31f,side*.679f),V(.45f),Cream);
                crane.Tri(V(-.4f),V(-.68f,.16f,side*.221f),V(.192f,-.083f),Shell);
            }
            crane.Beam(V(.25f),V(.61f,.08f),.102f,Gold,.025f);
            birds.Add(crane.Print(day));
        }
        var skyCut=new BookStock("Stars");
        for (int i=0;i<131;i++)
        {
            float x=Sin(i*32.39f)*66,y=16+34*Abs(Cos(i*437.52f));
            float r=.093f+(i%7)*.036f;
            var star=skyCut.At(x,y,45+Sin(i*1.89f)*14,0,r);
            star.Beam(V(0,-1.8f),V(0,1.8f),.49f,Cream);
            star.Beam(V(-1.2f),V(1.2f),.42f,Cream);
        }
        skyCut.Disc(V(-22,20.52f,31),3.14f,3.14f,.13f,Cream,null,48);
        skyCut.Print(night,"Lamplight");
        var clouds=new BookStock("Cut clouds");
        for (int j=0;j<12;j++)
        {
            float x=Sin(j*73.24f)*56,y=14+j%4*2.58f,z=30+Cos(j*1.28f)*11;
            clouds.Disc(V(x,y,z),4.3f,.76f,.1f,Cream);
            clouds.Disc(V(x-1,y+.62f,z+.04f),1.91f,1.0f,.11f,Cream);
            clouds.Disc(V(x+1.1f,y+.55f,z+.05f),1.12f,.73f,.1f,Cream);
        }
        clouds.Disc(V(-29.41f,19.4f,23),3.78f,3.78f,.19f,"ffdf85",null,44);
        clouds.Print(day);
        for (int i=0;i<32;i++)
        {
            var petal = new BookStock("Loose leaf");
            string tone=i%3==0?Gold:i%2==0?Rose:Cream;
            petal.Tri(V(-.11f),V(0,.037f,-.054f),V(.124f),tone);
            petal.Tri(V(-.11f),V(.124f),V(0,.066f,.073f),tone);
            sparks.Add(petal.Print(set));
        }
        trees.Print(set);
        for(int i=0;i<6;i++) travellers.Add(Visitor(set,i));
    }

}
