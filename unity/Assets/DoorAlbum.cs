using System;
using System.Collections;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

public partial class Letter
{
    bool WalkAtDoor(Vector3 at)
    {
        for(int n=0;n<960;n++)
        {
            var d=at-P;
            d.y=0;
            if(d.sqrMagnitude<.0049f)return true;
            Walk(d,false,1f/90);
        }
        Debug.LogError($"BLOCKED room passage {P} to {at}");
        return false;
    }

    IEnumerator InspectRooms()
    {
        string[] args=Environment.GetCommandLineArgs();
        int slot=Array.IndexOf(args,"-foldwings");
        string[] names=slot<0?null:args[slot+1].Split(',');
        int passed=0;
        mail.stage=12;
        mail.part=0;
        mail.repairs=3;
        mail.bridges=11;
        mail.bits=2047;
        foreach(var b in campus.bridges)
        {
            for(int i=0;i<b.fold.Length;i++)b.fold[i]=b.pattern[i]-(i==0?0:b.pattern[i-1]);
            b.bound=true;
            b.Pose(1,true);
        }
        foreach(var room in campus.interiors)
        {
            var place=room.info;
            string id=place.id;
            if(names!=null&&Array.IndexOf(names,id)<0)continue;
            notice=0;
            P=place.Front;
            if(!Ground(P,out float y,true))
            {
                Debug.LogError($"BLOCKED {id} approach {P}");
                continue;
            }
            P+=V(0,y-P.y);
            if(place.OpenAmount(P)>.03f)
            {
                var away=P-place.Threshold;
                away.y=0;
                int steps=0;
                while(place.OpenAmount(P)>.03f&&steps++<19)P+=away.normalized*.127f;
                if(!Ground(P,out y,true))
                {
                    Debug.LogError($"BLOCKED {id} exterior {P}");
                    continue;
                }
                P=V(P.x,y,P.z);
            }
            View(1);
            string name="Door-"+id;
            float height=Max(3.42f,place.floors*CampusScale.Read.storey);
            if(id=="EastGate")height=9.183f;
            float distance=id=="EastGate"?16.59f:Max(height*1.498f,place.width*.799f)+place.depth*.792f;
            float yaw=id switch
            {
                "Design"=>-55,
                "TeachingC"=>-56,
                "NorthSports"=>-118,
                "MoonBay"=>23,
                "Chulan"=>-9,
                "Conference"=>33,
                "Humanities"=>-46,
                "TeachingE"=>38,
                "Electronics"=>-56,
                "Business"=>-51,
                "NorthGate"=>-5,
                "Qianjiang"=>-16,
                "EastGate"=>-68,
                _=>13
            };
            float tilt=id switch {"TeachingC" or "Design" or "Electronics" or "Business" or "Humanities" or "Conference"=>37, "MoonBay"=>26,"Chulan"=>22,"NorthSports"=>56,"FieldTwo" or "SouthSports"=>47,_=>18};
            Vector3 aim=place.origin+V(0,height*.531f,-place.depth*.19f);
            if(id=="EastGate")aim=place.origin+V(0,4.212f);
            Vector3 arm=Quaternion.Euler(tilt,yaw,0)*Vector3.back*distance;
            yield return Study(name+"-Wide",aim+arm,aim,54);
            yield return Photo(name+"-Player");
            Debug.Log($"PORTICO_VIEW {id} P={P} neighbour={neighbour?.info.id} visit={visit?.info.id} eye={cam.transform.position} angle={cam.transform.eulerAngles} lift={following.Lift:F2} reach={following.Reach:F2}");
            if(!WalkAtDoor(place.Front))continue;
            if(!WalkAtDoor(place.Threshold))continue;
            yield return Photo(name+"-Threshold");
            if(!WalkAtDoor(place.Interior))continue;
            View(1);
            if(exhibit!=room||!LookInside()||(mail.visits&(1L<<room.slot))==0)throw new InvalidOperationException("Missing exhibition at "+id);
            yield return Photo(name+"-Room");
            var detail=room.Object;
            Vector3 closeup=id switch
            {
                "Business"=>V(-2.044f,1.593f,-.182f),
                "NorthSports"=>V(.73f,.326f,1.523f),
                "FieldTwo" or "SouthSports"=>V(.526f,.537f,-1.072f),
                "Swimming"=>V(-1.781f,.423f,-1.469f),
                "MoonBay"=>V(.977f,.472f,-1.61f),
                "EastGate"=>V(-1.592f,.548f,-.71f),
                "YouthSquare"=>V(-1.302f,.497f,-1.883f),
                "Chulan"=>V(-.771f,1.199f,1.579f),
                "Jinsha" or "Qianjiang"=>V(-1.681f,1.258f,-1.781f),
                _=>V(1.11f,1.27f,-2.271f)
            };
            yield return Study(name+"-Detail",detail+closeup,detail,44);
            if(!WalkAtDoor(place.Threshold)||!WalkAtDoor(place.Front))continue;
            passed++;
            Debug.Log($"PORTICO {id} exterior={P} floor={place.door.y:F3} visit={place.Interior} floors={place.floors}");
        }
        int requested=names?.Length??CampusAtlas.Current.places.Length;
        Debug.Log($"PORTICOS {passed}/{requested}");
        if(requested!=passed)throw new InvalidOperationException("A doorway or an exhibit failed inspection");
    }
}
