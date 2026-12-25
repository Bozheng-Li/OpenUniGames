using System;
using UnityEngine;

[Serializable]
internal sealed class Edition
{
    public string title, invitation, dedication, sponsor, sponsorNames, welcome;
    public string profile, identity, name, model, rules, missing, invalid, writeError, retired, confirm;
    public string outfit, on, off, locked, close, closet;
    public string service, source, branch, pack, builtin, returnCover, selection;
    public string absent, corrupt, mismatch, badCatalog, ready, maintain;
    public string[] models, modelLines, gear;
    public int idLimit;
    public uint steamAppId;

    static Edition cached;
    internal static Edition Text => cached ??= Read();

    static Edition Read()
    {
        var data = JsonUtility.FromJson<Edition>(Resources.Load<TextAsset>("EditionZh").text);
        if (data == null || string.IsNullOrWhiteSpace(data.title) || data.models?.Length != PaperCast.Readers.Length ||
            data.modelLines?.Length != data.models.Length || data.gear?.Length != 3 || data.idLimit is < 1 or > 32)
            throw new FormatException("Invalid edition settings");
        return data;
    }
}
