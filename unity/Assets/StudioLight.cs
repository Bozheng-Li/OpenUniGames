using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using static Campus;

public partial class Letter
{
    Light windowLight;
    Quaternion windowAxis;
    Color stockLight;
    float exposure,evening,autumnWash,summerWash;
    Material canopy;
    static readonly Color springSky=Dye("8acee2"),summerSky=Dye("63bce4"),autumnSky=Dye("f5be81");
    static readonly Color springHaze=Dye("ffe9dc"),summerHaze=Dye("fff1d6"),autumnHaze=Dye("ffd7a4");
    static readonly Color snowHaze=Dye("355776"),inkSky=Dye("163955"),nightLamp=Dye("c4e5ff");
    static readonly Color lowSun=Dye("ffcd88");

    void OpenStudio()
    {
        windowLight=RenderSettings.sun;
        if(!windowLight)windowLight=GameObject.Find("West window").GetComponent<Light>();
        windowAxis=windowLight.transform.rotation;
        stockLight=windowLight.color;
        exposure=windowLight.intensity;
        canopy=new Material(Resources.Load<Shader>("Sky"));
        canopy.mainTexture=Resources.Load<Material>("Stocks/Stationery").mainTexture;
        cam.clearFlags=CameraClearFlags.Skybox;
        RenderSettings.skybox=canopy;
        Shader.SetGlobalVector("_ReadingRoom",Sites[10]);
        Shader.SetGlobalVector("_Heliotropes",Sites[6]);
    }

    void LightPaper(float dt)
    {
        int season=Atlas.site[zone].season;
        float transition=dt>=1?1:1-Exp(-dt*1.47f);
        float night=S>=10?SmoothStep(1,0,InverseLerp(11,20,Gap(P,Sites[10]))):0;
        evening=Lerp(evening,night,transition);
        autumnWash=Lerp(autumnWash,season==2?1:0,transition);
        summerWash=Lerp(summerWash,season==1?1:0,transition);
        Color SkyBand(Color spring,Color summer,Color fall,Color winter)=>
            Color.Lerp(Color.Lerp(Color.Lerp(spring,summer,summerWash),fall,autumnWash),winter,evening);
        cam.backgroundColor=RenderSettings.fogColor=SkyBand(springHaze,summerHaze,autumnHaze,snowHaze);
        canopy.SetColor("_High",SkyBand(springSky,summerSky,autumnSky,inkSky));
        canopy.SetColor("_Horizon",cam.backgroundColor);
        windowLight.transform.rotation=Quaternion.Euler(0,81f*autumnWash+19f*evening,0)*windowAxis*
            Quaternion.Euler(summerWash*9-autumnWash*10+evening*5,0,0);
        windowLight.color=Color.Lerp(Color.Lerp(stockLight,lowSun,autumnWash),nightLamp,evening);
        windowLight.intensity=exposure*Lerp(1,.44f,evening);
        Shader.SetGlobalFloat("_Morning",campus.SunTravel);
        Shader.SetGlobalFloat("_Evening",evening);
        Shader.SetGlobalFloat("_Sunset",autumnWash);
    }
}
