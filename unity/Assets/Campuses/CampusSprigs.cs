using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

// Low strips of folded paper yield under the lantern and spring back after
// the traveller has passed. Each patch keeps its glued centre and its colour.
internal sealed class CampusSprigs
{
    sealed class Patch
    {
        internal readonly Transform sprig;
        internal readonly Vector3 centre;
        internal readonly Quaternion home;
        internal float fold;

        internal Patch(Transform part)
        {
            sprig=part;
            centre=part.position;
            home=part.localRotation;
        }
    }

    readonly List<Patch> patches=new();

    internal CampusSprigs(PaperModel garden)
    {
        foreach (var part in garden.Parts)
            if (part.name.StartsWith("Sprig_",StringComparison.Ordinal)) patches.Add(new Patch(part));
    }

    internal void Brush(Vector3 foot, float dt)
    {
        foreach (var patch in patches)
        {
            var delta=foot-patch.centre;
            delta.y=Max(0,Abs(delta.y)-.36f);
            float d=delta.sqrMagnitude;
            if (d>=4 && patch.fold==0) continue;
            float press=1-SmoothStep(0,1,InverseLerp(.63f,2,Sqrt(d)));
            float fold=MoveTowards(patch.fold,press,dt*(press>patch.fold?4.1f:1.7f));
            if (patch.fold==fold) continue;
            float angle=fold*68f-9f*Sin(fold*PI*2)*(1-fold);
            patch.sprig.localRotation=patch.home*Quaternion.AngleAxis(angle,Vector3.right);
            patch.fold=fold;
        }
    }
}
