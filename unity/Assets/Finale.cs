using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public partial class Letter {
    Transform stationery, flap, skyline, seal, textLayer;
    TextMesh chalk, slipText, openingLine, closingLine;
    bool bookOpen, closing;
    float spread;

    void BuildLetter(){
        stationery=Group(cam.transform,0,0,2,"Letter");
        var paper=Group(stationery);
        Box(paper,.017f,-.017f,.02f,2.17f,1.08f,.012f,Brown);
        Box(paper,0,0,0,2.17f,1.08f,.013f,Cream);
        for(int i=-12;i<=12;i++)for(int v=-1;v<=1;v+=2)
            Box(paper,i*.084f,v*.509f,-.01f,.058f,.018f,.002f,i%2==0?Blue:Red).Rotate(0,0,-17);
        for(int k=0;k<3;k++)Box(paper,0,-.17f-k*.117f,-.011f,1.57f,.003f,.002f,"dec59d");
        for(int i=0;i<4;i++){
            var stamp=Group(paper,(i%2==0?-1:1)*.927f,i<2?.352f:-.352f,-.023f);
            stamp.Rotate(0,0,i%2==0?5:-7);
            Box(stamp,0,0,0,.206f,.223f,.006f,Season[i]);
            for(int j=-3;j<=3;j++)for(int v=-1;v<=1;v+=2){
                Oval(stamp,v*.104f,j*.03f,-.005f,.008f,.009f,Cream);
                Oval(stamp,j*.029f,v*.11f,-.005f,.008f,.009f,Cream);
            }
            if(i==0)Flower(stamp,0,0,-.012f,.068f,Red);
            if(i==1)Flower(stamp,0,0,-.012f,.073f,Orange,12);
            if(i==2)Cut(stamp,0,0,-.014f,CedarInk,-.068f,.034f,-.025f,.065f,0,.048f,.025f,.065f,.068f,.034f,0,-.069f);
            if(i==3)for(int j=0;j<3;j++)Box(stamp,0,0,-.013f,.013f,.151f,.003f,Blue).Rotate(0,0,j*60);
        }
        Merge(paper);
        skyline=Group(stationery,0,.044f,-.051f,"Pop-up skyline");
        for(int v=-1;v<=1;v+=2){
            for(int j=0;j<5;j++){
                float x=v*(.376f+.075f*j),h=.27f-.032f*j;
                Box(skyline,x,h/2,.016f,.077f,h,.04f,j%2==0?Teal:Blue);
                for(float y=.04f;y<h;y+=.062f)Box(skyline,x,y,-.009f,.052f,.031f,.004f,Gold);
            }
            Cut(skyline,0,0,-.034f,CedarInk,.106f*v,.087f,.49f*v,.236f,.49f*v,.308f,.106f*v,.205f);
            Cut(skyline,0,0,-.039f,Orange,.106f*v,.175f,.49f*v,.28f,.49f*v,.308f,.106f*v,.205f);
            Flower(skyline,.662f*v,.078f,-.027f,.079f,Rose);
        }
        Box(skyline,0,.092f,-.041f,.231f,.185f,.028f,Red);
        Cut(skyline,0,0,-.064f,Cream,-.078f,.119f,.078f,.144f,-.025f,.04f,-.031f,.082f);
        Merge(skyline);
        textLayer=Group(stationery);
        openingLine=Label(textLayer,"",0,-.108f,-.021f,.068f,Blue).GetComponent<TextMesh>();
        closingLine=Label(textLayer,"",0,-.225f,-.021f,.068f,Blue).GetComponent<TextMesh>();
        signature=Label(textLayer,"",.365f,-.35f,-.02f,.048f,CedarInk).GetComponent<TextMesh>();
        pawprints=Group(textLayer,-.52f,-.355f,-.026f);
        for(int i=0;i<2;i++){
            var paw=Group(pawprints,i*.165f,i*.018f);if(i==1)companionPaw=paw;paw.Rotate(0,0,i==0?17:-14);
            string pigment=i==0?Orange:Teal;
            Oval(paw,0,0,0,.042f,.031f,pigment);
            for(int k=0;k<4;k++){
                float a=(k-1.5f)*.62f;
                Oval(paw,.062f*Sin(a),.062f*Cos(a),0,.012f,.017f,pigment).Rotate(0,0,-a*Rad2Deg);
            }
        }
        flap=Group(stationery,0,.493f,-.084f);
        Cut(flap,0,0,0,"e2ae72",-1.064f,0,1.064f,0,0,-.739f);
        Cut(flap,0,0,-.005f,"ffe6b8",-1.064f,0,1.064f,0,0,-.707f);
        seal=Group(flap,0,-.68f,-.015f);
        Oval(seal,0,0,0,.092f,.091f,Red);
        Flower(seal,0,0,-.005f,.047f,Cream);
    }
    const string CedarInk="a04326";
    TextMesh signature;
    Transform pawprints, companionPaw;
    void PresentEnding(){
        if(S!=12){won=false;return;}
        if(won)return;
        won=true;map=true;paused=false;read=-1;
        ReadLetter();
    }
    void ReadLetter(){
        if(mail.first<0||mail.last<0||mail.first>=Lines[0].Length||mail.last>=Lines[1].Length)return;
        if(!stationery)BuildLetter();
        companionPaw.gameObject.SetActive(paired);
        signature.text=(paired?StoryText.Get("Finale.001"):StoryText.Get("Finale.002"))+"  ·  "+(CampusServices.Active?.campus ?? StoryText.Get("SchoolMap.004"));
        openingLine.text=Lines[0][mail.first];closingLine.text=Lines[1][mail.last];
        bookOpen=true;closing=false;spread=0;stationery.gameObject.SetActive(true);UpdateLetter(0);PaperAction(turnLeaf);
    }
    void PutAway(){bookOpen=false;stationery.gameObject.SetActive(false);map=true;}
    void TurnPage(){
        if(closing&&spread<=0){PutAway();return;}
        if(!closing&&spread>=1){closing=true;Play(.76f,true);}
    }
    void UpdateLetter(float dt){
        if(!chalk){
            chalk=Label(campus.board,"",0,1.21f,-.212f,.273f,Gold).GetComponent<TextMesh>();
            var label=campus.Artwork(10).Part("WinterLine");
            slipText=Label(label,"",0,0,-.063f,.142f,Blue).GetComponent<TextMesh>();
        }
        chalk.text=mail.first>=0?Lines[0][mail.first]:"";
        slipText.transform.parent.gameObject.SetActive(mail.last>=0);
        if(mail.last>=0)slipText.text=Lines[1][mail.last];
        if(!bookOpen)return;
        spread=MoveTowards(spread,closing?0:1,dt*1.05f);
        float open=SmoothStep(0,1,InverseLerp(0,.68f,spread));
        float rise=SmoothStep(0,1,InverseLerp(.45f,1,spread));
        flap.localEulerAngles=V(5+173*open);
        flap.localScale=Vector3.one;
        skyline.localEulerAngles=V(-86*(1-rise));
        skyline.gameObject.SetActive(spread>.44f);
        textLayer.gameObject.SetActive(spread>.45f);
        seal.gameObject.SetActive(spread<.16f);
        stationery.localScale=Vector3.one*Min(1,cam.aspect/1.54f)*Lerp(.78f,1,open);
        stationery.localPosition=V(0,-.072f*open,2);
    }
    void FinaleGui(){
        Card(458,36,364,52);Write(closing?StoryText.Get("Finale.003"):StoryText.Get("Finale.004"),458,36,364,52,24,Blue);
        if((closing?spread<=0:spread>=1)&&Button(closing?StoryText.Get("Finale.005"):StoryText.Get("Finale.006"),515,621,250,48,true))TurnPage();
    }
}
