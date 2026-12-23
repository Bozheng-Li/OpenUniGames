using UnityEngine;
using UnityEngine.InputSystem;
using static Paper;

public partial class Letter
{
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
        firstBinding=true;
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
        readerId=card.id;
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
            selectedFigure=selectedFigure==Figure.Doll ? Figure.Cat : Figure.Doll;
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
        for(int i=0;i<3;i++)
        {
            float x=258+257*i;
            bool selected=(int)selectedFigure==i;
            var row=new Rect(x,172,244,128);
            bool hover=i<2 && row.Contains(Event.current.mousePosition);
            Plate(row,Print("CardStock"),selected?Cream:Ghost);
            if (i==1) PaperDollIcon(x+122,209);
            else Picture(i==0?"Marks/Cat":"Marks/Pen",x+94,182,56,56,null,i==0?1:.5f);
            Face(Copy.models[i],new Rect(x,237,244,29),21,selected?Berry:Blue,TextAnchor.MiddleCenter);
            Face(Copy.modelLines[i],new Rect(x,265,244,27),14,Buckram,TextAnchor.MiddleCenter);
            Fill(x,296,244,selected?5:2,selected?Red:hover?Blue:BrassInk);
            if(i<2 && Hit(row)) { selectedFigure=(Figure)i; focusId=true; PaperAction(turnLeaf); }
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

    void PaperDollIcon(float x,float y)
    {
        Fill(x-18,y+4,36,21,Petrol);
        Fill(x-22,y-19,44,32,Blue);
        Fill(x-18,y-15,36,24,Cream);
        Fill(x-9,y-6,4,6,Ink);
        Fill(x+5,y-6,4,6,Ink);
        Fill(x-18,y+10,36,5,Red);
        var saved=AtAngle(new Vector2(x,y-19),-30);
        Fill(x,y-25,14,7,Leaf);
        GUI.matrix=saved;
    }
}
