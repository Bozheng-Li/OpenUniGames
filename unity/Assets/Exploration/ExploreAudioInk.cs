using System;
using static UnityEngine.Mathf;

internal enum ExploreTone
{
    Bow, String, Wood, Reed, Breeze, Cricket,
    Handle, Slip, Wick, Paper, Deck, Court, Hall, Leaves, Snow
}

// A small set of reusable mono samples. Synthesis runs once when opening the walk.
internal static class ExploreAudioInk
{
    internal const int Rate = 22050;
    const float Circle = 2*PI;
    const float Peak = .72f;

    static float Duration(ExploreTone sound)
    {
        switch (sound)
        {
            case ExploreTone.Bow: return 7.83f;
            case ExploreTone.String: return 3.68f;
            case ExploreTone.Wood: return 1.63f;
            case ExploreTone.Reed: return 3.36f;
            case ExploreTone.Breeze: return 6.91f;
            case ExploreTone.Cricket: return .702f;
            case ExploreTone.Handle: return .71f;
            case ExploreTone.Slip: return .574f;
            case ExploreTone.Wick: return .923f;
            default: return .316f;
        }
    }

    static float Swell(float time, float centre, float width)
    {
        float x = (time-centre)/width;
        return Exp(-x*x);
    }

    static float Instrument(ExploreTone sound, float t, float grain)
    {
        switch (sound)
        {
            case ExploreTone.Bow:
                // The long fundamental and a second, lightly detuned course come in separately.
                float bow = Circle*164.8138f*t;
                float arc = SmoothStep(0,1,t/.94f)*SmoothStep(1,0,(t-3.97f)/3.8f);
                float pull = bow+.086f*Sin(t*3.1f)+.057f*Sin(t*12.76f);
                return arc*((.76f+.087f*Sin(t*1.63f))*Sin(pull) + .18f*Sin(bow*1.0023f+.63f)
                    + .235f*Sin(pull*2)+.126f*Sin(bow*3.0004f+.27f)+.057f*Sin(4*pull)+.054f*grain);
            case ExploreTone.String:
                float pluck = Circle*293.6648f*t;
                float flex = pluck+.15f*(1-Exp(-21*t));
                float decay = Exp(-1.13f*t);
                return SmoothStep(0,1,t/.029f)*decay*(.68f*Sin(flex)+.21f*Sin(pluck*1.003f)
                    + decay*(.36f*Sin(2.002f*flex)+.17f*Sin(3.001f*flex))
                    + Exp(-8.7f*t)*(.159f*Sin(pluck*4.013f)+.49f*grain));
            case ExploreTone.Wood:
                float head = Circle*220*t;
                return SmoothStep(0,1,t/.021f)*(.68f*Sin(head)*Exp(-3.1f*t)
                    + .22f*Sin(2.734f*head)*Exp(-12*t) + .17f*Sin(4.09f*head)*Exp(-18*t)
                    + grain*Swell(t,.019f,.014f));
            default:
                float reed = Circle*391.995f*t+.185f*Sin(27.4f*t+.52f*Sin(t*6.1f))+
                    .34f*Sin(t*1.31f)-.66f*Exp(-10*t);
                float breath = SmoothStep(0,1,t/.29f)*SmoothStep(1,0,(t-1.37f)/1.93f);
                return breath*(.83f+.057f*Sin(t*4.08f))*(Sin(reed)
                    + .139f*Sin(2*reed+.16f)+.161f*Sin(3*reed)+grain*.224f);
        }
    }

    static float Detail(ExploreTone sound, float t, float low, float grain, float air, int variation)
    {
        float tone = Circle*t;
        switch (sound)
        {
            case ExploreTone.Breeze:
                float gust = .79f+.14f*Sin(1.58f*t)+.084f*Sin(3.79f*t+Sin(.79f*t));
                return gust*(.73f*low+.184f*grain+.024f*air);
            case ExploreTone.Cricket:
                float chirp = Swell(t,.078f,.038f)+.79f*Swell(t,.182f,.044f)
                    + .46f*Swell(t,.336f,.047f)+.63f*Swell(t,.512f,.059f);
                return chirp*(.54f*Sin(tone*1719+3.19f*Sin(60*t))+
                    .37f*Sin(tone*1791+2.71f*Sin(44*t))+.25f*grain);
            case ExploreTone.Handle:
                return Exp(-7.1f*t)*(.8f*Sin(tone*783.99f)+.32f*Sin(tone*1175)+.14f*Sin(tone*1944))
                    + .45f*grain*Swell(t,.019f,.013f);
            case ExploreTone.Slip:
                return (low+.48f*grain+.096f*air)*Swell(t,.077f,.047f)
                    + .157f*Sin(440*tone)*Swell(t,.103f,.077f)
                    + .15f*Sin(659.25f*tone)*Swell(t,.238f,.119f);
            case ExploreTone.Wick:
                return (low+.235f*grain)*Swell(t,.062f,.042f) + .27f*Sin(293.66f*tone)*Swell(t,.174f,.127f)
                    + .185f*Sin(440*tone+.1f*Sin(t*17))*Swell(t,.318f,.222f);
        }

        // Heel compression, a rolling toe and a later brush are staggered for each surface.
        float heel = Swell(t,.033f+.002f*variation,.024f);
        float toe = Swell(t,.108f+.006f*variation,.045f);
        float brush = .73f*low+.39f*grain+.052f*air;
        float body = tone*(129+variation*8)+.398f*Sin(37*t);
        switch (sound)
        {
            case ExploreTone.Deck:
                return heel*(low+.15f*grain)+.24f*toe*brush
                    + Swell(t,.055f,.055f)*(.194f*Sin(body*1.202f)+.061f*Sin(body*2.403f));
            case ExploreTone.Court:
                return heel*(.7f*low+.123f*Sin(body*.784f))
                    + .67f*toe*brush+.044f*Sin(body*2.147f)*Swell(t,.132f,.023f);
            case ExploreTone.Hall:
                return heel*(low+.178f*grain+.179f*Sin(body*1.7f))+.146f*toe*brush
                    + .075f*Sin(body*1.662f)*Swell(t,.102f,.035f);
            case ExploreTone.Leaves:
                return (brush+.19f*grain+.052f*air)*(.58f*heel+toe+.47f*Swell(t,.184f,.041f));
            case ExploreTone.Snow:
                return (low+.19f*grain)*(.55f*heel+toe)*(.828f+.126f*Sin(t*115));
            default:
                return heel*(low+.089f*grain+.121f*Sin(body)) + toe*(.47f-.085f*variation)*brush;
        }
    }

    internal static float[] Print(ExploreTone sound, int variation = 0)
    {
        float seconds = Duration(sound);
        int count = RoundToInt(seconds*Rate);
        var samples = new float[count];
        uint seed = (uint)(15689+variation*319+(int)sound*1721);
        float low = 0, mid = 0, high = 0, peak = 0;
        float fade = sound == ExploreTone.Breeze ? .173f : .017f;
        for (int i = 0; i < count; ++i)
        {
            seed ^= seed << 13;
            seed ^= seed >> 17;
            seed ^= seed << 5;
            float air = (seed >> 8)*(1f/8388608)-1;
            high += .47f*(air-high);
            mid += .214f*(high-mid);
            low += .056f*(mid-low);
            float t = i/(float)Rate;
            float value = sound <= ExploreTone.Reed ? Instrument(sound,t,mid-low)
                : Detail(sound,t,low,mid-low,high-mid,variation);
            if (sound == ExploreTone.String || sound == ExploreTone.Wood)
            {
                if (i >= 1379) value += .167f*samples[i-1379];
                if (i >= 2573) value += .103f*samples[i-2573];
            }
            samples[i] = value*Clamp01(Min(t,seconds-t)/fade);
            peak = Max(peak,Abs(samples[i]));
        }
        if (!(peak > .00001f) || !float.IsFinite(peak)) throw new InvalidOperationException(sound.ToString());
        float gain = Peak/peak;
        for (int i = 0; i < count; ++i) samples[i] *= gain;
        return samples;
    }
}
