using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ExploreCarriers
{
    const int Ribs = 16, Treads = 24;
    readonly Transform[] ropes = new Transform[Ribs], steps = new Transform[Treads];
    readonly Vector3[] hems = new Vector3[Ribs];
    Transform tower, platform, canopy;
    Mesh dome;
    Vector3[] printed, folded;
    float tread, spread = -1;

    void Parachute(float altitude)
    {
        tower = Group(root, title:"Accordion launch");
        tread = altitude / (Treads - 1);
        for(int i=0;i<Treads;i++)
        {
            Vector3 a=V(-.86f), b=V(.86f);
            var c=b+V(0,0,tread);
            var d=a+V(0,0,tread);
            Card((i&1)==0 ? Shell : Silver, Sky,a,b,c);
            Card((i&1)==0 ? Cream : Sky, Shell,a,c,d);
            paper.Rod(Indigo,a,b,.022f);
            paper.Rod(Sunset,a,d,.022f);
            paper.Rod(Coral,b,c,.022f);
            steps[i]=paper.Bind(tower,"Paper pleat "+i);
        }
        var l=V(-1.16f,0,-1.17f);
        var r=V(1.16f,0,-1.17f);
        var f=V(-1.16f,0,1.17f);
        var g=V(1.16f,0,1.17f);
        Card(Sea,Shell,l,r,g,.087f);
        Card(Indigo,Shell,l,g,f,.087f);
        paper.Rod(Gold,f,g,.035f);
        for(int i=0;i<3;i++)
        {
            var a = V(0,.02f,.78f-i*.34f);
            Card(Cream,Shell,a,a+V(.42f,0,-.34f),a+V(0,0,-.186f));
            Card(Gold,Shell,a,a+V(-.42f,0,-.34f),a+V(0,0,-.186f));
        }
        platform=paper.Bind(tower,"Take-off strip");
        for(int i=0;i<Ribs;i++)
        {
            float angle = i * 2 * PI / Ribs;
            hems[i]=V(Sin(angle)*1.1f,-.56f,Cos(angle)*1.1f);
        }
        for(int i=0;i<Ribs;i++)
        {
            var a=hems[i];
            var b=hems[(i+1)%Ribs];
            var m=(a+b)*.5f+V(0,-.077f);
            var c=a*.64f+V(0,.194f);
            var d=b*.64f+V(0,.194f);
            string fill = i%4==0 ? Coral : i%4==1 ? Cream : i%4==2 ? Sunset : Shell;
            string rim = i%2==0 ? Red : Ochre;
            Card(fill,Shell,V(),c,d,.014f);
            Card(fill,Shell,c,m,d,.014f);
            Card(i%2==0 ? Sunset : Cream,Shell,c,a,m,.014f);
            Card(i%2==0 ? Coral : Shell,Shell,d,m,b,.014f);
            paper.Rod(rim,a,m,.019f);
            paper.Rod(rim,m,b,.019f);
            paper.Rod(Cream,V(),c,.012f);
            paper.Rod(Cream,c,a,.012f);
            paper.Rod(Sea,c,d,.019f);
            if ((i&1)==0) continue;
            Card(Sea,Blue,c*.87f+V(0,.02f),d*.87f+V(0,.02f),(c+d)*.245f+V(0,.022f));
        }
        paper.Sleeve(Coral,Gold,V(0,-.05f),V(0,.064f),.12f,.105f);
        canopy=paper.Bind(root,"Cut-paper canopy",glow:.24f);
        dome=canopy.GetComponent<MeshFilter>().sharedMesh;
        dome.MarkDynamic();
        printed=dome.vertices;
        folded=new Vector3[printed.Length];
        for(int i=0;i<Ribs;i++)
        {
            paper.Rod(i%2==0 ? Shell : Indigo,V(),Vector3.up,.0061f);
            ropes[i]=paper.Bind(root,"Suspension line "+i);
        }
    }

    static Vector3 CloseRib(Vector3 p, float angle)
    {
        float r = Sqrt(p.x*p.x+p.z*p.z);
        if (r<.13f) return p;
        float radius = Max(.067f,r*Cos(angle)+p.y*Sin(angle));
        return V(p.x*radius/r, p.y*Cos(angle)-r*Sin(angle),p.z*radius/r);
    }

    void ShowParachute(ExploreVoyage ride, float time, Quaternion facing, float bank)
    {
        float u=ride.Progress;
        bool raising=ride.Showing && u < 1;
        tower.gameObject.SetActive(raising);
        if(raising)
        {
            tower.SetPositionAndRotation(ride.Base,facing);
            float height = Max(.001f, Min(ride.Position.y,ride.Plan.platform) - ride.Base.y);
            height *= SmoothStep(1,0,InverseLerp(.63f,.99f,u));
            float rise = height/Treads;
            float tilt = Asin(Clamp01(rise/tread))*Rad2Deg;
            float run = Sqrt(Max(0,tread*tread-rise*rise));
            for(int i=0;i<Treads;i++)
            {
                float reverse = (i&1)==0 ? 1 : -1;
                steps[i].localPosition=V(0,i*rise,-reverse*run*.5f);
                steps[i].localRotation=Quaternion.Euler(-tilt,reverse>0?0:180,0);
            }
            platform.localPosition=V(0,height);
        }
        bool visible=ride.Open>.001f;
        canopy.gameObject.SetActive(visible);
        foreach(var rope in ropes)rope.gameObject.SetActive(visible);
        if(!visible)return;
        float angle=(1-ride.Open)*1.084f;
        if(spread!=ride.Open)
        {
            spread=ride.Open;
            for(int i=0;i<printed.Length;i++)folded[i]=CloseRib(printed[i],angle);
            dome.vertices=folded;
            dome.RecalculateNormals();
            dome.RecalculateBounds();
        }
        var rotation=facing*Quaternion.Euler(4+2*Sin(time*1.98f),0,bank+2*Sin(2.7f*time));
        var basePoint=ride.Position+Vector3.up*(.24f*ride.Mounted);
        var peak=basePoint+rotation*V(0,1.58f,-.16f-.19f*(1-ride.Open));
        canopy.SetPositionAndRotation(peak,rotation);
        for(int i=0;i<Ribs;i++)
        {
            var hitch=basePoint+facing*V(Sign(hems[i].x)*.123f,.013f,Sign(hems[i].z)*.076f);
            var line=peak+rotation*CloseRib(hems[i],angle)-hitch;
            ropes[i].SetPositionAndRotation(hitch,Quaternion.FromToRotation(Vector3.up,line));
            ropes[i].localScale=V(1,line.magnitude,1);
        }
    }
}
