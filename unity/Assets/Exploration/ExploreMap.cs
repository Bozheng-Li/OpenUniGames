using System;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;
using static ExploreJournal;

// Paper coordinates are north-up. Zoom and pan move the pins and the already
// printed track together. A pin always leads to the player's own bookmark.
internal sealed partial class ExploreMap : IDisposable
{
    const int Width = 858, Height = 466, Rows = 9, Margin = 37;
    static readonly Rect Plot = new(91, 125, Width, Height);
    internal static readonly Rect Close = new(1016, 599, 166, 44);
    static readonly Rect Fit = new(775, 606, 73, 37), Locate = new(855, 606, 78, 37);
    static readonly Rect Less = new(675, 606, 40, 37), More = new(723, 606, 40, 37);
    static readonly Rect Shelf = new(991, 70, 104, 42), Index = new(1095, 70, 107, 42);
    static readonly Rect Prior = new(995, 541, 94, 38), Next = new(1103, 541, 94, 38);
    static Rect Row(int i) => new(992, 126 + 45 * i, 207, 42);
    readonly ExploreWords words;
    readonly List<int> ids = new(), placed = new();
    readonly Vector2[] anchors, local;
    readonly string[] names;
    readonly Rect[] labels;
    readonly ExploreMapSheet sheet = new(Width, Height);
    Texture2D[] icons;
    Vector2[] lamps;
    Vector2 here, pin, origin, pan, last;
    float zoom, scale;
    int rowPage, selected;
    bool directory, dragging, waiting;
    internal int Nearest { get; private set; }

    internal ExploreMap(ExploreWords words)
    {
        this.words = words;
        int count = ExploreLayout.Count;
        anchors = new Vector2[count];
        local = new Vector2[count];
        labels = new Rect[count];
        names = new string[count];
        for (int i = 0; i < count; ++i) names[i] = ExploreStreets.Name(i, words);
    }

    Vector2 Sheet(Vector3 p) => (new Vector2(p.x, -p.z) - origin) * scale;
    Vector2 Pin(Vector2 v) => Plot.center + v * zoom + pan;
    bool Inside(Vector2 a) => a.x >= Plot.x + 8 && a.x < Plot.xMax - 8 &&
                              a.y >= Plot.y + 8 && a.y < Plot.yMax - 8;

    internal void Open(ExploreTrail trail, ExploreClimate climate, Vector3 position, TravelSheet streets, bool airborne)
    {
        addresses ??= IndexStreets(streets);
        districts=streets.districts;
        flying=airborne;
        district=0;
        visited.Clear();
        ids.Clear();
        // The sheet has a stable extent from the first step. Only the red
        // footprints, coloured landmarks and return pins depend on progress.
        var span = new Bounds(position, Vector3.zero);
        foreach (var p in ExploreLayout.Bounds) span.Encapsulate(p);
        foreach (var p in trail.Data.points) span.Encapsulate(p);
        for (int id = 0; id < local.Length; ++id)
        {
            if (!trail.Known(id)) continue;
            ids.Add(id);
            visited.Add(id);
            span.Encapsulate(Centre(id));
            span.Encapsulate(trail.Bookmark(id));
        }
        origin = new Vector2(span.center.x, -span.center.z);
        scale = Min(19, Min((Width - 2 * Margin) / Max(1, span.size.x),
                            (Height - 2 * Margin) / Max(1, span.size.z)));
        pin = Sheet(position);
        float best = float.MaxValue;
        foreach (int id in ids)
        {
            // The pin identifies the building. The foot route still ends on the player's safe step.
            local[id] = Sheet(id is 0 or 11 ? trail.Bookmark(id) : Centre(id));
            stops[id] = Sheet(trail.Bookmark(id));
            float d = (stops[id] - pin).sqrMagnitude;
            if (d < best) { best = d; Nearest = id; }
        }
        lamps = Array.ConvertAll(climate.Lamps, id => Sheet(climate.LampPosition(id)));
        sheet.Print(trail, ids, origin, scale);
        icons ??= ExploreMapSheet.Cuts();
        selected = Nearest;
        rowPage = ids.IndexOf(Nearest) / Rows;
        directory = waiting = dragging = false;
        pan = Vector2.zero;
        zoom = 1;
        Layout();
    }

    static Vector3 Centre(int id)
    {
        if (id >= Campus.Names.Length) return ExploreLayout.Points[id - Campus.Names.Length].centre;
        return CampusAtlas.Current.centres[id == 11 ? 0 : id];
    }

    void Layout()
    {
        pan.x = Clamp(pan.x, -(zoom - 1) * Width / 2, (zoom - 1) * Width / 2);
        pan.y = Clamp(pan.y, -(zoom - 1) * Height / 2, (zoom - 1) * Height / 2);
        here = Pin(pin);
        foreach (int id in ids)
        {
            anchors[id] = Pin(local[id]);
            labels[id] = default;
        }

        placed.Clear();
        Place(selected, true);
        if (selected != 0 && ids.Contains(0)) Place(0, true);
        foreach (int id in ids)
        {
            if (id == 0 || id == selected || id == 11) continue;
            if (Labelled(id)) Place(id, false);
        }
        if (ids.Contains(11) && selected != 11) Place(11, false);
    }

    void Place(int id, bool essential)
    {
        Vector2 a = anchors[id];
        if (!Inside(a)) return;
        float width = Max(53, NameOnMap(id).Length * 15.25f + 19);
        float best = float.PositiveInfinity;
        Rect choice = default;
        for (int reach = 0; reach < (essential ? 6 : 3); ++reach)
        for (int direction = 0; direction < 8; ++direction)
        {
            float turn = -PI * .5f + direction * PI * .25f;
            var offset = new Vector2(Cos(turn) * (width * .5f + 18 + reach * 27),
                                     Sin(turn) * (29 + reach * 24));
            Rect box = new(Round(Clamp(a.x + offset.x - width / 2, Plot.x + 4, Plot.xMax - width - 7)),
                           Round(Clamp(a.y + offset.y - 14, Plot.y + 4, Plot.yMax - 34)), width, 28);
            var pad = new Rect(box.x - 8, box.y - 7, box.width + 16, box.height + 14);
            bool crowded = pad.Contains(here);
            foreach (int other in ids) crowded |= pad.Contains(anchors[other]);
            if (crowded && !essential) continue;
            bool touch = false;
            foreach (int other in placed) touch |= pad.Overlaps(labels[other]);
            if (touch) continue;
            var centre = box.center;
            float cost = Vector2.Distance(a, centre) + direction * .35f + reach + (crowded ? 800 : 0);
            if (cost >= best) continue;
            choice = box;
            best = cost;
            if (cost < 30) break;
        }
        if (choice.width == 0) return;
        placed.Add(id);
        labels[id] = choice;
    }

    void Magnify(float factor, Vector2 focus)
    {
        float next = Clamp(zoom * factor, 1, 5);
        var pointer = focus - Plot.center;
        pan = pointer - (pointer - pan) * (next / zoom);
        zoom = next;
        Layout();
    }

    internal int Cycle(int id, int delta)
    {
        int row = (ids.IndexOf(id) + ids.Count + delta) % ids.Count;
        rowPage = row / Rows;
        selected = ids[row];
        if (!Inside(anchors[selected])) pan = -local[selected] * zoom;
        Layout();
        return selected;
    }

    int Hover(ExploreJournal ui)
    {
        if (!ui.Over(Plot)) return -1;
        foreach (int id in placed) if (ui.Over(labels[id])) return id;
        float best = 13 * 13;
        int picked = -1;
        foreach (int id in ids)
        {
            float d = (anchors[id] - ui.Cursor).sqrMagnitude;
            if (!Inside(anchors[id]) || d >= best) continue;
            best = d;
            picked = id;
        }
        return picked;
    }

    internal int Clicked(ExploreJournal ui)
    {
        var k = TouchDeck.Keys;
        float wheel = TouchDeck.Pointer?.scroll.ReadValue().y ?? 0;
        bool left=ui.Hit(PreviousArea) || k!=null && k.leftBracketKey.wasPressedThisFrame;
        bool right=ui.Hit(NextArea) || k!=null && k.rightBracketKey.wasPressedThisFrame;
        if (left || right) { Leaf(left?-1:1); return -1; }
        if (ui.Hit(Index)) directory = true;
        if (ui.Hit(Shelf)) directory = false;
        if (directory)
        {
            if (ui.Hit(Prior) || wheel > 0 && ui.Cursor.x >= Shelf.x) rowPage = Max(0, rowPage - 1);
            if (ui.Hit(Next) || wheel < 0 && ui.Cursor.x >= Shelf.x) rowPage = Min((ids.Count - 1) / Rows, rowPage + 1);
            for (int j = 0; j < Rows && j + rowPage * Rows < ids.Count; ++j)
                if (ui.Hit(Row(j))) return ids[j + rowPage * Rows];
        }
        if (ui.Hit(More) || k != null && k.equalsKey.wasPressedThisFrame) Magnify(1.55f, Plot.center);
        if (ui.Hit(Less) || k != null && k.minusKey.wasPressedThisFrame) Magnify(1 / 1.55f, Plot.center);
        if (ui.Hit(Fit)) ShowArea(0);
        if (ui.Hit(Locate))
        {
            if (district!=0) ShowArea(0);
            zoom = Max(zoom, 2.15f);
            pan = -pin * zoom;
            Layout();
        }
        if (wheel != 0 && ui.Over(Plot)) Magnify(wheel > 0 ? 1.16f : 1 / 1.16f, ui.Cursor);
        if (!waiting && ui.Held && Plot.Contains(ui.Press))
        {
            last = ui.Press;
            waiting = true;
        }
        if (waiting && ui.Held && zoom > 1 && (dragging || (ui.Cursor - last).sqrMagnitude > 16))
        {
            dragging = true;
            pan += ui.Cursor - last;
            last = ui.Cursor;
            Layout();
        }
        if (!ui.Held)
        {
            bool picked = waiting && !dragging && ui.Released && (ui.Cursor - ui.Press).sqrMagnitude < 100;
            waiting = dragging = false;
            if (picked) return Hover(ui);
        }
        return -1;
    }

    public void Dispose()
    {
        sheet.Dispose();
        if (icons != null) foreach (var icon in icons) UnityEngine.Object.Destroy(icon);
    }
}
