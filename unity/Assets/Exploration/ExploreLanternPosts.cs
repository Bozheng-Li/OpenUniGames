using UnityEngine;
using static Paper;

// Only the new street lamps live here. Their order is also the archive suffix.
internal static class ExploreLanternPosts
{
    const float Height = .008f;
    const string Brass = "eeb558", Enamel = "2b5358", Trim = "15374b";
    internal const string Prefix = "StreetPost";
    internal const int FirstId = 14000;
    const float Flame = 1.487f;
    internal static Vector3 Wick(int id) => V(0, Flame-Shorten(id-FirstId));

    // Keep folded lanterns on the verge at the narrow crossings and the northwest bend.
    static float Shorten(int index) => index switch { 8 or 28 => .51f, 29 => .7f, _ => 0 };

    internal static readonly Vector3[] Sites =
    {
        V(13.23f,Height,-3.65f), V(22.15f,Height,-0.83f), V(32.78f,Height,-1.27f),
        V(46.12f,Height,-1.44f), V(55.18f,Height,3.73f), V(65.77f,Height,10.28f),
        V(71.29f,Height,18.41f), V(44.01f,Height,10.02f), V(22.04f,Height,9.85f),
        V(42.14f,Height,44.69f), V(26.78f,Height,47.66f), V(49.53f,Height,45.15f),
        V(61.55f,Height,45.67f), V(71.59f,Height,45.89f), V(67.62f,Height,53.77f),
        V(59.06f,Height,58.66f), V(45.82f,Height,60.77f), V(31.53f,Height,64.07f),
        V(19.61f,Height,66.97f), V(3.84f,Height,63.3f), V(-8.9f,Height,72.13f),
        V(-23.82f,Height,72.13f), V(-38.01f,Height,72.13f), V(-50.88f,Height,72.4f),
        V(-62.32f,Height,73.38f), V(5.16f,Height,72.13f), V(14.75f,Height,72.82f),
        V(27.72f,Height,72.13f), V(42.45f,Height,72.25f), V(-52.74f,Height,60.42f),
        V(-52.16f,Height,48.81f), V(-40.81f,Height,59.1f), V(-32.16f,Height,52.49f),
        V(-20.92f,Height,50.98f), V(-31.1f,Height,37.47f), V(-48.22f,Height,37.88f),
        V(-54.83f,Height,5.72f), V(-39.06f,Height,-1.3f), V(-25.88f,Height,-1.07f)
    };

    // The safe folding direction on each verge was measured along the full length of its post.
    static readonly float[] Heading =
    {
        80, 94, 90, 90, 75, 35, 50, 90, -72, 25, 90, -90, 90,
        -100, 90, 105, 90, -60, 90, 50, 70, 90, 90, -92, 95, 90,
        90, 90, 76, -30, 0, 90, -140, 90, 10, -40, -5, -90, -90
    };

    internal static Transform[] Make(ExplorePress batch, ExploreTrail trail)
    {
        var posts = new Transform[Sites.Length];
        for (int i = 0; i < posts.Length; ++i)
        {
            var at=ExploreRelocation.Project(Sites[i],2);
            // Give the foot of the stand a clear apron on the shoulder of a mapped path.
            float score=float.PositiveInfinity;
            Vector3 best=at;
            foreach(var lane in CampusAtlas.Current.side)
            for(int k=1;k<lane.points.Length;k++)
            {
                var a=lane.points[k-1];var b=lane.points[k];
                var axis=(b-a).normalized;
                float l=Mathf.Clamp(Vector3.Dot(at-a,axis),0,Vector3.Distance(a,b));
                for(int sign=-1;sign<=1;sign+=2)
                {
                    var q=a+axis*l+Vector3.Cross(Vector3.up,axis)*(lane.width*.5f+.31f)*sign;
                    float d=(q-at).sqrMagnitude;
                    if(d>=score||!trail.Sample(q,out float y)||y>.13f||!trail.Sample(q-axis*.5f,out _)||
                       !trail.Sample(q+axis*.5f,out _)||!trail.Sample(q-axis*.18f+Vector3.right*.4f,out _))continue;
                    bool busy=false;
                    for(int j=0;j<i;j++)if((posts[j].position-q).sqrMagnitude<3.17f)busy=true;
                    if(busy||(trail.Position-q).sqrMagnitude<.64f)continue;
                    best=q;
                    best.y=y-.012f;
                    score=d;
                }
            }
            var leaf = batch.Prop(best, Heading[i]);
            var post = posts[i] = leaf.Root;
            post.name = Prefix+i;
            float drop = Shorten(i);
            Lantern(leaf, drop);
            // The cap and foot have separate widths. Register the brass stand
            // with the same index that the walker and its path finder share.
            void Block(string name, float bottom, float top, float width)
            {
                var piece = new GameObject(name);
                piece.transform.SetParent(post, false);
                var body = piece.AddComponent<PaperVolume>();
                body.purpose = PaperVolume.Use.Trunk;
                var box = piece.GetComponent<BoxCollider>();
                box.center = new Vector3(0,(bottom + top) * .5f,0);
                box.size = new Vector3(width,top - bottom,width);
                trail.Floors.Register(body);
            }
            Block("Base", 0, .156f, .204f);
            Block("Shaft", .156f, 1.257f - drop, .069f);
            Block("Lantern", 1.257f - drop, 1.80f - drop, .283f);
        }
        return posts;
    }

    static void Lantern(ExplorePress b, float drop)
    {
        b.Box(0,.051f,0,.204f,.102f,.204f,Trim);
        b.Box(0,.124f,0,.177f,.063f,.177f,Brass);
        b.Box(0,.224f,0,.121f,.209f,.121f,Enamel);
        b.Box(0,.763f-drop*.5f,0,.069f,1.049f-drop,.069f,Trim);
        b.Box(0,.742f-drop*.5f,-.038f,.019f,.845f-drop,.01f,"81aa97");
        b.Box(0,1.22f-drop,0,.154f,.096f,.154f,Brass);
        b.Box(0,1.289f-drop,0,.283f,.064f,.283f,Enamel);
        b.Glow(0,Flame-drop,0,.242f,.337f,.242f,"ffe2a2");
        for (int i = 0; i < 4; ++i)
        {
            var p = Quaternion.Euler(0,90*i,0);
            var a = p*V(-.122f,1.319f-drop,-.122f);
            var c = p*V(-.156f,1.66f-drop,-.156f);
            b.Beam(a,c,.023f,.023f,Trim);
            var l = p*V(-.171f,1.697f-drop,-.171f);
            var r = p*V(.171f,1.697f-drop,-.171f);
            b.Tri(l,V(0,1.829f-drop),r,i%2 == 0 ? Enamel : Trim);
        }
        b.Box(0,1.662f-drop,0,.326f,.053f,.326f,Brass);
        b.Box(0,1.693f-drop,0,.342f,.025f,.342f,Trim);
        b.Box(0,1.829f-drop,0,.057f,.061f,.057f,Brass);
    }
}
