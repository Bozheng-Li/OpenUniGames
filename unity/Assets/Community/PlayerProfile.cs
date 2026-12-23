using System;
using System.IO;
using System.Text.RegularExpressions;
using UnityEngine;

[Flags]
internal enum Gear { None = 0, Scarf = 1, Lantern = 2, Backpack = 4 }
internal enum Figure { Cat, Doll }

[Serializable]
internal sealed class PlayerProfile
{
    public int version = 1;
    public string id = "";
    public Figure model = Figure.Doll;
    public Gear owned = Gear.Scarf | Gear.Lantern | Gear.Backpack;
    public Gear equipped = Gear.Lantern;

    static string FileName => Path.Combine(LocalRecords.Root,"User","player.json");
    static PlayerProfile current;
    internal static PlayerProfile Current => current ??= Load();
    // Only the visible costume crosses the connection. It is never serialized into a map.
    internal int Look => (model==Figure.Doll ? 8 : 0) | (int)(equipped&owned);
    internal static PlayerProfile Costume(int look) =>
        new() {model=(look&8)!=0?Figure.Doll:Figure.Cat,equipped=(Gear)(look&7)};
    internal string Label => id+"   /   "+Edition.Text.models[(int)model];
    internal bool Wearing(Gear item) => (owned & equipped & item) != 0;
    internal static bool Valid(string value) => !string.IsNullOrEmpty(value) && value.Length <= Edition.Text.idLimit &&
        Regex.IsMatch(value,@"\A[A-Za-z0-9_\-\u3400-\u4DBF\u4E00-\u9FFF]+\z");

    static PlayerProfile Load()
    {
        foreach (var file in new[]{FileName,FileName+".previous"})
        {
            if (!File.Exists(file)) continue;
            try
            {
                var data = JsonUtility.FromJson<PlayerProfile>(File.ReadAllText(file));
                if (data != null && data.version == 1 && Valid(data.id) && Enum.IsDefined(typeof(Figure),data.model))
                {
                    data.equipped &= data.owned;
                    return data;
                }
                Debug.LogWarning("Invalid user card. Checking backup.");
            }
            catch (Exception e) when (e is IOException or UnauthorizedAccessException or ArgumentException)
            {
                Debug.LogWarning("Cannot read player card: " + e.Message);
            }
        }
        return new PlayerProfile();
    }

    internal bool Save(string name,Figure figure,Gear outfit)
    {
        if (!Valid(name) || !Enum.IsDefined(typeof(Figure),figure) || (outfit & ~owned) != 0) return false;
        var next = new PlayerProfile { id=name, model=figure, equipped=outfit, owned=owned };
        try
        {
            if (Valid(id)) LocalRecords.Write(FileName+".previous",JsonUtility.ToJson(this,true));
            LocalRecords.Write(FileName,JsonUtility.ToJson(next,true));
            current=next;
            return true;
        }
        catch (Exception e) when (e is IOException or UnauthorizedAccessException)
        {
            Debug.LogWarning("Cannot write user card: " + e.Message);
            return false;
        }
    }
}
