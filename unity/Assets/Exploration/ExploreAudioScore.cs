using System;
using static UnityEngine.Mathf;

// Independent breath, bass and plucked phrases. A phrase may finish in silence or be
// answered from the other side of the lane. There is no beat clock or looping song.
internal sealed class ExploreAudioScore
{
    static readonly int[] Roots = { 50, 55, 47, 52, 57, 55, 50, 52, 47, 55, 57 };
    static readonly int[][] Lines =
    {
        new[] { 62, 69, 66, 64 }, new[] { 59, 62, 69 }, new[] { 71, 69, 64 },
        new[] { 57, 62 }, new[] { 66, 64, 59, 62 }, new[] { 62, 66, 69, 74 },
        new[] { 69, 66 }, new[] { 64, 69, 71, 66 }, new[] { 62, 59, 57 }
    };
    static readonly float[] Spacing = { .51f, .823f, 1.34f, 1.053f, .681f, 1.78f };
    readonly System.Random pattern = new System.Random(7713);
    readonly Action<ExploreTone,float,float,float> play;
    int root, line, note;
    float bass, answer = 4.34f, pluck = .376f, cricket = 1.65f, side = -.29f;
    float harmony, harmonyPitch, harmonyPan, previousGap = .58f;

    internal ExploreAudioScore(Action<ExploreTone,float,float,float> play)
    {
        this.play = play;
    }

    float Range(float low, float high) => Lerp(low,high,(float)pattern.NextDouble());
    static float Pitch(int from, int to) => Pow(2,(to-from)/12f);

    internal void Tick(float dt, float evening, float indoors)
    {
        bass -= dt;
        if (bass <= 0)
        {
            float pitch = Pitch(52,Roots[root]);
            harmonyPan = -Sign(side)*Range(.26f,.44f);
            play(ExploreTone.Bow,pitch,Range(.133f,.154f),-harmonyPan*.63f);
            // Let the upper string join the bow a little later, a fifth or an octave above.
            harmony = Range(.41f,1.12f);
            harmonyPitch = pitch*(pattern.Next(5)==0 ? 2 : 1.499f)*Range(.999f,1.001f);
            root = (root+1+(pattern.Next(5)==0 ? 1 : 0))%Roots.Length;
            bass = Range(4.61f,5.94f)/pitch;
        }
        if (harmony > 0 && (harmony -= dt) <= 0)
            play(ExploreTone.Bow,harmonyPitch,Range(.126f,.154f),harmonyPan);

        pluck -= dt;
        if (pluck <= 0)
        {
            bool wood = note == 0 ? pattern.Next(3) == 0 : pattern.Next(6) == 0;
            int key = Lines[line][note];
            if (wood && key > 62) key -= 12;
            if (!wood && evening > .65f && key >= 69) key -= 12;
            play(wood ? ExploreTone.Wood : ExploreTone.String, Pitch(wood ? 57 : 62,key),
                Range(.279f,.338f)*(1-.073f*evening),side+Range(-.095f,.095f));
            if (++note < Lines[line].Length)
            {
                float gap = Spacing[pattern.Next(Spacing.Length)];
                if (Abs(gap-previousGap) < .25f) gap *= gap < .85f ? 1.88f : .62f;
                previousGap = gap;
                pluck = gap*Range(.92f,1.18f)*(1+.31f*evening);
            }
            else
            {
                note = 0;
                line = (line+1+pattern.Next(Lines.Length-1))%Lines.Length;
                side = -Sign(side)*Range(.17f,.43f);
                pluck = Range(1.66f,3.74f)+.86f*evening;
            }
        }

        answer -= dt;
        if (answer <= 0)
        {
            int key = Lines[line][pattern.Next(Lines[line].Length)];
            if (key < 60) key += 12;
            play(ExploreTone.Reed,Pitch(67,key),Range(.079f,.104f),-side*.93f);
            answer = Range(6.87f,12.7f);
        }

        cricket -= dt;
        if (cricket > 0) return;
        if (evening > .24f && indoors < .83f)
            play(ExploreTone.Cricket,Range(.807f,1.154f),Range(.011f,.023f),Range(-.8f,.8f));
        cricket = Range(2.47f,6.13f);
    }
}
