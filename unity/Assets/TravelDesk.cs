using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;

/// <summary>Local reader state is intentionally absent from the shared letter.</summary>
public partial class Letter
{
    TravelSheet sheet;
    internal TravelSheet StreetBook => sheet ??= TravelSheet.Unfold(Atlas);
    int leafIndex;
    bool atlasDown,draggingPage;
    Vector2 atlasPress,atlasLast;
    float startJournal,renewUntil;
    string mapMessage;
    float messageUntil;
    int memoryRow;
    const int LetterPage=2,BookmarksPage=1;

    void UnfoldMap()
    {
        map=true;
        read=-1;
        leafIndex=0;
        clue=-1;
        startJournal=Time.unscaledTime;
        atlasDown=false;
        renewUntil=messageUntil=0;
        StreetBook.Home(S,P);
        PaperAction(turnLeaf);
    }

    void FoldMap()
    {
        map=false;
        read=-1;
        atlasDown=false;
        PaperAction(turnLeaf);
    }

    void LeafTo(int index)
    {
        leafIndex=(index+3)%3;
        atlasDown=false;
        memoryRow=0;
        read=leafIndex==BookmarksPage?Clamp(S-1,0,11):-1;
        renewUntil=messageUntil=0;
        PaperAction(turnLeaf);
    }

    void MapMessage(string line)
    {
        mapMessage=line;
        messageUntil=Time.unscaledTime+3;
    }
    string MapNotice=>messageUntil>Time.unscaledTime?mapMessage:null;

    void MoveSheet(int to)
    {
        sheet.Switch(to);
        atlasDown=false;
        messageUntil=0;
        PaperAction(turnLeaf);
    }

    void JournalInput(Keyboard key)
    {
        if(sheet==null)UnfoldMap();
        if(key.mKey.wasPressedThisFrame||key.escapeKey.wasPressedThisFrame){FoldMap();return;}
        if(key.tabKey.wasPressedThisFrame){LeafTo(leafIndex+(key.shiftKey.isPressed?-1:1));return;}
        int horizontal=(key.dKey.wasPressedThisFrame||key.rightArrowKey.wasPressedThisFrame?1:0)-
            (key.aKey.wasPressedThisFrame||key.leftArrowKey.wasPressedThisFrame?1:0);
        int vertical=(key.sKey.wasPressedThisFrame||key.downArrowKey.wasPressedThisFrame?1:0)-
            (key.wKey.wasPressedThisFrame||key.upArrowKey.wasPressedThisFrame?1:0);
        bool e=key.eKey.wasPressedThisFrame||key.enterKey.wasPressedThisFrame;
        if(leafIndex==BookmarksPage)
        {
            read=(read+12+vertical+6*horizontal)%12;
            if(e)BookmarkWalk();
            return;
        }
        if(leafIndex==LetterPage)
        {
            memoryRow=(memoryRow+4+vertical+horizontal)%4;
            if(e&&!paired)MarginPage(memoryRow);
            if(key.rKey.wasPressedThisFrame&&won)ReadLetter();
            return;
        }
        if(horizontal!=0)MoveSheet(sheet.District+horizontal);
        for(int i=0;i<sheet.districts.Length;i++)
            if(key[(Key)((int)Key.Digit1+i)].wasPressedThisFrame)MoveSheet(i);
        if(vertical!=0)sheet.Row(vertical);
        if(key.spaceKey.wasPressedThisFrame)LocateReader();
        if(key.hKey.wasPressedThisFrame&&!won)LocateFold();
        if(key.fKey.wasPressedThisFrame)sheet.Choose(sheet.Current,true);
        if(e){StartMappedWalk(sheet.Current);return;}
        var mouse=TouchDeck.Pointer;
        if(mouse==null||!Application.isFocused){atlasDown=false;return;}
        var ptr=mouse.position.ReadValue();
        Vector2 local=new Vector2((ptr.x-ox)/scale,(Screen.height-ptr.y-oy)/scale)-TravelSheet.Start;
        bool inside=TravelSheet.Pane.Contains(local);
        if(inside)sheet.Wheel(local,mouse.scroll.ReadValue().y);
        if(mouse.leftButton.wasPressedThisFrame&&inside)
        {
            atlasDown=true;
            draggingPage=false;
            atlasPress=atlasLast=local;
        }
        if(!atlasDown)return;
        if((local-atlasPress).sqrMagnitude>16)draggingPage=true;
        if(draggingPage)sheet.Pan(local-atlasLast);
        atlasLast=local;
        if(mouse.leftButton.wasReleasedThisFrame||!mouse.leftButton.isPressed)
        {
            atlasDown=false;
            if(!draggingPage&&ChartAt(local) is {} item)
            {
                sheet.Choose(item,item==sheet.Current);
                messageUntil=0;
                PaperAction(turnLeaf);
            }
        }
    }

    void LocateReader()
    {
        var nearest=sheet.Nearest(P);
        sheet.Choose(nearest);
        sheet.Focus(TravelSheet.Local(P),3.62f);
        MapMessage(StoryText.Get("TravelDesk.001"));
    }

    void LocateFold()
    {
        if(won)return;
        sheet.Choose(sheet[Atlas.site[S==11?0:S].id]);
        sheet.Focus(TravelSheet.Local(Goal),3.34f);
        MapMessage(StoryText.Get("TravelDesk.002"));
    }

    bool InTransit=>afloat||slip>0||ride>0||Mending||Patching||Racing;
    bool Available(TravelSheet.Address address)=>!InTransit&&!paired&&
        (won||!address.OnFoot&&address.site>=0&&address.site<S);

    void StartMappedWalk(TravelSheet.Address address)
    {
        if(!Available(address))
        {
            if(address!=null)sheet.Choose(address,true);
            MapMessage(paired?StoryText.Get("TravelDesk.003"):InTransit?StoryText.Get("TravelDesk.004"):
                address.OnFoot?StoryText.Get("TravelDesk.005"):StoryText.Get("TravelDesk.006"));
            return;
        }
        if(won)
        {
            if(Gap(P,address.arrival)<.19f){MapMessage(StoryText.Get("TravelDesk.007"));return;}
            if(!TakeStreet(address.arrival)){MapMessage(StoryText.Get("TravelDesk.008"));return;}
        }
        else Visit(address.site);
        if(path.Count==0){MapMessage(StoryText.Get("TravelDesk.009"));return;}
        FoldMap();
    }

    void BookmarkWalk()
    {
        if(read<0||read>=S||paired||InTransit)return;
        int dest=read==11?0:read;
        Visit(dest);
        if(path.Count==0&&won)TakeStreet(Atlas.site[dest].origin+Atlas.site[dest].entry);
        if(path.Count==0){MapMessage(StoryText.Get("TravelDesk.009"));return;}
        FoldMap();
    }

    void MarginPage(int i)
    {
        memoryRow=clue=i;
        if(Found(i))OpenCard(i,true);
    }
}
