using UnityEngine;
using static UnityEngine.Mathf;
using static ExploreJournal;

internal sealed partial class ExploreMap
{
    internal void Paint(ExploreJournal ui, int focus, ExploreClimate finds, string status)
    {
        ui.Dim();
        ui.Tab(new Rect(58, 38, 1164, 638), PaperWhite);
        ui.Box(new Rect(58, 38, 9, 638), Seal);
        ui.Box(new Rect(971, 38, 251, 638), Alpha(Wheat, .39f));
        ui.Text(CampusServices.Active?.campus ?? words.map, new Rect(96, 54, 211, 59), 26, Navy, TextAnchor.MiddleLeft);
        string caption = visited.Count == 1 ? words.early : flying ? words.flyRoute : words.route;
        ui.Text(caption, new Rect(307, 65, 313, 44), 17, Rust, TextAnchor.MiddleLeft);
        AreaTabs(ui);
        ui.Text(words.north, new Rect(867, 67, 40, 32), 16, Navy);
        ui.Stroke(new(922, 102), new(922, 62), 2, Navy);
        ui.Stroke(new(922, 62), new(913, 80), 4, Seal);
        ui.Stroke(new(922, 62), new(931, 80), 2, Navy);
        ui.Box(new Rect(Plot.x - 1, Plot.y - 1, Plot.width + 2, Plot.height + 2), Rule);
        Vector2 fraction = new(pan.x / Width, -pan.y / Height);
        var from = (Vector2.one * ((zoom - 1) * .5f) - fraction) / zoom;
        ui.Crop(Plot, sheet.Book, new Rect(from, Vector2.one / zoom));
        foreach (var light in lamps)
        {
            var p = Pin(light);
            if (!Inside(p)) continue;
            ui.Dot(p, 5, Alpha(Fawn, .6f));
            ui.Dot(p, 3.3f, Rust);
            ui.Dot(p, 2.5f, Gold);
        }

        int hover = Hover(ui);
        if (directory)
        {
            for (int j = 0; j < Rows && j + rowPage * Rows < ids.Count; ++j)
                if (ui.Over(Row(j))) hover = ids[j + rowPage * Rows];
        }
        int pick = hover < 0 ? focus : hover;
        foreach (int id in placed)
        {
            var box = labels[id];
            Vector2 a = anchors[id];
            Vector2 edge = new(Clamp(a.x, box.x + 3, box.xMax - 3), Clamp(a.y, box.y, box.yMax));
            ui.Stroke(a, edge, pick == id ? 2 : 1.25f, pick == id ? Navy : Alpha(Rust, .72f));
        }
        foreach (int id in ids)
        {
            var a = anchors[id];
            if (!Inside(a)) continue;
            float size = id == pick ? 7.5f : Compact ? (Labelled(id) ? 5.1f : 3.6f) : 6.6f;
            ui.Dot(a, size, PaperWhite);
            ui.Dot(a, size * .81f, id == pick ? Navy : Seal);
            if (size > 4) ui.Dot(a, size * .43f, PaperWhite);
        }
        Destination(ui, pick);
        if (Inside(here))
        {
            ui.Dot(here, 9, PaperWhite);
            ui.Dot(here, 7, Teal);
            ui.Dot(here, 3.3f, PaperWhite);
        }
        foreach (int id in placed) Ticket(ui, labels[id], NameOnMap(id), pick == id);
        if (hover >= 0 && labels[hover].width == 0 && ui.Over(Plot))
        {
            float w = Max(76, names[hover].Length * 16 + 22);
            var at = anchors[hover];
            var hint = new Rect(Clamp(at.x - w / 2, Plot.x + 4, Plot.xMax - w - 4),
                at.y < Plot.y + 46 ? at.y + 14 : at.y - 44, w, 29);
            Ticket(ui, hint, names[hover], true);
        }
        ui.Dot(new(102, 624), 7, Teal);
        ui.Dot(new(102, 624), 3, PaperWhite);
        ui.Text(words.here, new Rect(118, 604, 102, 41), 16, Navy, TextAnchor.MiddleLeft);
        ui.Dot(new(218, 624), 6, Navy);
        ui.Dot(new(218, 624), 3.8f, Gold);
        ui.Dot(new(218, 624), 1.4f, Ink);
        ui.Text(words.landingPin, new Rect(232, 604, 90, 41), 16, Navy, TextAnchor.MiddleLeft);
        ui.Text(status ?? words.browse, new Rect(320, 604, 335, 41), 15,
            status == null ? Rust : Seal, TextAnchor.MiddleRight);
        ui.Button("−", Less, false, 22);
        ui.Button("+", More, false, 20);
        ui.Button(words.sheet, Fit, false, 16);
        ui.Button(words.locate, Locate, false, 16);
        ui.Button(words.journal, Shelf, !directory, 16);
        ui.Button(words.index, Index, directory, 16);
        if (directory) Places(ui, pick);
        else Collection(ui, finds);
        ui.Button(words.fold, Close, false, 17);
    }

    static void Ticket(ExploreJournal ui, Rect box, string text, bool picked)
    {
        ui.Box(new Rect(box.x + 1, box.y + 2, box.width, box.height), Alpha(Rust, .25f));
        ui.Box(box, picked ? Navy : PaperWhite);
        ui.Box(new Rect(box.x, box.y, 3, box.height), picked ? Gold : Seal);
        ui.Text(text, box, 15, picked ? PaperWhite : Ink);
    }

    void Places(ExploreJournal ui, int pick)
    {
        for (int j = 0; j < Rows && j + rowPage * Rows < ids.Count; j++)
        {
            var row = Row(j);
            int id = ids[j + rowPage * Rows];
            bool hot = id == pick;
            if (hot) ui.Box(row, Alpha(Wheat, .91f));
            ui.Dot(new(row.x + 12, row.center.y), 4, hot ? Seal : Fawn);
            Rect label = new(row.x + 28, row.y, row.width - 28, row.height);
            ui.Text(names[id], label, Min(17, FloorToInt(label.width / names[id].Length)), hot ? Seal : Navy, TextAnchor.MiddleLeft);
            ui.Box(new Rect(row.x + 6, row.yMax + 1, row.width - 13, 1), Rule);
        }
        if (rowPage > 0) ui.Button(words.lastPage, Prior, false, 16);
        if ((rowPage + 1) * Rows < ids.Count) ui.Button(words.nextPage, Next, false, 16);
        if (ids.Count <= Rows) ui.Text(words.manual, new Rect(985, 538, 222, 42), 15, Rust);
    }

    void Collection(ExploreJournal ui, ExploreClimate finds)
    {
        for (int i = 0; i < words.finds.Length; i++)
        {
            int count = finds.CountOf(i);
            var row = Row(i);
            Color tone = count > 0 ? Navy : Alpha(Rust, .75f);
            ui.Box(new Rect(row.x + 5, row.y + 5, 32, 32), Alpha(Color.white, count > 0 ? 1 : .29f), icons[i]);
            ui.Text(words.finds[i], new Rect(row.x + 48, row.y, 112, row.height), 17, tone, TextAnchor.MiddleLeft);
            ui.Text(count == 0 ? "·" : count.ToString(), new Rect(row.xMax - 57, row.y, 43, row.height), 19, tone, TextAnchor.MiddleRight);
            ui.Box(new Rect(row.x + 5, row.yMax + 1, row.width - 18, 1), Rule);
        }
        ui.Text(words.lit + "  " + finds.LampCount + "  " + words.lamp, new Rect(994, 539, 200, 40), 18, Teal);
    }
}
