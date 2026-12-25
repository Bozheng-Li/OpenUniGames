using UnityEngine;
using UnityEngine.InputSystem;
using static Paper;

public partial class Letter
{
#if UNITY_EDITOR
    public static GameObject PrintStudent(bool source=false)
    {
        var parent=new GameObject("Student");
        var model=new ExploreWalker(parent.transform,null,null,outfit:new PlayerProfile{model=Figure.Doll,equipped=Gear.Scarf},sourceGeometry:source);
        model.StoryFrame(Vector3.zero,0,0,Vector3.zero,1);
        return parent;
    }
#endif
    bool firstBinding, focusId, oldChapter, earlierProgress;
    Figure selectedFigure;
    string readerId, formError;
    GUIStyle readerField;
    Edition Copy => Edition.Text;

    void WelcomeInput(Keyboard keys)
    {
        if (keys.enterKey.wasPressedThisFrame || keys.numpadEnterKey.wasPressedThisFrame ||
            keys.spaceKey.wasPressedThisFrame || keys.eKey.wasPressedThisFrame) Unseal();
    }

    void Unseal()
    {
        firstBinding=!PlayerProfile.Valid(PlayerProfile.Current.id);
        OpenFlyleaf();
    }

    void WelcomePage()
    {
        Dim(.60f);
        Picture("Flyleaf",238,87,804,535);
        Picture("TapeStrip",531,87,218,43);
        Picture("Marks/Pen",603,154,74,74);
        BookType(Copy.title,new Rect(277,236,726,83),58,Blue);
        Face(Copy.invitation,new Rect(390,328,500,42),24,Ink,TextAnchor.MiddleCenter);
        Stroke(new Vector2(469,395),new Vector2(811,395),2,BrassInk);
        Face(Copy.dedication,new Rect(317,411,646,50),20,Petrol,TextAnchor.MiddleCenter);
        if (Flag(new Rect(506,496,268,56),Copy.welcome,true,21,Berry)) Unseal();
    }

    void OpenIdentity()
    {
        var card=PlayerProfile.Current;
        readerId=PlayerProfile.Valid(card.id)?card.id:MenuText.Text.guest;
        oldChapter=LegacyRecords.Retired;
        selectedFigure=card.model;
        formError=null;
        coverPage=CoverPage.Identity;
        focusId=true;
    }

    void IdentityInput(Keyboard keys)
    {
        if (!firstBinding && keys.escapeKey.wasPressedThisFrame) { BackToCover(); return; }
        if (keys.tabKey.wasPressedThisFrame)
        {
            int slot=System.Array.IndexOf(PaperCast.Readers,selectedFigure);
            selectedFigure=PaperCast.Readers[(slot+1)%PaperCast.Readers.Length];
            PaperAction(turnLeaf);
            focusId=true;
        }
        if (keys.enterKey.wasPressedThisFrame || keys.numpadEnterKey.wasPressedThisFrame) ConfirmReader();
    }

    void ConfirmReader()
    {
        if (!PlayerProfile.Valid(readerId))
        {
            formError=string.IsNullOrWhiteSpace(readerId) ? Copy.missing : Copy.invalid;
            focusId=true;
            return;
        }
        var card=PlayerProfile.Current;
        if (!card.Save(readerId,selectedFigure,card.equipped)) { formError=Copy.writeError; return; }
        earlierProgress=LocalRecords.EarlierProgress;
        firstBinding=false;
        PaperAction(turnLeaf);
        menuFocus=0;
        BackToCover();
    }

    void IdentityPage()
    {
        Dim(.53f);
        Picture("Flyleaf",167,35,946,645);
        Picture("Marks/Bookmark",256,99,52,52);
        BookType(Copy.identity,new Rect(326,92,412,64),36,Blue,TextAnchor.MiddleLeft);
        Face(Copy.model,new Rect(752,109,251,40),20,Petrol,TextAnchor.MiddleRight);
        for(int i=0;i<PaperCast.Readers.Length;i++)
        {
            var reader=PaperCast.Readers[i];
            float x=246+159*i;
            bool selected=selectedFigure==reader;
            var row=new Rect(x,165,150,143);
            bool hover=row.Contains(Event.current.mousePosition);
            Plate(row,Print("CardStock"),selected?Cream:Ghost);
            Picture("Places/"+(reader==Figure.Doll?"Student":PaperCast.Cats[i]),x+31,163,88,88);
            Face(Copy.models[(int)reader],new Rect(x,244,150,29),21,selected?Berry:Blue,TextAnchor.MiddleCenter);
            Face(Copy.modelLines[(int)reader],new Rect(x,272,150,27),15,Buckram,TextAnchor.MiddleCenter);
            Fill(x,303,150,selected?5:2,selected?Red:hover?Blue:BrassInk);
            if(Hit(row)) { selectedFigure=reader; focusId=true; PaperAction(turnLeaf); }
        }
        Face(Copy.name,new Rect(263,327,130,54),24,Blue);
        readerField??=new GUIStyle(GUI.skin.textField)
        {
            font=font,fontSize=26,alignment=TextAnchor.MiddleLeft,
            padding=new RectOffset(16,16,3,3),richText=false
        };
        readerField.normal.background=readerField.hover.background=readerField.focused.background=Texture2D.whiteTexture;
        readerField.normal.textColor=readerField.hover.textColor=readerField.focused.textColor=Dye(Ink);
        GUI.backgroundColor=Dye(Ghost);
        GUI.SetNextControlName("ReaderID");
        string typed=TouchEntry.Field("ReaderID",new Rect(393,327,612,54),readerId,Copy.idLimit+1,readerField);
        GUI.backgroundColor=Color.white;
        if(typed!=readerId){readerId=typed;formError=null;}
        if(focusId && !TouchScreenKeyboard.isSupported && Event.current.type==EventType.Repaint){GUI.FocusControl("ReaderID");focusId=false;}
        Fill(393,381,612,2,GUI.GetNameOfFocusedControl()=="ReaderID"?Red:BrassInk);
        Face(Copy.rules,new Rect(393,389,640,34),17,Petrol);
        Face(formError ?? (oldChapter?Copy.retired:Copy.dedication),new Rect(250,432,780,48),18,
            formError==null?Blue:Berry,TextAnchor.MiddleCenter,true);
        if(Flag(new Rect(486,498,308,57),Copy.confirm,true,21,Berry)) ConfirmReader();
    }
}
