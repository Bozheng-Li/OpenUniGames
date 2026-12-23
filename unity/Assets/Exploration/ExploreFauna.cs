using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

/// <summary>Keep the flock's walk and flight. Add attention to the swimmers and perched birds.</summary>
internal sealed class ExploreFauna
{
    const float Notice = 4.6f, Close = 1.4f, MaxTurn = 61f, Response = .18f;
    const float Tucked = .65f, Upright = 1.25f, Settled = .02f;
    const float Shoulder = .12f, PerchDistance = 3.7f, PerchTurn = 33f, Bow = 6f;
    readonly Transform[] heads;
    readonly Quaternion[] swimming;
    readonly float[] turns;
    readonly List<(Transform bird, Quaternion rest)> roosts = new();

    internal ExploreFauna(Campus campus)
    {
        var lake = campus.Artwork((int)CampusAtlas.Landmark.InkLake);
        heads = new Transform[campus.swans.Length];
        swimming = new Quaternion[heads.Length];
        turns = new float[heads.Length];
        for (int i = 0; i < heads.Length; i++)
            heads[i] = lake.Part($"Head{i}");
        foreach (var page in campus.ExploreScenery)
        {
            if (page.document != nameof(CampusAtlas.Landmark.PigeonCourt)) continue;
            for (int roof = 0; page.Find($"Dovecote{roof}", out _); ++roof)
            for (int i = 0; page.Find($"Roost{roof}_{i}", out var bird); ++i)
                roosts.Add((bird, bird.localRotation));
        }
    }

    internal void Tick(Vector3 player, float dt)
    {
        float blend = dt >= 1 ? 1 : 1 - Exp(-dt / Response);
        for (int i = 0; i < heads.Length; i++)
        {
            var head = heads[i];
            var delta = player - head.position;
            delta.y = 0;
            if (delta.sqrMagnitude > Notice * Notice && turns[i] == 0) continue;
            float attention = SmoothStep(0, 1, InverseLerp(Notice, Close, delta.magnitude));
            attention *= InverseLerp(Tucked, Upright, head.localPosition.y);
            // The bill points along local +X. Look over a shoulder without twisting the neck backwards.
            var local = head.parent.InverseTransformDirection(delta);
            float yaw = Atan2(-local.z, local.x) * Rad2Deg;
            if (local.x < 0 && Abs(local.z) < Shoulder && turns[i] != 0)
                yaw = Sign(turns[i]) * MaxTurn;
            float desired = Clamp(yaw, -MaxTurn, MaxTurn) * attention;
            turns[i] = Lerp(turns[i], desired, blend);
            if (Abs(turns[i]) < Settled) turns[i] = 0;
            swimming[i] = head.localRotation;
            head.localRotation = Quaternion.AngleAxis(turns[i], Vector3.up) * swimming[i];
        }
        // Each roost is a single printed bird with a pivot at the feet.
        foreach (var (bird, rest) in roosts)
        {
            var delta = player - bird.position;
            delta.y = 0;
            float watch = SmoothStep(0, 1, InverseLerp(PerchDistance, Close, delta.magnitude));
            watch *= Clamp01(bird.parent.up.y);
            if (watch == 0 && bird.localRotation == rest) continue;
            var local = Quaternion.Inverse(rest) * bird.parent.InverseTransformDirection(delta);
            float yaw = Clamp(Atan2(local.x, Abs(local.z)) * Rad2Deg, -PerchTurn, PerchTurn);
            var facing = rest * Quaternion.Euler(Bow * watch, yaw * watch, 0);
            bird.localRotation = Quaternion.Slerp(bird.localRotation, facing, blend);
        }
    }

    internal void Restore()
    {
        for (int i = 0; i < heads.Length; i++)
            if (heads[i] && turns[i] != 0)
                heads[i].localRotation = swimming[i];
        foreach (var (bird, rest) in roosts)
            if (bird) bird.localRotation = rest;
    }
}
