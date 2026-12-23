using System;
using UnityEngine;

// The walk owns time and input. This scope owns only its temporary presentation and discoveries.
internal sealed class ExploreClimate : IDisposable
{
    readonly Transform effects;
    readonly ExploreSeasons seasons;
    readonly ExploreLights lighting;
    readonly ExploreFinds scraps;
    float time;

    public int Nearby => scraps.Nearby;
    public int Found => scraps.Found;
    public bool CanLight => lighting.CanLight;
    public bool LitNow => lighting.LitNow;
    public int FindCount => scraps.Collected.Count;
    public int LampCount => lighting.Lit.Count;
    public int[] Finds => scraps.Collected.ToArray();
    public int[] Lamps => lighting.Lit.ToArray();
    public int CountOf(int kind) => scraps.CountOf(kind);
    public Vector3 LampPosition(int id) => lighting.Position(id);
    internal void Street(Renderer r, bool meadow) => seasons.Street(r, meadow);
    internal void Posts(Transform[] heads) => lighting.Posts(heads);

    public ExploreClimate(Transform root, Camera camera, Transform[] flakes, Transform[] lights,
        int[] finds, int[] lamps, ExploreTrail trail, Campus campus, ExploreWalker walker)
    {
        effects = Paper.Group(root, title: "Walking through the seasons");
        seasons = new ExploreSeasons(camera, flakes, campus);
        lighting = new ExploreLights(effects, camera, lights, lamps, walker);
        scraps = new ExploreFinds(effects, camera, trail, finds);
    }

    internal void RefreshLantern() => lighting.RefreshLantern(seasons.Evening);

    public void Apply(ExploreDay day)=>seasons.Configure(day);

    public void Tick(Vector3 player, bool night, bool use, float dt)
    {
        if (dt < 1) time += dt;
        seasons.Tick(player, night, time, dt);
        scraps.Tick(player, night, use, time, dt);
        lighting.Tick(player, seasons.Evening, use && Found < 0, dt);
    }

    public void Dispose()
    {
        if (effects) effects.gameObject.SetActive(false);
        seasons.Dispose();
        lighting.Dispose();
        scraps.Dispose();
        if (effects) UnityEngine.Object.Destroy(effects.gameObject);
    }
}
