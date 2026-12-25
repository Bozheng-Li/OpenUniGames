using UnityEngine;
using static UnityEngine.Mathf;
using static CutStock;
using static Paper;

// A hinged keepsake opens on the pavement outside the last dining hall during the joint close-up.
internal sealed class LastTable
{
    internal readonly Transform root;
    readonly Transform top,letter,awning;
    readonly Transform[] steam=new Transform[3];
    internal LastTable(ExploreWalkerPaper p,Transform parent)
    {
        root=Group(parent,title:"The third place");
        root.gameObject.SetActive(false);
        for(int s=-1;s<=1;s+=2)
        {
            p.Plank("95482c",Kraft,V(.67f*s,.45f),.07f,.65f,.45f);
            p.Plank("c58d52",Core,V(.67f*s,.055f),.22f,.73f,.049f);
        }
        p.Plank(Kraft,Umber,V(0,.185f),1.38f,.064f,.073f);
        p.Print(root,"Interlocking legs");
        p.Plank("ae6340",Umber,V(),1.87f,.88f,.068f);
        for(int i=-3;i<=3;i++)p.Plank(i%2==0?"f6c16e":"ebaa5b",Kraft,V(0,.014f,i*.122f),1.85f,.117f,.015f);
        for(int i=-1;i<=1;i++)
        {
            var bowl=V(i*.58f,.037f,i==0?.09f:-.073f);
            p.Plank(i==0?Teal:Red,Core,bowl,.498f,.55f,.022f);
            p.Sleeve(Blue,Marine,bowl,bowl+V(0,.042f),.092f,.091f);
            p.Sleeve(Cream,Core,bowl+V(0,.039f),bowl+V(0,.213f),.09f,.198f,1,12);
            p.Sleeve(Marine,Teal,bowl+V(0,.169f),bowl+V(0,.19f),.184f,.196f,1,12);
            p.Sleeve(Orange,Gold,bowl+V(0,.214f),bowl+V(0,.219f),.174f,.174f,1,12);
            p.Rod(Kraft,bowl+V(-.081f,.19f),bowl+V(.103f,.43f,.125f),.009f);
            p.Rod(Umber,bowl+V(-.054f,.19f),bowl+V(.15f,.43f,.125f),.009f);
            for(int n=0;n<5;n++)
            {
                var c=bowl+V(Cos(n*2.4f)*.071f,.222f+n*.002f,Sin(n*2.4f)*.083f);
                p.PoolRing(Cream,c,.071f,.031f,.009f,0,PI*1.75f,12);
                p.Blade(c,c+V(.057f,.047f,.029f),V(.028f,0,-.026f),V(0,.021f),Leaf,Lime);
            }
        }
        top=p.Print(root,"Canteen counter",V(0,.524f));
        for(int i=0;i<3;i++)
        {
            for(int j=0;j<6;j++)
            {
                Vector3 Point(int k)=>V(.047f*Sin(k*1.14f+i),k*.073f,0);
                p.Fold(Cream,Point(j),Point(j+1),Point(j+1)+V(.022f),Point(j)+V(.022f));
            }
            steam[i]=p.Print(top,"Folded steam",V((i-1)*.58f,.273f,i==1?.09f:-.073f),"Tracing");
        }
        p.Panel(Cream,Kraft,V(0,0,.014f),V(-.236f),V(.236f),V(.236f,.257f),V(-.236f,.257f));
        p.Fold("f4c68c",V(-.234f,.258f,-.006f),V(0,.092f,-.009f),V(.234f,.258f,-.006f));
        p.Seal(Red,Umber,V(0,.11f,-.019f),.049f,.047f,.014f,10);
        letter=p.Print(top,"An unused seat",V(0,.02f,-.41f));
        for(int side=-1;side<=1;side+=2)
        {
            var foot=V(side*1.78f,0,.54f);
            p.Rod(Umber,foot,foot+V(0,1.89f),.035f);
            p.Sleeve(Teal,Blue,foot,foot+V(0,.27f),.142f,.084f,1,8);
            var bell=foot+V(0,1.22f);
            p.Sleeve(Red,Ember,bell,bell+V(0,.41f),.206f,.217f,1,10);
            for(int n=0;n<2;n++)p.Sleeve(Blue,Gold,bell+V(0,n*.41f),bell+V(0,n*.41f+.035f),.219f,.212f,1,10);
            p.Rod(Gold,bell+V(0,-.14f),bell+V(0,.61f),.009f);
        }
        for(int i=0;i<22;i++)
        {
            float x=-1.78f+i*3.56f/21;
            var peak=V(x,1.65f+.21f*x*x/3.18f,.54f);
            var bottom=peak+V(0,-.132f);
            p.Fold(i%2==0?Red:Gold,peak-V(.072f),peak+V(.072f),bottom);
            if(i>0)p.Rod(Umber,peak,peak-V(.17f,.021f*x),.009f);
        }
        awning=p.Print(root,"Paper pennants");
    }
    internal void Reveal(Vector3 centre,float t,float time)
    {
        root.gameObject.SetActive(true);
        root.position=centre;
        top.localRotation=Quaternion.Euler(-65*SmoothStep(1,0,t*3),0,0);
        letter.localRotation=Quaternion.Euler(84*SmoothStep(1,0,(t-.33f)*3),0,0);
        awning.localRotation=Quaternion.Euler(74*SmoothStep(1,0,t*2.5f),0,0);
        for(int i=0;i<steam.Length;i++)steam[i].localRotation=Quaternion.Euler(0,0,12*Sin(time*2+i*2));
    }
}
