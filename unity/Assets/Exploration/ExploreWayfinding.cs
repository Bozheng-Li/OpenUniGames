using System;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal sealed partial class ExploreStreets
{
#pragma warning disable CS0649
    [Serializable] sealed class Fork
    {
        public float x, z;
        public int first, second;
    }

    [Serializable] sealed class SignBook
    {
        public Fork[] forks;
    }
#pragma warning restore CS0649

    // Building and faculty share the existing science tower. The west lab
    // canopy and central stair are separate arrivals on that one facade.
    static void TechnologyDirectory(ExplorePress page, ExploreLayout.Point site)
    {
        var lab = site.entrance - site.centre;
        float left = lab.x - .17f, lintel = lab.z + 1.677f;
        for (int i = -1; i <= 1; i += 2)
            page.Box(left + i * 1.543f, 2.704f, lintel + .079f, .067f, .569f, .089f, "345564");
        page.Box(left, 2.736f, lintel + .093f, 4.24f, .067f, .342f, "d8a262");
        page.Sign(site.sign, V(left, 2.964f, lintel), 4.18f, .493f);
        page.Box(1.415f, 2.61f, 4.296f, 2.866f, .099f, .367f, "d8a262");
        page.Sign(Campus.Names[(int)CampusAtlas.Landmark.Innovation],
            V(1.415f, 2.601f, 4.077f), 2.643f, .465f);
    }

    void Wayfinding()
    {
        var notes = JsonUtility.FromJson<SignBook>(Resources.Load<TextAsset>("ExploreSigns").text);
        var signs = Page("College lanes");
        var words = JsonUtility.FromJson<ExploreWords>(Resources.Load<TextAsset>("ExploreZh").text);
        foreach (var fork in notes.forks)
        {
            var pin = V(fork.x, .025f, fork.z);
            var cut = signs.Prop(pin);
            cut.Box(0, .067f, 0, .335f, .132f, .226f, "80573f");
            cut.Box(0, .183f, 0, .202f, .115f, .168f, "dfad6b");
            cut.Box(0, .736f, 0, .13f, 1.443f, .093f, "345564");
            cut.Box(0, 1.489f, 0, .18f, .069f, .14f, Gold);
            Label(fork.first, 1.247f);
            Label(fork.second, .792f);

            void Label(int id, float y)
            {
                int prior = Campus.Names.Length;
                var place = id < prior ? null : lots[id - prior];
                var name = place == null ? words.sites[id] : place.sign;
                var end = place == null ? atlas.centres[id] : place.entrance;
                float length = Clamp(name.Length * .221f + .242f, 1.367f, 2.896f);
                cut.Sign(name, V(.11f, y, -.096f), length, .353f);
                var pivot = V(-length * .5f - .113f, y, -.103f);
                float turn = Round(Atan2(pin.x - end.x, end.z - pin.z) * 4 / PI) * PI / 4;
                var up = V(-Sin(turn), Cos(turn));
                var side = V(Cos(turn), Sin(turn));
                cut.Box(pivot.x, y, -.061f, .37f, .365f, .06f, "d88345");
                cut.Box(pivot.x, y, -.079f, .343f, .333f, .038f, "a24b36");
                cut.Beam(pivot - up * .101f, pivot + up * .107f, .04f, .015f, Cream);
                foreach (float s in new[] { -1, 1 })
                    cut.Beam(pivot + up * .108f, pivot + side * (s * .092f), .038f, .013f, Cream);
            }
        }
        signs.Finish();
    }
}
