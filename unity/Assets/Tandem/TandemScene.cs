using System;
using UnityEngine;

/// <summary>Host-owned poses on one local paper stage. The stage root carries its world offset.</summary>
[Serializable]
public sealed class TandemScene
{
    public int chapter, beat, fireSkin, waterSkin, fireGear, waterGear, fireHurt, waterHurt;
    public Vector3 fire, water, fireDir, waterDir, fireGoal, waterGoal, beast;
    public float time, beatTime, progress, danger, exit, fireWalk, waterWalk, fireAir, waterAir;
    public bool firing, pouring, rescuing, leafTaken, shield, firePress, waterPress;
    public bool fireReady, waterReady, paused, clear, waiting, far, finished;
    public int speech, line, eventId, attempt, epoch, unlocked;
    public float rescue, remaining, turn, primed, retry;
}
