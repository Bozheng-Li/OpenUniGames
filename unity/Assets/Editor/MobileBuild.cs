using System;
using System.IO;
using System.Linq;
using System.Xml.Linq;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEngine;

public static partial class Bind
{
    [MenuItem("Foldbook/Build/iOS device project")]
    public static void PrintIOS() => Apple(false);

    [MenuItem("Foldbook/Build/iOS simulator project")]
    public static void PrintSimulator() => Apple(true);

    [MenuItem("Foldbook/Build/Android test APK")]
    public static void PrintAndroid()
    {
        string output=FindOutput("Build/Android/OrigamiCampus.apk");
        if(!output.EndsWith(".apk",StringComparison.OrdinalIgnoreCase))
            throw new ArgumentException("Expected an APK destination.");
        var bundle=EditorUserBuildSettings.buildAppBundle;
        var export=EditorUserBuildSettings.exportAsGoogleAndroidProject;
        var custom=PlayerSettings.Android.useCustomKeystore;
        try
        {
            EditorUserBuildSettings.buildAppBundle=false;
            EditorUserBuildSettings.exportAsGoogleAndroidProject=false;
            PlayerSettings.Android.useCustomKeystore=false;
            PrintMobile(BuildTarget.Android,output);
        }
        finally
        {
            EditorUserBuildSettings.buildAppBundle=bundle;
            EditorUserBuildSettings.exportAsGoogleAndroidProject=export;
            PlayerSettings.Android.useCustomKeystore=custom;
        }
    }

    static void Apple(bool simulator)
    {
        var sdk=PlayerSettings.iOS.sdkVersion;
        var arch=PlayerSettings.iOS.simulatorSdkArchitecture;
        var full=PlayerSettings.iOS.requiresFullScreen;
        string output=FindOutput(simulator?"Build/iOS-Simulator":"Build/iOS");
        if(Directory.Exists(output) && Directory.EnumerateFileSystemEntries(output).Any())
            throw new IOException("Export into an empty directory to preserve previous Xcode changes.");
        try
        {
            PlayerSettings.iOS.sdkVersion=simulator?iOSSdkVersion.SimulatorSDK:iOSSdkVersion.DeviceSDK;
            if(simulator)PlayerSettings.iOS.simulatorSdkArchitecture=AppleMobileArchitectureSimulator.ARM64;
            PlayerSettings.iOS.requiresFullScreen=true;
            PrintMobile(BuildTarget.iOS,output);
#if UNITY_IOS
            // The default Xcode target name collapses a CJK-only title to a dash.
            var project=new UnityEditor.iOS.Xcode.PBXProject();
            var pbx=UnityEditor.iOS.Xcode.PBXProject.GetPBXProjectPath(output);
            project.ReadFromFile(pbx);
            project.SetBuildProperty(project.GetUnityMainTargetGuid(),"PRODUCT_NAME_APP","OrigamiCampus");
            project.WriteToFile(pbx);
#endif
            var info=Path.Combine(output,"Info.plist");
            var doc=XDocument.Load(info);
            doc.DocumentType?.Remove();
            var dict=doc.Root.Element("dict");
            var release=EditionSettings();
            if(string.IsNullOrWhiteSpace(release.localNetwork))throw new InvalidDataException("Missing LAN permission copy");
            void Entry(string name,string value)
            {
                var key=dict.Elements("key").FirstOrDefault(node=>node.Value==name);
                if(key==null)dict.Add(new XElement("key",name),new XElement("string",value));
                else ((XElement)key.NextNode).Value=value;
            }
            Entry("NSLocalNetworkUsageDescription",release.localNetwork);
            Entry("CFBundleDisplayName",release.title);
            Entry("CFBundleDevelopmentRegion","zh-Hans");
            doc.Save(info);
        }
        finally
        {
            PlayerSettings.iOS.sdkVersion=sdk;
            PlayerSettings.iOS.simulatorSdkArchitecture=arch;
            PlayerSettings.iOS.requiresFullScreen=full;
        }
    }

    static void PrintMobile(BuildTarget target,string output)
    {
        EditionSettings();
        if(EditorUserBuildSettings.activeBuildTarget!=target ||
           !BuildPipeline.IsBuildTargetSupported(BuildPipeline.GetBuildTargetGroup(target),target))
            throw new InvalidOperationException("Install the matching build module and select "+target);
        var scenes=SavedScenes();
        Directory.CreateDirectory(Path.GetDirectoryName(output));
        var result=BuildPipeline.BuildPlayer(scenes,output,target,BuildOptions.CompressWithLz4HC);
        if(result.summary.result!=BuildResult.Succeeded || result.summary.totalErrors!=0)
            throw new InvalidOperationException($"Mobile build {result.summary.result}: {result.summary.totalErrors} errors");
        Debug.Log($"OrigamiCampus built {target} with {scenes.Length} saved scenes: {output}");
    }
}
