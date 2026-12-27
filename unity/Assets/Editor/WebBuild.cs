using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Security.Cryptography;
using System.Text;
using System.Text.RegularExpressions;
using Newtonsoft.Json;
using Newtonsoft.Json.Linq;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

/// <summary>Build the WebGL static site with unity run . -- -executeMethod Bind.PrintWeb.</summary>
public static partial class Bind
{
    public const string ReleaseVersion = "0.5.0";
    public const int ReleaseBuildNumber = 7;
    const int WebChunkBytes = 3145728; // 3 MiB raw -> 4 MiB base64 JS chunk
    const long GitHubSafeFileLimit = 95L * 1024 * 1024; // 95 MiB safety cap (< 100 MB GitHub limit)

    [MenuItem("Foldbook/Build/Sync release version and WebGL settings")]
    public static void SyncReleaseVersion()
    {
        PlayerSettings.bundleVersion = ReleaseVersion;
        PlayerSettings.iOS.buildNumber = ReleaseBuildNumber.ToString();
        PlayerSettings.Android.bundleVersionCode = ReleaseBuildNumber;

        var webTarget = NamedBuildTarget.WebGL;
        PlayerSettings.stripEngineCode = true;
        PlayerSettings.SetIl2CppCodeGeneration(webTarget, Il2CppCodeGeneration.OptimizeSize);
        PlayerSettings.WebGL.compressionFormat = WebGLCompressionFormat.Gzip;
        PlayerSettings.WebGL.decompressionFallback = true;
        PlayerSettings.WebGL.dataCaching = true;
        PlayerSettings.WebGL.exceptionSupport = WebGLExceptionSupport.ExplicitlyThrownExceptionsOnly;
        PlayerSettings.WebGL.debugSymbolMode = WebGLDebugSymbolMode.Off;
        PlayerSettings.WebGL.initialMemorySize = 64;
        PlayerSettings.WebGL.maximumMemorySize = 2048;
        PlayerSettings.WebGL.memoryGrowthMode = WebGLMemoryGrowthMode.Geometric;

        string codeOpt = ApplyWebCodeOptimization("DiskSizeLTO");
        AssetDatabase.SaveAssets();

        Debug.Log(
            "WEBGL release settings saved:\n"
            + $"  bundleVersion = {PlayerSettings.bundleVersion}\n"
            + $"  iOS.buildNumber = {PlayerSettings.iOS.buildNumber}\n"
            + $"  Android.bundleVersionCode = {PlayerSettings.Android.bundleVersionCode}\n"
            + $"  compressionFormat = {PlayerSettings.WebGL.compressionFormat}\n"
            + $"  decompressionFallback = {PlayerSettings.WebGL.decompressionFallback}\n"
            + $"  dataCaching = {PlayerSettings.WebGL.dataCaching}\n"
            + $"  exceptionSupport = {PlayerSettings.WebGL.exceptionSupport}\n"
            + $"  stripEngineCode = {PlayerSettings.stripEngineCode}\n"
            + $"  il2cppCodeGeneration = {PlayerSettings.GetIl2CppCodeGeneration(webTarget)}\n"
            + $"  initialMemorySize = {PlayerSettings.WebGL.initialMemorySize}\n"
            + $"  maximumMemorySize = {PlayerSettings.WebGL.maximumMemorySize}\n"
            + $"  memoryGrowthMode = {PlayerSettings.WebGL.memoryGrowthMode}\n"
            + $"  codeOptimization = {codeOpt}");
    }

    static string ApplyWebCodeOptimization(string enumName)
    {
        var settingsType = Type.GetType("UnityEditor.WebGL.UserBuildSettings, UnityEditor.WebGL.Extensions");
        var enumType = Type.GetType("UnityEditor.WebGL.WasmCodeOptimization, UnityEditor.WebGL.Extensions");
        var prop = settingsType?.GetProperty("codeOptimization");
        if (settingsType == null || enumType == null || prop == null)
        {
            return "unavailable (WebGL module not loaded)";
        }

        object value = Enum.Parse(enumType, enumName);
        prop.SetValue(null, value);
        return prop.GetValue(null)?.ToString() ?? enumName;
    }

    [MenuItem("Foldbook/Build/Saved campus for WebGL")]
    public static void PrintWeb()
    {
        if (!BuildPipeline.IsBuildTargetSupported(BuildTargetGroup.WebGL, BuildTarget.WebGL))
            throw new InvalidOperationException("Install the Unity WebGL build support module.");

        SyncReleaseVersion();
        EditionSettings();

        var scenes = SavedScenes();
        string webRoot = FindOutput("../web");
        string stageRoot = Path.GetFullPath("Build/WebStage");
        string rawOut = Path.Combine(stageRoot, "Player");
        string packsParent = Path.Combine(stageRoot, "Packs");

        if (Directory.Exists(stageRoot)) Directory.Delete(stageRoot, true);
        Directory.CreateDirectory(rawOut);
        Directory.CreateDirectory(packsParent);

        var delivery = CampusBuild.Publish(BuildTarget.WebGL, packsParent);
        var coreScenes = scenes.Where(path => !delivery.Standalone(Path.GetFileNameWithoutExtension(path))).ToArray();
        var report = CampusBuild.Player(coreScenes, rawOut, BuildTarget.WebGL, BuildOptions.None, delivery);
        if (report.summary.result != BuildResult.Succeeded || report.summary.totalErrors != 0)
            throw new InvalidOperationException($"WebGL build {report.summary.result}, errors {report.summary.totalErrors}");

        PackageWebSite(rawOut, Path.Combine(packsParent, CampusDelivery.DirectoryName), webRoot, coreScenes.Length, delivery);
    }

    public static void PackageExistingWeb()
    {
        string webRoot = FindOutput("../web");
        string stageRoot = Path.GetFullPath("Build/WebStage");
        string rawOut = Path.Combine(stageRoot, "Player");
        string packsDir = Path.Combine(stageRoot, "Packs", CampusDelivery.DirectoryName);
        string deliveryJson = File.ReadAllText(Path.Combine(rawOut, "StreamingAssets", CampusDelivery.Index));
        var delivery = JsonUtility.FromJson<CampusDelivery>(deliveryJson);
        int coreSceneCount = SavedScenes().Length - delivery.files.Length;
        PackageWebSite(rawOut, packsDir, webRoot, coreSceneCount, delivery);
    }

    static void PackageWebSite(string rawOut, string packsSourceDir, string webRoot, int coreSceneCount, CampusDelivery delivery)
    {
        string rawBuildDir = Path.Combine(rawOut, "Build");
        string loaderPath = FindSingleFile(rawBuildDir, "*.loader.js");
        string frameworkPath = FindFirstMatch(rawBuildDir, "*.framework.js.unityweb", "*.framework.js.gz");
        string wasmPath = FindFirstMatch(rawBuildDir, "*.wasm.unityweb", "*.wasm.gz");
        string dataPath = FindFirstMatch(rawBuildDir, "*.data.unityweb", "*.data.gz");

        string indexPath = Path.Combine(webRoot, "index.html");
        if (!File.Exists(indexPath))
            throw new FileNotFoundException("Expected existing web/index.html template.", indexPath);

        string webBuildDir = Path.Combine(webRoot, "Build");
        if (Directory.Exists(webBuildDir)) Directory.Delete(webBuildDir, true);
        Directory.CreateDirectory(webBuildDir);

        var filesObj = new JObject
        {
            ["frameworkUrl"] = WriteChunks(frameworkPath, webBuildDir),
            ["codeUrl"] = WriteChunks(wasmPath, webBuildDir),
            ["dataUrl"] = WriteChunks(dataPath, webBuildDir)
        };

        // Sync StreamingAssets (Notices + CampusDelivery.json)
        string rawStreaming = Path.Combine(rawOut, "StreamingAssets");
        string webStreaming = Path.Combine(webRoot, "StreamingAssets");
        if (Directory.Exists(webStreaming)) Directory.Delete(webStreaming, true);
        if (Directory.Exists(rawStreaming)) CopyDirectory(rawStreaming, webStreaming);

        // Sync CampusPacks (12 WebGL .campus AssetBundles)
        string webPacks = Path.Combine(webRoot, CampusDelivery.DirectoryName);
        if (Directory.Exists(webPacks)) Directory.Delete(webPacks, true);
        if (Directory.Exists(packsSourceDir)) CopyDirectory(packsSourceDir, webPacks);

        // Update web/index.html configuration JSON and inline loader
        string html = File.ReadAllText(indexPath, Encoding.UTF8);
        var cfgRegex = new Regex(
            @"(<script id=""configuration"" type=""application/json"">)(.*?)(</script>)",
            RegexOptions.Singleline);
        var cfgMatch = cfgRegex.Match(html);
        if (!cfgMatch.Success)
            throw new InvalidDataException("Could not find #configuration script in web/index.html.");

        var cfg = JObject.Parse(cfgMatch.Groups[2].Value);
        var gameObj = (JObject)(cfg["game"] ?? (cfg["game"] = new JObject()));
        gameObj["companyName"] = PlayerSettings.companyName;
        gameObj["productName"] = PlayerSettings.productName;
        gameObj["productVersion"] = PlayerSettings.bundleVersion;
        gameObj["streamingAssetsUrl"] = "StreamingAssets";
        cfg["files"] = filesObj;

        string serializedCfg = cfg.ToString(Formatting.None);
        html = cfgRegex.Replace(html, m => m.Groups[1].Value + serializedCfg + m.Groups[3].Value, 1);

        string loaderCode = File.ReadAllText(loaderPath, Encoding.UTF8).Trim();
        var loaderRegex = new Regex(@"(<script>)(function createUnityInstance[\s\S]*?)(</script>)");
        if (!loaderRegex.IsMatch(html))
            throw new InvalidDataException("Could not find inline createUnityInstance script in web/index.html.");
        html = loaderRegex.Replace(html, m => m.Groups[1].Value + loaderCode + m.Groups[3].Value, 1);

        File.WriteAllText(indexPath, html, new UTF8Encoding(false));

        // Verify every file under web/ is safely under GitHub's 100 MB per-file limit
        long maxBytes = 0;
        string maxFile = "";
        long totalBuildBytes = 0;
        long totalPackBytes = 0;
        int buildFiles = 0;
        int packFiles = 0;
        foreach (string file in Directory.EnumerateFiles(webRoot, "*", SearchOption.AllDirectories))
        {
            long len = new FileInfo(file).Length;
            if (len > maxBytes) { maxBytes = len; maxFile = Path.GetRelativePath(webRoot, file); }
            if (len > GitHubSafeFileLimit)
                throw new InvalidOperationException($"Web file exceeds GitHub 100 MB safety limit: {file} ({len} bytes)");
            if (file.StartsWith(webBuildDir, StringComparison.Ordinal)) { totalBuildBytes += len; buildFiles++; }
            else if (file.StartsWith(webPacks, StringComparison.Ordinal)) { totalPackBytes += len; packFiles++; }
        }

        Debug.Log(
            $"WEBGL packaged v{PlayerSettings.bundleVersion} to {webRoot}:\n"
            + $"  coreScenes={coreSceneCount}, optionalPacks={delivery.files.Length}\n"
            + $"  raw framework.gz={new FileInfo(frameworkPath).Length:N0} B, wasm.gz={new FileInfo(wasmPath).Length:N0} B, data.gz={new FileInfo(dataPath).Length:N0} B\n"
            + $"  web/Build: {buildFiles} chunks, {totalBuildBytes / 1048576.0:F2} MiB\n"
            + $"  web/CampusPacks: {packFiles} packs, {totalPackBytes / 1048576.0:F2} MiB\n"
            + $"  largest file: {maxFile} ({maxBytes / 1048576.0:F2} MiB)");
    }

    static JArray WriteChunks(string sourceFile, string destBuildDir)
    {
        var list = new JArray();
        byte[] buffer = new byte[WebChunkBytes];
        using var sha = SHA256.Create();
        using var stream = File.OpenRead(sourceFile);
        while (true)
        {
            int read = 0;
            while (read < buffer.Length)
            {
                int n = stream.Read(buffer, read, buffer.Length - read);
                if (n <= 0) break;
                read += n;
            }
            if (read == 0) break;

            byte[] chunk = read == buffer.Length ? buffer : buffer.Take(read).ToArray();
            string hash = BitConverter.ToString(sha.ComputeHash(chunk)).Replace("-", "").ToLowerInvariant().Substring(0, 24);
            string relPath = "Build/" + hash + ".js";
            string outPath = Path.Combine(destBuildDir, hash + ".js");
            string payload = "document.currentScript.campusData=\"" + Convert.ToBase64String(chunk) + "\";\n";
            File.WriteAllText(outPath, payload, new UTF8Encoding(false));
            list.Add(new JObject { ["path"] = relPath, ["bytes"] = read });
        }
        return list;
    }

    static string FindFirstMatch(string dir, params string[] patterns)
    {
        foreach (string pattern in patterns)
        {
            var matches = Directory.GetFiles(dir, pattern);
            if (matches.Length == 1) return matches[0];
            if (matches.Length > 1)
                throw new FileNotFoundException($"Expected 1 match for {pattern} in {dir}, found {matches.Length}.");
        }
        throw new FileNotFoundException($"Expected 1 match for [{string.Join(", ", patterns)}] in {dir}, found 0.");
    }

    static string FindSingleFile(string dir, string pattern)
    {
        var matches = Directory.GetFiles(dir, pattern);
        if (matches.Length != 1)
            throw new FileNotFoundException($"Expected 1 match for {pattern} in {dir}, found {matches.Length}.");
        return matches[0];
    }

    static void CopyDirectory(string source, string destination)
    {
        Directory.CreateDirectory(destination);
        foreach (string file in Directory.GetFiles(source))
            File.Copy(file, Path.Combine(destination, Path.GetFileName(file)), true);
        foreach (string sub in Directory.GetDirectories(source))
            CopyDirectory(sub, Path.Combine(destination, Path.GetFileName(sub)));
    }
}
