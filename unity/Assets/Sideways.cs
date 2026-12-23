using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static Paper;

public partial class Letter
{
    bool edgeLatch,modifierWithStep;
    float sideHelp;

    void ReadModifier(Event ev)
    {
        if(!LensInput||ev.type!=EventType.KeyDown)return;
        // macOS can report a modified movement key before the device has reported the modifier itself.
        if(ev.shift&&ev.keyCode is KeyCode.W or KeyCode.S or KeyCode.A or KeyCode.D or
            KeyCode.LeftArrow or KeyCode.RightArrow or KeyCode.UpArrow or KeyCode.DownArrow)modifierWithStep=true;
    }

    bool EdgeHeld(Keyboard keys)
    {
        bool moving=keys.wKey.isPressed||keys.sKey.isPressed||keys.aKey.isPressed||keys.dKey.isPressed||
            keys.upArrowKey.isPressed||keys.downArrowKey.isPressed||keys.leftArrowKey.isPressed||keys.rightArrowKey.isPressed;
        bool held=keys.shiftKey.isPressed||keys.leftShiftKey.isPressed||keys.rightShiftKey.isPressed;
        if(held||!moving||keys.leftShiftKey.wasReleasedThisFrame||keys.rightShiftKey.wasReleasedThisFrame)
            modifierWithStep=false;
        if(held)edgeLatch=false;
        if(keys.qKey.wasPressedThisFrame&&!held)
        {
            edgeLatch=!edgeLatch;
            sideHelp=Time.unscaledTime+2.5f;
            PaperAction(turnLeaf);
        }
        return edgeLatch||held||modifierWithStep;
    }

    static float SlotInfluence(Vector3 at)
    {
        var entry=Atlas.site[0];
        var d=at-entry.origin-entry.room;
        float lateral=1-SmoothStep(0,1,InverseLerp(entry.volume.x,entry.volume.x+1.12f,Abs(d.x)));
        float depth=1-SmoothStep(0,1,InverseLerp(entry.volume.z+.31f,entry.volume.z+2.46f,Abs(d.z)));
        return lateral*depth;
    }

    Vector3 GuideSlot(Vector3 step)
    {
        if(Abs(step.z)<.001f||Abs(step.x)>.26f*Abs(step.z))return step;
        var slot=Atlas.site[0];
        var delta=P-slot.origin-slot.room;
        if(delta.z*step.z>.0001f||Abs(delta.x)>slot.volume.x+.16f||Abs(delta.z)>slot.volume.z+1.27f)return step;
        var dx=MoveTowards(delta.x,0,Abs(step.z)*.93f)-delta.x;
        return Vector3.ClampMagnitude(V(dx,0,step.z),step.magnitude);
    }

    static float GateChannel(Vector3 at)
    {
        var entry=Atlas.site[0];
        var d=at-entry.origin-entry.room;
        float lateral=SmoothStep(1,0,InverseLerp(.49f,1.48f,Abs(d.x)));
        float first=SmoothStep(0,1,InverseLerp(-2.13f,-.18f,at.z-entry.origin.z));
        float last=SmoothStep(1,0,InverseLerp(1.98f,5.59f,d.z));
        return first*last*lateral;
    }

    void ViewSlit(ref Vector3 view,ref Vector3 offset)
    {
        float align=GateChannel(P);
        if(align<.001f)return;
        var slot=Atlas.site[0];
        var centre=slot.origin+slot.room;
        float clearance=P.z-centre.z;
        float size=Clamp(sights.Size,.417f,2.07f);
        var aim=P+V((centre.x-P.x)*.19f,.885f+.29f*Air,.13f);
        bool reverse=Cos(sights.Yaw*Deg2Rad)<0;
        // Share the opening with the actor until the camera clears the underside of the wing.
        float crossing=SmoothStep(0,1,InverseLerp(-.47f,1.45f,clearance));
        float leaving=SmoothStep(0,1,InverseLerp(1.17f,4.69f,clearance));
        float eye=Clamp(size*4.82f,3.18f,7.7f);
        var low=V(centre.x,South.y+2.235f,P.z-eye);
        var sill=V(centre.x,South.y+2.345f,slot.origin.z+1.125f);
        var high=V(centre.x,South.y+Clamp(5.14f*size,3.05f,8.35f),Max(sill.z,P.z-eye));
        var at=Vector3.Lerp(Vector3.Lerp(low,sill,crossing),high,leaving);
        if(reverse)
        {
            aim.z-=.29f;
            at=aim+V(0,.68f,1).normalized*Clamp(6.12f*size,3.46f,9.31f);
        }
        view=Vector3.Lerp(view,aim,align);
        offset=Vector3.Lerp(offset,at-aim,align);
    }

    void ClearEave(ref Vector3 next)
    {
        if(Cos(sights.Yaw*Deg2Rad)<0||P.z<South.z-.27f)return;
        float factor=GateChannel(P);
        if(factor<.001f)return;
        // The soft boom may trail behind the commanded path, especially during a jump.
        if(next.z<South.z+.872f)
        {
            next.y=Lerp(next.y,Min(next.y,South.y+2.384f),factor);
            next.x=Lerp(next.x,Atlas.site[0].room.x+South.x,factor);
        }
    }

    void EdgeHint()
    {
        if(edgeLatch||sideHelp>Time.unscaledTime)
        {
            Picture("Band",20,532,218,37,Cream);
            Write(edgeLatch?StoryText.Get("Sideways.001"):StoryText.Get("Sideways.002"),20,532,218,37,16,Blue);
        }
    }
}
