using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public sealed partial class Campus
{
    Transform readingCover,upright;
    Transform[] pagesOfSnow;
    float arrival,driftOfSnow;
    bool rearHinge;
    Vector3 homeAxis;
    public bool FromNorth=>rearHinge;
    public static float SnowTop=>.187f+CampusScale.Read.snowRise[3];

    void Books()
    {
        var hall=Artwork(10);
        library=hall.transform;
        readingCover=hall.Part("ReadingCover");
        hall.Find("UpperFold",out upright);
        homeAxis=readingCover.localPosition;
        var mark=hall.Part("WestEnd");
        for(int i=0;i<3;i++)
            Label(mark,Names[10][i].ToString(),0,7.104f-i*1.19f,-.682f,.883f,Blue);
        pagesOfSnow=new Transform[hall.Find("SnowFold6",out _)?CampusScale.Read.snowRise.Length:6];
        for(int i=0;i<pagesOfSnow.Length;i++)pagesOfSnow[i]=hall.Part($"SnowFold{i}");
    }

    public void ReadingRoom(Vector3 player,bool snow,float dt)
    {
        var q=library.InverseTransformPoint(player);
        if(arrival<.001f&&Abs(q.z)>2.614f)rearHinge=q.z>0;
        float zEdge=rearHinge?4.53f:4.29f;
        float outside=Max(Abs(q.x)-6.59f,Max(q.z-zEdge,-q.z-3.574f));
        float amount=SmoothStep(1,0,InverseLerp(-.313f,.502f,outside));
        arrival=MoveTowards(arrival,amount,dt>=1?1:dt*1.61f);
        var pivot=rearHinge?V(0,homeAxis.y,-4.131f):homeAxis;
        var tilt=Quaternion.Euler((rearHinge?-91:91)*SmoothStep(0,1,arrival),0,0);
        readingCover.localPosition=pivot+tilt*(homeAxis-pivot);
        readingCover.localRotation=tilt;
        if(upright)upright.localRotation=Quaternion.Inverse(tilt);
        float older=driftOfSnow;
        driftOfSnow=MoveTowards(older,snow?1:0,dt>=1?1:dt*.738f);
        if(dt<1&&driftOfSnow==older)return;
        for(int j=0;j<pagesOfSnow.Length;j++)
        {
            var leaf=pagesOfSnow[j];
            float delay=j*.54f/(pagesOfSnow.Length-1);
            float t=SmoothStep(0,1,InverseLerp(delay,delay+.454f,driftOfSnow));
            leaf.localRotation=Quaternion.Euler((t-1)*93,0,0);
            leaf.localPosition=V(0,.155f-.615f*(1-t),-CampusScale.Read.snowOrigin-j*CampusScale.Read.snowTread);
            leaf.gameObject.SetActive(t>.009f);
        }
    }
}
