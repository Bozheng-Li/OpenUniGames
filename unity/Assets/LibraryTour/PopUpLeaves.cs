using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    Transform loanSlip, cutter, pressFold, dialNeedle;
    readonly Transform[] orbits=new Transform[3];

    static void TinyVolume(BookStock s,Vector3 at,float w,float h,float depth,string color)
    {
        var p=s.Turn(at,default);
        p.Box(0,h*.5f,0,w,h,depth,color);
        p.Box(.018f,h*.5f,-.016f,w,h*.657f,depth,Pearl);
        p.Box(-w*.43f,h*.5f,-.034f,.127f*w,h*.964f,depth*.978f,color);
        p.Box(-w*.43f,h*.5f,-depth*.5f-.039f,.048f*w,h*.776f,.024f,Gilt);
        p.Box(.046f,h+.003f,-.027f,.491f*w,.015f,.275f*depth,Cloud);
        p.Box(.046f,h+.017f,-.027f,.32f*w,.015f,.038f*depth,color);
    }

    void FirstLoan()
    {
        var shop=new BookStock("Circulation carousel");
        shop.Box(0,.865f,0,3.877f,1.715f,.18f,Marine);
        for(int k=0;k<3;k++)
        {
            float baseY=.053f+k*.497f;
            for(int j=0;j<22;j++)
            {
                float x=(j-10.5f)*.164f;
                if(Abs(x)<.607f && k<2) continue;
                float h=.321f+.103f*Sin(j*7+k*3.51f);
                var ink=Shirts[(k*3+j)%Shirts.Length];
                shop.Box(x,baseY+h*.5f,-.17f,.137f,h,.183f,ink);
                shop.Box(x,baseY+.077f,-.26f,.094f,.031f,.014f,Cloud);
            }
            shop.Box(0,baseY+.488f,-.17f,3.821f,.056f,.246f,Birch);
        }
        shop.Box(0,1.72f,-.148f,4.068f,.166f,.36f,Caramel);
        shop.Box(0,1.819f,-.162f,1.765f,.398f,.442f,Scarlet);
        var sign=Hinge(0,shop,V(0,.051f,.982f),.106f);
        Type(sign,Name(8),V(0,1.825f,-.405f),1.438f,.28f,Cloud);
        var books=new BookStock("A pair of waiting readers");
        for(int k=-1;k<=1;k+=2)
        {
            for(int i=0;i<3;i++)
            {
                var at=books.At(k*(1.393f+.033f*i),i*.222f,0,11*k*(i-1));
                TinyVolume(at,V(),1.236f-.145f*i,.221f,.8f,k>0?Shirts[2+i]:Shirts[5-i]);
            }
        }
        Hinge(0,books,V(0,.058f,.118f),.18f);
        var pass=new BookStock("The returned volume");
        TinyVolume(pass,default,.826f,.154f,.6f,Teal);
        pass.Box(.198f,.06f,-.378f,.089f,.023f,.195f,Ribbon);
        loanSlip=pass.Print(tableaux[0]);
    }

    void MoonPoem()
    {
        var distant=new BookStock("Indigo ink");
        distant.Disc(V(.578f,1.096f),1.223f,1.223f,.097f,"235573",Marine,48);
        distant.Disc(V(.724f,1.721f,-.076f),.421f,.421f,.053f,"ffe7a3",Birch,40);
        for(int i=0;i<18;i++)
        {
            float x=.633f+Sin(i*9.64f)*.93f,y=1.345f+.573f*Cos(i*41.8f);
            if(Abs(x-.724f)<.469f && y>1.208f) continue;
            Starlet(distant,V(x,y,-.085f),.031f+(i%3)*.011f,Gilt);
        }
        distant.Box(-1.25f,.897f,-.147f,1.263f,1.768f,.096f,"f5dfac");
        distant.Box(-1.25f,1.809f,-.184f,1.473f,.107f,.173f,SaddleInk);
        distant.Box(-1.25f,.078f,-.187f,1.473f,.102f,.173f,SaddleInk);
        distant.Box(-1.65f,.317f,-.204f,.173f,.196f,.011f,Scarlet);
        var scroll=Hinge(1,distant,V(0,.056f,1.138f),.026f);
        for(int i=0;i<10;i++)
            Type(scroll,story.poem[i].ToString(),V(i<5?-1.046f:-1.453f,1.555f-(i%5)*.276f,-.212f),.239f,.237f,Blue);
        for(int n=0;n<3;n++)
        {
            var ridges=new BookStock("Mountain silhouettes");
            var ink=n==0?"579b99":n==1?"236d73":"164656";
            for(int i=0;i<6;i++)
            {
                float x=(i-2.5f)*.658f+.12f*n;
                float peak=.439f+.553f*Abs(Sin(3.831f*i+n))-.176f*n;
                if(x<-.6f)peak*=.34f;
                ridges.Panel(V(x-.6f,0,.015f*i),V(x-.156f,peak,.015f*i),
                    V(x+.153f,peak*.78f,.015f*i),V(x+.643f,0,.015f*i),V(0,0,.059f),ink,Lake);
            }
            Hinge(1,ridges,V(0,.048f,.851f-n*.366f),.123f+n*.106f);
        }
        var water=new BookStock("Ink Lake");
        for(int j=0;j<12;j++)water.Box(.314f*Sin(13*j),.057f,-.698f+.064f*j,3.335f+.763f*Cos(4*j),.019f,.047f,
            j%3==1?Gilt:j%2==0?"449994":"68b5ad");
        water.Print(tableaux[1]);
        var boat=new BookStock("Sail");
        boat.Panel(V(-.489f,.247f),V(.451f,.247f),V(.256f,.079f),V(-.253f,.079f),V(0,0,.142f),Scarlet,Plum);
        boat.Beam(V(0,.241f),V(0,.956f),.023f,SaddleInk);
        boat.Tri(V(-.013f,.914f),V(-.395f,.312f),V(-.01f,.31f),Cloud);
        boat.Tri(V(.014f,.751f),V(.015f,.31f),V(.29f,.31f),Gilt);
        cutter=boat.Print(tableaux[1]);
    }

    void NewsFlash()
    {
        var paper=new BookStock("The campus paper");
        void Column(BookStock s,float x,float center,int lines,float width)
        {
            for(int j=0;j<lines;j++)
                s.Box(x,center-j*.063f,-.096f,width*(j%5==4?.74f:1),.023f,.013f,j%4==1?Lake:"7c726a");
        }
        paper.Box(0,1,0,2.244f,1.968f,.143f,"ffedc7","b07c4d");
        paper.Box(0,1.471f,-.084f,2.071f,.023f,.015f,Scarlet);
        paper.Box(0,1.423f,-.083f,2.071f,.013f,.015f,Lake);
        paper.Box(.317f,.917f,-.078f,1.406f,.826f,.021f,Marine);
        paper.Disc(V(.717f,1.119f,-.133f),.149f,.149f,.013f,Gilt,null,20);
        for(int i=-2;i<=2;i++)
        {
            var house=paper.At(.298f+i*.249f,.54f,-.144f);
            house.Box(0,.202f,0,.223f,.42f,.065f,"c18752");
            for(int j=0;j<3;j++)house.Box(0,.101f+.112f*j,-.047f,.19f,.068f,.016f,"ffe9ac");
        }
        Column(paper,-.733f,1.297f,13,.508f);
        for(int k=-1;k<=1;k++)Column(paper,k*.706f,.419f,5,.604f);
        var panel=Hinge(2,paper,V(-.573f,.052f,.43f),.047f);
        Type(panel,story.paper,V(-.563f,1.721f,-.113f),.81f,.359f,"ad392d");
        Type(panel,story.date,V(.564f,1.727f,-.113f),.919f,.197f,Blue);
        var wing=new BookStock("Fold out");
        wing.Box(.78f,.964f,.008f,1.557f,1.917f,.089f,Cloud,"d2a872");
        for(int k=0;k<3;k++)
        {
            wing.Box(.756f,1.764f-.58f*k,-.067f,1.249f,.089f,.024f,k==1?Scarlet:Lake);
            Column(wing,.746f,1.604f-.58f*k,6,1.232f);
        }
        pressFold=wing.Print(panel);
        pressFold.localPosition=V(1.129f,0,0);
        var reels=new BookStock("Bound back issues");
        for(int k=0;k<4;k++)
            TinyVolume(reels.At(1.34f-.061f*k,k*.13f,0,10-k*7),V(),1.523f-k*.08f,.128f,.622f,k%2==0?Plum:Marine);
        Hinge(2,reels,V(0,.052f,-.38f),.17f);
    }

    void Planetarium()
    {
        var cosmos=new BookStock("Folding midnight chart");
        cosmos.Disc(V(0,1.188f),1.339f,1.339f,.103f,NightInk,Marine,64);
        cosmos.Wheel(V(0,1.188f,-.028f),1.278f,.025f,.018f,Gilt,64);
        for(int j=0;j<39;j++)
        {
            float r=Sqrt(j/40f)*1.144f;
            Starlet(cosmos,V(r*Cos(2.39996f*j),1.188f+r*Sin(2.39996f*j),-.031f),.024f+.012f*(j%4),Cloud);
        }
        Hinge(3,cosmos,V(0,.08f,1.11f));
        var basePlate=new BookStock("Brass pedestal");
        basePlate.FlatDisc(V(0,.126f),.63f,.63f,.112f,Marine,null,32);
        basePlate.FlatDisc(V(0,.206f),.52f,.52f,.084f,Gilt,null,32);
        basePlate.Beam(V(0,.226f),V(0,1.042f),.073f,Caramel);
        basePlate.Disc(V(0,1.109f,-.158f),.369f,.369f,.223f,"f6b332","da6034",32);
        basePlate.Wheel(V(0,1.109f,-.188f),.417f,.021f,.036f,Cloud,36);
        for(int j=0;j<14;j++)
            basePlate.Turn(V(0,1.109f,-.19f),V(0,0,j*360f/14)).Beam(V(0,.457f),V(0,.522f+j%2*.051f),.018f,Gilt);
        var axis=Hinge(3,basePlate,V(0,.076f,.103f),.115f);
        for(int i=0;i<orbits.Length;i++)
        {
            var circle=new BookStock("Planet "+i);
            float r=.791f+i*.475f, radius=i==1?.229f:.143f;
            circle.Turn(default,V(90)).Wheel(default,r,.019f,.014f,Gilt,64);
            circle.FlatDisc(V(r,.063f,0),radius,radius,.157f,i==1?Wave:i==0?Scarlet:Rose,Marine,18);
            circle.FlatDisc(V(r,.127f,0),radius*.704f,radius*.704f,.068f,i==1?Jade:Gilt,null,18);
            circle.FlatDisc(V(r,-.09f,0),radius*.739f,radius*.739f,.049f,i==1?Jade:Ribbon,null,18);
            if(i==1)circle.Turn(V(r,0),V(68)).Wheel(default,.361f,.042f,.029f,Cloud,32);
            orbits[i]=circle.Print(axis,"Gold");
            orbits[i].localPosition=V(0,.933f,.328f);
        }
        for(int k=-1;k<=1;k+=2)
        {
            var pop=new BookStock("Paper stars");
            for(int j=0;j<4;j++)
            {
                float x=k*(1.382f+.201f*j), h=.632f+1.026f*Abs(Cos(j*1.577f+k*.9f));
                pop.Beam(V(x,0),V(x,h),.012f,Caramel);
                Starlet(pop,V(x,h,-.013f),.116f+(j%2)*.061f,Gilt);
            }
            Hinge(3,pop,V(0,.05f,.68f),.234f);
        }
    }
}
