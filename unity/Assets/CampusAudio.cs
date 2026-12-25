using UnityEngine;
using static UnityEngine.Mathf;
using static Campus;
using static Paper;

public partial class Letter {
    const string AirKey="Foldbook.Audio.Air", ActionKey="Foldbook.Audio.Action";
    const int SampleRate=22050;
    readonly AudioSource[] beds=new AudioSource[4];
    readonly int[] soundSites={2,5,8,10};
    readonly AudioClip[,] steps=new AudioClip[4,3];
    readonly System.Random noise=new System.Random(1978);
    AudioSource stepsPlayer, gestures;
    AudioClip lift,crease,turnLeaf;
    bool ambience,effects;
    int variation;

    AudioClip PrintSound(string name,float duration,System.Func<float,float,float,float,float> sample){
        int count=RoundToInt(duration*SampleRate);
        var data=new float[count];float low=0,mid=0,peak=0;
        for(int i=0;i<count;i++){
            float t=i/(float)SampleRate;
            float white=(float)noise.NextDouble()*2-1;
            low+=(white-low)*.034f;mid+=(white-mid)*.32f;
            float fade=Clamp01(Min(t,duration-t)/Min(.035f,duration*.05f));
            data[i]=sample(t,low,mid-low,white-mid)*fade;
            peak=Max(peak,Abs(data[i]));
        }
        if(!(peak>.00001f)||float.IsInfinity(peak))throw new System.InvalidOperationException(name);
        for(int i=0;i<count;i++)data[i]*=.72f/peak;
        var clip=AudioClip.Create(name,count,1,SampleRate,false);
        if(!clip.SetData(data,0))throw new System.InvalidOperationException(name);
        return clip;
    }
    static float Pulse(float t,float centre,float width){float d=(t-centre)/width;return Exp(-d*d);}
    static float LeafWave(float t,float l,float m,float h){
        float flick=Pulse(t,.092f,.039f)+.7f*Pulse(t,.37f,.028f);
        return m*flick+(.46f*l+.175f*h)*Pulse(t,.21f,.121f);
    }
    void PrepareCampusAudio(){
        ambience=replay||LocalRecords.GetInt(saveSpace+AirKey,1)!=0;
        effects=replay||LocalRecords.GetInt(saveSpace+ActionKey,1)!=0;
        stepsPlayer=gameObject.AddComponent<AudioSource>();gestures=gameObject.AddComponent<AudioSource>();
        for(int i=0;i<beds.Length;i++){
            var source=beds[i]=gameObject.AddComponent<AudioSource>();
            source.loop=true;source.volume=0;source.playOnAwake=false;
        }
        beds[0].clip=PrintSound("Ink Lake",9,(t,l,m,h)=>{
            float wash=.56f+.24f*Sin(t*3.48f)+.14f*Sin(t*5.59f);
            float a=Repeat(t,2.25f);
            return wash*(l+.29f*m)+.105f*Pulse(a,.31f,.064f)*Sin(2*PI*(570*a+360*a*a))+.052f*Pulse(a,.46f,.045f)*Sin(2*PI*853*a);
        });
        beds[1].clip=PrintSound("Paper Wings",11,(t,l,m,h)=>{
            float group=Pulse(t,2.5f,.55f)+Pulse(t,8,.86f);
            float flap=Pulse(Repeat(t,.185f),.085f,.041f);
            float coo=Pulse(t,4.92f,.2f)+Pulse(t,5.41f,.29f);
            return .08f*l+group*flap*(l+.5f*m+.083f*h)+coo*.11f*Sin(2*PI*317*t+6*Sin(t*17));
        });
        beds[2].clip=PrintSound("Ginkgo",10,(t,l,m,h)=>{
            float gust=.46f+.3f*Sin(1.88f*t)+.17f*Sin(3.14f*t);
            return l*.68f+gust*(m*.42f+h*.119f)*(.64f+.36f*Sin(49*t+Sin(13*t)*4));
        });
        beds[3].clip=PrintSound("Reading Room",13,(t,l,m,h)=>.13f*l+LeafWave(t-2,l,m,h)+.81f*LeafWave(t-8.8f,l,m,h));
        foreach(var source in beds)source.Play();
        lift=PrintSound("Curl",.31f,(t,l,m,h)=>Pulse(t,.124f,.087f)*(.22f*Sin(2*PI*(215*t+589*t*t))+l+.19f*m));
        crease=PrintSound("Bone folder",.24f,(t,l,m,h)=>Pulse(t,.105f,.058f)*(m+.28f*h)+Pulse(t,.18f,.013f)*(l+.22f*Sin(2*PI*656*t)));
        turnLeaf=PrintSound("Turn page",.52f,LeafWave);
        for(int k=0;k<3;k++){
            float resonance=151+k*16;
            steps[0,k]=PrintSound("Card",.18f,(t,l,m,h)=>Exp(-35*t)*(l+.25f*m+.18f*Sin(2*PI*resonance*t)));
            steps[1,k]=PrintSound("Pier",.23f,(t,l,m,h)=>Exp(-23*t)*(.46f*Sin(2*PI*resonance*t)+.17f*Sin(PI*resonance*5*t)+m*.31f));
            steps[2,k]=PrintSound("Leaves",.24f,(t,l,m,h)=>(m+.39f*h)*(Pulse(t,.043f,.021f)+.62f*Pulse(t,.12f,.047f)));
            steps[3,k]=PrintSound("Snow",.265f,(t,l,m,h)=>(l+.19f*m)*Pulse(t,.089f,.079f)*(.65f+.35f*Sin(t*resonance)));
        }
    }
    void PaperAction(AudioClip action){if(!replay&&effects&&gestures&&action)gestures.PlayOneShot(action,.31f);}
    void Footfall(){
        if(replay||!effects)return;
        int kind=Night?3:Gap(P,Sites[8])<8?2:Gap(P,Sites[2])<4?1:0;
        variation=(variation+1+noise.Next(2))%3;
        stepsPlayer.pitch=.95f+.1f*(float)noise.NextDouble();
        stepsPlayer.PlayOneShot(steps[kind,variation],.18f);
    }
    static float Proximity(Vector3 p,int site)=>SmoothStep(1,0,InverseLerp(3,12,Gap(p,Sites[site])));
    void MixCampus(float dt){
        float blend=1-Exp(-dt*4);
        bool reading=map||bookOpen||openedCard>=0||edit!=null||ring>=0;
        music.mute=!mail.music;music.pitch=Lerp(music.pitch,Night?.82f:1,blend);
        music.volume=Lerp(music.volume,paused?.021f:reading?.044f:.082f,blend);
        sounds.mute=stepsPlayer.mute=gestures.mute=!effects;
        for(int i=0;i<beds.Length;i++){
            var source=beds[i];source.mute=!ambience;
            float amount=Proximity(P,soundSites[i]);
            source.volume=Lerp(source.volume,amount*(paused?.03f:reading?.076f:.19f),blend);
            source.panStereo=Clamp((Sites[soundSites[i]].x-P.x)*.082f,-.54f,.54f);
        }
    }
    void SetPreference(string key,ref bool enabledNow){
        enabledNow=!enabledNow;
        if(!replay){LocalRecords.SetInt(saveSpace+key,enabledNow?1:0);LocalRecords.Save();}
    }
    bool AudioCheck(){
        for(int i=0;i<beds.Length;i++){
            if(Proximity(Sites[soundSites[i]],soundSites[i])!=1||Proximity(Sites[0],soundSites[i])!=0)return false;
            var audio=beds[i].clip;var values=new float[audio.samples];if(!audio.GetData(values,0))return false;
            float peak=0;foreach(float value in values)peak=Max(peak,Abs(value));if(peak<.7f||peak>.73f)return false;
        }
        ambience=effects=false;MixCampus(1);bool muted=sounds.mute&&gestures.mute&&stepsPlayer.mute;
        foreach(var source in beds)muted&=source.mute;
        ambience=effects=true;MixCampus(1);return muted&&!sounds.mute&&!beds[0].mute;
    }
}
