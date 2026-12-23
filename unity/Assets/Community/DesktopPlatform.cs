using System;
using UnityEngine;

internal interface ISteamFeatures
{
    bool UnlockAchievement(string apiName);
    bool SyncCloud(string userDirectory);
    bool ShowOverlay(string section);
}

internal sealed class OfflineFeatures : ISteamFeatures
{
    readonly string reason;
    internal OfflineFeatures(string reason)
    {
        this.reason=reason;
        Debug.Log("Steam achievements, cloud saves and overlay disabled: "+reason);
    }
    bool Disabled(string feature)
    {
        Debug.LogWarning("Steam "+feature+" unavailable: "+reason);
        return false;
    }
    public bool UnlockAchievement(string apiName) => Disabled("achievement");
    public bool SyncCloud(string userDirectory) => Disabled("cloud");
    public bool ShowOverlay(string section) => Disabled("overlay");
}

internal static class DesktopPlatform
{
    internal static ISteamFeatures Steam { get; private set; }
    internal static string RequestedService { get; private set; }
    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    static void Start()
    {
        var args=Environment.GetCommandLineArgs();
        bool launch=Array.IndexOf(args,"-steam")>=0 || !string.IsNullOrEmpty(Environment.GetEnvironmentVariable("SteamGameId"));
        int service=Array.IndexOf(args,"-service");
        RequestedService=service>=0 && service+1<args.Length ? args[service+1] : null;
        Debug.Log(launch ? "Steam launch requested. Local game available." : "Standalone launch.");
        Steam=new OfflineFeatures(Edition.Text.steamAppId==0 ? "no Steam App ID configured" :
            Array.IndexOf(args,"-offline")>=0 ? "offline launch requested" : "Steamworks provider not installed");
        Debug.Log("Local save directory: "+LocalRecords.Root);
    }
}
