using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

// Local reprint of the campus room tone, paper wave, card footfalls and the existing
// A Letter in May motif. No AudioSource or preferences travel between scenes.
internal sealed class VisitSound : IDisposable
{
    readonly AudioSource music,room,garden,feet,paper,ring;
    readonly AudioClip turn,stamp,lift,fold,letter;
    readonly List<AudioClip> stock=new();
    readonly AudioClip[] steps=new AudioClip[3];
    readonly VisitAudio settings;
    readonly System.Random noise;
    int variation;

    internal VisitSound(GameObject owner,VisitAudio audio,bool melody,bool ambient,bool effects)
    {
        settings=audio;
        noise=new System.Random(audio.seed);
        AudioSource Source(AudioClip track=null)
        {
            var source=owner.AddComponent<AudioSource>();
            source.playOnAwake=false;
            source.spatialBlend=0;
            if(track!=null)
            {
                source.volume=0;
                source.loop=true;
                source.clip=track;
                source.Play();
            }
            return source;
        }
        feet=Source();
        paper=Source();
        ring=Source();
        room=Source(Print("Reading Room",13,(t,l,m,h)=>.13f*l+Wave(t-2,l,m,h)+.81f*Wave(t-8.8f,l,m,h)));
        garden=Source(Print("Ginkgo",10,(t,l,m,h)=>l*.68f+(.46f+.3f*Sin(1.88f*t)+.17f*Sin(3.14f*t))*
            (m*.42f+h*.119f)*(.64f+.36f*Sin(49*t+Sin(13*t)*4))));
        music=Source(Print("A letter in May",12,Melody));
        music.pitch=.86f;
        lift=Print("Curl",.31f,(t,l,m,h)=>Pulse(t,.124f,.087f)*(.22f*Sin(2*PI*(215*t+589*t*t))+l+.19f*m));
        turn=Print("Turn page",.52f,Wave);
        fold=Print("Concertina",.84f,(t,l,m,h)=>Wave(t,l,m,h)+.7f*Wave(t-.19f,l,m,h)+.49f*Wave(t-.33f,l,m,h));
        stamp=Print("Stamp",.52f,(t,l,m,h)=>Sin(t*2*PI*554)*Exp(-10*t)+.27f*Pulse(t,.045f,.026f)*m);
        letter=Print("A folded reply",1.23f,(t,l,m,h)=>Wave(t,l,m,h)+
            .16f*(Tone(t,392)+Tone(t-.14f,587.33f)+Tone(t-.34f,784)));
        for(int k=0;k<3;k++)
        {
            float f=151+k*16;
            steps[k]=Print("Card",.18f,(t,l,m,h)=>Exp(-35*t)*(l+.25f*m+.18f*Sin(2*PI*f*t)));
        }
        Mix(melody,ambient,effects,false,false,1);
    }

    static float Tone(float t,float frequency)=>t<0?0:Sin(2*PI*t*frequency)*Exp(-5*t)*Min(1,t*180);
    static float Pulse(float t,float center,float width)
    {
        float d=(t-center)/width;
        return Exp(-d*d);
    }
    static float Wave(float t,float l,float m,float h)
    {
        float flick=Pulse(t,.092f,.039f)+.7f*Pulse(t,.37f,.028f);
        return m*flick+(.46f*l+.175f*h)*Pulse(t,.21f,.121f);
    }

    static readonly int[] Harmony={3,0,-2,3};
    static readonly int[] Score={64,67,69,0,71,69,67,62,60,0,64,67,69,0,67,0,62,64,67,0,72,71,69,67,64,62,60,0,55,0,62,0};
    static float Melody(float t,float l,float m,float h)
    {
        int j=FloorToInt(t/.375f);
        int n=Score[j];
        float a=t%.375f,f=440*Pow(2,(n-69)/12f),bass=110*Pow(2,Harmony[j/8]/12f);
        return (n==0?0:(Sin(2*PI*f*a)+.2f*Sin(4*PI*f*a))*Exp(-8*a)*Min(1,a*100))
            +.29f*Sin(t*PI*2*bass)*Sin(PI*(t%1.5f)/1.5f);
    }

    AudioClip Print(string name,float length,Func<float,float,float,float,float> sample)
    {
        int rate=settings.sampleRate;
        var data=new float[RoundToInt(rate*length)];
        float low=0,mid=0,peak=0;
        for(int i=0;i<data.Length;i++)
        {
            float t=i/(float)rate;
            float white=(float)noise.NextDouble()*2-1;
            low+=(white-low)*.034f;
            mid+=(white-mid)*.32f;
            data[i]=sample(t,low,mid-low,white-mid)*Clamp01(Min(t,length-t)/Min(.035f,length*.05f));
            peak=Max(peak,Abs(data[i]));
        }
        if(!(peak>0) || !float.IsFinite(peak))throw new InvalidOperationException("Silent paper sample: "+name);
        for(int i=0;i<data.Length;i++)data[i]*=.72f/peak;
        var clip=AudioClip.Create(name,data.Length,1,rate,false);
        if(!clip.SetData(data,0))throw new InvalidOperationException("Unreadable clip: "+name);
        stock.Add(clip);
        return clip;
    }

    internal void Mix(bool melody,bool ambient,bool effects,bool inside,bool reading,float dt)
    {
        float blend=1-Exp(-4*dt);
        music.mute=!melody;
        garden.mute=room.mute=!ambient;
        feet.mute=paper.mute=ring.mute=!effects;
        music.volume=Lerp(music.volume,settings.music*(reading?.34f:inside?.55f:1),blend);
        garden.volume=Lerp(garden.volume,inside?0:settings.ambient,blend);
        room.volume=Lerp(room.volume,inside?settings.ambient:0,blend);
    }

    internal void Step(bool inside)
    {
        feet.pitch=(inside?.86f:.95f)+.1f*(float)noise.NextDouble();
        feet.PlayOneShot(steps[variation++%steps.Length],settings.step);
    }
    internal void Lift()=>paper.PlayOneShot(lift,settings.effect);
    internal void Land()=>feet.PlayOneShot(steps[0],settings.effect);
    internal void Turn()=>paper.PlayOneShot(turn,settings.effect);
    internal void Fold()=>paper.PlayOneShot(fold,settings.effect);
    internal void Letter()=>paper.PlayOneShot(letter,settings.effect);
    // The memory lamps use the existing stamp sound and respect the effects mute.
    internal void Chime(int key)
    {
        ring.pitch=.68f+.24f*key;
        ring.PlayOneShot(stamp,settings.effect*.84f);
    }
    internal void Pick(bool page)
    {
        ring.pitch=page?1.41f:1.09f;
        ring.PlayOneShot(stamp,settings.effect*(page?.92f:.52f));
    }
    public void Dispose()
    {
        foreach(var clip in stock)if(clip)UnityEngine.Object.Destroy(clip);
        stock.Clear();
    }
}

[Serializable]
internal sealed class VisitAudio
{
    public int sampleRate, seed;
    public float ambient, step, effect, music;
}
