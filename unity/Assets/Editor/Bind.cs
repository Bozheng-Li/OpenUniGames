using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

/// <summary>Build the saved campus with unity build . --target StandaloneOSX --execute-method Bind.Print.</summary>
public static partial class Bind
{
    public const string CampusPath = "Assets/Scenes/Xiasha.unity";

    [MenuItem("Foldbook/Recovery/Initialize missing scene")]
    public static void InitializeMissingScene()
    {
        if (File.Exists(CampusPath) || AssetDatabase.LoadAssetAtPath<SceneAsset>(CampusPath))
            throw new InvalidOperationException("Campus already exists. Initialization never replaces a scene.");

        Directory.CreateDirectory(Path.GetDirectoryName(CampusPath));
        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Additive);
        var root = new GameObject("Xiasha • The folded letter");
        SceneManager.MoveGameObjectToScene(root, scene);
        root.AddComponent<Letter>();
        if (!EditorSceneManager.SaveScene(scene, CampusPath))
            throw new IOException("Could not save the new campus.");
    }

    [MenuItem("Foldbook/Build/Saved campus for macOS")]
    public static void Print() => Build(BuildOptions.None, "Build/OrigamiCampus.app",BuildTarget.StandaloneOSX);

    [MenuItem("Foldbook/Build/Saved campus for Windows x64")]
    public static void PrintWindows() => Build(BuildOptions.None, "Build/Windows/OrigamiCampus.exe",BuildTarget.StandaloneWindows64);

    public static void Profile()
    {
        var original=PlayerSettings.insecureHttpOption;
        try
        {
            PlayerSettings.insecureHttpOption=InsecureHttpOption.DevelopmentOnly;
            Build(BuildOptions.Development,"Build/Measure.app",BuildTarget.StandaloneOSX);
        }
        finally {PlayerSettings.insecureHttpOption=original;AssetDatabase.SaveAssets();}
    }

    static string[] SavedScenes()
    {
        // Read saved authored scenes only. Never initialize or save during a build.
        var scenes = new[]{CampusDoor.Cover}.Concat(CampusDoor.Scenes).Select(name => $"Assets/Scenes/{name}.unity").ToArray();
        foreach (string path in scenes)
        {
            if (!File.Exists(path) || !AssetDatabase.LoadAssetAtPath<SceneAsset>(path))
                throw new FileNotFoundException("Restore the saved scene before building.", path);
            var scene = SceneManager.GetSceneByPath(path);
            if (scene.IsValid() && scene.isDirty)
                throw new InvalidOperationException($"Save or revert {path} before building.");
        }

        return scenes;
    }

    static string FindOutput(string output)
    {
        var args = Environment.GetCommandLineArgs();
        int index = Array.IndexOf(args, "-buildOutput");
        if (index >= 0 && index + 1 < args.Length) output = args[index + 1];
        return Path.GetFullPath(output);
    }

    static ReleaseText EditionSettings()
    {
        var config=JsonUtility.FromJson<ReleaseText>(File.ReadAllText("Assets/Community/Resources/EditionZh.json"));
        if (string.IsNullOrWhiteSpace(config.title) || config.title!=PlayerSettings.productName)
            throw new InvalidDataException("Update Player Settings to match the edition title.");
        return config;
    }

    static void Build(BuildOptions options, string output, BuildTarget target)
    {
        var scenes=SavedScenes();
        output=FindOutput(output);
        bool mac=target==BuildTarget.StandaloneOSX;
        if (!output.EndsWith(mac?".app":".exe",StringComparison.OrdinalIgnoreCase))
            throw new ArgumentException("Output extension does not match the requested desktop target.");
        if (!BuildPipeline.IsBuildTargetSupported(BuildTargetGroup.Standalone,target))
            throw new InvalidOperationException("Install the Unity build support module for "+target);
        var title=EditionSettings().title;
        // Build in a fresh sibling folder. Incremental macOS builds otherwise leave a
        // second executable behind after the bundle has been localized and signed.
        var final=Path.GetFullPath(output);
        var parent=Path.GetDirectoryName(final);
        Directory.CreateDirectory(parent);
        var stage=mac ? Path.Combine(parent,"Pending-"+Guid.NewGuid().ToString("N")) : parent;
        var destination=Path.Combine(stage,Path.GetFileName(final));
        Directory.CreateDirectory(stage);
        var delivery=CampusBuild.Publish(target,parent);
        scenes=scenes.Where(path=>!delivery.Standalone(Path.GetFileNameWithoutExtension(path))).ToArray();
        var report=CampusBuild.Player(scenes,destination,target,options,delivery);
        if (report.summary.result != BuildResult.Succeeded || report.summary.totalErrors != 0)
            throw new InvalidOperationException($"Build {report.summary.result}, errors {report.summary.totalErrors}");
        if (mac)
        {
            NameBundle(destination,title);
            var previous=Path.Combine(stage,"Previous.app");
            if (Directory.Exists(final)) Directory.Move(final,previous);
            try { Directory.Move(destination,final); }
            catch
            {
                if (Directory.Exists(previous) && !Directory.Exists(final)) Directory.Move(previous,final);
                throw;
            }
            if (Directory.Exists(previous)) Directory.Delete(previous,true);
            if (Directory.GetFileSystemEntries(stage).Length==0) Directory.Delete(stage);
        }
        Debug.Log($"OrigamiCampus built {target} with {scenes.Length} saved scenes: {output}");
    }

    [Serializable] sealed class ReleaseText { public string title, localNetwork; }

    // Keep a stable Steam executable path and the localized window / Dock name.
    static void NameBundle(string app,string title)
    {
        var directory=Path.Combine(app,"Contents","MacOS");
        var binary=Path.Combine(directory,"OrigamiCampus");
        var original=Path.Combine(directory,title);
        if(File.Exists(original)) File.Move(original,binary);
        if(!File.Exists(binary)) throw new FileNotFoundException("Missing player binary",binary);
        string plist=Path.Combine(app,"Contents","Info.plist");
        var xml=System.Xml.Linq.XDocument.Load(plist);
        xml.DocumentType?.Remove();
        var dictionary=xml.Root.Element("dict");
        void Set(string key,string value)
        {
            foreach(var node in dictionary.Elements("key"))
                if(node.Value==key)
                {
                    ((System.Xml.Linq.XElement)node.NextNode).Value=value;
                    return;
                }
            dictionary.Add(new System.Xml.Linq.XElement("key",key),new System.Xml.Linq.XElement("string",value));
        }
        Set("CFBundleExecutable","OrigamiCampus");
        Set("CFBundleDisplayName",title);
        Set("CFBundleName",title);
        xml.Save(plist);
#if UNITY_EDITOR_OSX
        var start=new System.Diagnostics.ProcessStartInfo("/usr/bin/codesign","--force --deep --sign - \""+app+"\"")
            {UseShellExecute=false};
        using var signature=System.Diagnostics.Process.Start(start);
        signature.WaitForExit();
        if(signature.ExitCode!=0) throw new InvalidOperationException("Local ad hoc signing failed");
#endif
    }
}
