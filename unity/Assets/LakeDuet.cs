using UnityEngine;
using static Paper;

public partial class Letter {
    const int LeftOar=1,RightOar=2,BothOars=3;
    int boarding,oars;
    float channel;
    bool AtPier=>paired&&S==2&&!Crossing&&(I==0||I==3);
    Vector3 Dock=>I==0?Atlas.site[2].Entrance:Campus.Sites[2];
    void PrepareBoat(){
        if(jump>0)return;
        boarding^=asGuest?RightOar:LeftOar;
        Play(.93f,true);
    }
    void CheckBoarding(){
        if(!AtPier){boarding=0;return;}
        if(Gap(P,Dock)>1.03f||jump>0)boarding&=~LeftOar;
        if(Gap(other.pos,Dock)>1.03f||other.jump>0)boarding&=~RightOar;
        if(boarding!=BothOars||I==0&&!campus.ReadyToBoard)return;
        Save();ride=1;channel=0;boarding=oars=0;path.Clear();
        side=stride=other.side=other.stride=0;
        SeatCats();Say(I==0?StoryText.Get("LakeDuet.001"):StoryText.Get("LakeDuet.002"));
    }
    void SeatCats(){
        var center=Campus.Sites[2]+V(channel,.32f,I==0?-3*ride:3.68f*(1-ride));
        P=center+V(-.54f);other.pos=center+V(.54f);
    }
    void RowTogether(int left,int right,float dt){
        oars=(left<0?LeftOar:0)|(right>0?RightOar:0);
        if(oars==BothOars){
            channel=Mathf.MoveTowards(channel,0,dt*.62f);
            if(Mathf.Abs(channel)<.28f)ride=Mathf.Max(0,ride-dt*.26f);
        }else if(oars!=0)channel=Mathf.Clamp(channel+(oars==LeftOar?1:-1)*dt*.55f,-.85f,.85f);
        if(ride==0)channel=0;
        SeatCats();
        if(ride==0){oars=0;Next();Confetti();}
    }
    string LakePrompt(){
        if(ride<=0){
            bool ready=(boarding&(box.Hosting?LeftOar:RightOar))!=0;
            if(ready)return StoryText.Get("LakeDuet.003");
            return I==0?(box.Hosting?StoryText.Get("LakeDuet.004"):StoryText.Get("LakeDuet.005")):StoryText.Get("LakeDuet.006");
        }
        if(Mathf.Abs((P.x+other.pos.x)*.5f-Campus.Sites[2].x)>.28f)return box.Hosting?StoryText.Get("LakeDuet.007"):StoryText.Get("LakeDuet.008");
        return (box.Hosting?StoryText.Get("LakeDuet.009"):StoryText.Get("LakeDuet.010"))+"    ·    "+(oars==BothOars?StoryText.Get("LakeDuet.011"):oars==0?StoryText.Get("LakeDuet.012"):StoryText.Get("LakeDuet.013"))+"    "+Mathf.RoundToInt((1-ride)*100)+"%";
    }
}
