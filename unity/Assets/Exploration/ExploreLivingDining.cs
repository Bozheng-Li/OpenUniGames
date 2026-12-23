using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

internal static partial class ExploreLiving
{
    const float DiningRoof = 3.76f, DiningHall = 1.56f, DiningFloor = 1.1f;

    static void Refectory(ExplorePress b, ExploreLayout.Point site)
    {
        bool west = site.form == "westdining";
        float east = site.width*.5f-.21f, north = site.depth*.5f-.21f;
        float door = -site.depth*.5f+.702f;
        // A long convex street window at Qingfeng, a rolled-in corner and deep wing at Xingyun.
        Vector3[] outline = west ? new[] {
            V(-1.19f,0,door),V(1.19f,0,door),V(2.49f,0,door+.147f),V(3.62f,0,door+.574f),
            V(east,0,door+1.17f),V(east-.31f,0,north-.83f),V(2.37f,0,north),V(-2.13f,0,north),
            V(-east,0,north-1.25f),V(-east,0,door+1.29f),V(-3.56f,0,door+.58f),V(-2.49f,0,door+.147f)
        } : new[] {
            V(-1.19f,0,door),V(1.19f,0,door),V(2.39f,0,door-.236f),V(3.27f,0,door-.125f),
            V(3.831f,0,door+.262f),V(east,0,door+1.027f),V(east,0,north-.879f),
            V(east-.863f,0,north),V(-east+.235f,0,north),V(-east,0,north-.525f),
            V(-east,0,door-.307f),V(-2.54f,0,door-.307f)
        };
        var raised = V(0,DiningRoof);
        for (int i = 0; i < outline.Length; ++i)
        {
            var a = outline[i];
            var c = outline[(i+1)%outline.Length];
            DiningBay(b,a,c,i,west);
            b.Tri(raised,c+raised,a+raised,"b4b9a8");
        }
        Doors(b,0,door-.03f,1.594f,1.38f);
        ArcadeRoof(b,site.sign,door,west);
        for (int k = -1; k <= 1; k += 2)
        {
            Planter(b,k*1.545f,door-.43f,k+5);
            RoofGlass(b,k*(west ? 1.369f : 1.628f),west ? .461f : .684f, west ? 1.798f : 2.194f);
            Vent(b,k*2.263f,DiningRoof,north-.641f);
        }
        b.Box(0,DiningRoof+.106f,north-.567f,1.925f,.212f,.76f,Stone);
        b.Box(0,DiningRoof+.239f,north-.567f,2.005f,.081f,.804f,Slate);
    }

    static void DiningBay(ExplorePress b, Vector3 a, Vector3 end, int index, bool west)
    {
        var span = end-a;
        var mid = (a+end)*.5f;
        float width = span.magnitude, yaw = -Atan2(span.z,span.x)*Rad2Deg;
        int count = Max(1,RoundToInt(width/1.069f));
        var face = Vector3.Cross(Vector3.up,span/width);
        string tint = west ? "a25335" : "397b7a";
        b.Box(mid.x,(DiningRoof+Grade)*.5f,mid.z, width+.046f,DiningRoof-Grade,.09f,Core,yaw);
        b.Box(mid.x,.202f,mid.z, width+.123f,.35f,.18f,Stone,yaw);
        b.Box(a.x,1.831f,a.z, .137f,3.601f,.164f,Core,yaw);
        for (int level = 0; level < 3; ++level)
        {
            float y = level == 0 ? 0 : DiningHall+(level-1)*DiningFloor;
            if (level == 0 && index == 0) continue;
            if (level == 0 && index == (west ? 11 : 10))
            {
                ServingHatch(b, mid, span/width, face, width-.153f, yaw, west);
                continue;
            }
            for (int j = 0; j < count; ++j)
            {
                float centre = level == 0 ? .875f : y+.561f;
                var panel = a+span*((j+.5f)/count)+face*.046f+V(0,centre);
                Window(b,panel,width/count-.096f,level == 0 ? .927f : .816f,index*7+level*3+j,yaw);
            }
            float cornice = y+(level == 0 ? DiningHall : DiningFloor);
            b.Box(mid.x,cornice-.011f,mid.z, width+.101f,.115f,.264f, Cream,yaw);
            b.Box(mid.x,cornice-.088f,mid.z, width+.062f,.063f,.228f, tint,yaw);
        }
        b.Box(mid.x,DiningRoof+.061f,mid.z, width+.125f,.139f,.143f, tint,yaw);
        b.Box(mid.x,DiningRoof+.152f,mid.z, width+.167f,.057f,.222f, Core,yaw);
    }

    static void ServingHatch(ExplorePress b, Vector3 wall, Vector3 along, Vector3 face, float width,
        float yaw, bool west)
    {
        Vector3 At(float x, float y, float depth) => wall + along*x + V(0,y) + face*depth;
        void Cut(float x, float y, float edge, float w, float h, float d, string paper)
        {
            var p = At(x,y,edge);
            b.Box(p.x,p.y,p.z,w,h,d,paper,yaw);
        }
        Cut(0,.854f,.048f,width,.959f,.063f,Edge);
        Cut(0,.901f,.082f,width-.094f,.761f,.027f,"98584a");
        Cut(0,.49f,.12f,width-.023f,.287f,.061f,west ? Sage : Apricot);
        Cut(0,.639f,.187f,width+.071f,.062f,.327f,Core);
        Cut(0,1.368f,.154f,width+.062f,.081f,.275f,west ? "b15336" : Sage);
        var bulb = At(0,1.314f,.236f);
        b.Glow(bulb.x,bulb.y,bulb.z,width-.053f,.048f,.043f,Honey,yaw);
        for (int k = -1; k <= 1; ++k)
        {
            float x = k*width*.274f;
            Cut(x,1.198f,.106f,.189f,.192f,.017f, k == 0 ? Honey : Core);
            Cut(x,1.217f,.121f,.117f,.019f,.012f,Brown);
            Cut(x,1.161f,.121f,.079f,.017f,.012f,Brown);

            // Three pleated buns in bamboo steamers, or deep serving bowls with paired chopsticks.
            Vector3 Rim(int i, float r, float y) =>
                At(x+r*Cos(i*PI*.25f),y,.223f+r*Sin(i*PI*.25f));
            for (int i = 0; i < 8; ++i)
            {
                float radius = west ? .111f : .057f;
                var a = Rim(i,.121f,.761f);
                var c = Rim(i+1,.121f,.761f);
                string rim = west ? (i%2 == 0 ? "d49040" : "bd6a32") : (i%2 == 0 ? Core : Stone);
                b.Panel(Rim(i,radius,.67f),a,c,Rim(i+1,radius,.67f),rim);
                b.Tri(a,c,At(x,west ? .849f : .763f,.223f),
                    west ? (i%2 == 0 ? Cream : Core) : (k == 0 ? "cd5427" : "e5a435"));
            }
            if (west) continue;
            for (int i = 0; i < 2; ++i)
                b.Beam(At(x+.036f,.755f,.21f),At(x+.079f+i*.042f,.954f,.188f),.013f,.014f,Honey);
        }
    }

    static void ArcadeRoof(ExplorePress b, string title, float door, bool west)
    {
        string cloth = west ? "c66037" : "348178";
        for (int k = -1; k <= 1; k += 2)
        {
            b.Box(k*1.128f,.797f,door-.421f, .109f,1.54f,.121f, Slate);
            b.Box(k*1.128f,.153f,door-.421f, .172f,.25f,.185f, Stone);
            b.Beam(V(k*1.128f,1.2f,door-.421f), V(k*.824f,1.578f,door-.421f), .056f,.052f, Core);
        }
        b.Box(0,1.588f,door-.32f, 3.068f,.092f,.632f, Slate);
        b.Glow(0,1.54f,door-.569f, 2.08f,.059f,.07f, Honey);
        const float pitch = .276f;
        for (int i = -5; i <= 5; ++i)
        {
            float x = pitch*i;
            string colour = i%2 == 0 ? Core : cloth;
            b.Panel(V(x-.138f,1.629f,door-.624f),V(x-.138f,1.88f,door),
                V(x+.138f,1.88f,door),V(x+.138f,1.629f,door-.624f),colour);
            b.Box(x,1.586f,door-.636f,pitch,.119f,.047f,colour);
        }
        b.Sign(title,V(0,1.978f,door-.276f),2.393f,.46f);
        for (int k = -1; k <= 1; k += 2)
        {
            b.Box(k*.957f,1.84f,door-.231f,.047f,.469f,.047f,Edge);
            b.Box(k*1.364f,1.462f,door-.457f, .035f,.434f,.047f, Edge);
            b.Glow(k*1.364f,1.2f,door-.457f,.156f,.254f,.169f,Honey);
            b.Box(k*1.364f,1.069f,door-.457f, .167f,.055f,.173f, cloth);
        }
    }

    static void RoofGlass(ExplorePress b, float x, float z, float width)
    {
        float y = DiningRoof+.119f;
        b.Box(x,y-.061f,z, width+.054f,.162f,1.986f, Slate);
        b.Box(x,y+.028f,z, width,.047f,1.917f,"85b8b7");
        for (int i = -2; i <= 2; ++i)
            b.Box(x+i*width*.233f,y+.063f,z,.041f,.043f,1.964f,Core);
        b.Box(x,y+.069f,z, width,.046f,.066f,Core);
    }
}
