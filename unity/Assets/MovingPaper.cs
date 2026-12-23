using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

public sealed partial class Campus
{
    const int Pleats=20,Braces=16;
    float Blade,LinkLength,halfChord,stations;
    readonly Vector2[] clearances=new Vector2[2];
    readonly Transform[] panels=new Transform[Pleats],doors=new Transform[2];
    readonly Transform[,] braces=new Transform[2,Braces];
    readonly float[] charge=new float[2];
    readonly Vector3[] halls=new Vector3[2];
    Vector3 baseLine;
    float opening;
    public float InArena=>Max(charge[0],charge[1]);
    public Vector3 ArenaNear(Vector3 player,out float amount)
    {
        int k=(halls[0]-player).sqrMagnitude<(halls[1]-player).sqrMagnitude?0:1;
        amount=charge[k];
        return halls[k];
    }

    void Track()
    {
        var stadium=Artwork(7);
        var data=CampusAtlas.Current.track;
        Blade=data.DoubleHall?data.blade:.68f;
        LinkLength=data.DoubleHall?data.brace:.409f;
        halfChord=data.DoubleHall?data.chord:4.303f;
        stations=data.DoubleHall?data.stations:10.4f;
        if(LinkLength*Braces<Blade*Pleats*.5f*Cos(32*Deg2Rad))
            throw new System.InvalidOperationException("Roof linkage is too short to unfold");
        roof=stadium.Part("Concertina");
        baseLine=roof.localPosition;
        stamp=stadium.Part("YellowBaton");
        Label(stadium.Part("NorthGate"),StoryText.Get("MovingPaper.001"),0,2.908f,4.673f,.215f,Cream);
        for(int i=0;i<2;i++)
        {
            string name=i==0?"Arena":"Practice";
            doors[i]=stadium.Part(name+"Hinge");
            halls[i]=stadium.Part(name+"Court").position;
            Vector3 axes=i==0?data.primaryRadius:data.secondaryRadius;
            clearances[i]=data.DoubleHall?new Vector2(axes.x,axes.z):
                i==0?new Vector2(4.467f,3.239f):new Vector2(2.577f,2.159f);
            if(data.DoubleHall&&(halls[i]-Sites[7]-(i==0?data.court:data.annex)).sqrMagnitude>.00025f)
                throw new System.InvalidOperationException("Court moved away from its published doors");
            for(int k=0;k<Braces;k++)braces[i,k]=stadium.Part($"Link{i*2-1}_{k}");
        }
        for(int j=0;j<Pleats;j++)panels[j]=stadium.Part($"Pleat{j}");
        OpenRoof(false,1);
    }

    public void GamesHall(Vector3 player,Vector3 friend,float dt)
    {
        for(int i=0;i<2;i++)
        {
            float Amount(Vector3 q)
            {
                var p=q-halls[i];
                float x=p.x/clearances[i].x,z=p.z/clearances[i].y;
                float edge=i==1&&CampusAtlas.Current.track.DoubleHall?
                    Sqrt(Sqrt(x*x*x*x+z*z*z*z)):Sqrt(x*x+z*z);
                return SmoothStep(1,0,InverseLerp(.931f,1.393f,edge));
            }
            float goal=Max(Amount(player),Amount(friend));
            if(charge[i]==goal&&dt<1)continue;
            charge[i]=MoveTowards(charge[i],goal,dt>=1?1:1.69f*dt);
            doors[i].localRotation=Quaternion.Euler(87*SmoothStep(0,1,charge[i]),0,0);
        }
    }

    public void OpenRoof(bool complete,float dt)
    {
        float target=complete?1:0;
        if(dt<1&&opening==target)return;
        opening=MoveTowards(opening,target,dt>=1?1:dt*.72f);
        float x=0;
        for(int j=0;j<Pleats;j+=2)
        {
            float delay=Abs(j-9)*.038f;
            float angle=SmoothStep(78,32,InverseLerp(delay,delay+.65f,opening));
            float dx=Blade*Cos(angle*Deg2Rad),dy=Blade*Sin(angle*Deg2Rad);
            panels[j].localPosition=V(x);
            panels[j].localEulerAngles=V(0,0,angle);
            panels[j+1].localPosition=V(x+dx,dy);
            panels[j+1].localEulerAngles=V(0,0,-angle);
            x+=2*dx;
        }
        roof.localPosition=baseLine-V(x*.5f);
        // Two pinned zigzags, with the same end displacement as the last valley.
        float d=x*.5f/Braces;
        float rise=Sqrt(LinkLength*LinkLength-d*d);
        float beta=Acos(d/LinkLength)*Rad2Deg;
        for(int side=0;side<2;side++)
        {
            int sign=side*2-1;
            for(int k=0;k<Braces;k++)
            {
                var rib=braces[side,k];
                rib.localPosition=V(sign*k*d,-(k%2)*rise);
                rib.localRotation=Quaternion.Euler(0,0,sign*(k%2==0?-beta:beta));
            }
        }
    }

    public bool RoofConnected()
    {
        for(int i=0;i<Pleats;i++)
        {
            var end=panels[i].TransformPoint(V(Blade));
            if(Abs(Vector3.Distance(panels[i].position,end)-Blade)>.001f)return false;
            if(i==Pleats-1)continue;
            var next=panels[i+1];
            if(Vector3.Distance(end,next.position)>.001f)return false;
            float tip=halfChord*Sqrt(1-Pow((i-9)/stations,2));
            if(Vector3.Distance(panels[i].TransformPoint(V(Blade,0,tip)),next.TransformPoint(V(0,0,tip)))>.001f)return false;
        }
        for(int side=0;side<2;side++)
        {
            for(int i=0;i<Braces;i++)
            {
                Vector3 end=braces[side,i].TransformPoint(V((2*side-1)*LinkLength));
                Vector3 next=i<Braces-1?braces[side,i+1].position:side==0?panels[0].position:panels[Pleats-1].TransformPoint(V(Blade));
                if(Vector3.Distance(end,next)>.001f)return false;
            }
        }
        return true;
    }

    public bool PaperFits()
    {
        if(!RoofConnected())return false;
        for(int j=0;j<5;j++)
            if(!birds[j].Joined()||birds[j].smoothed<.99f)return false;
        return Abs(2*roof.localPosition.x+Pleats*Blade*Cos(32*Deg2Rad))<.001f;
    }
}
