using System;
using UnityEngine;

// Four clock faces share one instant, independent of the player's time zone.
internal sealed class ScutClock
{
    readonly Transform[] hours=new Transform[4], minutes=new Transform[4];
    float next;
    int last=-1;

    // The solid dials already stop the camera. Turning hands need no moving colliders.
    internal static bool IsHand(PaperModel halls,Transform part) =>
        halls.document==CampusDoor.ScutGzic+"Halls" &&
        (part.name.StartsWith("Minute_",StringComparison.Ordinal) || part.name.StartsWith("Hour_",StringComparison.Ordinal));

    internal static ScutClock Bind(PaperModel halls)
    {
        if (!halls.Find("Dial_0",out _)) return null;
        var clock=new ScutClock();
        for (int i=0;i<4;++i)
        {
            clock.hours[i]=halls.Part("Hour_"+i);
            clock.minutes[i]=halls.Part("Minute_"+i);
        }
        clock.Tick();
        return clock;
    }

    internal void Tick()
    {
        float now=Time.unscaledTime;
        if (now<next) return;
        next=now+1;
        Set(DateTime.UtcNow.AddHours(8));
    }

    internal void Set(DateTime local)
    {
        int value=(local.Hour%12)*60+local.Minute;
        if (last==value) return;
        last=value;
        var hour=Quaternion.Euler(0,0,-.5f*value);
        var minute=Quaternion.Euler(0,0,-6*local.Minute);
        for (int i=0;i<4;++i)
        {
            hours[i].localRotation=hour;
            minutes[i].localRotation=minute;
        }
    }
}
