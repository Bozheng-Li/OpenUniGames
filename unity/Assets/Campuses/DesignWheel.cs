using UnityEngine;
using static UnityEngine.Mathf;

// Folded vanes turn on the brass axle in the industrial design gallery.
// The pedestal and its walking volume remain stationary.
internal sealed class DesignWheel
{
    readonly Transform rotor;
    readonly Quaternion start;
    float speed, angle;

    DesignWheel(Transform part)
    {
        rotor=part;
        start=part.localRotation;
    }

    internal static DesignWheel Bind(PaperModel halls) =>
        halls.Find("DesignWheel",out var part) ? new DesignWheel(part) : null;

    internal void Step(Vector3 foot, float dt)
    {
        float target=145*SmoothStep(0,1,InverseLerp(5.7f,2.6f,(foot-rotor.position).magnitude));
        if (speed==0 && target==0) return;
        speed=MoveTowards(speed,target,dt*(target>speed ? 96 : 48));
        angle=Repeat(angle+speed*dt,360);
        rotor.localRotation=start*Quaternion.Euler(0,0,-angle);
    }
}
