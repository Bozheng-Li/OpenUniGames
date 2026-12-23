using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;

public partial class Letter
{
    Footprints floors;
    static Vector3 South=>Sites[0];
    bool afloat=>!Crossing&&S==2&&I>0;
    bool snowSteps=>S>10||S==10&&I>0;
    bool NearSlot(Vector3 at,float margin)
    {
        var slot=Atlas.site[0];
        var delta=at-South-slot.room;
        return Abs(delta.z)<slot.volume.z+margin&&Abs(delta.x)<slot.volume.x+margin;
    }

    bool BridgeFloor(Vector3 point,int id,out float y,out bool channel)
    {
        var road=Atlas.road[id];
        var delta=point-road.centre;
        float z=Vector3.Dot(delta,road.axis);
        float x=Abs(Vector3.Dot(delta,road.Side));
        channel=false;
        y=0;
        if(x>road.channel*.5f)return false;
        if(road.patch>mail.repairs&&Abs(z+road.Span*.5f+road.notch)<.243f&&x<road.width*.5f-.037f)
        {
            channel=true;
            return false;
        }
        if(Abs(z)>road.Span*.5f)return false;
        channel=true;
        var b=campus.bridges[id];
        return b.bound&&b.Surface(point,out y);
    }

    bool Ground(Vector3 p,out float y,bool planning=false)
    {
        y=0;
        if(!Atlas.Contains(p))return false;
        if(afloat)
        {
            var local=p-Sites[2];
            y=.316f;
            return Abs(local.x)<1.301f&&Abs(local.z)<.411f;
        }
        for(int i=0;i<11;i++)
        {
            if((Atlas.road[i].centre-p).sqrMagnitude>31)continue;
            bool pass=BridgeFloor(p,i,out var height,out bool channel);
            if(!channel)continue;
            y=height;
            return pass&&(planning||Abs(p.y-y)<.611f+Air);
        }

        Vector3 gate=p-South;
        if(Abs(gate.x)<4.109f&&Abs(gate.z)<4.8f)
        {
            if(NeedPrints&&gate.z>=-2.56f)return false;
            if(Abs(gate.z+.295f)<.35f&&Abs(gate.x)<3.213f&&S==0&&(gate.x<0||I==0))return false;
            if(Atlas.AtSlit(p)&&!planning&&side<.97f)return false;
        }
        var snow=p-Sites[10];
        if(snowSteps&&Abs(snow.x)<=1.189f)
        {
            var scale=CampusScale.Read;
            int tread=FloorToInt((-snow.z-scale.snowOrigin)/scale.snowTread);
            if(tread>=0&&tread<(Atlas.edition>=3?scale.snowRise.Length:6))
            {
                if(!planning&&S==10&&P.z>=Sites[10].z-scale.snowOrigin&&Air<.317f)return false;
                y=.187f+scale.snowRise[tread];
                return true;
            }
        }

        if(S>2&&Atlas.Pontoon(p,out y))return floors.ClearPontoon(p,y);
        Vector3 pyramid=p-Sites[1];
        if(Max(Abs(pyramid.x),Abs(pyramid.z))<1.648f)return false;
        bool slim=side>.97f&&!planning||planning&&NearSlot(p,.397f);
        if(!floors.Sample(p,planning?0:Air,slim,planning,out y,out bool deck))return false;
        if(!Atlas.Shoreline(p,deck,ref y))return false;
        if(!deck&&Max(Abs(pyramid.x),Abs(pyramid.z))<3.47f)y=.34f;
        return true;
    }

    bool OverWaterOrGap(Vector3 p)
    {
        if(Atlas.Wet(p))return true;
        for(int i=0;i<Atlas.road.Length;i++)
        {
            var r=Atlas.road[i];
            var q=p-r.centre;
            if(Abs(Vector3.Dot(q,r.axis))<r.Span*.5f&&Abs(Vector3.Dot(q,r.Side))<r.channel*.5f)return true;
        }
        return false;
    }
}
