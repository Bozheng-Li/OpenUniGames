using System;
using System.IO;
using System.Collections.ObjectModel;
using System.Collections.Generic;
using System.Text.RegularExpressions;
using UnityEngine;

// The shipped list declares scene identities. User-edited v3 metadata cannot add executable content.
internal static class CampusCatalog
{
    static readonly Lazy<ReadOnlyCollection<string>> names=new(Read);
    internal static ReadOnlyCollection<string> Scenes => names.Value;
    internal static CampusServices.Catalog Stock => JsonUtility.FromJson<CampusServices.Catalog>(
        Resources.Load<TextAsset>("ServiceCatalogZh").text);

    static ReadOnlyCollection<string> Read()
    {
        var entries=Stock.services;
        var known=new HashSet<string>(StringComparer.OrdinalIgnoreCase){CampusDoor.Cover};
        var scenes=new List<string>();
        foreach(var entry in entries)
        {
            if(!Regex.IsMatch(entry.scene??"",@"\A[A-Za-z][A-Za-z0-9_]{0,47}\z") || !known.Add(entry.scene) ||
                scenes.Count==0 && (entry.scene!="Xiasha" || entry.download))
                throw new InvalidDataException("Invalid campus scene identity");
            scenes.Add(entry.scene);
        }
        return scenes.AsReadOnly();
    }
}

[Serializable]
public sealed class CampusDelivery
{
    public const string Index="CampusDelivery.json", DirectoryName="CampusPacks";
    [Serializable]
    public sealed class FileEntry
    {
        public string scene, digest;
        public long length;
        public string Name => scene+"-"+digest+".campus";
    }
    public FileEntry[] files;
    public bool Standalone(string scene)=>Array.Exists(files,f=>f.scene==scene);
    public static string Digest(string path)
    {
        using var stream=File.OpenRead(path);
        using var sha=System.Security.Cryptography.SHA256.Create();
        return BitConverter.ToString(sha.ComputeHash(stream)).Replace("-","").ToLowerInvariant();
    }
    public static string Digest(byte[] data)
    {
        using var sha=System.Security.Cryptography.SHA256.Create();
        return BitConverter.ToString(sha.ComputeHash(data)).Replace("-","").ToLowerInvariant();
    }
    public static string[] OptionalScenes() => Array.ConvertAll(Array.FindAll(CampusCatalog.Stock.services,
        s=>s.download),s=>s.scene);
}
