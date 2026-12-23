using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.SceneManagement;
using static Paper;

public partial class Letter
{
    int pauseFocus;
    static int PauseCount=>Application.isMobilePlatform?3:4;

    void GetPreferences()
    {
        showControls=LocalRecords.GetInt(saveSpace+CaptionKey,1)!=0;
        lowMotion=LocalRecords.GetInt(saveSpace+MotionKey,0)!=0;
        if(!replay&&LocalRecords.HasKey(saveSpace+ThemeKey))
            mail.music=LocalRecords.GetInt(saveSpace+ThemeKey)!=0;
    }

    const string ThemeKey="Foldbook.Theme";

    void ToggleSetting(int i)
    {
        switch(i)
        {
            case 0:SetPreference(ThemeKey,ref mail.music);break;
            case 1:SetPreference(AirKey,ref ambience);break;
            case 2:SetPreference(ActionKey,ref effects);break;
            case 3:SetPreference(CaptionKey,ref showControls);break;
            case 4:SetPreference(MotionKey,ref lowMotion);break;
            case 5:if(title)OpenFlyleaf();else BackToCover();return;
            case 6:OpenColophon();FlipColophon(1);return;
            case 7:BackToCover();return;
        }
        PaperAction(turnLeaf);
    }

    void Preferences()
    {
        Desk(StoryText.Get("ReadingBreak.001"),"Settings");
        for(int i=0;i<5;i++)
        {
            (string line,bool active)=i switch {
                0=>(StoryText.Get("ReadingBreak.002"),mail.music),
                1=>(StoryText.Get("ReadingBreak.003"),ambience),
                2=>(StoryText.Get("ReadingBreak.004"),effects),
                3=>(StoryText.Get("ReadingBreak.005"),showControls),
                _=>(leaf.motion,lowMotion)
            };
            var row=new Rect(429,174+i*(title?47:55),416,43);
            if(optionFocus==i||row.Contains(Event.current.mousePosition))Plate(row,Print("Band"),Ghost);
            Face(line,new Rect(row.x+29,row.y,247,row.height),20);
            Face(active?StoryText.Get("ReadingBreak.006"):StoryText.Get("ReadingBreak.007"),new Rect(row.x+308,row.y,40,row.height),18,active?Petrol:Dull);
            if(active)Picture("Paw",row.x+347,row.y+6,35,35);
            else Write("○",row.x+347,row.y+6,35,35,26,Buckram);
            if(Hit(row))ToggleSetting(i);
        }
        if(title)
        {
            if(Flag(new Rect(460,414,355,43),leaf.replay,optionFocus==5,18))OpenFlyleaf();
            if(Flag(new Rect(460,467,355,43),MenuText.Text.manual,optionFocus==6,18))ToggleSetting(6);
        }
        else Face(StoryText.Get("ReadingBreak.008"),new Rect(400,469,477,38),16,Buckram,TextAnchor.MiddleCenter);
        if(Flag(new Rect(490,524,294,45),StoryText.Get("ReadingBreak.009"),optionFocus==(title?7:5),18))BackToCover();
    }

    void PauseInput(Keyboard key)
    {
        bool back=key.escapeKey.wasPressedThisFrame;
        bool enter=key.eKey.wasPressedThisFrame||key.enterKey.wasPressedThisFrame;
        if(inSettings)
        {
            optionFocus=(optionFocus+6+Rows(key))%6;
            if(back)BackToCover();
            else if(enter)ToggleSetting(optionFocus);
            return;
        }
        pauseFocus=(pauseFocus+Rows(key)+PauseCount)%PauseCount;
        if(back)PlayChoice(0);
        else if(enter)PlayChoice(pauseFocus);
    }

    void PauseAtPage()
    {
        paused=true;
        pauseFocus=0;
        coverPage=CoverPage.Start;
    }

    void PlayChoice(int choice)
    {
        if(choice==0){paused=false;pauseFocus=0;return;}
        if(choice==1){coverPage=CoverPage.Preferences;optionFocus=0;return;}
        if(replay)return;
        if(choice==2)
        {
            if(paired)Leave();
            else
            {
                Save();
                title=true;
                SceneManager.LoadScene(0,LoadSceneMode.Single);
            }
            return;
        }
        Save();
        Application.Quit();
    }

    void PauseMenu()
    {
        if(inSettings){Preferences();return;}
        Desk(paired?StoryText.Get("ReadingBreak.010"):StoryText.Get("ReadingBreak.011"),"Bookmark");
        for(int i=0;i<PauseCount;i++)
        {
            string line=i switch {
                0=>StoryText.Get("ReadingBreak.012"),
                1=>StoryText.Get("ReadingBreak.013"),
                2=>paired?StoryText.Get("ReadingBreak.014"):StoryText.Get("ReadingBreak.015"),
                _=>paired&&!box.Hosting?StoryText.Get("ReadingBreak.016"):StoryText.Get("ReadingBreak.017")
            };
            if(Flag(new Rect(458,213+i*67,362,50),line,pauseFocus==i,20))PlayChoice(i);
        }
        for(int i=0;i<4;i++)Ticket(i,new Vector2(521+i*81,532),30,i<Stamps,i*2-3);
    }
}
