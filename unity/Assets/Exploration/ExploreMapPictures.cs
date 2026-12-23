using UnityEngine;
using static UnityEngine.Mathf;
using static ExploreJournal;

// Little folded plans of visited courts. The lake and the two gardens use the
// same shore outlines as the walk, with no cartographic data downloaded in play.
internal sealed partial class ExploreMapSheet
{
    static readonly Color32 Green = Paper.Dye("89a75e"), Moss = Paper.Dye("adc486");
    static readonly Color32 Clay = Paper.Dye("dc9271"), Tile = Paper.Dye("448282");

    void Illustrate(int id)
    {
        if (id == 11 || id == 44) return;
        var campus = CampusAtlas.Current;
        var lot = id < Campus.Names.Length ? null : ExploreLayout.Points[id - Campus.Names.Length];
        var centre = lot == null ? campus.centres[id] : lot.centre;
        Vector2 c = Pixel(centre);
        float x = c.x, y = c.y, s = scale;
        string shape=lot?.form;
        if(id==2 || id==41 || id==42 || shape=="YueyaLake")
        {
            if(id==41)Roof(x,y,s*2.6f,s*1.7f,Tile);
            else if(shape=="YueyaLake")
            {
                foreach(var path in campus.side)
                    if(path.points.Length>1)
                    {
                        var p=path.points[0];
                        if(Abs(p.x-centre.x)<lot.width*.5f&&p.z>centre.z&&path.points[1].z<centre.z&&
                           Abs(p.x-path.points[1].x)<.1f)
                            RectInk(Pixel(p).x,y,1.35f*s,s*3.75f,Fawn);
                    }
            }
            else if(id==42)RectInk(x,y,1.51f*s,s*5.58f,Fawn);
            else
            {
                RectInk(x,y,1.59f*s,s*6.62f,Fawn);
                RectInk(x,y+3.56f*s,s*2.63f,s*.95f,Rust);
                RectInk(x,y-3.56f*s,s*2.63f,s*.95f,Rust);
            }
            return;
        }
        if (id==7||id==31)
        {
            float radius=s*(id==7?campus.track.radius:6.81f);
            float straight=s*(id==7?campus.track.straight:16.28f);
            for(int i=0;i<=6;i++)
            {
                float r=radius*(1.21f-i*.069f);
                var ink=i==6?Green:i%2==0?Clay:Fawn;
                Oval(x,y+straight*.5f,r,r,ink);
                Oval(x,y-straight*.5f,r,r,ink);
                RectInk(x,y,r*2,straight+1,ink);
            }
            RectInk(x,y,radius*1.19f,straight*1.14f,PaperWhite);
            RectInk(x,y,radius*1.11f,straight*1.08f,Moss);
            RectInk(x,y,radius*1.18f,Max(1,.18f*s),PaperWhite);
            return;
        }
        if(shape is "FirstPitch" or "SkyTennis" or "SkateCourt")
        {
            float width=s*lot.width,depth=s*lot.depth;
            RectInk(x,y,width,depth,PaperWhite);
            RectInk(x,y,width*.93f,depth*.91f,shape=="FirstPitch"?Moss:Tile);
            RectInk(x,y,Max(1,s*.21f),depth,PaperWhite);
            Oval(x,y,s*.95f,s*.95f,PaperWhite);
            Oval(x,y,s*.79f,s*.79f,shape=="FirstPitch"?Moss:Tile);
            return;
        }
        if (id == 32 || id == 45)
        {
            int pairs = id == 32 ? 2 : 3;
            for (int i = 0; i < pairs; ++i)
            {
                float width = s * lot.width / pairs;
                float u = x + (i + .5f - pairs * .5f) * width;
                RectInk(u, y, width - 2, lot.depth * s, Tile);
                RectInk(u, y, width * .81f, lot.depth * s * .81f, PaperWhite);
                RectInk(u, y, width * .76f, lot.depth * s * .77f, Clay);
                RectInk(u, y, width * .81f, 2, PaperWhite);
            }
            return;
        }
        if (id == 3 || id == 5 || id == 43 || shape=="ShurenSquare")
        {
            float r = s * (id == 5 ? 4.5f : 3.1f);
            Oval(x, y, r, r, Fawn);
            Oval(x, y, r * .79f, r * .79f, PaperWhite);
            for (int k = 0; k < 12; ++k)
            {
                float angle = k * PI / 6;
                Oval(x + Sin(angle) * r * .61f, y + Cos(angle) * r * .61f, r * .104f, r * .104f,
                    id == 3 && k % 2 == 0 ? Clay : Moss);
            }
            return;
        }
        if (id == 6 || id == 8)
        {
            for (int i = -4; i <= 4; ++i)
            for (int k = -2; k <= 2; ++k)
            {
                if (id == 6 ? i == 0 : Abs(k) < 2) continue;
                float u = x + i * s * 1.13f, v = y + k * s * 1.55f;
                Oval(u, v, .73f * s, .74f * s, id == 6 ? Moss : Clay);
                Oval(u, v + .17f * s, .57f * s, .53f * s, Gold);
                if (id == 6) Oval(u, v + .17f * s, .21f * s, .24f * s, Rust);
            }
            return;
        }
        if (id == 0 || id == 34 || id == 40 || shape is "GateFour" or "GardenGate")
        {
            bool east = id == 40;
            for (int i = -1; i <= 1; i += 2)
                Roof(x + (east ? 0 : i * 3.49f * s), y + (east ? i * 3.49f * s : 0),
                    1.98f * s, 1.96f * s, Tile);
            RectInk(x, y + .85f * s, s * (east ? 1 : 8.93f), s * (east ? 8.93f : 1), Clay);
            RectInk(x, y + 1.21f * s, s * (east ? .39f : 8.93f), s * (east ? 8.93f : .39f), Fawn);
            return;
        }

        float w = s * (lot?.width ?? (id == 10 ? 15 : 11));
        float h = s * (lot?.depth ?? 5);
        if (w == 0 || h == 0) { w = 10 * s; h = 6 * s; }
        if (id is 18 or 19 or 21 or 36 or 37 or 1 or 10)
        {
            float d = id is 18 or 19 ? -1 : 1;
            Roof(x, y + d * h * .287f, w, h * .43f, Tile);
            Roof(x - .39f * w, y - d * .2f * h, w * .22f, h * .55f, Clay);
            if (id is not (19 or 21)) Roof(x + .39f * w, y - d * .2f * h, w * .22f, h * .55f, Clay);
            if (id == 1) Oval(x, y - h * .65f, s * 1.13f, s * 1.13f, Tile);
            return;
        }
        Roof(x, y, w, h, id is 12 or 16 or 22 or 26 or 30 or 33 or 39 ? Tile : Clay);
        if (w > s * 6)
        {
            float end = (id % 2 == 0 ? 1 : -1) * w * .358f;
            Roof(x + end, y - h * .139f, w * .187f, h * 1.14f, Tile);
        }
    }

    void Roof(float x, float y, float width, float depth, Color32 tile)
    {
        float eave = Min(depth * .215f, 7);
        RectInk(x + 1, y - eave, width + 1, depth, Rust);
        RectInk(x, y, width, depth, PaperWhite);
        RectInk(x, y + 1, width - 3, depth - 3, tile);
        RectInk(x, y + .26f * depth, width - 3, 1.8f, Wheat);
        int windows = Max(1, FloorToInt(width / 9));
        for (int k = 0; k < windows; ++k)
            RectInk(x + width * ((k + .5f) / windows - .5f), y - depth * .5f - eave * .53f,
                3.32f, eave * .67f, Fawn);
    }
}
