using UnityEngine;
using static Paper;

internal static partial class ExploreLiving
{
    static void Clinic(ExplorePress b, ExploreLayout.Point site)
    {
        float north = site.depth*.5f-.159f, front = -site.depth*.5f+.733f;
        float east = site.width*.5f-.165f, right = east-1.464f;
        float width = east+right, x = right-width*.5f;
        float z = (north+front)*.5f, depth = north-front;
        const float lobby = 1.518f, floor = 1.089f, roof = lobby+3*floor;
        const string white = "fffdef", mint = "a4d4b3";

        b.Box(x,(roof+Grade)*.5f,z, width,roof-Grade,depth,white);
        b.Box(x,.148f,z,width+.17f,.238f,depth+.182f, Sage);
        for (int level = 0; level < 4; ++level)
        {
            float baseY = level == 0 ? Grade : lobby+(level-1)*floor;
            float y = baseY+(level == 0 ? .778f : .544f);
            b.Box(x,baseY+.092f,z, width+.126f,.109f,depth+.13f,mint);
            b.Box(x,baseY+.172f,z, width+.178f,.058f,depth+.195f,white);
            for (int k = 0; k < 5; ++k)
            {
                float px = -east+width*(k+.5f)/5;
                if (level > 0 || k < 2)
                    Window(b,V(px,y,front),width/5-.118f,.649f,5*level+2*k);
                Window(b,V(px,y,north),width/5-.296f,.579f,k+level,180);
            }
            for (int k = -1; k <= 1; ++k)
            {
                Window(b,V(-east,y,z+k*.904f),.629f,.642f,level+k+3,90);
                if (level >= 2) Window(b,V(right,y,z+k*.904f),.637f,.536f,level+k+7,-90);
            }
        }
        b.Box(x,roof,z, width+.266f,.165f,depth+.211f,Core);
        b.Box(x,roof+.092f,z, width+.16f,.059f,depth+.19f, Sage);
        b.Box(x,roof+.143f,z, width-.073f,.047f,depth-.123f,"c9d6cb");
        Vent(b,x-.968f,roof+.16f,north-.409f);
        Vent(b,x+.728f,roof+.16f,north-.409f);

        // A quiet mint pharmacy wing under the ward ribbon windows.
        float annex = (right+east)*.5f, span = east-right;
        b.Box(annex,1.271f,z-.129f, span,2.487f,depth+.258f, mint);
        for (int i = 0; i < 2; ++i)
        {
            float y = .719f+i*1.153f;
            Window(b,V(annex,y,front-.258f),span-.255f,.752f,6+i);
            Window(b,V(annex,y,north),span-.364f,.565f,8+i,180);
            for (int j = -1; j <= 1; ++j)
                Window(b,V(east,y,z+j*.944f-.129f),.671f,.572f,i+j+1,-90);
            b.Box(annex,y+.524f,z-.129f,span+.155f,.113f,depth+.389f,white);
        }
        b.Box(annex,2.508f,z-.129f,span+.208f,.121f,depth+.478f,Sage);
        b.Box(annex,2.592f,z-.129f,span+.131f,.052f,depth+.379f,Core);
        Vent(b,annex,2.612f,north-.546f);

        Doors(b,0,front,1.787f,1.404f);
        b.Box(0,1.563f,front-.31f,2.958f,.124f,.717f,Sage);
        b.Box(0,1.649f,front-.31f,3.021f,.062f,.763f,white);
        b.Glow(0,1.482f,front-.512f,1.965f,.049f,.083f,Honey);
        for (int k = -1; k <= 1; k += 2)
        {
            b.Box(k*1.269f,.784f,front-.525f,.114f,1.512f,.125f,white);
            b.Box(k*1.269f,.144f,front-.525f,.17f,.233f,.177f,Sage);
            b.Beam(V(k*1.269f,1.507f,front-.541f),V(k*1.269f,2.067f,front),.037f,.046f,Sage);
        }
        b.Sign(site.sign,V(0,1.877f,front-.532f),1.773f,.438f);
        Planter(b,-1.963f,front-.436f,7);
        Planter(b,2.574f,front-.507f,3);

        // A folded heart with a cut pulse line. No institution insignia.
        float badge = -east+.518f;
        b.Box(badge,3.661f,front-.115f,.986f,2.427f,.208f,Sage);
        b.Box(badge,3.779f,front-.233f,.858f,.884f,.053f,Core);
        Vector3 At(float dx, float dy, float offset = 0) => V(badge+dx,3.778f+dy,front-.273f-offset);
        b.Panel(At(0,-.31f),At(-.349f,.087f),At(-.165f,.289f),At(0,.168f),"be5445");
        b.Panel(At(0,-.31f),At(0,.168f),At(.165f,.289f),At(.349f,.087f),"ef8061");
        Vector3[] line = { At(-.264f,.04f,.026f), At(-.088f,.04f,.026f), At(-.019f,.137f,.026f),
            At(.032f,-.104f,.026f), At(.081f,.04f,.026f), At(.252f,.04f,.026f) };
        for (int i = 1; i < line.Length; ++i) b.Beam(line[i-1],line[i],.027f,.028f,Cream);
    }
}
