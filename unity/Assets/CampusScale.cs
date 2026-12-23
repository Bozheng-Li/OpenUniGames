using System;
using UnityEngine;

[Serializable]
public sealed class CampusScale
{
    public float avatar,depth,storey,door,doorWidth,step,tread,chair,desk,rail,lamp,tree,street,path,alley,bicycle;
    public float snowTread,snowOrigin;
    public float[] snowRise;
    public float lecture,landing,seminarAngle,innovationDeck,innovationPleat;
    static CampusScale paper;
    public static CampusScale Read=>paper??=Load();

    static CampusScale Load()
    {
        var scale=JsonUtility.FromJson<CampusScale>(Resources.Load<TextAsset>("Measurements").text);
        if(scale.snowRise==null||scale.snowRise.Length<6||scale.snowTread<.3f||scale.avatar<=0||scale.door<=scale.avatar||scale.storey<scale.door||
           scale.lecture<scale.door||scale.landing-scale.lecture<scale.door||
           scale.innovationDeck<scale.storey*2||scale.innovationPleat is <45 or >78||
           scale.seminarAngle is <1 or >91||scale.doorWidth<1||Mathf.Abs(scale.depth*18-scale.avatar)>.002f)
            throw new FormatException("Inconsistent model scale");
        return scale;
    }

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    static void Release()=>paper=null;
}
