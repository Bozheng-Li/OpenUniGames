using System;
using System.Collections;
using UnityEngine;

public partial class Letter {
    string Role=>Environment.GetEnvironmentVariable("FOLD_TEST_ROLE");
    bool PairReplay()=>Application.isBatchMode&&(Role=="orange"||Role=="jade");
    float nextDialTurn;
    int lastVote=-1,lastBoard=-1;
    int lastProbe,probeStep,verifiedBridges;
    int[] originalAngles,turnedAngles;
    static bool Matches(int[] a,int[] b)=>System.Linq.Enumerable.SequenceEqual(a,b);
    int[] LinkedPreview(){
        int[] expected=new int[edit.fold.Length];
        for(int i=0;i<expected.Length;i++)expected[i]=Mathf.RoundToInt(edit.Preview(i,-1));
        return expected;
    }
    void ProbeGuest(Keys input){
        if(lastProbe!=S){lastProbe=S;probeStep=0;}
        int driver=S==7?1:0;
        if(probeStep==0){
            if(driver!=edit.selected){input.step=1;probeStep=1;return;}
            probeStep=1;
        }
        if(probeStep==1&&edit.selected==driver){
            originalAngles=(int[])edit.fold.Clone();turnedAngles=LinkedPreview();
            input.turn=-1;probeStep=2;
        }else if(probeStep==2&&Matches(edit.fold,turnedAngles)){
            input.undo=true;probeStep=3;
        }else if(probeStep==3&&Matches(edit.fold,originalAngles)){
            input.step=1;probeStep=4;verifiedBridges++;
            Debug.Log($"JADE verified bridge {S} angles={string.Join(",",turnedAngles)} undo=ok");
        }
    }
    IEnumerator ProbeHost(){
        int driver=S==7?1:0;
        var before=(int[])edit.fold.Clone();float deadline=Time.realtimeSinceStartup+6;
        while(undo.Count==0&&Time.realtimeSinceStartup<deadline)yield return null;
        int changed=0;for(int i=0;i<before.Length;i++)if(before[i]!=edit.fold[i])changed++;
        if(changed<2||edit.selected!=driver){Debug.LogError("No linked guest turn at "+S);Application.Quit(19);yield break;}
        string angles=string.Join(",",edit.fold);
        while((undo.Count>0||edit.selected!=driver+1)&&Time.realtimeSinceStartup<deadline)yield return null;
        if(undo.Count!=0||!Matches(edit.fold,before)||edit.selected!=driver+1){Debug.LogError("Missing guest undo at "+S);Application.Quit(19);yield break;}
        verifiedBridges++;Debug.Log($"ORANGE verified bridge {S} angles={angles} undo=ok");
    }
    Keys ReplayKeys(){
        var input=new Keys{phase=Phase};
        if(edit!=null&&edit.Linked){if(!box.Hosting)ProbeGuest(input);return input;}
        if(composing&&!sealedNote&&(!box.Hosting||peerSealed)){
            draft=box.Hosting?"Orange test letter":"Jade test letter";
            if(!peerSealed&&Outgoing().body!=null){Application.Quit(18);return input;}
            Seal();
        }
        if(readingNote)readingNote=false;
        if(AtClock){
            bool minutes=box.Hosting;
            Vector3 offset=DialPoint(minutes)-P;
            if(Gap(P,DialPoint(minutes))>5&&!minutes)input.meet=true;
            else if(!InDial(P,jump,minutes)){
                input.x=Math.Abs(offset.x)>.25f?Math.Sign(offset.x):0;
                input.z=Math.Abs(offset.z)>.25f?Math.Sign(offset.z):0;
            }else if(Time.realtimeSinceStartup>=nextDialTurn&&(minutes?mail.clock!=MeetingTick:mail.hour!=MeetingHour)){
                nextDialTurn=Time.realtimeSinceStartup+.18f;input.use=true;
            }
        }
        if(AtPier){
            if(ride>0)input.x=box.Hosting?-1:1;
            else if(!box.Hosting&&boarding==LeftOar){
                if(Gap(P,Dock)>1.03f)input.meet=true;
                else if(lastBoard!=I){input.use=true;lastBoard=I;}
            }
        }
        if(!box.Hosting&&Returning&&Gap(other.pos,StopPoint(0))<2.02f&&Gap(P,StopPoint(0))>3.34f)
            input.meet=true;
        if(!box.Hosting&&choice>=0&&lastVote!=S){
            lastVote=S;input.step=S==4?1:-1;input.use=true;
            Debug.Log("Guest voting at "+S);
        }
        return input;
    }
    IEnumerator NetworkProof(){
        bool host=Role=="orange";
        int port=int.Parse(Environment.GetEnvironmentVariable("FOLD_TEST_PORT"));
        string token=Environment.GetEnvironmentVariable("FOLD_TEST_TOKEN");
        box=host?new Postbox(port,token):new Postbox("127.0.0.1:"+port+"/"+token);
        if(host)Debug.Log("Loopback listener ready");
        while(!paired)yield return null;
        if(host){
            if(NeedPrints){
                P=OrangePrint;TogetherStep(new Keys{hand=true},0);
                bool soloBlocked=NeedPrints&&hands==Hands.Orange;
                other.pos=JadePrint;remote.hand=true;TogetherStep(new Keys(),0);remote.Consume();
                bool joint=mail.printed&&hands==Hands.Together;
                TogetherStep(new Keys{hand=true},0);
                if(!soloBlocked||!joint||hands!=Hands.Free){Application.Quit(12);yield break;}
                Debug.Log("Paired prints and mutual hand consent passed");
            }
            yield return Proof();
        }
        while(!won||spread<1)yield return null;
        Debug.Log("Linked handovers="+verifiedBridges);
        bool ok=verifiedBridges==8&&HasPostcard&&lastNote==(host?"Jade test letter":"Orange test letter")&&!JsonUtility.ToJson(mail).Contains("test letter")&&mail.flowerSeal&&AlignedTime&&bookOpen&&mail.first==1&&mail.last==2&&signature.text.Contains(StoryText.Get("PairJourney.001"))&&Stamps==4&&Cards==4&&mail.bridges==11;
        if(host){TurnPage();UpdateLetter(1);TurnPage();ok&=!bookOpen&&map;}
        yield return new WaitForSecondsRealtime(.65f);
        ok&=host?!bookOpen:bookOpen&&spread==1;
        if(!host)PutAway();
        ReadLetter();UpdateLetter(1);ok&=bookOpen&&openingLine.text==Lines[0][1]&&closingLine.text==Lines[1][2];
        Debug.Log($"DUET {Role} independent={ok} stage={S} first={mail.first} last={mail.last}");
        if(host)yield return new WaitForSecondsRealtime(.4f);
        Application.Quit(ok?0:11);
    }
}
