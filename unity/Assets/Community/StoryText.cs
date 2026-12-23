using System;
using System.Collections.Generic;
using UnityEngine;

internal static class StoryText
{
    [Serializable] sealed class Table { public Line[] lines; }
    [Serializable] sealed class Line { public string id, text; }
    static Dictionary<string,string> strings;

    // Populate on the main thread before any scene component is deserialized.
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    static void Load()
    {
        TextAsset resource = Resources.Load<TextAsset>("StoryZh");
        var table = JsonUtility.FromJson<Table>(resource.text);
        var values = new Dictionary<string,string>(table.lines.Length, StringComparer.Ordinal);
        foreach (var line in table.lines) values.Add(line.id,line.text);
        strings = values;
    }

    internal static string Get(string id)
    {
        if (strings == null) Load();
        return strings[id];
    }
}
