using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal static partial class ExploreLiving
{
    const float GateHalf = 1.66f, CourtDepth = 3.76f;
    const float Arcade = 1.12f, Storey = .89f;
    const int Floors = 6;

    static void Residence(ExplorePress b, ExploreLayout.Point site)
    {
        bool west = site.form == "westdorm";
        float south = -site.depth*.5f, court = south+CourtDepth;
        float span = site.width*.5f-GateHalf;
        for (int side = -1; side <= 1; side += 2)
        {
            float x = (GateHalf+span*.5f)*side;
            int number = (west ? 1 : 29) + (side == 1 ? 1 : 0);
            Wing(b, x, south+.55f, court-.19f, span-.34f, west, number, true);
            Wing(b, x, court+.49f, -south-.21f, span-.42f, west, number, false);
            Planter(b, x-side*span*.31f, south+.195f, number);
        }

        // The two front wings frame an open court. Keep the central path free up to the rear wall.
        float front = court+.35f, back = -south-.34f;
        float width = GateHalf*2+.49f, roof = Arcade+Storey*Floors-.16f;
        b.Box(0,(roof+Grade)*.5f,(front+back)*.5f, width,roof-Grade,back-front, west ? "ead4aa" : "c4795e");
        Doors(b,0,front,1.76f,1.26f);
        b.Box(0,1.43f,front-.13f, 2.31f,.107f,.436f, Core);
        b.Glow(0,1.368f,front-.28f, 1.79f,.041f,.055f, Honey);
        for (int i = 0; i < Floors; i++)
        {
            float y = Arcade+Storey*(i+.43f);
            for (int k = -1; k <= 1; k += 2)
            {
                Window(b,V(k*.94f,y,back),1.19f,.51f,i+(k+1)*2,180);
                if (i > 0) Window(b,V(k*.83f,y,front),1.45f,.62f,i+(k+1)*3);
            }
        }
        b.Box(0,roof, (front+back)*.5f, width+.18f,.142f,back-front+.19f, Core);
        b.Box(0,roof+.09f, (front+back)*.5f, width,.048f,back-front, Slate);
        Vent(b,-.78f,roof+.11f,back-.4f);
        Vent(b,.78f,roof+.11f,back-.4f);
        EntranceArch(b,site.sign,south,west);
    }

    static void EntranceArch(ExplorePress b, string title, float south, bool west)
    {
        string paint = west ? "ad5d39" : "345765";
        float z = south+.403f;
        for (int side = -1; side <= 1; side += 2)
        {
            float x = side*1.889f;
            b.Box(x,1.19f,z, .33f,2.32f,.525f, Core);
            b.Box(x,1.14f,z-.283f, .17f,2.15f,.061f, paint);
            b.Box(x,.185f,z, .42f,.313f,.615f, Stone);
            b.Glow(x,1.72f,z-.335f, .114f,.45f,.055f, Honey);
            b.Box(x,2.197f,z, .425f,.106f,.626f, Stone);
        }
        z += .303f;
        b.Box(0,2.412f,z, 4.55f,.292f,.782f, paint);
        b.Box(0,2.483f,z-.416f, 3.76f,.324f,.177f, paint);
        b.Glow(0,2.265f,z-.32f, 3.38f,.047f,.077f, Honey);
        b.Box(0,2.587f,z, 4.778f,.093f,.897f, Core);
        b.Box(0,2.657f,z, 4.632f,.065f,.85f, west ? "a84c38" : Slate);
        if (west)
        {
            b.Panel(V(-2.3f,2.69f,z-.42f),V(-2.3f,2.88f,z),
                V(2.3f,2.88f,z),V(2.3f,2.69f,z-.42f),"b35338");
            b.Panel(V(-2.3f,2.88f,z),V(-2.3f,2.69f,z+.42f),
                V(2.3f,2.69f,z+.42f),V(2.3f,2.88f,z),"89372f");
            b.Box(0,2.88f,z, 4.6f,.064f,.08f, Core);
        }
        b.Sign(title,V(0,2.512f,south+.146f),3.55f,.525f);
    }

    static void Wing(ExplorePress b, float x, float front, float back, float width, bool west, int number, bool street)
    {
        int side = x < 0 ? -1 : 1;
        float depth = back-front, z = (back+front)*.5f;
        float roof = Arcade+Storey*Floors+(street ? 0 : .19f);
        string brick = west ? "d79c75" : "bc6852";
        b.Box(x,(roof+Arcade)*.5f,z, width,roof-Arcade,depth, brick);
        b.Box(x,(Grade+Arcade)*.5f,z+.131f, width-.16f,Arcade-Grade,depth-.262f, Shade);
        b.Box(x,.093f,z, width+.157f,.13f,depth+.197f, Stone);
        b.Box(x,Arcade,z, width+.194f,.133f,depth+.221f, Core);
        float pitch = (width-.24f)/4;
        for (int p = -2; p <= 2; ++p)
        {
            float px = x+pitch*p;
            b.Box(px,.574f,front, .145f,1.075f,.211f, Core);
            b.Box(px,.191f,front, .192f,.221f,.246f, Stone);
            b.Box(px,3.78f,front-.05f, .088f,5.346f,.185f, Core);
        }
        if (street)
        {
            float entry = x-side*pitch*.5f;
            Doors(b,entry,front+.211f,pitch-.37f,.969f);
            b.Box(entry,1.147f,front-.393f,.324f,.115f,.049f,Slate);
            b.Sign(number.ToString(),V(entry,1.008f,front-.462f),.588f,.269f);
        }
        for (int i = 0; i < Floors; ++i)
        {
            float y = Arcade+Storey*i;
            b.Box(x,y+.039f,z, width+.063f,.061f,depth+.096f, Stone);
            b.Box(x,y+.108f,front-.198f, width+.112f,.085f,.506f, Cream);
            b.Box(x,y+.183f,front-.408f, width+.073f,.113f,.064f, Core);
            b.Box(x,y+.374f,front-.41f, width+.101f,.045f,.072f, Slate);
            for (int k = 0; k < 4; ++k)
            {
                int seed = number+11*i+3*k;
                float px = x+(k-1.5f)*pitch;
                Window(b,V(px,y+.478f,front),pitch-.22f,.626f,seed);
                b.Box(px,y+.288f,front-.41f, .025f,.137f,.035f, Core);
                b.Box(px-pitch*.5f,y+.287f,front-.24f, .064f,.25f,.374f, Core);
                if (street && (seed%5 == 2 || seed%7 == 0))
                    Laundry(b,px,y+.753f,front-.326f,seed);
                if (!street) Window(b,V(px,y+.47f,back),pitch-.464f,.5f,seed+6,180);
                if (i == 0 && (!street || k != (side < 0 ? 2 : 1)))
                    Window(b,V(px,.59f,front+.258f),pitch-.366f,.568f,seed+9);
            }
            b.Box(x+pitch*2,y+.287f,front-.24f, .064f,.25f,.374f, Core);
            for (int j = -1; j <= 1; j += 2)
            {
                float end = x+j*width*.5f;
                Window(b,V(end,y+.46f,z),.675f,.538f,number+i,-90*j);
                if (street) Window(b,V(end,y+.46f,z-.908f),.439f,.55f,number+i+3,-90*j);
            }
        }
        for (int k = -1; k <= 1; k += 2)
        {
            b.Box(x+k*(width*.5f-.041f),3.691f,front-.058f,.158f,5.575f,.182f, Core);
            b.Box(x+k*(width*.5f+.039f),3.533f,back-.254f,.063f,5.963f,.083f, Slate);
        }
        FoldRoof(b,x,z,width+.21f,depth+.263f,roof,west);
    }
}
