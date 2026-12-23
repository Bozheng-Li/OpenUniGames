using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ExploreWalker
{
    float LampRise => treads == null ? .49f : 1.04f;
    Vector3 dodge;
    float ribbonFold, sleeveFold, poleLift, glanceLimit;

    bool BrushesWall()
    {
        foreach (var tip in crown)
            if (floors.Touches(sprout.TransformPoint(tip),.019f)) return true;
        return false;
    }

    bool CuffTouches(Vector3 point, float radius)
    {
        if (floors.Touches(point,radius)) return true;
        if (treads == null) return false;
        float foot = root.position.y;
        return treads.Height(point,radius,foot,foot+.54f) > point.y-radius;
    }

    // Let the shoulders lead around furniture. Keep each boot planted and
    // ease back to the walking cycle after passing the edge of the sheet.
    void ClearClothes(float dt, Vector3 upright, float tilt, float sidle)
    {
        dodge=Vector3.MoveTowards(dodge,Vector3.zero,dt*1.05f);
        dodge+=floors.ShoulderSpace(coat.position+dodge,.242f,.18f);
        dodge+=floors.ShoulderSpace(hood.position+dodge,.352f,.13f);
        dodge=Vector3.ClampMagnitude(dodge,.172f);
        coat.position+=dodge;

        // A steep look up at a sill can tip the leaves beyond the hood.
        // Reduce only the pitch, preserving the sideways glance.
        glanceLimit=Max(0,glanceLimit-dt*3);
        while (true)
        {
            hood.localRotation=Quaternion.Euler(upright+Vector3.right*(tilt*(1-glanceLimit)));
            if (glanceLimit>=1 || !BrushesWall()) break;
            glanceLimit=Min(1,glanceLimit+.1f);
        }

        ribbonFold=Max(sidle,ribbonFold-dt*3.5f);
        var flutter=ribbon.localRotation;
        var tucked=Quaternion.Euler(8,0,98);
        while (true)
        {
            ribbon.localRotation=Quaternion.Slerp(flutter,tucked,ribbonFold);
            if (ribbonFold>=1 ||
                !(floors.Touches(ribbon.TransformPoint(V(-.329f,.078f,.105f)),.032f) ||
                  floors.Touches(ribbon.TransformPoint(V(-.268f,.019f,.095f)),.07f) ||
                  floors.Touches(ribbon.TransformPoint(V(-.211f,-.08f,.106f)),.043f))) break;
            ribbonFold=Min(1,ribbonFold+.125f);
        }

        sleeveFold=Max(sidle,sleeveFold-dt*4);
        var swingFree=freeArm.localRotation;
        var closed=Quaternion.Euler(13,-9,37);
        while (true)
        {
            freeArm.localRotation=Quaternion.Slerp(swingFree,closed,sleeveFold);
            if (sleeveFold>=1 ||
                !(CuffTouches(freeArm.TransformPoint(V(-.119f,-.183f,-.095f)),.069f) ||
                  CuffTouches(freeArm.TransformPoint(V(-.105f,-.124f,-.056f)),.091f))) break;
            sleeveFold=Min(1,sleeveFold+.2f);
        }
    }

    // As a step rises under the cord, pivot the bamboo at the elbow.
    // Gravity keeps the shade vertical. Lower it gradually after the crest.
    void LiftOverStep(Vector3 foot, float dt)
    {
        Vector3 end=tassel.TransformPoint(V(0,-.143f));
        float low=Support(end,foot.y+LampRise,.132f);
        float gap=low+.07f-end.y;
        float wanted=0;
        if (gap>0)
        {
            var arm=staff.TransformPoint(Hook)-staff.position;
            float span=Max(.001f,arm.magnitude);
            float pitch=Asin(Clamp(arm.y/span,-1,1));
            wanted=Max(0,(Asin(Clamp((arm.y+gap)/span,-1,1))-pitch)*Rad2Deg);
        }
        poleLift=Clamp(Max(wanted,poleLift-123*dt),0,28);
        if (poleLift<=0) return;
        var horizontal=staff.TransformPoint(Hook)-staff.position;
        var vertical=cage.rotation;
        staff.rotation=Quaternion.AngleAxis(poleLift,Vector3.Cross(horizontal,Vector3.up))*staff.rotation;
        cage.rotation=vertical;
    }

    // At a jamb, the closest two faces may belong to different objects.
    // Rotate the whole grip by the smallest available arc. The cage is
    // suspended vertically, so its offset from the hook stays in world space.
    void ClearCorners(Vector3 at)
    {
        var hook=staff.TransformPoint(Hook);
        var palm=staff.TransformPoint(V(.187f,.046f,-.083f))-at;
        var upper=cage.TransformPoint(V(0,-.145f))-hook;
        var lip=cage.TransformPoint(V(0,-.286f))-hook;
        var lower=cage.TransformPoint(V(0,-.49f))-hook;
        var knot=tassel.TransformPoint(V(0,-.122f))-hook;
        bool Clear(Quaternion turn)
        {
            var tip=at+turn*(hook-at);
            var gripPoint=at+turn*palm;
            var silk=tip+knot;
            if (silk.y-.07f < Support(silk,at.y+LampRise,.076f) ||
                tip.y+lower.y-.093f < Support(tip+lower,at.y+LampRise,.162f)) return false;
            return !(floors.Touches(tip+lip,.233f) || floors.Touches(tip+lower,.219f) ||
                     floors.Touches(tip+upper,.178f) || floors.Touches(tip+knot,.064f) ||
                     floors.Touches(gripPoint,PalmRadius) ||
                     floors.Touches(Vector3.Lerp(gripPoint,tip,.5f),.052f) ||
                     floors.Touches(tip,.057f));
        }

        if (Clear(Quaternion.identity)) return;
        for (int degrees=4;degrees<=180;degrees+=4)
        {
            if (Clear(Quaternion.Euler(0,degrees,0))) { TurnArm(at,degrees); return; }
            if (Clear(Quaternion.Euler(0,-degrees,0))) { TurnArm(at,-degrees); return; }
        }
    }
}
