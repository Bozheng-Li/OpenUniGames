using UnityEngine;
using static UnityEngine.Mathf;
using static Campus;
using static Paper;

public partial class Letter {
    Vector3 trackingPoint, anticipation;
    float heldHeading;
    static float RoomBlend(Vector3 p){
        float Door(Vector3 center,float x,float z,float border){
            float distance=Max(Abs(p.x-center.x)-x,Abs(p.z-center.z)-z);
            return SmoothStep(1,0,Clamp01(distance/border));
        }
        return Max(SlotInfluence(p),
            Max(Door(Sites[4],2.1f,1.92f,2.18f),Door(Sites[10],2.32f,2.58f,1.98f)));
    }
    static Vector3 Pan(Vector3 current,Vector3 desired,float dt)=>
        Vector3.Lerp(current,desired,1-Exp(-dt/.30f));

    void FrameWalk(float dt,out Vector3 view,out Vector3 offset){
        Vector3 motion=P-trackingPoint;trackingPoint=P;motion.y=0;
        bool reset=dt>=1||title||edit!=null||ring>=0||motion.sqrMagnitude>2.25f;
        if(reset){anticipation=Vector3.zero;heldHeading=0;}
        else if(!map&&!paused&&openedCard<0){
            float pace=motion.magnitude/Max(.0001f,dt);
            if(pace>.18f){
                anticipation=Pan(anticipation,motion.normalized*Clamp01(pace/3.4f),dt);
                heldHeading=.16f;
            }else if((heldHeading-=dt)<0)anticipation=Pan(anticipation,Vector3.zero,dt);
        }
        float inside=RoomBlend(P);
        float gateWeight=1-SmoothStep(0,1,InverseLerp(2,7,Max(Abs(P.z),Abs(P.x)-2.7f)));
        float ahead=1-SmoothStep(0,1,anticipation.magnitude);
        float idleZ=S==11&&P.z>5||S==10&&P.z>Sites[10].z?-1.08f:1.13f;
        Vector3 lead=V(anticipation.x*1.81f,0,anticipation.z*1.54f+idleZ*ahead);
        lead*=Lerp(1,.48f,inside);
        float yaw=Lerp(5+gateWeight*8+anticipation.x*12,-35,inside);
        view=P+V(-.7f*gateWeight,.73f)+lead;
        offset=Quaternion.Euler(0,yaw,0)*V(0,Lerp(4.77f,3.46f,inside),-7.11f);
        // Leading the frame must not let the optical centre outrun the cat.
        offset-=lead*.26f;
        var strip=P-Sites[6];
        if(strip.sqrMagnitude<82)
        {
            float amount=SmoothStep(1,0,InverseLerp(5.213f,8.841f,strip.magnitude));
            view=Vector3.Lerp(view,P+V(-.234f*strip.x,1.023f,.942f),amount);
            offset=Vector3.Lerp(offset,V(.024f,3.442f,-5.558f),amount);
        }
        var square=P-Sites[5];
        if(square.sqrMagnitude<81)
        {
            float approach=SmoothStep(1,0,InverseLerp(3.585f,8.957f,square.magnitude));
            Vector3 hunt=Sites[5]+V(.299f*square.x,.527f,.194f*square.z);
            view=Vector3.Lerp(view,hunt,approach);
            offset=Vector3.Lerp(offset,V(-.346f,6.537f,-6.224f),approach);
        }
        var garden=P-Sites[3];
        if(garden.sqrMagnitude<59)
        {
            float amount=SmoothStep(1,0,InverseLerp(3.3f,7.56f,garden.magnitude));
            view=Vector3.Lerp(view,P+V(-garden.x*.308f,.573f,.847f-garden.z*.225f),amount);
            offset=Vector3.Lerp(offset,V(1.32f,5.87f,-6.73f),amount);
        }
        var classPosition=P-Sites[4];
        if(classPosition.sqrMagnitude<150&&classPosition.x< -3.176f&&Abs(classPosition.z)<3.821f)
        {
            float comeIn=SmoothStep(0,1,InverseLerp(-11.473f,-7.449f,classPosition.x));
            comeIn*=SmoothStep(0,1,InverseLerp(-3.176f,-4.012f,classPosition.x));
            comeIn*=SmoothStep(1,0,InverseLerp(.989f,3.821f,Abs(classPosition.z)));
            view=Vector3.Lerp(view,P+V(1.049f,1.161f,0),comeIn);
            offset=Vector3.Lerp(offset,V(-5.69f,2.722f,-1.617f),comeIn);
        }
        if(campus.OpenClass>.001f&&classPosition.sqrMagnitude<144)
        {
            float balcony=SmoothStep(0,1,InverseLerp(Campus.Lecture+.471f,Campus.Landing,P.y));
            float farDoor=SmoothStep(0,1,InverseLerp(.7f,4,Abs(classPosition.x)));
            float reveal=campus.OpenClass;
            float forward=Lerp(.581f,.196f,balcony);
            float tilt=Lerp(3.597f,2.291f,balcony);
            float swivel=Lerp(-.61f,1.584f,farDoor)*-Sign(classPosition.x);
            if(classPosition.x< -3.772f)swivel=-.42f;
            view=Vector3.Lerp(view,P+V(-.117f*classPosition.x,.931f+1.037f*balcony,forward),reveal);
            offset=Vector3.Lerp(offset,V(swivel,tilt,-4.784f-balcony*1.477f),reveal);
        }
        var reading=P-Sites[10];
        if(Abs(reading.x)<8.33f&&Abs(reading.z)<8.66f)
        {
            float amount=(1-SmoothStep(0,1,InverseLerp(6.39f,8.541f,Abs(reading.z))))*
                (1-SmoothStep(0,1,InverseLerp(6.11f,8.316f,Abs(reading.x))));
            float along=campus.FromNorth?-1:1;
            float hallway=SmoothStep(0,1,InverseLerp(1.361f,4.624f,Abs(reading.z)));
            float alcove=SmoothStep(1,0,InverseLerp(.361f,1.682f,Abs(reading.x)))*
                SmoothStep(1,0,InverseLerp(2.063f,3.919f,Abs(reading.z)));
            var direct=P+V(0,.688f,along*(.318f+hallway*1.13f));
            var arm=V(-along*2.413f,4.147f+hallway*.37f,-along*(4.152f+hallway*.966f));
            // Keep the indoor lens under pendant lights on either approach to the aisle.
            direct=Vector3.Lerp(direct,P+V(.197f,.996f,.44f*along),alcove);
            arm=Vector3.Lerp(arm,V(-along*.728f,1.42f,-along*4.812f),alcove);
            view=Vector3.Lerp(view,direct,amount);
            offset=Vector3.Lerp(offset,arm,amount);
        }
        if(inside>.01f && Atlas.Nearest(P)==0)
        {
            view=Vector3.Lerp(view,P+V(0,.81f,.42f),inside);
            offset=Vector3.Lerp(offset,V(2.09f,2.46f,-2.62f),inside);
        }
        if(gateWeight>0)
        {
            float reveal=gateWeight*SmoothStep(0,1,InverseLerp(-.85f,-4.31f,P.z));
            view+=V(-.381f,.73f,.123f)*reveal;
            offset+=V(.181f,-.41f,-1.311f)*reveal;
        }
    }
    static bool CheckRig(){
        if(!CheckZoom())return false;
        if(RoomBlend(Sites[4])<.99f||RoomBlend(Sites[10])<.99f||RoomBlend(V(2.3f,0,3))<.99f)return false;
        if(RoomBlend(Sites[4]+V(-6))>.01f||RoomBlend(Sites[10]+V(0,0,6))>.01f)return false;
        foreach(int fps in new[]{30,60,120}){
            var facing=Vector3.right;
            for(int i=0;i<fps*3/10;i++)facing=Pan(facing,Vector3.forward,1f/fps);
            if(Abs(facing.z-.63212f)>.001f||Abs(facing.x-.36788f)>.001f)return false;
        }
        return true;
    }
}
