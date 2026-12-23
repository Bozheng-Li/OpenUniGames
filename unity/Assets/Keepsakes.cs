using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;

public partial class Letter {
    static int[] Stops => Atlas.shards;

    static readonly System.Lazy<string[]> cachedTitles = new(() => new string[] {StoryText.Get("Keepsakes.001"),StoryText.Get("Keepsakes.002"),StoryText.Get("Keepsakes.003"),StoryText.Get("Keepsakes.004")});
    static string[] Titles => cachedTitles.Value;
    static readonly System.Lazy<string[]> cachedClues = new(() => new string[] {StoryText.Get("Keepsakes.005"),StoryText.Get("Keepsakes.006"),StoryText.Get("Keepsakes.007"),StoryText.Get("Keepsakes.008")});
    static string[] Clues => cachedClues.Value;
    static readonly System.Lazy<string[]> cachedMargins = new(() => new string[] {
        StoryText.Get("Keepsakes.009"),
        StoryText.Get("Keepsakes.010"),
        StoryText.Get("Keepsakes.011"),
        StoryText.Get("Keepsakes.012")
    });
    static string[] Margins => cachedMargins.Value;
    readonly Transform[] notes = new Transform[4];
    Transform album,cover,pop;
    int openedCard=-1,nearCard=-1,clue=-1;
    float reveal;
    bool fromMap,pulling;
    Vector3 NotePoint(int i)=>Sites[Stops[i]]+Atlas.site[Stops[i]].letter;
    bool Found(int i)=>(mail.keepsakes&(1<<i))!=0;
    void SetKeepsakes(){
        for(int i=0;i<4;i++){
            Vector3 p=Atlas.site[Stops[i]].letter;var a=notes[i]=Group(campus.land[Stops[i]],p.x,1,p.z,"Keepsake "+i);
            Box(a,0,0,0,.68f,.45f,.05f,Cream);
            Cut(a,0,0,-.035f,Season[i],-.34f,.225f,.34f,.225f,0,-.084f);
            Oval(a,0,0,-.048f,.074f,.074f,Red);
            Box(a,.25f,.23f,0,.09f,.21f,.024f,Red);
        }
    }
    void ShowKeepsakes(float t){
        nearCard=-1;
        for(int i=0;i<4;i++){
            bool show=!paired&&!Found(i)&&!title&&edit==null&&mail.bridges>=Stops[i];
            notes[i].gameObject.SetActive(show);
            if(!show)continue;
            notes[i].rotation=cam.transform.rotation*Quaternion.Euler(0,0,6*Sin(2*t));
            var place=NotePoint(i);
            float near=SmoothStep(1,0,InverseLerp(.37f,1.719f,Gap(P,place)));
            notes[i].position=place+V(0,1.23f+.089f*Sin(t*3+i))+(cam.transform.up*1.073f+cam.transform.right*.406f)*near;
            if(Gap(P,NotePoint(i))<1.22f&&ride<=0&&slip<=0&&ring<0&&choice<0)nearCard=i;
        }
        if(openedCard<0)return;
        cover.localRotation=Quaternion.Euler(0,178*(1-reveal),0);
        pop.localScale=Vector3.one;
        pop.gameObject.SetActive(reveal>.35f);
        pop.localEulerAngles=V(88*(1-reveal));
    }
    void OpenCard(int i,bool archive){
        path.Clear();openedCard=i;fromMap=archive;reveal=archive?1:0;pulling=false;
        album=Group(cam.transform,0,0,3.3f,Titles[i]);float unit=Min(1,cam.aspect/1.6f);album.localScale=Vector3.one*unit;
        Box(album,-.77f,0,0,1.54f,1.38f,.04f,Cream);
        Box(album,-.77f,.02f,-.03f,1.45f,1.26f,.019f,Season[i]);
        cover=Group(album,0,0,-.06f);Box(cover,.77f,0,0,1.54f,1.38f,.037f,Cream);
        Box(cover,.77f,.02f,-.024f,1.45f,1.26f,.01f,Season[i]);
        Cut(cover,.77f,0,.023f,Season[i],-.75f,.67f,.75f,.67f,0,-.12f);
        Oval(cover,.77f,0,.029f,.146f,.146f,Red);
        pop=Group(album,0,-.48f,-.14f);
        for(int j=-1;j<=1;j+=2){
            var wing=Group(pop,.64f*j,0,0);wing.Rotate(0,j*-13,0);
            Cut(wing,0,0,0,i==2?CopperInk:Teal,-.71f,0,.7f,0,.63f,.24f,.26f,.35f,-.27f,.23f,-.58f,.33f);
            for(int k=0;k<3;k++)Flower(wing,-.45f+k*.37f,.24f+.09f*Sin(k*5),-.033f,.095f,k==1?Red:Cream);
        }
        switch(i){
            case 0:
                Cut(pop,0,.17f,-.16f,Cream,-.75f,.33f,.75f,.33f,.43f,0,-.43f,0);
                Cut(pop,0,.52f,-.17f,Blue,-.06f,0,-.06f,.59f,-.48f,0);
                Cut(pop,0,.52f,-.17f,Red,0,0,.49f,0,0,.75f);break;
            case 1:
                for(int k=-1;k<=1;k++){
                    var a=Group(pop,k*.62f,.6f+.3f*Cos(k*3),-.15f);a.Rotate(0,0,k*14);
                    Cut(a,0,0,0,Cream,-.46f,.27f,.05f,-.02f,.36f,.19f,.16f,-.14f,-.1f,-.16f);
                    Cut(a,0,0,-.021f,Blue,-.46f,.27f,-.1f,-.16f,0,-.08f);
                }break;
            case 2:
                for(int j=-1;j<=1;j++){
                    var a=Group(pop,j*.38f,.24f,-.12f-.047f*j);a.Rotate(0,0,-j*34);
                    Cut(a,0,0,0,j==0?Gold:Orange,0,0,-.47f,.64f,-.19f,.87f,0,.69f,.18f,.87f,.47f,.64f);
                    for(int v=-1;v<=1;v++)Box(a,.1f*v,.32f,-.017f,.012f,.79f,.014f,Brown).Rotate(0,0,-v*19);
                }break;
            case 3:
                for(int j=-3;j<=3;j++){
                    float x=j*.22f,h=.81f-.036f*j*j;Box(pop,x,h/2,-.15f,.214f,h,.055f,Blue);
                    for(float y=.19f;y<h;y+=.19f)Box(pop,x,y,-.19f,.132f,.107f,.012f,Gold);
                }
                Oval(pop,.67f,.97f,-.09f,.18f,.18f,Cream);break;
        }
        PaperAction(turnLeaf);
    }
    const string CopperInk="a9562d";
    void ShutCard(bool keep){
        if(keep&&reveal>=.98f&&!Found(openedCard)){
            mail.keepsakes|=1<<openedCard;Save();Confetti();
            Say(mail.keepsakes==15?StoryText.Get("Keepsakes.013"):StoryText.Get("Keepsakes.014"));
        }
        Destroy(album.gameObject);openedCard=-1;pulling=false;
    }
    bool InspectCard(Keyboard k,float dt,bool confirm,bool escape){
        if(openedCard<0){
            if(!map&&!paused&&nearCard>=0&&k.rKey.wasPressedThisFrame){OpenCard(nearCard,false);return true;}
            return false;
        }
        if(escape){ShutCard(false);return true;}
        var mouse=TouchDeck.Pointer;
        if(mouse!=null){
            Vector2 at=mouse.position.ReadValue();
            if(mouse.leftButton.wasPressedThisFrame&&Abs(at.y-Screen.height*.5f)<Screen.height*.24f)pulling=true;
            if(pulling){float w=Min(Screen.width/1.6f,Screen.height)*.49f;reveal=Clamp01(.5f+(at.x-Screen.width*.5f)/(2*w));}
            if(mouse.leftButton.wasReleasedThisFrame)pulling=false;
        }
        if(k.rightArrowKey.isPressed||k.dKey.isPressed)reveal=MoveTowards(reveal,1,dt*1.5f);
        if(k.leftArrowKey.isPressed||k.aKey.isPressed)reveal=MoveTowards(reveal,0,dt*1.5f);
        if(confirm&&reveal>=.98f)ShutCard(true);
        return true;
    }
    void KeepsakeGui(){
        Card(391,67,498,56);Write(Titles[openedCard],391,67,498,56,25,Blue);
        Card(249,556,782,96);
        Write(reveal>=.98f?Margins[openedCard]:StoryText.Get("Keepsakes.015"),249,560,782,45,21);
        Write(reveal>=.98f?(fromMap?StoryText.Get("Keepsakes.016"):StoryText.Get("Keepsakes.017")):StoryText.Get("Keepsakes.018"),249,604,782,39,17,Red);
    }
}
