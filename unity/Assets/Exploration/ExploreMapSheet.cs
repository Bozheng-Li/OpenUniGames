using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;
using static ExploreJournal;

// The map is printed on demand. It receives only seen landmarks and traversed
// edges. While the player pans we crop the same printing, without touching data.
internal sealed partial class ExploreMapSheet : IDisposable
{
    const int Quality = 2;
    readonly int w, h;
    Texture2D paper;
    Color32[] pixels;
    float[] field;
    Vector2 origin;
    float scale;
    int inkRadius;
    internal Texture Book => paper;

    internal ExploreMapSheet(int width, int height)
    {
        w = width * Quality;
        h = height * Quality;
    }

    Vector2 Pixel(Vector3 p) => new(w / 2 + (p.x - origin.x) * scale, h / 2 + (p.z + origin.y) * scale);

    void Prepare()
    {
        if (paper) return;
        paper = new Texture2D(w, h, TextureFormat.RGBA32, false)
        {
            name = "Footprints on laid paper", wrapMode = TextureWrapMode.Clamp
        };
        pixels = new Color32[w * h];
        field = new float[pixels.Length];
    }

    internal void Print(ExploreTrail walk, List<int> places, Vector2 centre, float scale)
    {
        Prepare();
        origin = centre;
        this.scale = scale * Quality;
        inkRadius = RoundToInt(Clamp(this.scale * 3.45f, 27, 47));
        Array.Fill(field, float.MaxValue);
        foreach (var edge in walk.Trace) Strike(Pixel(edge.a), Pixel(edge.b));
        Strike(Pixel(walk.Data.points[walk.Data.anchor]), Pixel(walk.Position));

        Color32 stock = Paper.Dye("fcf4df");
        Array.Fill(pixels, stock);
        // Dry, unvisited buildings leave a blind impression under the roads.
        // Colour and interactive tags are reserved for actual visits.
        if (places.Count<ExploreLayout.Count)
        {
            for (int id=0; id<ExploreLayout.Count; ++id) Illustrate(id);
            for (int i=0; i<pixels.Length; ++i)
            {
                var c=pixels[i];
                if (c.r==stock.r && c.g==stock.g && c.b==stock.b) continue;
                pixels[i]=Color32.Lerp(stock,c,.265f);
            }
        }
        for (int x = 28; x < w; x += 50)
        for (int y = 22; y < h; y += 50)
        {
            int i = y * w + x;
            pixels[i] = pixels[i + 1] = pixels[i - 1] = pixels[i + w] = pixels[i - w] = Rule;
        }
        for (int x = 1; x <= 2; ++x)
            RectInk(x * w / 3, h * .5f, 2.4f, h, new Color32(237,225,198,247));

        var wash = new Color32[inkRadius + 1];
        for (int i = 0; i <= inkRadius; ++i)
        {
            float t = (float)i / inkRadius;
            var bank = Color.Lerp(Paper.Dye("dce7cc"), stock, SmoothStep(0, 1, InverseLerp(.56f, 1, t)));
            wash[i] = Color.Lerp(Paper.Dye("efd9a9"), bank, InverseLerp(9, 13, i));
        }
        int limit = inkRadius * inkRadius;
        for (int i = 0; i < pixels.Length; ++i)
            if (field[i] < limit) pixels[i] = wash[RoundToInt(Sqrt(field[i]))];

        PrintGround();
        foreach (int id in places) Illustrate(id);
        // Fade the halo according to the print scale. At overview scale a
        // thick trace used to obliterate the lanes and gates between dorms.
        float weight=InverseLerp(4,16,this.scale);
        float stroke=Lerp(2.8f,8,weight), halo=Lerp(14,42,weight);
        for (int i = 0; i < pixels.Length; ++i)
        {
            if (field[i] > halo) continue;
            var ink = Color.Lerp(Seal,PaperWhite,InverseLerp(stroke*.72f,stroke*1.7f,field[i]));
            pixels[i] = Color.Lerp(ink, pixels[i], InverseLerp(halo*.57f,halo,field[i]));
        }
        paper.SetPixels32(pixels);
        paper.Apply(false);
    }

    // One texture per visit. The small north-up crop follows the walker without
    // reprinting the book, reading pixels back or rendering a second camera.
    internal Bounds PrintPocket(Bounds bounds)
    {
        Prepare();
        scale=Min(w / bounds.size.x,h / bounds.size.z);
        origin=new Vector2(bounds.center.x,-bounds.center.z);
        Array.Fill(pixels,(Color32)Paper.Dye("fff5dc"));
        PrintGround();
        for(int i=0;i<ExploreLayout.Count;i++) Illustrate(i);
        paper.SetPixels32(pixels);
        paper.Apply(false,true);
        pixels=null;
        field=null;
        return new Bounds(bounds.center,new Vector3(w/scale,1,h/scale));
    }

    void PrintGround()
    {
        // A pale street underlay stays separate from the red, traversable trace.
        var outline = ExploreLayout.Bounds;
        var edge = (Color32)Paper.Dye("87a697");
        var lane = (Color32)Paper.Dye("e3cfad");
        var avenue = (Color32)Paper.Dye("d3b47f");
        for (int i = 0; i < outline.Length; ++i)
            Line(outline[i], outline[(i + 1) % outline.Length], 1.5f*Quality, edge);
        foreach (var road in ExploreLayout.Roads)
        {
            if (road.type == "bridge") continue;
            float stroke = Clamp(scale * road.width * .44f, Quality, 5 * Quality);
            for (int i = 1; i < road.line.Length; ++i)
                Line(road.line[i - 1], road.line[i], stroke, road.type == "main" ? avenue : lane);
        }
        var atlas = CampusAtlas.Current;
        Pond(atlas.centres[(int)CampusAtlas.Landmark.InkLake], atlas.pond);
        foreach (var water in atlas.waters) Pond(Vector3.zero, water.bank);
        foreach (var road in ExploreLayout.Roads)
        {
            if (road.type != "bridge") continue;
            for (int i = 1; i < road.line.Length; ++i)
                Line(road.line[i - 1], road.line[i], Max(Quality, road.width * scale * .55f), Fawn);
        }
    }

    void Line(Vector3 a, Vector3 b, float width, Color32 ink)
    {
        Vector2 start = Pixel(a), end = Pixel(b);
        int left = Max(0, FloorToInt(Min(start.x, end.x) - width));
        int right = Min(w - 1, CeilToInt(Max(start.x, end.x) + width));
        int low = Max(0, FloorToInt(Min(start.y, end.y) - width));
        int high = Min(h - 1, CeilToInt(Max(start.y, end.y) + width));
        var span = end - start;
        float inverse = 1 / Max(.000001f, span.sqrMagnitude);
        for (int y = low; y <= high; ++y)
        for (int x = left; x <= right; ++x)
        {
            var d = new Vector2(x, y) - start;
            var offset = d - span * Clamp01(Vector2.Dot(d, span) * inverse);
            if (offset.sqrMagnitude <= width * width * .25f) pixels[y * w + x] = ink;
        }
    }

    void Strike(Vector2 from, Vector2 to)
    {
        float dx = to.x - from.x, dy = to.y - from.y;
        float inv = 1 / Max(.000001f, dx * dx + dy * dy);
        int x0 = Max(0, FloorToInt(Min(from.x, to.x)) - inkRadius);
        int x1 = Min(w - 1, CeilToInt(Max(from.x, to.x)) + inkRadius);
        int y0 = Max(0, FloorToInt(Min(from.y, to.y)) - inkRadius);
        int y1 = Min(h - 1, CeilToInt(Max(from.y, to.y)) + inkRadius);
        for (int y = y0; y <= y1; ++y)
        for (int x = x0; x <= x1; ++x)
        {
            float u = x - from.x, v = y - from.y;
            float t = Clamp01((u * dx + v * dy) * inv);
            u -= t * dx;
            v -= t * dy;
            int i = x + w * y;
            field[i] = Min(field[i], u * u + v * v);
        }
    }

    void RectInk(float x, float y, float width, float height, Color32 color)
    {
        int l = Max(0, RoundToInt(x - .5f * width));
        int r = Min(w, RoundToInt(x + .5f * width));
        int bottom = Max(0, RoundToInt(y - .5f * height));
        int top = Min(h, RoundToInt(y + .5f * height));
        if (r <= l) return;
        for (int j = bottom; j < top; j++) Array.Fill(pixels, color, j * w + l, r - l);
    }

    void Oval(float x, float y, float rx, float ry, Color32 color)
    {
        int floor = Max(0, CeilToInt(y - ry)), end = Min(h - 1, FloorToInt(y + ry));
        for (int j = floor; j <= end; ++j)
        {
            float d = (j - y) / ry;
            float radius = rx * Sqrt(Max(0, 1 - d * d));
            int l = Max(0, RoundToInt(x - radius)), r = Min(w, RoundToInt(x + radius));
            if (r > l) Array.Fill(pixels, color, j * w + l, r - l);
        }
    }

    void Pond(Vector3 at, Vector3[] contour)
    {
        var crossings = new List<float>();
        var line = Array.ConvertAll(contour, p => Pixel(p + at));
        int low = h, high = 0;
        foreach (var p in line)
        {
            low = Min(low, FloorToInt(p.y));
            high = Max(high, CeilToInt(p.y));
        }
        for (int y = Max(0, low); y < Min(h, high); ++y)
        {
            crossings.Clear();
            var b = line[^1];
            foreach (var a in line)
            {
                if ((a.y > y) != (b.y > y)) crossings.Add(a.x + (b.x - a.x) * ((y - a.y) / (b.y - a.y)));
                b = a;
            }
            crossings.Sort();
            for (int i = 1; i < crossings.Count; i += 2)
            {
                int left = Max(0, FloorToInt(crossings[i - 1])), right = Min(w, CeilToInt(crossings[i]));
                if (right <= left) continue;
                Array.Fill(pixels, new Color32(126,198,194,255), y*w+left, right-left);
                pixels[y*w+left] = pixels[y*w+right-1] = new Color32(62,146,148,255);
                if ((y - low) % 11 != 0 || right - left < 31) continue;
                int mark = left + 5 + 7 * (y % 3);
                Array.Fill(pixels, new Color32(216,234,213,255), y * w + mark, 10);
            }
        }
    }

    public void Dispose()
    {
        if (paper) UnityEngine.Object.Destroy(paper);
    }
}
