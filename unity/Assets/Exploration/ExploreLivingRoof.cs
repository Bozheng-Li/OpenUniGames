using UnityEngine;
using static Paper;

internal static partial class ExploreLiving
{
    static readonly string[] Cotton = { "f48869", "71c1b7", "ffcf55", "c8dfef", "92bc5e", "d6879d" };

    static void Laundry(ExplorePress b, float x, float y, float z, int seed)
    {
        b.Box(x,y,z, .928f,.023f,.023f, Edge);
        for (int k = -1; k <= 1; k += 2)
            b.Beam(V(x+k*.441f,y,z),V(x+k*.441f,y+.048f,z+.312f),.018f,.018f,Slate);
        string dye = Cotton[seed%Cotton.Length];
        string towel = Cotton[(seed+3)%Cotton.Length];
        float shirt = x-.155f, cloth = x+.226f;
        Vector3 At(float dx, float down, float wind) => V(shirt+dx,y-down,z-wind);
        b.Beam(At(0,0,0),At(-.112f,.063f,.016f),.016f,.012f, Stone);
        b.Beam(At(0,0,0),At(.112f,.063f,.016f),.016f,.012f, Stone);
        b.Panel(At(-.133f,.384f,.057f),At(-.108f,.054f,.017f),At(.112f,.054f,.019f),At(.117f,.366f,.042f),dye);
        b.Panel(At(-.213f,.179f,.038f),At(-.185f,.082f,.025f),At(-.106f,.053f,.016f),At(-.099f,.157f,.031f),dye);
        b.Panel(At(.11f,.153f,.031f),At(.108f,.054f,.019f),At(.193f,.081f,.017f),At(.219f,.17f,.038f),dye);
        b.Tri(At(-.054f,.052f,.022f),At(.054f,.052f,.022f),At(.002f,.105f,.033f),Core);
        b.Box(cloth,y-.175f,z-.023f, .201f,.336f,.024f, towel);
        b.Box(cloth,y-.291f,z-.041f, .202f,.027f,.017f, Cream);
        for (int k = -1; k <= 1; k += 2)
            b.Box(cloth+k*.071f,y-.017f,z-.021f,.023f,.062f,.041f, Gold);
    }

    static void FoldRoof(ExplorePress b, float x, float z, float width, float depth, float y, bool west)
    {
        float left = x-width*.5f, right = x+width*.5f;
        float front = z-depth*.5f, back = z+depth*.5f;
        float baseY = y+.116f, peak = baseY+(west ? .557f : .394f);
        float hip = west ? 0 : .77f;
        var a = V(left,baseY,front);
        var c = V(right,baseY,front);
        var d = V(right,baseY,back);
        var f = V(left,baseY,back);
        var ridgeLeft = V(left+hip,peak,z);
        var ridgeRight = V(right-hip,peak,z);
        string tile = west ? "964f3f" : "42596d";
        b.Box(x,y+.051f,z, width,.129f,depth, Cream);
        b.Box(x,baseY-.022f,z, width+.045f,.065f,depth+.04f, Edge);
        b.Panel(a,ridgeLeft,ridgeRight,c, west ? "c26849" : "627c8a");
        b.Panel(f,d,ridgeRight,ridgeLeft,tile);
        b.Tri(f,ridgeLeft,a,west ? Core : tile);
        b.Tri(c,ridgeRight,d,west ? Core : tile);
        b.Beam(ridgeLeft,ridgeRight,.087f,.091f,Edge);
        for (int i = 0; i <= 10; i++)
        {
            float q = i*.1f;
            var top = Vector3.Lerp(ridgeLeft,ridgeRight,q);
            b.Beam(Vector3.Lerp(a,c,q),top,.027f,.034f,tile);
            b.Beam(top,Vector3.Lerp(f,d,q),.027f,.034f,Edge);
        }
        for (int k = -1; k <= 1; k += 2)
        {
            float px = x+k*width*.284f;
            b.Box(px,peak-.056f,z+.22f,.311f,.326f,.292f, Core);
            b.Box(px,peak+.113f,z+.22f,.389f,.081f,.358f, Slate);
            b.Box(px,peak+.166f,z+.22f,.355f,.039f,.327f, Core);
        }
    }
}
