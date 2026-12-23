using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

// Street-facing cuts of the two residential districts. Local south is the public pavement.
internal static partial class ExploreLiving
{
    const float Grade = .027f;
    const string Core = "fff4d7", Stone = "dcbf98", Shade = "8d796a";
    const string Slate = "40556a", Edge = "253d54", Glass = "78afbd";
    const string Honey = "ffd585", Apricot = "ed8844", Sage = "479389";

    internal static void Make(ExplorePress b, ExploreLayout.Point site)
    {
        switch (site.form)
        {
            case "dorm": case "westdorm": Residence(b, site); break;
            case "dining": case "westdining": Refectory(b, site); break;
            case "clinic": Clinic(b, site); break;
        }
    }

    // The anchor sits on the wall. Raised cut edges cast a narrow shadow over the glazing.
    static void Window(ExplorePress b, Vector3 anchor, float width, float height, int seed, float yaw = 0)
    {
        float s = Sin(yaw*Deg2Rad), c = Cos(yaw*Deg2Rad);
        var outwards = V(-s,0,-c);
        var edge = anchor + outwards*.013f;
        var face = anchor + outwards*.034f;
        var bar = anchor + outwards*.051f;
        b.Box(edge.x, edge.y, edge.z, width, height, .044f, Edge, yaw);
        if (seed % 5 < 2)
            b.Glow(face.x, face.y, face.z, width-.064f, height-.066f, .022f, Honey, yaw);
        else
            b.Box(face.x, face.y, face.z, width-.064f, height-.066f, .022f,
                seed % 3 == 0 ? "9ac9d1" : Glass, yaw);
        b.Box(bar.x, bar.y, bar.z, .029f, height, .025f, Core, yaw);
        b.Box(bar.x, bar.y-height*.5f, bar.z, width+.066f, .043f, .093f, Cream, yaw);
        if (height < .61f) return;
        b.Box(bar.x, bar.y+height*.24f, bar.z, width, .023f, .03f, Slate, yaw);
        var glint = face + outwards*.016f - V(c,0,-s)*(width*.5f-.036f);
        b.Tri(glint, glint + V(0,height*.2f), glint + V(c,0,-s)*(width*.2f) + V(0,height*.2f),
            seed % 5 < 2 ? Core : "cfe9e3");
    }

    static void Doors(ExplorePress b, float x, float z, float width, float height)
    {
        float mid = Grade+height*.5f, leaf = width*.5f;
        b.Box(x, mid, z, width+.16f, height, .135f, Edge);
        for (int k = -1; k <= 1; k += 2)
        {
            float centre = x+k*leaf*.5f;
            b.Box(centre, mid, z-.072f, leaf-.027f, height-.052f, .048f, "afd2cc");
            b.Box(centre, mid+.051f, z-.108f, leaf-.1f, height-.24f, .039f, "527787");
            b.Glow(centre, mid+height*.28f, z-.132f, leaf-.11f, height*.21f, .018f, Honey);
            b.Box(centre, mid+.056f, z-.139f, leaf-.058f, .038f, .018f, Core);
            b.Box(x+k*.098f, mid-.11f, z-.158f, .037f, .31f, .043f, Honey);
            b.Box(x+k*(leaf+.093f), mid, z-.078f, .117f, height, .21f, Core);
        }
        b.Box(x, Grade+height, z-.092f, width+.32f, .11f, .23f, Stone);
        b.Box(x, Grade+.033f, z-.183f, width+.37f, .063f, .31f, Stone);
    }

    static void Planter(ExplorePress b, float x, float z, int seed)
    {
        var pot = b.Prop(V(x,Grade,z));
        pot.Box(0,.129f,0, .41f,.258f,.28f, "b66242");
        pot.Box(0,.241f,0, .46f,.063f,.33f, "eea364");
        pot.Box(0,.275f,0, .393f,.019f,.277f, Brown);
        for (int i = 0; i < 7; ++i)
        {
            float a = (seed+i)*2.4f;
            var side = V(Cos(a),0,-Sin(a))*.085f;
            var root = V(.09f*Sin(a),.276f,.061f*Cos(a));
            var tip = root + V(.114f*Sin(a),.22f+.127f*Cos(a*2),.077f*Cos(a));
            var fold = Vector3.Lerp(root,tip,.46f);
            pot.Tri(root, fold-side, tip, "497e57");
            pot.Tri(root, tip, fold+side, "95ba56");
        }
    }

    static void Vent(ExplorePress b, float x, float roof, float z)
    {
        b.Box(x,roof+.115f,z, .49f,.23f,.43f, Stone);
        b.Box(x,roof+.133f,z-.218f, .357f,.14f,.028f, Slate);
        for (int i = 0; i < 3; ++i)
            b.Box(x,roof+.084f+.045f*i,z-.237f, .357f,.015f,.028f, Core);
        b.Box(x,roof+.244f,z, .558f,.055f,.49f, Edge);
        b.Box(x,roof+.279f,z, .539f,.023f,.48f, Cream);
    }
}
