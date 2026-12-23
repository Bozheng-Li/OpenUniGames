using UnityEngine;
using UnityEngine.InputSystem;
using static ExploreJournal;

internal sealed class Wardrobe
{
    static readonly Rect Tab = new(464,22,126,44);
    int focus;
    bool failed;
    static Rect Row(int i) => new(790,236+i*69,360,51);

    internal static bool Requested(ExploreJournal ui,Keyboard keyboard,Mouse mouse) =>
        keyboard!=null && keyboard.uKey.wasPressedThisFrame ||
        mouse!=null && mouse.leftButton.wasPressedThisFrame && ui.Over(Tab);

    internal static void Badge(ExploreJournal ui)
    {
        ui.Tab(Tab,ui.Over(Tab)?Wheat:PaperWhite);
        ui.Text(Edition.Text.closet,Tab,17,Navy);
    }

    internal bool Input(ExploreJournal ui,Keyboard k,ExploreWalker walker)
    {
        int choice=-1;
        if (k!=null)
        {
            if(k.escapeKey.wasPressedThisFrame || k.uKey.wasPressedThisFrame) return true;
            if(k.downArrowKey.wasPressedThisFrame || k.sKey.wasPressedThisFrame) focus=(focus+1)%4;
            if(k.upArrowKey.wasPressedThisFrame || k.wKey.wasPressedThisFrame) focus=(focus+3)%4;
            if(k.enterKey.wasPressedThisFrame || k.eKey.wasPressedThisFrame || k.spaceKey.wasPressedThisFrame) choice=focus;
            for(int i=0;i<3;i++) if(k[(Key)((int)Key.Digit1+i)].wasPressedThisFrame) choice=i;
        }
        for(int i=0;i<4;i++) if(ui.Hit(Row(i))) choice=i;
        if(choice==3) return true;
        if(choice<0) return false;
        focus=choice;
        var card=PlayerProfile.Current;
        var item=(Gear)(1<<focus);
        if((card.owned&item)==0) return false;
        failed=!card.Save(card.id,card.model,card.equipped^item);
        if(!failed) walker.Dress();
        return false;
    }

    internal void Draw(ExploreJournal ui)
    {
        var text=Edition.Text;
        var card=PlayerProfile.Current;
        ui.Box(new Rect(750,121,456,480),Shadow);
        ui.Tab(new Rect(742,112,456,480),PaperWhite);
        ui.Box(new Rect(742,112,9,480),Paper.Dye(Paper.Red));
        ui.Text(text.outfit,new Rect(790,139,360,44),28,Navy,TextAnchor.MiddleLeft);
        ui.Text(card.id+"    /    "+text.models[(int)card.model],new Rect(790,184,365,33),18,Teal,TextAnchor.MiddleLeft);
        for(int i=0;i<3;i++)
        {
            var gear=(Gear)(1<<i);
            string state=(card.owned&gear)==0 ? text.locked : card.Wearing(gear)?text.on:text.off;
            ui.Button(text.gear[i]+"     /     "+state,Row(i),focus==i,19);
        }
        ui.Button(text.close,Row(3),focus==3);
        ui.Text(failed?text.writeError:"",new Rect(759,514,423,46),failed?14:16,failed?Seal:Rust);
    }
}
