using UnityEngine;
using static UnityEngine.Mathf;

internal sealed partial class CampusCamera
{
    // Blend towards the indoor lens before crossing the doorway. The exterior
    // view and the shoulder camera use separate collision masks for each frame.
    ScutGuide.House ScutEntrance(Vector3 p,CampusSheet.Site room,CampusSheet.Site nearby,
        ref float altitude,ref float desiredPitch,ref float desiredReach,ref float fov,out float entry)
    {
        entry=0;
        var house=room?.house;
        if (room==null && page.lens==0 && nearby.house!=null)
        {
            var local=nearby.Local(p);
            float edge=Max(Abs(local.x)-.92f,Abs(local.z+nearby.d*.5f));
            entry=SmoothStep(0,1,InverseLerp(3.36f,.16f,edge));
            if (entry>0) house=nearby.house;
        }
        if (house==null) return null;
        float blend=room==null?entry:1;
        var inside=spec.inside;
        altitude=Lerp(altitude,1.16f,blend);
        fov=Lerp(fov,inside[0],blend);
        desiredPitch=Lerp(desiredPitch,Atan2(inside[1]-1.16f,inside[2])*Rad2Deg,blend);
        desiredReach=Lerp(desiredReach,Sqrt(Pow(inside[1]-1.16f,2)+Pow(inside[2],2)),blend);
        return house;
    }

    // The walking guard in the central stair well fills more than a storey.
    // Sight can clear its handrail. Sweep the actual paper from BindPaper in
    // these interiors, keeping the proxy walls for walking and flight.
    const int ScutPaperSight=1<<2;
    float scutRoomTilt;
    Vector3 ScutFollowRoom(ScutGuide.House h,Vector3 foot,Vector3 pivot,float ceiling,float dt,float entry,out float limit)
    {
        float Sight(Vector3 angle,float distance,float cap,Vector3 shift=default) =>
            Length(pivot,angle,distance,cap,ScutPaperSight,shift);
        var local=h.Shaft(h.site.Local(foot));
        float aisle=Max(Abs(local.x)-h.half,Max(-local.z,local.z-h.run-h.landing));
        float approach=SmoothStep(0,1,InverseLerp(1.55f,.17f,aisle));
        // Leave a shallow sight line below the hanging storey sign at the
        // stair mouth. Raise it for the handrail at the far landing.
        float bank=SmoothStep(0,1,InverseLerp(.85f,h.run+.14f,local.z));
        float tilt=Max(pitch,approach*(Lerp(20,43,bank)+pitchOffset*.6f));
        float range=Min(reach,Lerp(3.52f,2.28f,approach)*page.zoom);
        if(entry>0)range=Lerp(reach,range,entry);
        var travel=pivot-previousPivot;
        bool tracking=dt>.001f && dt<.18f && travel.sqrMagnitude<1;
        var lead=tracking?Vector3.ClampMagnitude(travel*(.25f/dt),.74f):Vector3.zero;
        Vector3 Back(float side,float elevation) => Quaternion.Euler(elevation,yaw+side,0)*Vector3.back;
        var normal=Back(0,tilt);
        float clear=Sight(normal,range,ceiling);
        if(lead.sqrMagnitude>.001f) clear=Min(clear,Sight(normal,range,ceiling+lead.y,lead)+.21f);
        float wanted=0,angle=tilt,best=Min(2.45f,clear)-Abs(shoulder)*.005f;
        if(clear<2.28f)
        {
            // Look over a chair or railing before moving sideways. A switch
            // from one shoulder to the other used to turn the view by 180°.
            for(int i=0;i<3;i++)
            {
                float elevation=Max(tilt,i==2?55:i==1?39:tilt);
                for(int j=0;j<5;j++)
                {
                    if(i==0 && j==0)continue;
                    float side=(j%2==1?1:-1)*((j+1)/2)*24;
                    var candidate=Back(side,elevation);
                    float distance=Sight(candidate,range,ceiling);
                    if(lead.sqrMagnitude>.001f && distance>best)
                        distance=Min(distance,Sight(candidate,range,ceiling+lead.y,lead)+.21f);
                    float score=Min(2.45f,distance)
                        -.008f*Abs(side)-.005f*Abs(side-shoulder)-.006f*(elevation-tilt);
                    if(score<=best+.048f)continue;
                    best=score;
                    wanted=side;
                    angle=elevation;
                }
            }
        }
        shoulder=MoveTowards(shoulder,wanted,dt*122);
        scutRoomTilt=MoveTowards(scutRoomTilt,angle,dt*112);
        var back=Back(shoulder,scutRoomTilt);
        limit=Sight(back,range,ceiling);
        // A jamb may be just outside the current ray. Leave room to brake
        // before it intersects the camera, including while rounding the bend.
        if(tracking)
        {
            var turn=Vector3.ClampMagnitude((back-previousBack)*(.24f/dt),.56f);
            for(int i=1;i<=6;i++)
            {
                float k=i/6f;
                var future=(back+turn*k).normalized;
                limit=Min(limit,Sight(future,range,ceiling+lead.y*k,lead*k)+1.32f*k);
            }
        }
        return back;
    }
}
