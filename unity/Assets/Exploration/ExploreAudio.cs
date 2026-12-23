using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using Site = CampusAtlas.Landmark;

public partial class Letter
{
    internal sealed class ExploreAudio : IDisposable
    {
        const float TrackHalfWidth = 1.08f, EffectRelease = .69f, FadeSeconds = .21f;
        const int Polyphony = 10;
        const float GestureGain = .58f;
        readonly Letter book;
        readonly ExploreWalker walker;
        readonly GameObject voices;
        readonly System.Random variation = new System.Random(4121);
        readonly ExploreAudioScore score;
        readonly AudioClip[,] clips = new AudioClip[(int)ExploreTone.Snow+1,3];
        readonly AudioSource[] parts = new AudioSource[Polyphony], steps = new AudioSource[2];
        readonly float[] gains = new float[Polyphony];
        readonly AudioSource bell, pocket, wick, insect, near, far;
        readonly List<Setting> original = new();
        float evening = -1, clock, pause = 1, scoreGain, impact, chimeGap, wickDelay = -1;
        double lastAudio = -1;
        int foot, variant;
        internal bool Music { get; set; }

        readonly struct Setting
        {
            readonly AudioSource source;
            readonly float pitch, pan, gain;
            readonly bool mute;

            internal Setting(AudioSource source)
            {
                this.source = source;
                pitch = source.pitch;
                pan = source.panStereo;
                gain = source.volume;
                mute = source.mute;
            }

            internal void Restore()
            {
                if (!source) return;
                source.pitch = pitch;
                source.panStereo = pan;
                source.volume = gain;
                source.mute = mute;
            }
        }

        internal ExploreAudio(Letter book, ExploreWalker walker)
        {
            this.book = book;
            this.walker = walker;
            Music = book.mail.music;
            voices = Paper.Group(book.transform, title: "Walking sounds").gameObject;
            original.Add(new Setting(book.music));
            original.Add(new Setting(book.gestures));
            foreach (var bed in book.beds) original.Add(new Setting(bed));
            // Keep the original score running in its own scene, silent for this visit alone.
            book.music.mute = true;
            book.gestures.pitch = .847f;
            book.gestures.volume = GestureGain;
            for (int i = 0; i < clips.GetLength(0); ++i)
            for (int k = 0; k < (i < (int)ExploreTone.Paper ? 1 : clips.GetLength(1)); ++k)
            {
                var tone = (ExploreTone)i;
                var data = ExploreAudioInk.Print(tone,k);
                var clip = AudioClip.Create(tone.ToString(),data.Length,1,ExploreAudioInk.Rate,false);
                if (!clip.SetData(data,0)) throw new InvalidOperationException(clip.name);
                clips[i,k] = clip;
            }
            for (int i = 0; i < parts.Length; ++i) parts[i] = Voice(book.music,0);
            score = new ExploreAudioScore(Phrase);
            steps[0] = Voice(book.stepsPlayer,-.101f);
            steps[1] = Voice(book.stepsPlayer,.101f);
            bell = Voice(book.gestures,.23f);
            pocket = Voice(book.gestures,-.13f);
            wick = Voice(book.gestures,.06f);
            insect = Voice(book.beds[0],-.66f);
            near = Wind(-.61f,1.037f,1.36f);
            far = Wind(.714f,.763f,4.72f);
        }

        AudioSource Voice(AudioSource bus, float pan)
        {
            var source = voices.AddComponent<AudioSource>();
            source.playOnAwake = false;
            source.panStereo = pan;
            source.outputAudioMixerGroup = bus.outputAudioMixerGroup;
            return source;
        }

        AudioSource Wind(float pan, float pitch, float offset)
        {
            var source = Voice(book.beds[0],pan);
            source.clip = clips[(int)ExploreTone.Breeze,0];
            source.volume = 0;
            source.loop = true;
            source.pitch = pitch;
            source.time = offset;
            source.Play();
            return source;
        }

        float Range(float low, float high) => Lerp(low,high,(float)variation.NextDouble());

        void Phrase(ExploreTone tone, float pitch, float gain, float pan)
        {
            if (tone == ExploreTone.Cricket)
            {
                if (!book.ambience) return;
                insect.pitch = pitch;
                insect.panStereo = pan;
                insect.PlayOneShot(clips[(int)tone,0],gain);
                return;
            }
            // A note has its own pitch and pan until its tail has died out.
            for (int i = 0; i < parts.Length; ++i)
            {
                var source = parts[i];
                if (source.isPlaying) continue;
                gains[i] = gain;
                source.volume = gain*scoreGain;
                source.pitch = pitch;
                source.panStereo = pan;
                source.clip = clips[(int)tone,0];
                source.Play();
                return;
            }
        }

        float Inside(Vector3 position)
        {
            float amount = Max(book.campus.InArena,book.campus.OpenClass);
            foreach (var site in Atlas.site) amount = Max(amount,site.RoomWeight(position));
            return amount;
        }

        ExploreDay sky;
        internal void Weather(ExploreDay day)=>sky=day;
        ExploreTone Surface(Vector3 p)
        {
            foreach (var bridge in Atlas.road)
            {
                var local = p-bridge.centre;
                if (Abs(Vector3.Dot(local,bridge.axis)) <= bridge.Span*.5f &&
                    Abs(Vector3.Dot(local,bridge.Side)) <= bridge.width*.5f) return ExploreTone.Deck;
            }
            foreach (var road in ExploreLayout.Roads)
            {
                if (road.type != "bridge") continue;
                for (int i = 1; i < road.line.Length; ++i)
                {
                    var delta = p-road.line[i-1];
                    var axis = road.line[i]-road.line[i-1];
                    delta.y = axis.y = 0;
                    float t = Clamp01(Vector3.Dot(delta,axis)/Max(.0001f,axis.sqrMagnitude));
                    if ((delta-axis*t).sqrMagnitude <= road.width*road.width*.25f) return ExploreTone.Deck;
                }
            }
            if (Inside(p) > .58f) return ExploreTone.Hall;
            var field = p-Atlas.centres[(int)Site.FieldHouse];
            if (Abs(Atlas.track.Deviation(field)) <= TrackHalfWidth) return ExploreTone.Court;
            foreach (var site in ExploreLayout.Points)
            {
                if (site.form is not ("track" or "basket" or "northcourts")) continue;
                var d = p-site.centre;
                if (Abs(d.x) < site.width*.5f && Abs(d.z) < site.depth*.5f) return ExploreTone.Court;
            }
            int nearest = Atlas.Nearest(p);
            if (nearest == (int)Site.InkLake && p.y > .17f) return ExploreTone.Deck;
            if (sky.weather==ExploreDay.Sky.Snow) return ExploreTone.Snow;
            var grove = p-Atlas.centres[(int)Site.GinkgoWalk];
            return grove.sqrMagnitude < 52 ? ExploreTone.Leaves : ExploreTone.Paper;
        }

        internal void Tick(Vector3 position, int found, bool litNow, float dt)
        {
            if (dt >= 1 || !book.effects) return;
            chimeGap = Max(0,chimeGap-dt);
            if (found >= 0 && !pocket.isPlaying)
            {
                pocket.pitch = .936f+.029f*(found%5);
                pocket.PlayOneShot(clips[(int)ExploreTone.Slip,0],.241f);
                impact = EffectRelease;
            }
            if (litNow && !wick.isPlaying) wickDelay = pocket.isPlaying ? .341f : 0;
            if (wickDelay >= 0)
            {
                wickDelay -= dt;
                if (wickDelay <= 0)
                {
                    wickDelay = -1;
                    wick.PlayOneShot(clips[(int)ExploreTone.Wick,0],.17f);
                    impact = EffectRelease;
                }
            }
            if (walker.FootDown)
            {
                var source = steps[foot];
                foot ^= 1;
                variant = (variant+1+variation.Next(2))%3;
                var floor = Surface(position);
                float gain = floor switch
                {
                    ExploreTone.Leaves => .133f,
                    ExploreTone.Paper => .152f,
                    ExploreTone.Deck => .16f,
                    _ => .18f
                };
                bool wet=sky.weather==ExploreDay.Sky.Rain && floor!=ExploreTone.Hall;
                if(wet)gain*=.76f;
                source.pitch = Range(.914f,1.069f)*(wet?.74f:1);
                source.PlayOneShot(clips[(int)floor,variant],gain*Range(.85f,1.06f)
                    *Lerp(.69f,1,walker.Effort)*(1-.31f*impact/EffectRelease));
            }
            if (impact > 0) chimeGap = Max(chimeGap,.93f);
            if (walker.Chime < .15f || chimeGap > 0) return;
            bell.pitch = Range(.93f,1.073f);
            bell.PlayOneShot(clips[(int)ExploreTone.Handle,0],Lerp(.029f,.077f,walker.Chime));
            chimeGap = Range(2.73f,4.68f);
        }

        internal void Mix(Vector3 at, bool night, bool quiet, float dt)
        {
            dt = Min(dt,.15f);
            clock += dt;
            float blend = 1-Exp(-dt*4);
            float indoors = Inside(at);
            float dusk = night ? 1 : 0;
            evening = evening < 0 ? dusk : MoveTowards(evening,dusk,dt/1.83f);
            pause = Lerp(pause,quiet ? .37f : 1,blend);
            impact = Max(0,impact-dt);
            float attention = impact/EffectRelease;
            scoreGain = MoveTowards(scoreGain,Music ? pause*(1-.147f*indoors-.173f*attention) : 0,
                dt/FadeSeconds);
            // The renderer can run faster or slower than playback during capture or heavy frames.
            double now = AudioSettings.dspTime;
            float elapsed = lastAudio >= 0 && now >= lastAudio ? Min(.25f,(float)(now-lastAudio)) : dt;
            lastAudio = now;
            score.Tick(elapsed,evening,indoors);
            for (int i = 0; i < parts.Length; ++i) parts[i].volume = gains[i]*scoreGain;

            book.gestures.mute = !book.effects;
            book.gestures.volume = GestureGain*(1-.59f*attention);
            float air = book.ambience ? pause*(1-.86f*indoors) : 0;
            float gust = .86f+.169f*Sin(.529f*clock+.21f*Sin(.173f*clock));
            near.volume = air*gust*Lerp(.093f,.056f,evening);
            far.volume = air*(1.49f-.62f*gust)*Lerp(.062f,.079f,evening);
            insect.volume = air*evening*(sky.season==1?1:sky.season==0?.4f:0);
            for (int i = 0; i < book.beds.Length; ++i)
            {
                var source = book.beds[i];
                source.mute = !book.ambience;
                int site = book.soundSites[i];
                float reach = Proximity(at,site);
                if (site != (int)Site.Library) reach *= 1-.77f*indoors;
                if (site == (int)Site.PigeonCourt) reach *= 1-.59f*evening;
                source.volume = Lerp(source.volume,reach*pause*.169f,blend);
                source.panStereo = Clamp((Atlas.centres[site].x-at.x)*.082f,-.54f,.54f);
            }
        }

        public void Dispose()
        {
            foreach (var setting in original) setting.Restore();
            if (voices) UnityEngine.Object.Destroy(voices);
            foreach (var clip in clips) if (clip) UnityEngine.Object.Destroy(clip);
        }
    }
}
