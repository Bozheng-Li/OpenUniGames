using System.Collections.Generic;
using UnityEngine;
using static ExploreJournal;
using static UnityEngine.Mathf;

internal sealed partial class ExploreMap
{
    static readonly Rect PreviousArea = new(630, 66, 39, 36);
    static readonly Rect NextArea = new(807, 66, 39, 36);
    readonly List<int> visited = new();
    TravelSheet.Address[] addresses;
    TravelSheet.Area[] districts;
    Vector2[] stops;
    int district;
    bool flying;
    internal int Selected => selected;

    TravelSheet.Address[] IndexStreets(TravelSheet streets)
    {
        stops = new Vector2[local.Length];
        var entries = new TravelSheet.Address[local.Length];
        for (int i = 0; i < entries.Length; i++)
            entries[i] = streets[ExploreCampusIndex.Address(i)];
        return entries;
    }

    // Use the hand-bound district order, intersected with the active walk's
    // bookmarks. A gate may be listed on both sides of the northern avenue.
    void Leaf(int direction)
    {
        int next = district;
        do
        {
            next = (next + districts.Length + direction) % districts.Length;
            if (ShowArea(next)) return;
        } while (next != district);
    }

    bool ShowArea(int index)
    {
        ids.Clear();
        if (index == 0) ids.AddRange(visited);
        else
        {
            foreach (var address in districts[index].items)
            foreach (int id in visited)
                if (addresses[id] == address) ids.Add(id);
            if (ids.Count == 0) return false;
        }
        district = index;
        if (!ids.Contains(selected)) selected = ids[0];
        rowPage = ids.IndexOf(selected) / Rows;
        dragging = waiting = false;
        zoom = 1;
        pan = Vector2.zero;
        if (index != 0)
        {
            directory = true;
            var lo = local[selected];
            var hi = lo;
            foreach (int id in ids)
            {
                lo = Vector2.Min(lo, Vector2.Min(local[id], stops[id]));
                hi = Vector2.Max(hi, Vector2.Max(local[id], stops[id]));
            }
            zoom = Clamp(Min((Width-130)/Max(1,hi.x-lo.x), (Height-102)/Max(1,hi.y-lo.y)), 1, 4.2f);
            pan = -(lo + hi) * (.5f * zoom);
        }
        Layout();
        return true;
    }

    bool Compact => scale * zoom < 3.25f && visited.Count > 30;

    bool Labelled(int id)
    {
        if (!Compact) return true;
        var site = addresses[id];
        if (site.detail < 0) return id != 44;
        if (district != 0) return true;
        return site.id is "GateFour" or "GardenGate" or "FirstPitch" or "YueyaLake" or "Mingyue" or "Liushui";
    }

    string NameOnMap(int id) => id == 11 || !Compact && id == selected ? names[id] : addresses[id].shortName;

    void AreaTabs(ExploreJournal ui)
    {
        ui.Button("‹", PreviousArea, false, 24);
        ui.Button("›", NextArea, false, 24);
        ui.Text(districts[district].name, new Rect(672,63,132,40), 19, Navy);
        ui.Box(new Rect(691,104,94,2), district==0 ? Rule : Seal);
    }

    void Destination(ExploreJournal ui, int id)
    {
        if (id < 0 || !ids.Contains(id)) return;
        var foot = Pin(stops[id]);
        var anchor = anchors[id];
        if (!Inside(foot)) return;
        if (Inside(anchor) && (foot-anchor).sqrMagnitude > 121)
            ui.Stroke(anchor, foot, 1.75f, Navy);
        ui.Dot(foot, 7, Navy);
        ui.Dot(foot, 4.6f, Gold);
        ui.Dot(foot, 1.8f, Ink);
    }
}
