using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;

internal sealed partial class ReadingStage
{
    Transform dustRoot, starBook;
    readonly Transform[] motes=new Transform[14];

    void Inlay()
    {
        var volume=new BookStock("One star");
        volume.Box(0,0,0,.348f,.424f,.097f,Cloud);
        volume.Box(-.174f,0,0,.041f,.448f,.142f,Marine);
        for(int j=-1;j<=1;j+=2) volume.Box(.007f,0,.056f*j,.383f,.448f,.026f,"1f625d");
        for(int j=-1;j<=1;j+=2) volume.Box(-.17f,.132f*j,0,.061f,.019f,.145f,Gilt);
        volume.Box(.012f,-.14f,-.074f,.187f,.012f,.012f,Gilt);
        volume.Wheel(V(.012f,.026f,-.076f),.105f,.009f,.006f,Gilt,24);
        Starlet(volume,V(.012f,.026f,-.081f),.095f,Cloud);
        volume.Box(.097f,-.227f,-.002f,.044f,.118f,.013f,Scarlet);
        starBook=volume.Print(theatre);
        starBook.gameObject.SetActive(false);
        dustRoot=Group(theatre,title:"Foil from the edge");
        for(int i=0;i<motes.Length;i++)
        {
            var point=new BookStock("Gold flake");
            Starlet(point,V(),1,i%4==0?Cloud:Gilt);
            motes[i]=point.Print(dustRoot,"Gold");
        }
    }

    // Sample the previous positions on the cubic instead of accumulating a trail.
    // This keeps the arc stable when a player reverses or seeks.
    void FollowBookmark(PictureStory.Shot shot,float u,float fov,float angle,float reach)
    {
        dustRoot.gameObject.SetActive(true);
        bool hold=shot.light>.38f;
        int i=0;
        foreach(var flake in motes)
        {
            float wave=i*1.168f;
            float lag=(i+1f)/motes.Length;
            float t=u-.21f*lag;
            Vector3 coord=PictureStory.Shot.At(shot.flight,Max(t,0));
            float size=Max(0,Sin(wave+angle*.751f));
            if(hold)
            {
                coord.x+=(.083f+.019f*Cos(angle*.456f))*Sin(wave+angle*.095f)*1.737f/lens.aspect;
                coord.y+=.298f*Cos(wave+angle*.095f);
            }
            else
            {
                coord.x+=.023f*Sin(angle*.786f+wave);
                coord.y+=.067f*Cos(angle*.273f+wave);
            }
            coord.z*=1.036f;
            flake.position=lens.ViewportToWorldPoint(coord);
            flake.localScale=Vector3.one*(t<0?0:reach*(.007f+.013f*size)*(hold?1:1-lag)*(.3f+.7f*size));
            flake.rotation=lens.transform.rotation*Quaternion.Euler(0,0,wave*173+angle*6);
            i++;
        }
    }

    void SelectVolume(float second)
    {
        bool show=second>=66.83f && second<68.64f;
        starBook.gameObject.SetActive(show);
        if(scienceBook)scienceBook.gameObject.SetActive(!show);
        if(!show)return;
        float u=SmoothStep(0,1,InverseLerp(66.83f,68.44f,second));
        starBook.localPosition=Vector3.Lerp(V(.711f,1.27f,7.408f),V(1.259f,.767f,6.783f),u)
            +V(-.126f,.081f,-.334f)*Sin(u*PI);
        starBook.localRotation=Quaternion.Euler(14*Sin(u*PI),83-91*u,21*u);
    }

    void Handoff(float elapsed,float fov,ref float focus)
    {
        if(elapsed<=0||elapsed>=2.407f)return;
        float rise=SmoothStep(0,1,elapsed/1.018f);
        float depart=SmoothStep(0,1,InverseLerp(1.897f,2.399f,elapsed));
        float dx=.034f*Sin(4*elapsed)+.071f*(1-rise);
        float dy=Lerp(-.34f,.531f,rise)+depart*1.1f+.009f*Sin(5*elapsed);
        flying.gameObject.SetActive(true);
        float depth=3.416f-rise*1.434f-depart*.761f;
        flying.position=lens.ViewportToWorldPoint(V(.5f+dx,dy,depth));
        flying.rotation=lens.transform.rotation*Quaternion.Euler(9*(1-rise),-56*(1-rise)+depart*44,
            23*(1-rise)-4.5f+6*Sin(3*elapsed)-depart*22);
        cord.localRotation=Quaternion.Euler(0,3,Sin(4.9f*elapsed)*19);
        flying.localScale=Vector3.one*depth*Tan(fov*Deg2Rad*.5f)*(.29f+.181f*rise);
        focus=Lerp(focus,depth,rise*(1-depart));
    }
}
