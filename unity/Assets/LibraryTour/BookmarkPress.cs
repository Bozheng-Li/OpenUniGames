using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class ReadingStage
{
    static float MarkX(int i)=>(i-2)*.754f;
    void MakeMarks()
    {
        var strip=new BookStock("Five spaces for a reader");
        strip.Box(0,.068f,LineZ,4.527f,.045f,.795f,"97242e",Plum);
        strip.Box(0,.099f,LineZ,4.489f,.026f,.774f,Scarlet);
        for(int k=-1;k<=1;k+=2)
        {
            strip.Box(0,.117f,LineZ+k*.346f,4.398f,.011f,.016f,Gilt);
            strip.Box(k*2.178f,.117f,LineZ,.019f,.011f,.706f,Gilt);
            for(int n=0;n<4;n++)
                strip.FlatDisc(V(k*2.052f,.127f,LineZ-.133f+.089f*n),.017f,.017f,.011f,Gilt,null,8);
        }
        for(int i=0;i<5;i++)
        {
            float x=MarkX(i);
            strip.FlatDisc(V(x,.122f,LineZ),.297f,.297f,.016f,"842434",null,40);
            strip.Turn(V(x,.129f,LineZ),V(90)).Wheel(default,.307f,.021f,.015f,"ea8c59",40);
            var joint=seals[i]=Group(desk,x,.135f,LineZ,"Impression "+(i+1));
            var pressed=new BookStock("Gilt leaf");
            pressed.FlatDisc(V(),.313f,.313f,.018f,Gilt,Caramel,36);
            pressed.FlatDisc(V(0,.013f),.272f,.272f,.014f,Cloud,null,36);
            pressed.Turn(V(0,.021f),V(90)).Wheel(default,.235f,.014f,.009f,Scarlet,32);
            pressed.Print(joint);
            Printed(joint,story.imprints[i],V(0,.032f),.318f,.318f,"932226");
        }
        strip.Print(desk);
        var block=new BookStock("Turned wooden stamp");
        block.FlatDisc(V(0,.071f),.351f,.351f,.068f,"7e232e",Plum,40);
        block.FlatDisc(V(0,.225f),.387f,.387f,.168f,"b96839","b77946",40);
        block.FlatDisc(V(0,.201f),.397f,.397f,.032f,Gilt,Caramel,40);
        block.FlatDisc(V(0,.29f),.285f,.285f,.068f,"8c4425",null,32);
        block.Beam(V(0,.27f,0),V(0,.796f,0),.29f,"653029",.212f);
        block.FlatDisc(V(0,.593f),.205f,.205f,.091f,Gilt,null,24);
        block.FlatDisc(V(0,.881f),.293f,.293f,.245f,Scarlet,Plum,28);
        block.FlatDisc(V(0,.906f),.249f,.249f,.043f,"fcb04c",null,28);
        block.FlatDisc(V(0,.993f),.106f,.106f,.097f,"9d3932",null,18);
        die=block.Print(desk);
        var sparks=new BookStock("Foil caught in light");
        for(int i=0;i<14;i++)
        {
            float r=.511f+.149f*Sin(17*i);
            var s=sparks.At(0,.157f+.129f*(i%4),0,i*137.5f);
            s.Turn(V(r,0,0),V(7*i,11*i,43*i)).Box(0,0,0,.039f,.146f,.013f,i%3==0?Scarlet:Gilt);
        }
        twinkles=sparks.Print(desk,"Gold");
    }

    Transform Hinge(int n,BookStock paper,Vector3 position,float delay=0)
    {
        var root=Group(tableaux[n],position.x,position.y,position.z,paperLabel(n));
        paper.Print(root);
        folds.Add((n,root,position,delay));
        return root;
    }

    static string paperLabel(int n)=>"Lift "+(n+1);

    void Press(int n,float age,float time)
    {
        float step=time-story.impacts[n];
        for(int i=0;i<5;i++)
        {
            tableaux[i].gameObject.SetActive(n==i);
            bool active=i<n||i==n&&step>=0;
            seals[i].gameObject.SetActive(active);
            if(active)seals[i].localScale=Vector3.one*(1+(i==n?.164f*Sin(16*step)*Exp(-8*step):0));
        }
        foreach(var lift in folds)
        {
            if(lift.spread!=n)continue;
            float speed=n==4?.774f:.67f;
            float p=Clamp01((age-lift.delay)/speed);
            float raised=SmoothStep(0,1,p)+.104f*Sin(PI*p)*p;
            lift.node.localRotation=Quaternion.Euler((1-raised)*-86,0,0);
            lift.node.localPosition=lift.offset+V(0,.057f*Sin(PI*p));
        }
        float turn=Clamp01(age/.5f);
        turningLeaf.gameObject.SetActive(turn<.98f);
        turningLeaf.localRotation=Quaternion.Euler(0,0,176*SmoothStep(0,1,turn));
        die.gameObject.SetActive(step>-.61f && step<.72f);
        float distance=step<0?Min(1,-step/.55f):Min(1,step/.611f);
        float h=step<0?1-Pow(1-distance,1.29f):SmoothStep(0,1,InverseLerp(.186f,1,distance));
        die.localPosition=V(MarkX(n)+.996f*h,.119f+5.65f*h,LineZ+.34f*h);
        die.localEulerAngles=V(0,24*h,-19*h);
        bool shower=step>=0&&step<.73f;
        twinkles.gameObject.SetActive(shower);
        if(shower)
        {
            float a=Clamp01(step/.73f);
            twinkles.localPosition=V(MarkX(n),.145f+Sin(a*PI)*.46f,LineZ);
            twinkles.localEulerAngles=V(0,104*a);
            twinkles.localScale=Vector3.one*(.71f+1.36f*Sin(a*PI*.7f))*(1-SmoothStep(0,1,InverseLerp(.51f,1,a)));
        }
        if(n==3)
        {
            for(int i=0;i<orbits.Length;i++)
                orbits[i].localEulerAngles=V(6+i*10,age*(82-i*9)+i*115,8+i*7);
        }
        if(n==2)
        {
            pressFold.localRotation=Quaternion.Euler(0,-66+56*SmoothStep(0,1,(age-.34f)*1.18f),0);
        }
        if(n==0)
        {
            float pass=SmoothStep(0,1,(age-.43f)*.704f);
            loanSlip.localPosition=V(-.619f+1.26f*pass,.21f+.157f*Sin(PI*pass),-.469f);
            loanSlip.localEulerAngles=V(0,11-23*pass,0);
        }
        if(n==1) cutter.localPosition=V(-1.13f+.724f*age,.012f+.054f*Sin(2.41f*age),-.41f);
        if(n==4)dialNeedle.localRotation=Quaternion.Euler(0,20+age*29,0);
    }
}
