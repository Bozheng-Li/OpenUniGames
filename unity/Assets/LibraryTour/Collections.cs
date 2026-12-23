using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ReadingStage
{
    static readonly string[] Spines =
    {
        Marine,Teal,"edc680","af5840","784041","ecdfc1","486b8d","8c3c48","67a392",
        "cc8c4b","f3d88f","505574","f4b08d","6a7854","ac5937","a6c9bf","264056"
    };

    void Shelf(Transform set,BookStock s,float x,float z,int label,int seed,
               float width=2.59f,bool display=false,bool low=false)
    {
        var unit=s.At(x,0,z);
        int levels=low?3:5;
        float height=.456f*levels+.214f;
        unit.Box(0,height/2,0,width,height,.44f,"e1a56d","975934");
        unit.Box(0,height+.027f,0,width+.11f,.086f,.618f,Birch,"bc7742");
        for (int j=-1;j<=1;j+=2) unit.Box(j*(width-.096f)*.5f,height/2,-.26f,.083f,height,.218f,Birch);
        for (int k=0;k<levels;k++)
        {
            float y=.18f+.456f*k;
            unit.Box(0,y,-.26f,width,.052f,.31f,"efb76d","d4945c");
            if(display)
            {
                int count=(int)((width-.128f)/.294f);
                for (int j=0;j<count;j++)
                {
                    var cover=unit.Turn(V(.291f*(j-(count-1)*.5f),y+.207f,-.31f),V(12));
                    int q=(j*7+seed+11*k)%Spines.Length;
                    cover.Box(0,0,0,.263f,.359f,.051f,Spines[q]);
                    cover.Box(-.009f,.091f,-.027f,.181f,.034f,.012f,Cream);
                    cover.Box(-.034f,.038f,-.027f,.141f,.016f,.012f,Cream);
                    if (j%3==0) cover.Disc(V(.012f,-.062f,-.031f),.062f,.062f,.02f,Birch,null,8);
                    else cover.Box(0,-.072f,-.027f,.18f,.09f,.012f,Spines[(q+6)%Spines.Length]);
                }
                unit.Box(0,y+.078f,-.41f,width-.08f,.04f,.038f,Shell);
                continue;
            }
            float left=.12f-width/2;
            int number=0;
            while (left<width/2-.181f)
            {
                int q=(number*7+seed*17+3*k);
                float w=.065f+.011f*(q%5);
                float h=.281f+.014f*((q*3+seed+number)%9);
                float u=left+w/2;
                var dye=Spines[(q+seed+number/4)%Spines.Length];
                unit.Box(u,y+.027f+h/2,-.288f,w,h,.148f,Pearl,dye);
                unit.Box(u,y+.123f,-.372f,w*.76f,.044f,.018f,Pearl);
                if (number%3!=0)
                    unit.Box(u,y+h-.031f,-.372f,w*.826f,.016f,.018f,Birch);
                left+=w+.006f;
                number++;
            }
        }
        if (label<0) return;
        Plate(set,s,Name(label),x,height+.232f,z-.183f,Min(width,Max(1.056f,Name(label).Length*.296f+.432f)),.401f,Accent(page));
    }

    void Printer(Transform set,BookStock s,float x,float z,int label)
    {
        var p=s.At(x,0,z);
        p.Box(0,.579f,0,1.047f,1.16f,.826f,Pearl,"c2d6d5");
        for(int j=0;j<2;j++) p.Box(0,.256f+.246f*j,-.436f,.657f,.029f,.09f,Pewter);
        p.Box(0,.876f,-.377f,.933f,.216f,.14f,Blue);
        p.Box(0,1.204f,.018f,1.107f,.132f,.884f,"eff2ea",Pewter);
        p.Box(-.082f,1.291f,.033f,.643f,.077f,.533f,Cream);
        p.Box(.282f,1.111f,-.414f,.402f,.114f,.146f,Teal);
        for(int j=0;j<3;j++) p.Box(.143f+.079f*j,1.112f,-.492f,.051f,.06f,.028f,Gold);
        Plate(set,s,Name(label),x,1.718f,z+.257f,1.891f,.469f);
        p.Box(0,1.458f,.304f,.06f,.406f,.057f,Marine);
        var paper=new BookStock("Copy tray • "+page);
        paper.Box(0,0,0,.636f,.021f,.712f,Cream);
        for(int k=0;k<4;k++) paper.Box(0,.014f,-.27f+k*.047f,.436f,.011f,.012f,Marine);
        var print=paper.Print(set);
        print.localPosition=V(x,.84f,z-.373f);
        if(page==4)copySheet=print;
    }

    void NewsRack(Transform set,BookStock s,float x,float z)
    {
        var p=s.At(x,0,z);
        for(int k=-1;k<=1;k+=2)
        {
            p.Box(k*.941f,.72f,0,.054f,1.468f,.054f,Pewter);
            p.Box(k*.941f,.074f,0,.13f,.127f,.716f,Marine);
        }
        for(int i=0;i<3;i++)
        {
            var bar=p.At(0,1.367f-i*.259f,-i*.128f);
            bar.Box(0,0,0,1.94f,.052f,.06f,Birch);
            for (int j=-1;j<=1;j++)
            {
                var news=bar.Turn(V(j*.572f,-.25f,-.056f),V(6));
                news.Box(0,0,0,.524f,.539f,.033f,"fff6da");
                news.Box(0,.181f,-.021f,.423f,.066f,.014f,j==0?Ribbon:Marine);
                for(int m=0;m<7;m++)
                    for(int k=-1;k<=1;k+=2)
                        news.Box(.116f*k,.073f-.04f*m,-.022f,.196f,.015f,.012f,Pewter);
            }
        }
        Plate(set,s,Name(31),x,1.618f,z,1.412f,.377f,Plum);
    }

    void Computers(Transform set,BookStock s,BookStock light)
    {
        for(int row=0;row<3;row++)
        {
            float z=7.146f+row*2.553f;
            for(int side=-1;side<=1;side+=2)
            {
                float x=2.612f+side*3.262f;
                var p=s.At(x,0,z);
                p.Box(0,.749f,0,4.411f,.14f,1.1f,"f5d7a3","b77849");
                for (int j=-1;j<=1;j+=2) p.Box(2.013f*j,.364f,0,.139f,.722f,.951f,Pewter);
                for(int j=-1;j<=1;j++)
                {
                    Terminal(p,j*1.329f,.833f,.146f,false,j+row);
                    p.Box(j*1.33f+.48f,.493f,.221f,.226f,.431f,.517f,Marine);
                    light.Box(x+j*1.33f+.477f,.621f,z-.046f,.061f,.033f,.026f,Jade);
                    if ((j+row+side+4)%3!=0)
                        Sitting(set,x+j*1.329f,z-.871f,7+row*2+j+side,180,false);
                }
            }
        }
        Printer(set,s,5.371f,5.211f,15);
        Counter(set,s,-.639f,5.44f,14,8,3.06f);
        var click=new BookStock("Mouse");
        click.FlatDisc(default,.076f,.113f,.049f,Pearl);
        mouseHand=click.Print(set);
        mouseHand.localPosition=V(4.929f,.897f,6.967f);
        for(int k=0;k<2;k++)
        {
            Shelf(set,s,-7.165f+k*2.93f,9.189f,k==0?35:36,9+k);
            Shelf(set,s,-7.165f+k*2.93f,14.37f,48,6+k);
        }
        SeminarTable(set,s,-8.359f,6.666f,8,2);
    }

    void Stacks(Transform set,BookStock s,BookStock light,BookStock metal,int floor)
    {
        if(floor==6) { Computers(set,s,light);return; }
        int[] labels=floor switch
        {
            2=>new[]{49,23,24,49,49,24},
            3=>new[]{25,26,27,28,44,26},
            4=>new[]{29,30,29,30,29,30},
            _=>new[]{51,52,50,16,17,53}
        };
        for(int row=0;row<3;row++)
        {
            for(int j=0;j<2;j++)
            {
                float x=j==0?-.336f:5.656f;
                float z=7.941f+2.831f*row;
                bool covers=floor==4||(floor==5&&row==2&&j==0);
                Shelf(set,s,x,z,labels[row*2+j],j+row*2+floor,2.826f,covers,floor==4);
                Shelf(set,s,x+(j==0?-2.811f:2.811f),z,-1,21+j+floor,2.798f,covers,floor==4);
            }
        }
        SeminarTable(set,s,-6.467f,6.94f,floor+2);
        SeminarTable(set,s,-6.317f,11.47f,floor+7);
        if(floor!=4) SeminarTable(set,s,2.714f,14.678f,floor*3,2);
        if(floor==4)
        {
            NewsRack(set,s,.131f,5.667f);
            Printer(set,s,5.241f,5.806f,43);
            SeminarTable(set,s,2.642f,14.79f,16,3);
        }
        if(floor==5)
        {
            var selected=new BookStock("Reference book");
            selected.Box(0,.171f,0,.128f,.34f,.284f,Shell,Ribbon);
            selected.Box(0,.212f,-.152f,.083f,.041f,.028f,Cream);
            scienceBook=selected.Print(set);
            scienceBook.localPosition=V(.634f,1.127f,7.413f);
        }
        if(floor==3)
        {
            for(int k=-1;k<=1;k++)
                Shelf(set,s,-8.302f+k*2.49f,14.58f,47,k+15,2.43f);
        }
        PlantBox(s,9,5.892f,1.68f);
    }
}
