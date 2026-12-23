using System;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;
using Ride = ExploreRide;

// Local +Z is the nose. Every wing turns on its own scored edge; only the
// borrowed skiff already has its own rig and faces across the lake (+X).
internal sealed partial class ExploreCarriers : IDisposable
{
    const string Sea = "148794", Sky = "81c9ce", Coral = "f24728", Sunset = "ff9c27";
    const string Ochre = "bb5d28", Shell = "ffe9af", Indigo = "1d4c71", Silver = "c3ecdf";
    readonly ExploreWalkerPaper paper = new();
    readonly Transform root, hilt, crane, plane, skiff, tassel, head;
    readonly Transform[] edges = new Transform[2], tips = new Transform[2], wings = new Transform[2], sails = new Transform[2];
    Transform grip;
    readonly Vector3 hullScale;

    internal ExploreCarriers(Transform parent, Transform boat, ExploreFlightPlan plan)
    {
        root = Group(parent, title: "Folded journeys");
        localSkiff = !boat;
        skiff = boat ? boat : FoldSkiff();
        hullScale = skiff.localScale;
        hilt = Group(root, title: "The returning sword");
        tassel = Forge();
        crane = Group(root, title: "Thousand folds");
        head = Bird();
        plane = Group(root, title: "Airmail");
        Dart();
        Parachute(plan.platform);
        Stow();
    }

    // A warm paper core is visible under the printed surface and on all cut edges.
    void Card(string ink, string core, Vector3 a, Vector3 b, Vector3 c, float thickness = .017f)
    {
        Vector3 normal = Vector3.Cross(b - a,c - a).normalized;
        Vector3 d = normal * (normal.y < 0 ? thickness : -thickness);
        paper.Fold(ink, a, b, c);
        paper.Fold(core, a+d, c+d, b+d);
        paper.Fold(core, a, a+d, b+d, b);
        paper.Fold(core, b, b+d, c+d, c);
        paper.Fold(core, c, c+d, a+d, a);
    }

    Transform Forge()
    {
        for (int i = 0; i < 2; ++i)
        {
            int s = i * 2 - 1;
            var a = V(0,0,-.59f);
            var b = V(.183f*s,-.06f,-.55f);
            var c = V(.148f*s,-.047f,.49f);
            var seam = V(0,0,.49f);
            Card(i == 0 ? Silver : Cream, Sky, a,b,c);
            Card(i == 0 ? Cream : "fcf6d2", Shell, a,c,seam);
            paper.Rod(Gold,a,seam,.014f);
            paper.Rod(Sea,b,c,.014f);
            paper.Fold(Indigo, V(.015f*s,.003f,-.58f), V(.115f*s,-.026f,-.55f), V(.054f*s,-.009f,.44f));
            paper.Fold(Sea, V(.05f*s,-.01f,.38f), V(.106f*s,-.022f,.15f), V(.037f*s,-.004f,.48f));
            for (int n = 0; n < 4; ++n)
            {
                float z = -.46f + .128f * n;
                paper.Rod(Gold,V(.028f*s,.004f,z),V(.072f*s,-.009f,z - .056f),.007f);
            }
            edges[i] = paper.Bind(hilt, "Brocade blade " + i, glow:.3f);
            var ridge = V(.125f*s,-.039f,.5f);
            var tip = V(0,.015f,1.03f);
            Card(i == 0 ? Silver : Cream, Sky, V(),c-seam,ridge);
            Card(i == 0 ? Cream : Silver, Shell, V(),ridge,tip);
            paper.Rod(Sea,c-seam,ridge,.014f);
            paper.Rod(Gold,ridge,tip,.011f);
            paper.Rod(Gold,V(),tip,.014f);
            paper.Fold(Sea,V(.074f*s,-.016f),V(.02f*s,.001f),V(.033f*s,-.002f,.71f));
            tips[i] = paper.Bind(edges[i], "Blade point " + i, seam,.3f);
        }
        grip = Group(hilt, 0, 0,-.59f,"Returned handle");
        paper.Sleeve(Blue, Indigo, V(0,0,-1.12f), V(0,0,-.56f),.056f,.048f);
        for (int i = 0; i < 5; ++i)
            paper.Rod(i == 0 || i == 4 ? Gold : Sea, V(0,0,-.7f-i*.088f), V(0,0,-.735f-i*.088f),.062f);
        paper.Rod(Gold,V(0,0,-1.12f),V(0,0,-1.22f),.082f);
        for (int s = -1; s <= 1; s += 2)
        {
            Card(Sea, Gold, V(0,.069f,-.72f), V(0,.066f,-.49f), V(s*.38f,.093f,-.435f),.09f);
            paper.Rod(Gold, V(0,.082f,-.68f), V(s*.38f,.1f,-.435f),.017f);
        }
        paper.Sleeve(Coral, Sunset, V(0,.067f,-.597f), V(0,.125f,-.597f),.072f,.048f);
        paper.Bind(grip,"Sword guard",V(0,0,.59f),.22f);
        paper.Rod(Coral, V(),V(0,0,-.21f),.014f);
        paper.Rod(Gold,V(0,0,-.18f),V(0,0,-.255f),.034f);
        for(int i = -1; i <= 1; ++i)
            Card(i == 0 ? Coral : Red, Coral, V(-.029f,0,-.24f), V(.029f,0,-.24f), V(.1f*i,.03f*i,-.76f-.112f*i),.009f);
        return paper.Bind(grip, "Lucky knot", V(0,0,-.625f), .4f);
    }

    Transform Bird()
    {
        var beak = V(0,.79f,.96f);
        var chest = V(0,.31f,.49f);
        for(int i = 0; i < 2; ++i)
        {
            int s = i*2 - 1;
            var joint = V(s*.22f,.16f,-.08f);
            var spine = V(0,.306f,-.13f);
            var tail = V(0,.383f,-1.28f);
            Card(Cream,Shell,joint,chest,spine);
            Card(Shell,Ochre,joint,V(0,-.055f),chest);
            Card(i == 0 ? Shell : Cream,Gold,joint,spine,tail);
            Card(Cream,Shell,joint,V(0,-.055f),tail);
            Card(Indigo,Blue,tail,Vector3.Lerp(tail,joint,.28f),Vector3.Lerp(tail,spine,.28f));
        }
        paper.Bind(crane, "White body");
        for(int i = 0; i < 2; ++i)
        {
            int s = i * 2 - 1;
            var top = V(.079f*s,-.04f,.02f);
            var side = V(.067f*s,-.018f,-.196f);
            var neck = V(.04f*s,.66f,.24f);
            Card(Cream,Shell,side,top,neck);
            Card(i == 0 ? Cream : Silver,Shell,neck,top,V(0,.68f,.36f));
            Card(Red,Coral,neck,V(0,.68f,.36f),V(0,.725f,.29f));
            Card(Blue,Ink,V(0,.68f,.36f),neck,beak-chest);
            paper.Rod(Ink, V(0,.61f,.249f), V(.058f*s,.61f,.249f),.019f);
        }
        // The small head is a separate fold, nodding towards each change of course.
        var neckFold = paper.Bind(crane, "White neck", chest);
        for(int i = 0; i < 2; ++i)
        {
            int s = i * 2 - 1;
            var a = V(0, .04f, .46f);
            var b = V(0,-.041f,-.49f);
            var c = V(.76f*s,.19f,-.11f);
            var d = V(1.415f*s,.352f,-.861f);
            Card(Cream, Shell, a,b,c);
            Card(i == 0 ? Silver : Shell, Cream,b,c,d);
            var edge = Vector3.Lerp(a,c,.66f);
            Card(Cream, Shell,a,edge,d);
            Card(Indigo,Blue,d,Vector3.Lerp(d,b,.34f),Vector3.Lerp(d,c,.41f));
            paper.Rod(Gold,a,d,.011f);
            paper.Rod(Sunset,b,c,.008f);
            wings[i] = paper.Bind(crane,"Crane wing " + i,V(.067f*s,.18f,-.03f),.2f);
        }
        paper.Sleeve(Sea,Blue,V(0,.239f,-.12f),V(0,.312f,-.12f),.17f,.141f);
        paper.Sleeve(Coral, Gold,V(0,.298f,-.12f),V(0,.323f,-.12f),.143f,.148f);
        paper.Bind(crane,"Saddle");
        return neckFold;
    }

    void Dart()
    {
        var nose = V(0,.131f,1.42f);
        var stern = V(0,-.179f,-.941f);
        for (int i=0;i<2;i++)
        {
            int s = i*2 - 1;
            var keel = V(.131f*s,.04f,-.91f);
            Card(Indigo, Blue, stern,keel,nose);
            var tip = V(1.218f*s,.173f,-1.03f);
            var fillet = V(.193f*s,.061f,-.734f);
            var fold = V(.856f*s,.047f,-.861f);
            Card(i == 0 ? "ffcc49" : "ffe774", Shell, nose,keel,fold);
            Card(Sunset, Ochre,nose,fold,tip);
            Card(Cream,Shell,nose,fillet,Vector3.Lerp(fillet,fold,.37f));
            Card(Coral,Red,tip,Vector3.Lerp(tip,nose,.27f),Vector3.Lerp(tip,fold,.72f));
            paper.Rod(Gold,nose,keel,.011f);
            paper.Rod(Blue,nose,tip,.011f);
            for(int k=0;k<3;k++)
            {
                var a = Vector3.Lerp(fold,nose,.09f*k+.09f);
                var b = Vector3.Lerp(fillet,nose,.09f*k+.09f);
                paper.Rod(Coral,a + V(0,.013f),Vector3.Lerp(a,b,.31f)+V(0,.013f),.018f);
            }
            sails[i] = paper.Bind(plane,"Airmail wing " + i,glow:.18f);
        }
    }

    internal Vector3 Pose(ExploreVoyage ride, Vector3 end, float time, float turn, float speed, float kick)
    {
        var mode = ride.Mode;
        float open = ride.Open;
        float bank = -turn * .187f;
        float pitch = -kick * 17;
        float wave = Sin(time * 3.06f);
        var at = ride.Position;
        Quaternion facing = Quaternion.Euler(0, ride.Heading, 0);
        var seat = at;
        if (mode == Ride.Skiff)
        {
            // Campus.Sail continues to drive the original bow, gunwale and paper bellows.
            float bob = (localSkiff ? .017f : .009f) * wave;
            if (localSkiff) skiff.gameObject.SetActive(true);
            if (localSkiff)
            {
                float fan=Max(.015f,ride.Manifold);
                skiff.localScale=Vector3.Scale(hullScale,V(fan,1,fan*fan));
            }
            else skiff.localScale = hullScale * .37f;
            var hull = ride.Showing || ride.Folding ? end : at;
            skiff.SetPositionAndRotation(hull + Vector3.up * bob,
                facing * Quaternion.Euler(1.3f * wave,-90,1.9f * Cos(time * 2.9f)));
            return at + Vector3.up * ((bob + .018f) * ride.Mounted);
        }
        if (mode == Ride.Canopy)
        {
            ShowParachute(ride, time, facing, bank);
            return seat;
        }
        var pivot = mode == Ride.Sword ? hilt : mode == Ride.Crane ? crane : plane;
        pivot.gameObject.SetActive(open > 0);
        float hinge = 1 - open;
        if (mode == Ride.Sword)
        {
            float tip = -7 * open * ride.Nose - wave * 1.4f;
            edges[0].localRotation = Quaternion.Euler(0,0,-hinge*88);
            edges[1].localRotation = Quaternion.Euler(0,0,hinge*88);
            foreach(var tipFold in tips) tipFold.localRotation=Quaternion.Euler(-153*hinge,0,0);
            grip.localRotation = Quaternion.Euler(159*hinge,0,0);
            tassel.localRotation = Quaternion.Euler(-7 + 6*wave + speed*.34f + 142*hinge, 11*Sin(time*4), 7*wave);
            pitch += tip;
            seat += Vector3.up * (.035f * ride.Mounted);
        }
        else if (mode == Ride.Crane)
        {
            float beat = Sin(time * 5.8f);
            head.localRotation = Quaternion.Euler(-98 * hinge + beat * 6, turn * .22f, 0);
            float wing = 77*hinge + (beat * 26 - 12)*open;
            for(int i=0;i<2;i++)
                wings[i].localRotation = Quaternion.Euler(-5*Cos(time*5.8f), 0, (2*i-1)*wing);
            float lift = -.052f*beat*ride.Mounted;
            at += Vector3.up * lift;
            pitch += 4 * beat * open;
            seat = at + facing * V(0,.319f,-.12f) * ride.Mounted;
        }
        else
        {
            for(int i=0;i<2;i++) sails[i].localRotation = Quaternion.Euler(0,0,(2*i-1)*hinge*81);
            pitch -= Lerp(5,1,ride.Lean);
            seat += Vector3.up * (.032f * ride.Mounted);
        }
        Present(ride,pivot,end,facing,at,pitch,bank);
        return seat;
    }

    // Unfold alongside the keeper. Move the deck under the feet at the top
    // of the step, and slide it clear again before the keeper grows back.
    static void Present(ExploreVoyage ride,Transform pivot,Vector3 end,Quaternion facing,
        Vector3 at,float pitch,float bank)
    {
        float u=ride.Progress;
        float slide=ride.Showing ? 1-SmoothStep(0,1,InverseLerp(.37f,.56f,u)) :
                    ride.Folding ? SmoothStep(0,1,InverseLerp(.015f,.32f,u)) : 0;
        float fold=1-ride.Open;
        float scale=ride.Showing ? SmoothStep(.14f,1,InverseLerp(.17f,.59f,u)) :
                    ride.Folding ? 1-SmoothStep(0,.86f,InverseLerp(0,.77f,u)) : 1;
        if (ride.Showing && u<.62f)
        {
            float lift=SmoothStep(0,1,InverseLerp(.52f,.62f,u));
            at.y=Lerp(ride.Base.y+.30f+fold*.27f,at.y,lift);
        }
        if (ride.Folding) at=end;
        float shift=ride.Mode==Ride.Sword?.64f:.79f;
        var offset=V(ride.UnfoldSide*slide*shift,.075f*slide,-.08f*slide);
        pivot.localScale=Vector3.one*scale;
        pivot.SetPositionAndRotation(at+facing*offset,
            facing*Quaternion.Euler(pitch*(1-slide)-19*fold,0,bank+fold*42*ride.UnfoldSide));
    }

    internal void Stow()
    {
        if (localSkiff) skiff.gameObject.SetActive(false);
        hilt.gameObject.SetActive(false);
        crane.gameObject.SetActive(false);
        plane.gameObject.SetActive(false);
        canopy.gameObject.SetActive(false);
        tower.gameObject.SetActive(false);
        foreach(var rope in ropes)rope.gameObject.SetActive(false);
        if (skiff) skiff.localScale = hullScale;
    }

    public void Dispose()
    {
        if (root) UnityEngine.Object.Destroy(root.gameObject);
        paper.Dispose();
    }
}
