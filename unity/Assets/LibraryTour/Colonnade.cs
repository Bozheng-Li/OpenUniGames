using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class ReadingStage
{
    const float Radius = 21.8f, ArcCentre = -8.6f, Bay = 5.9f;
    const float Arcade = 3.52f, Storey = 2.59f, Roof = Arcade+4*Storey;

    void Plaza(Transform set)
    {
        night = Group(set,title:"Night lanterns");
        day = Group(set,title:"Sunlit leaves");
        var stone = new BookStock("Pearl • court and colonnade");
        var glass = new BookStock("Sky reflections");
        var lamps = new BookStock("Lit panes");
        var brass = new BookStock("Brass • clock and fins");
        for (int j = -10; j < 10; ++j)
        {
            float angle = (j+.5f)*Bay;
            BookStock BayAt(BookStock stock) => stock.At(Radius*Sin(angle*Deg2Rad),0,
                                                     ArcCentre + Radius*Cos(angle*Deg2Rad),angle);
            BuildBay(BayAt(stone),BayAt(glass),BayAt(lamps),BayAt(brass),j);
        }
        Cylinder(stone.At(0,0,12.6f),glass.At(0,0,12.6f),brass.At(0,0,12.6f));
        EndWall(set,stone,glass,brass,-1);
        EndWall(set,stone,glass,brass,1);
        CampusMuseum(set,stone,glass,brass);
        Courtyard(set,stone,brass,lamps);
        Garden(set,stone,glass,lamps,brass);
        stone.Print(set);
        glass.Print(set,"Window");
        lamps.Print(set,"Lamplight");
        brass.Print(set,"Gold");
    }

    static void BuildBay(BookStock s,BookStock g,BookStock lamps,BookStock gold,int i)
    {
        float width = 2*Radius*Tan(.5f*Bay*Deg2Rad);
        s.Box(0,Roof*.5f,3.98f,width+1.2f,Roof,7.6f,Pearl,"e4d6c0");
        s.Box(0,Roof+.04f,4,width+1.2f,.11f,7.66f,"bea787");
        s.Box(0,Roof+.18f,.11f,width+.04f,.43f,.43f,Cream,Pearl);
        s.Box(0,Roof+.28f,.12f,width+.085f,.09f,.65f,Cream);
        gold.Box(0,Roof+.16f,-.146f,width+.018f,.046f,.04f,Birch);
        s.Box(0,Roof+.08f,7.7f,width+1.14f,.24f,.2f,Pearl);
        if ((i+1)%4==0)
        {
            s.Box(0,Roof+.31f,5.7f,1.98f,.59f,1.07f,Pearl,Shell);
            for (int a=-2;a<=2;a++) s.Box(.36f*a,Roof+.64f,5.7f,.23f,.09f,.92f,Pewter);
        }
        for (int floor = 0; floor < 4; ++floor)
        {
            float foot = Arcade+floor*Storey;
            s.Box(0,foot-.29f,.01f,width+.052f,.79f,.61f,Cream,"f7f3e8");
            s.Box(0,foot-.63f,-.27f,width+.045f,.085f,.12f,"d8bb9b");
            s.Box(0,foot+.089f,-.03f,width+.065f,.085f,.7f,Cream);
            s.Box(0,foot+.99f,.1f,width+.035f,1.82f,.27f,Marine);
            s.Box(-width*.5f,foot+.99f,-.014f,.19f,1.91f,.27f,Shell,Pearl);
            for (int pane = 0; pane < 3; ++pane)
            {
                float x = (pane-1)*.681f;
                bool lit = (i*23+floor*11+pane+1000)%9 != 0;
                var surface = lit ? g : s;
                string color = (i+floor+pane)%5 == 0 ? "477c8b" : floor>1?"37627a":"264f63";
                surface.Box(x,foot+.97f,-.046f,.613f,1.59f,.034f,color);
                surface.Box(x,foot+1.604f,-.071f,.617f,.29f,.028f,"528393");
                s.Box(x,foot+1.422f,-.095f,.669f,.052f,.065f,Blue);
                if ((pane+floor+i)%4==0)
                    s.Box(x-.21f,foot+.81f,-.073f,.116f,1.21f,.02f,"759da3");
                if ((pane+floor+i)%7==0)
                    s.Tri(V(x-.29f,foot+.21f,-.086f),V(x+.295f,foot+1.11f,-.086f),V(x+.295f,foot+.2f,-.086f),"456e79");
            }
        }
        // Deep, sheltered first storey.
        s.Box(0,1.44f,.103f,width+.012f,2.98f,.14f,Marine);
        for (int j=0; j<3; j++)
        {
            float x = (j-1)*.726f;
            g.Box(x,1.32f,.007f,.665f,2.29f,.075f,"73a7a7");
            g.Box(x,2.655f,.007f,.67f,.302f,.075f,"93babe");
            s.Box(x,.25f,-.047f,.65f,.04f,.04f,Cream);
            if (j==1) gold.Box(x+.227f,1.23f,-.085f,.052f,.54f,.063f,Birch);
        }
        s.Box(0,2.85f,-.74f,width,.22f,1.75f,Pearl,Shell);
        lamps.Box(0,2.734f,-.92f,.87f,.069f,.33f,Cream);
        if (i%2==0)
        {
            s.Box(-1.035f,1.34f,-1.18f,.42f,2.9f,.43f,Cream,Pearl);
            s.Box(-1.035f,.196f,-1.18f,.54f,.393f,.54f,Marine,Pewter);
            s.Box(-1.035f,2.666f,-1.18f,.55f,.22f,.55f,Shell,Pearl);
            gold.Box(-1.035f,2.543f,-1.18f,.49f,.046f,.49f,Shell);
        }
        if (i==2 || i==-3)
        {
            s.Box(0,.056f,-1.55f,2.75f,.102f,3.21f,Ribbon,Plum);
            for (int k=-1;k<=1;k+=2) gold.Box(k*1.23f,.12f,-1.55f,.055f,.024f,3.16f,Gold);
        }
    }

    static void Cylinder(BookStock s,BookStock g,BookStock gold)
    {
        const float r = 2.31f;
        const int count = 32;
        s.FlatDisc(V(0,Roof+.164f),r+.03f,r+.03f,.21f,Pewter,null,count);
        s.FlatDisc(V(0,Roof-.06f),r,r,Roof,Marine,null,count);
        for (int i=0;i<count;i++)
        {
            float a=360f*i/count;
            var at=V(-Sin(a*Deg2Rad)*r,0,-Cos(a*Deg2Rad)*r);
            var panel=g.Turn(at,V(0,a));
            var bars=s.Turn(at,V(0,a));
            bars.Box(-.226f,Roof*.5f,-.026f,.033f,Roof,.073f,Blue);
            for (int f=0;f<5;f++)
            {
                float floor = f==0? 0 : Arcade+(f-1)*Storey;
                float h = f==0? Arcade : Storey;
                string c = (i%12) switch
                {
                    0 or 1 or 2 => f>=3?"a5d4dd":"7baeb9",
                    3 or 8 or 9 => "69a0aa",
                    _ => f>=3?"5596ae":"448396"
                };
                panel.Box(0,floor+h*.5f,-.015f,.43f,h-.05f,.045f,c);
                bars.Box(0,floor+h*.66f,-.059f,.46f,.049f,.046f,"345867");
                if ((i+f*3)%7==0) bars.Beam(V(-.196f,floor+.26f,-.044f),
                                         V(.19f,floor+h*.61f,-.044f),.033f,"c4e2df");
            }
            if (i%3==0) bars.Box(0,Roof+.56f,0,.079f,1.02f,.09f,Pewter);
        }
        for (int j=0;j<=5;j++)
        {
            float level=j==0 ? .25f : Arcade+(j-1)*Storey;
            s.FlatDisc(V(0,level),2.425f,2.425f,j==0?.25f:.144f,Pearl,Shell,count);
            gold.FlatDisc(V(0,level+.03f),2.446f,2.446f,.048f,Cream,null,count);
        }
        s.Turn(V(0,Roof+1.092f),V(90)).Wheel(default,2.83f,.61f,.28f,Cream,count);
        gold.Turn(V(0,Roof+.858f),V(90)).Wheel(default,2.851f,.18f,.079f,Birch,count);
    }

    void EndWall(Transform set,BookStock s,BookStock glass,BookStock gold,int side)
    {
        float x=side*20.58f;
        float a=side*13;
        var wall=s.At(x,0,1.41f,a);
        var trim=gold.At(x,0,1.41f,a);
        var pane=glass.At(x,0,1.41f,a);
        wall.Box(0,Roof/2,6.36f,5.45f,Roof,12.51f,Pearl,"ded3c2");
        wall.Box(-side*2.19f,Roof/2,2.6f,1.61f,Roof,4.91f,Pearl,"d7c6b3");
        wall.Box(0,Roof+.11f,6.32f,5.59f,.29f,12.87f,Cream,Pearl);
        wall.Box(.02f,Roof/2,-.072f,5.54f,Roof,.12f,"d2c3b0");
        string[] pattern={"ece7d9","f3ecdf","f1e7d4","f5f1e9","ede7dc"};
        for (int j=0;j<16;j++)
            for (int k=0;k<6;k++)
                wall.Box((k-2.5f)*.921f,(j+.5f)*Roof/16,-.115f,.907f,Roof/16-.017f,.127f,pattern[(j*j+k*43)%5]);
        wall.Box(side*2.171f,6.94f,-.213f,.47f,13.51f,.16f,Blue);
        for (int j=0;j<5;j++)
        {
            pane.Box(side*2.171f,1.51f+j*2.693f,-.322f,.341f,2.386f,.073f,"51768a");
            wall.Box(side*2.171f,1.86f+j*2.693f,-.373f,.356f,.058f,.034f,Marine);
            wall.Box(side*2.782f,1.46f+j*2.647f,5.82f,.26f,1.93f,8.93f,Blue);
            for (int l=0;l<9;l++)
                pane.Box(side*2.951f,1.46f+j*2.647f,1.895f+l*.977f,.136f,1.69f,.831f,"538898");
        }
        wall.Box(0,.31f,-.223f,5.59f,.62f,.31f,Pewter);
        trim.Box(0,.657f,-.227f,5.61f,.057f,.313f,Birch);
        if (side>0) return;
        var support=Group(set,x,0,1.41f,"West wall");
        support.localEulerAngles=V(0,a);
        string name=Name(0);
        for (int j=0;j<3;++j)
        {
            float y=9.785f-j*2.08f;
            Type(support,name[j].ToString(),V(.267f,y-.045f,-.19f),1.71f,1.95f,"b3a18d");
            Type(support,name[j].ToString(),V(.224f,y,-.233f),1.71f,1.95f,"152635");
        }
        trim.Disc(V(.24f,12.01f,-.253f),.94f,.94f,.073f,Birch,null,36);
        wall.Disc(V(.24f,12.01f,-.281f),.865f,.865f,.068f,Cream,null,36);
        for(int leafIndex=-1;leafIndex<=1;leafIndex+=2)
            trim.Box(.24f+leafIndex*.29f,12.01f,-.34f,.51f,.66f,.07f,Blue);
        trim.Box(.24f,11.96f,-.37f,.052f,.71f,.05f,Gold);
    }

    void CampusMuseum(Transform set,BookStock s,BookStock g,BookStock gold)
    {
        var wall=s.At(15.86f,0,4.56f,47);
        var trim=gold.At(15.86f,0,4.56f,47);
        var sign=Group(set,15.86f,0,4.56f,"Museum • letters only");
        sign.localEulerAngles=V(0,47);
        wall.Box(0,1.55f,1.19f,7.57f,3.13f,2.4f,Pearl,"d9ccbf");
        wall.Box(0,3.16f,1.12f,7.69f,.23f,2.98f,Cream);
        for (int i=-4;i<=4;i++)
            wall.Box(.79f*i,1.55f,-.032f,.774f,2.9f,.068f,"f2e7d1");
        Type(sign,Name(1),V(-.39f,2.35f,-.105f),3.22f,1.07f,Blue);
        trim.Box(-.39f,1.79f,-.093f,2.9f,.046f,.043f,Birch);
        for (int i=0;i<8;i++)
        {
            float x=-3.96f+i*.944f,y=.102f+i*.135f;
            wall.Box(x,y*.5f,-1.36f,.948f,y,2.54f,"e7d9bf","c4ad90");
            wall.Box(x,y+.073f,-2.61f,.95f,.204f,.244f,Cream,Shell);
            wall.Box(x,y+.52f,-2.616f,.061f,.8f,.061f,Pewter);
        }
        wall.Beam(V(-4.4f,.777f,-2.614f),V(3.11f,1.85f,-2.614f),.102f,Marine);
        var entrance=s.At(5.05f,0,10.985f,14);
        entrance.Box(0,2.61f,0,4.25f,.45f,.71f,Marine);
        entrance.Box(0,2.87f,0,4.64f,.099f,.99f,Cream);
        for (int j=-1;j<=1;j+=2)
        {
            entrance.Box(j*1.99f,1.25f,0,.151f,2.5f,.32f,Marine);
            entrance.Box(j*1.99f,2.16f,-.16f,.25f,.47f,.24f,Gold,Ribbon);
        }
    }
}
