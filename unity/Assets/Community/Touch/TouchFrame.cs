using System;
using UnityEngine;
using UnityEngine.InputSystem;

internal enum TouchPage { Menu, Walk, Ride, Campus, Adventure, Companion, Puzzle, Wheel, Choice, Read, Book, Tandem }

internal readonly struct TouchFrame
{
    internal readonly TouchPage Page;
    internal readonly bool Door,Library,Card,Transfer,InTransit,CanSkip,Airborne,Gliding;
    internal TouchFrame(TouchPage page,bool door=false,bool library=false,bool card=false,bool transfer=false,
        ExploreVoyage voyage=null)
    {
        Page=page;
        Door=door;
        Library=library;
        Card=card;
        Transfer=transfer;
        InTransit=voyage?.Busy==true;
        CanSkip=voyage?.CanSkip==true;
        Airborne=voyage?.Airborne==true;
        Gliding=voyage?.Mode==ExploreRide.Canopy;
    }
    internal bool Moving=>Page is TouchPage.Walk or TouchPage.Campus or TouchPage.Ride
        or TouchPage.Adventure or TouchPage.Companion or TouchPage.Tandem or TouchPage.Book;
    internal bool Sight=>Moving && Page is not (TouchPage.Tandem or TouchPage.Book);
    internal bool Exploring=>Page is TouchPage.Walk or TouchPage.Ride or TouchPage.Campus;
}

internal static class PaperViewport
{
    internal static Rect Safe
    {
        get
        {
            Rect r=Screen.safeArea;
            if(r.width<=0 || r.height<=0)return new Rect(0,0,Screen.width,Screen.height);
            return new Rect(r.x,Screen.height-r.yMax,r.width,r.height);
        }
    }

    internal static float Scale=>Mathf.Max(.01f,Mathf.Min(Safe.width/1280,Safe.height/720));
    internal static Vector2 Offset=>Safe.center-new Vector2(640,360)*Scale;
    internal static Matrix4x4 Matrix=>Matrix4x4.TRS(Offset,Quaternion.identity,new Vector3(Scale,Scale,1));
    internal static Rect Edges=>new((Safe.position-Offset)/Scale,Safe.size/Scale);
    internal static Vector2 Local(Vector2 screen)=>(new Vector2(screen.x,Screen.height-screen.y)-Offset)/Scale;
}

public partial class Letter
{
    internal TouchFrame TouchContext()
    {
        if(title||paused||panel||map||studying||replay||composing)return default;
        if(bookOpen||readingNote)return new TouchFrame(TouchPage.Read);
        if(ring>=0)return new TouchFrame(TouchPage.Wheel);
        if(choice>=0)return new TouchFrame(TouchPage.Choice);
        if(!LensInput)return new TouchFrame(TouchPage.Puzzle);
        return new TouchFrame(paired?TouchPage.Companion:TouchPage.Adventure,
            library:ByLibrary,card:!paired && nearCard>=0,transfer:paired);
    }
}

internal sealed partial class ExploreMode
{
    internal TouchFrame TouchContext()=>page==Page.Walking
        ?new TouchFrame(voyage.Riding?TouchPage.Ride:TouchPage.Walk,library:VisitingStacks,voyage:voyage):default;
}

public sealed partial class CampusVisit
{
    internal TouchFrame TouchContext()=>ready && page==Page.Walking ?
        new TouchFrame(voyage.Riding?TouchPage.Ride:TouchPage.Campus,door:AtDoor,voyage:voyage):default;
}

internal sealed partial class LibraryGate
{
    internal TouchFrame TouchContext()=>mode==Play.Free && !notes && !hidden ?
        new TouchFrame(TouchPage.Book):default;
}

[Serializable]
internal sealed class TouchText
{
    public string letter,invite,pause,lens,night,jump,walk,run,use,side,read,meet,hand,door,library,movie,up,down,land,boost,glide,shore,
        tool,assist,skip,back,hint,undo,submit,more,continueText,forward,reverse,left,right;
    public float deadzone,radius,tapDistance,lookScale;
    internal static TouchText Load()
    {
        var t=JsonUtility.FromJson<TouchText>(Resources.Load<TextAsset>("TouchZh").text);
        if(t==null || t.deadzone<0 || t.deadzone>=1 || t.radius<20 || t.radius>125 ||
            t.tapDistance<=0 || t.lookScale<=0 || string.IsNullOrWhiteSpace(t.jump))
            throw new InvalidOperationException("Check touch settings.");
        return t;
    }
}
