using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    void SmallLibrary()
    {
        var hall=new BookStock("A library on the page");
        for(int j=-8;j<8;j++)
        {
            float a=(j+.5f)*6.47f;
            var bay=hall.At(2.11f*Sin(a*Deg2Rad),0,2.11f*(Cos(a*Deg2Rad)-1),a);
            bay.Box(0,.735f,.118f,.316f,1.47f,.323f,Cloud,"d0ad85");
            bay.Box(0,1.47f,.041f,.278f,.081f,.302f,Cloud);
            for(int n=0;n<5;n++)
            {
                float y=n==0?.177f:.487f+(n-1)*.267f;
                bay.Box(0,y,-.056f,.231f,n==0?.348f:.204f,.055f,Lake);
                for(int k=-1;k<=1;k+=2)
                    bay.Box(k*.054f,y,-.094f,.092f,n==0?.285f:.156f,.017f,
                        (n+j+8+k)%7==0?"649ca3":"ffc960");
                bay.Box(0,y+.114f,-.117f,.259f,.045f,n==0?.205f:.089f,Cloud);
            }
            if(j%2==0)bay.Box(-.089f,.154f,-.199f,.046f,.345f,.049f,Cloud);
        }
        for(int k=-1;k<=1;k+=2)
        {
            var end=hall.At(k*1.931f,0,-.98f,k*11);
            end.Box(0,.734f,.176f,.426f,1.465f,.37f,Pearl,Birch);
            end.Box(0,1.481f,.181f,.479f,.067f,.432f,Gilt);
            end.Box(.135f*k,.713f,-.023f,.035f,1.312f,.031f,Lake);
        }
        hall.Disc(V(-1.917f,1.241f,-1.049f),.089f,.089f,.029f,Jade,null,16);
        var facade=Hinge(4,hall,V(0,.055f,1.395f),.092f);
        for(int i=0;i<3;i++)Type(facade,Name(0)[i].ToString(),V(-1.928f,.986f-i*.244f,-1.041f),.182f,.219f,Blue,-11);
        var heart=new BookStock("Central drum");
        for(int k=0;k<24;k++)
        {
            var bay=heart.At(.243f*Sin(15*k*Deg2Rad),0,.243f*Cos(15*k*Deg2Rad),15*k);
            bay.Box(0,.751f,0,.067f,1.499f,.04f,k%3==0?Wave:Marine);
            bay.Box(0,.751f,.022f,.047f,1.483f,.018f,k%3==0?Gilt:"68b6c6");
        }
        for(int f=0;f<6;f++)heart.FlatDisc(V(0,.062f+.296f*f),.288f,.288f,.042f,Cloud,Birch,28);
        heart.Turn(V(0,1.608f),V(90)).Wheel(default,.333f,.067f,.073f,Gilt,36);
        Hinge(4,heart,V(0,.071f,1.126f),.259f);
        var dial=new BookStock("Twelve petals");
        dial.FlatDisc(V(0,.126f,-.149f),.557f,.557f,.093f,Pine,null,36);
        dial.FlatDisc(V(0,.153f,-.149f),.47f,.47f,.025f,Marine,null,36);
        for(int j=0;j<36;j++)
        {
            var at=dial.At(0,.16f,-.149f,10*j);
            at.FlatDisc(V(0,0,.509f),.055f,.055f,.023f,j%3==0?Rose:Jade,null,7);
            if(j%3==0)at.Box(0,.018f,.365f,.032f,.023f,.158f,Cloud);
        }
        dial.Beam(V(0,.197f,-.149f),V(.328f,.199f,.078f),.039f,Gilt);
        dial.Beam(V(0,.207f,-.149f),V(-.19f,.209f,.065f),.045f,Gilt);
        dial.Print(tableaux[4]);
        var tick=new BookStock("The red hand");
        tick.Beam(V(0,0,-.071f),V(0,0,.424f),.023f,Scarlet);
        dialNeedle=tick.Print(tableaux[4]);
        dialNeedle.localPosition=V(0,.229f,-.149f);
        for(int k=-1;k<=1;k+=2)
        {
            var plant=new BookStock("Rosy bank");
            for(int j=0;j<3;j++)
            {
                float x=k*(1.609f+.343f*j),h=.23f+.32f*(j%2)+.297f*j;
                plant.Beam(V(x),V(x,h),.053f,Caramel);
                plant.Disc(V(x,h),.194f+j*.051f,.222f+j*.062f,.083f,j==0?Jade:j==1?Rose:Gilt,null,10);
            }
            Hinge(4,plant,V(0,.053f,-.198f),.286f);
        }
    }
}
