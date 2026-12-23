using System;
using UnityEngine;
using static Paper;

public partial class Letter {
    const int LetterLimit=120;
    [Serializable] class Delivery {
        public string id,body;
        public bool sealedNote,received;
    }
    bool composing,sealedNote,peerSealed,posted,peerReceived,readingNote;
    string draft="",incoming="",exchange="",lastNote="";
    float arrived;
    string LocalNoteKey=>saveSpace+"Foldbook.Inbox."+(box.Hosting?"Orange.":"Jade.")+mail.postmark;
    bool HasPostcard=>paired&&!string.IsNullOrEmpty(mail.postmark)&&(replay?lastNote.Length>0:LocalRecords.HasKey(LocalNoteKey));

    void ResetPostcard(){
        composing=sealedNote=peerSealed=posted=peerReceived=readingNote=false;
        draft=incoming=exchange="";
    }
    void StartPostcard(string id){
        ResetPostcard();exchange=id;composing=true;map=paused=false;
    }
    static string OneLine(string value){
        string result=string.Join(" ",value.Split(new[]{'\r','\n','\t'},StringSplitOptions.RemoveEmptyEntries)).Trim();
        if(result.Length>LetterLimit)result=result.Substring(0,LetterLimit);
        if(result.Length>0&&char.IsHighSurrogate(result[result.Length-1]))result=result.Substring(0,result.Length-1);
        return result;
    }
    void Seal(){
        draft=OneLine(draft);
        if(draft.Length==0)return;
        sealedNote=true;Play(1.08f,true);
    }
    Delivery Outgoing(){
        if(!composing)return null;
        var packet=new Delivery{id=exchange,sealedNote=sealedNote,received=incoming.Length>0};
        if(sealedNote&&peerSealed&&!posted){packet.body=draft;posted=true;}
        return packet;
    }
    void AcceptDelivery(Delivery packet){
        if(packet==null||string.IsNullOrEmpty(packet.id))return;
        if(!Guid.TryParseExact(packet.id,"N",out _))throw new FormatException();
        if(!box.Hosting&&!composing&&S==4&&I==1)StartPostcard(packet.id);
        if(!composing||packet.id!=exchange)return;
        peerSealed|=packet.sealedNote;
        if(sealedNote&&peerSealed&&incoming.Length==0&&!string.IsNullOrEmpty(packet.body)){
            if(packet.body.Length>LetterLimit||OneLine(packet.body)!=packet.body)throw new FormatException();
            incoming=packet.body;
        }
        if(posted&&packet.received)peerReceived=true;
    }
    void StorePostcard(){
        if(!composing||exchange!=mail.postmark||incoming.Length==0)return;
        lastNote=incoming;
        if(!replay){LocalRecords.SetString(LocalNoteKey,incoming);LocalRecords.Save();}
        ResetPostcard();readingNote=true;arrived=Time.unscaledTime;Play(1.32f);
    }
    void ExchangeStep(){
        if(!posted||incoming.Length==0||!peerReceived)return;
        mail.postmark=exchange;StorePostcard();Next();
    }
    void PostcardGui(){
        Card(273,116,734,483);Fill(273,116,734,8,box.Hosting?Orange:Teal);
        Write(composing?StoryText.Get("Postcards.001"):StoryText.Get("Postcards.002"),300,145,680,53,27,Blue);
        var bodyStyle=new GUIStyle(text){wordWrap=true,richText=false,fontSize=21,alignment=TextAnchor.UpperLeft,clipping=TextClipping.Clip,padding=new RectOffset(18,18,14,14)};
        bodyStyle.normal.textColor=Dye(Ink);
        if(composing){
            Write(peerSealed?StoryText.Get("Postcards.003"):StoryText.Get("Postcards.004"),300,204,680,34,17,Brown);
            if(sealedNote){
                Write(StoryText.Get("Postcards.005"),300,286,680,70,23,Red);
                Write(StoryText.Get("Postcards.006"),300,488,680,40,17,Brown);
            }else{
                Fill(332,260,616,188,"f7ebd4");
                var area=new GUIStyle(GUI.skin.textArea){font=font,fontSize=20,wordWrap=true,richText=false,padding=new RectOffset(16,16,12,12)};
                draft=TouchEntry.Field("Letter",new Rect(332,260,616,188),draft,LetterLimit,area,true);
                Write(string.Format(StoryText.Get("Postcards.007"), draft.Length, LetterLimit),330,451,620,37,15,Brown);
                if(Button(StoryText.Get("Postcards.008"),341,507,187,47))draft=box.Hosting?StoryText.Get("Postcards.009"):StoryText.Get("Postcards.010");
                if(Button(StoryText.Get("Postcards.011"),650,507,278,47,true)&&OneLine(draft).Length>0)Seal();
            }
            return;
        }
        float t=Mathf.Clamp01((Time.unscaledTime-arrived)/.85f);
        if(t<1){
            var p=new Vector2(365+550*t,350-90*Mathf.Sin(t*Mathf.PI));
            Stroke(p+new Vector2(-74,-18),p,4,Blue);Stroke(p,p+new Vector2(-57,27),4,Red);
            Stroke(p+new Vector2(-57,27),p+new Vector2(-44,3),3,Red);Stroke(p+new Vector2(-44,3),p+new Vector2(-74,-18),3,Blue);
        }else{
            Write(box.Hosting?StoryText.Get("Postcards.012"):StoryText.Get("Postcards.013"),320,207,640,32,18,Teal);
            GUI.Label(new Rect(332,249,616,218),lastNote,bodyStyle);
            if(Button(StoryText.Get("Postcards.014"),518,508,244,48,true))readingNote=false;
        }
    }
}
