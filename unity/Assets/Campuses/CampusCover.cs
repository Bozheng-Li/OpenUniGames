using UnityEngine;
using UnityEngine.InputSystem;

public partial class Letter
{
    ExploreJournal serviceJournal;
    ExploreJournal ServiceJournal => serviceJournal ??= new ExploreJournal();

    void OpenServices(CampusMode mode)
    {
        CampusDoor.Open(mode);
        coverPage=CoverPage.Campuses;
    }

    void ServiceInput(Keyboard keys)
    {
        if(changingPage)return;
        ServiceJournal.Read(TouchDeck.Pointer);
        int slot=CampusDoor.Selection(ServiceJournal,keys);
        if(slot==CampusDoor.Cancel)BackToCover();
        else if(slot>=0)
        {
            changingPage=true;
            CampusDoor.Enter(slot);
        }
    }

    void CampusMenu()
    {
        if(Event.current.type!=EventType.Repaint)return;
        if(serviceJournal==null)ServiceJournal.Read(TouchDeck.Pointer);
        ServiceJournal.Begin();
        try { CampusDoor.Paint(ServiceJournal,null); }
        finally { ServiceJournal.End(); }
    }

    internal void Arrived(CampusMode mode)
    {
        optionFocus=0;
        menuFocus=mode==CampusMode.Duo?1:0;
        if(mode==CampusMode.Duo)coverPage=CoverPage.Duo;
        else if(HasProgress||dataRepaired)coverPage=CoverPage.Plot;
        else StartTrip();
    }
}

internal sealed partial class ExploreMode
{
    void Start()
    {
        if(!CampusDoor.Take())return;
        if(CampusDoor.Mode!=CampusMode.Explore){book.Arrived(CampusDoor.Mode);return;}
        if(!Offer(HasEntry))return;
        day=CampusDoor.Day;
        Enter(archive.Last);
    }

    void SwitchCampus(Keyboard keys)
    {
        int index=CampusDoor.Selection(ui,keys);
        if(index==CampusDoor.Cancel){Turn(Page.Walking);return;}
        if(index<0)return;
        dirty=true;
        if(!Save())return;
        page=Page.Leaving;
        CampusDoor.Enter(index);
    }
}
