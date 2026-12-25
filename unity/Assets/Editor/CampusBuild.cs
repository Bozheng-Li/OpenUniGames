using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

// The desktop player gets only the trusted file index. Publish the sibling directory separately.
public sealed class CampusBuild : BuildPlayerProcessor
{
    static string indexPath;
    public override void PrepareForBuild(BuildPlayerContext context)
    {
        if(indexPath!=null) context.AddAdditionalPathToStreamingAssets(indexPath,CampusDelivery.Index);
    }

    internal static CampusDelivery Publish(BuildTarget target,string parent)
    {
        string work=Path.GetFullPath("Build/BundleWork/"+target);
        string output=Path.Combine(parent,CampusDelivery.DirectoryName);
        Directory.CreateDirectory(work);
        Directory.CreateDirectory(output);
        var optional=CampusDelivery.OptionalScenes();
        var builds=optional.Select(scene=>new AssetBundleBuild {
            assetBundleName=scene.ToLowerInvariant()+".campus",
            assetNames=new[]{"Assets/Scenes/"+scene+".unity"}
        }).ToArray();
        if(builds.Length>0 && !BuildPipeline.BuildAssetBundles(work,builds,
            BuildAssetBundleOptions.ChunkBasedCompression|BuildAssetBundleOptions.StrictMode,target))
            throw new BuildFailedException("Could not pack the visiting campuses.");
        var delivery=new CampusDelivery{files=new CampusDelivery.FileEntry[builds.Length]};
        for(int i=0;i<builds.Length;i++)
        {
            var file=Path.Combine(work,builds[i].assetBundleName);
            var entry=delivery.files[i]=new CampusDelivery.FileEntry{scene=optional[i],
                length=new FileInfo(file).Length,digest=CampusDelivery.Digest(file)};
            var destination=Path.Combine(output,entry.Name);
            if(!File.Exists(destination)||CampusDelivery.Digest(destination)!=entry.digest)File.Copy(file,destination,true);
            Debug.Log($"CAMPUS pack {entry.Name} ({entry.length} bytes)");
        }
        return delivery;
    }

    internal static BuildReport Player(string[] scenes,string output,BuildTarget target,BuildOptions options,CampusDelivery delivery)
    {
        string work=Path.GetFullPath("Build/BundleWork/"+target);
        indexPath=Path.Combine(work,CampusDelivery.Index);
        try
        {
            File.WriteAllText(indexPath,JsonUtility.ToJson(delivery,true));
            return BuildPipeline.BuildPlayer(new BuildPlayerOptions {scenes=scenes,locationPathName=output,
                target=target,options=options,
                extraScriptingDefines=(options&BuildOptions.Development)!=0?new[]{"CAMPUS_PLAYTEST"}:Array.Empty<string>(),
                assetBundleManifestPath=delivery.files.Length==0?null:
                    Path.Combine(work,target+".manifest")});
        }
        finally {indexPath=null;}
    }
}
