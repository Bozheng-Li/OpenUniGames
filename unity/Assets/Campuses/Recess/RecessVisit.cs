using UnityEngine;
using UnityEngine.InputSystem;

// Only an explicitly requested walk opens the invitation on arrival.
// Passing the venue or picking it on the map never interrupts exploration.
public sealed partial class CampusVisit
{
    RecessGame recess;
    bool goingToGame;
    bool ShowRecess => recess!=null && !voyage.Riding && !ui.Scenic &&
        emoteWheelGui?.IsOpen!=true && diyWorkshop?.IsOpen!=true;
    bool AtGame => room==recess.Venue || (Here-recess.Venue.Door).sqrMagnitude<=spec.reach*spec.reach;

    bool RequestRecess(Keyboard keys,Mouse mouse)
    {
        if (!ShowRecess || !recess.Requested(keys,mouse)) return false;
        if (voyage.Busy || jump>0) { Tell(pass.wait); return true; }
        OpenRecess();
        return true;
    }

    void OpenRecess()
    {
        recess.Open(AtGame);
        Turn(Page.Recess);
    }

    void RecessInput(Keyboard keys)
    {
        var action=recess.Input(keys,Mathf.Min(.1f,Time.unscaledDeltaTime));
        if (action==RecessGame.Action.Stay) return;
        Turn(Page.Walking);
        if (action!=RecessGame.Action.Go) return;
        supper.Stop();
        target=null;
        goingToGame=trail.Aim(recess.Venue.Door);
        if (!goingToGame) { Tell(W.blocked); return; }
        target=recess.Venue;
        until=0;
    }

    void CheckRecessWalk()
    {
        if (!goingToGame) return;
        if (target!=recess.Venue) { goingToGame=false; return; }
        if (trail.Moving) return;
        goingToGame=false;
        if (AtGame && jump<=0) OpenRecess();
    }
}
