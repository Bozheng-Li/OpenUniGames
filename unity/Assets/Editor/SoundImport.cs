using System;
using System.IO;
using UnityEditor;
using UnityEngine;

/// <summary>The import policy only applies to the authored masters of the main journey.</summary>
public sealed class SoundImport : AssetPostprocessor
{
    const string Root="Assets/Studio/Resources/Sound/";

    void OnPreprocessAudio()
    {
        if(!assetPath.StartsWith(Root,StringComparison.Ordinal))return;
        var importer=(AudioImporter)assetImporter;
        bool theme=assetPath.StartsWith(Root+"Score/",StringComparison.Ordinal)&&
            !Path.GetFileName(assetPath).StartsWith("Stamp",StringComparison.Ordinal);
        bool field=assetPath.StartsWith(Root+"Air/",StringComparison.Ordinal);
        var stock=importer.defaultSampleSettings;
        stock.loadType=theme?AudioClipLoadType.Streaming:
            field?AudioClipLoadType.CompressedInMemory:AudioClipLoadType.DecompressOnLoad;
        stock.compressionFormat=theme||field?AudioCompressionFormat.Vorbis:AudioCompressionFormat.PCM;
        stock.quality=theme?.90f:.83f;
        stock.preloadAudioData=!theme;
        stock.sampleRateSetting=AudioSampleRateSetting.PreserveSampleRate;
        importer.defaultSampleSettings=stock;
        importer.forceToMono=false;
        importer.loadInBackground=theme;
        importer.ambisonic=false;
    }

    [MenuItem("Foldbook/Sound/Check all masters")]
    public static void Inspect()
    {
        int count=0;
        foreach(string file in Directory.EnumerateFiles(Root,"*.wav",SearchOption.AllDirectories))
        {
            var clip=AssetDatabase.LoadAssetAtPath<AudioClip>(file);
            var a=(AudioImporter)AssetImporter.GetAtPath(file);
            var s=a.defaultSampleSettings;
            int channels=file.Contains("/Score/")||file.Contains("/Air/")?2:1;
            if(!clip||clip.frequency!=44100||clip.samples<=0||clip.channels!=channels||
               (clip.length>22&&s.loadType==AudioClipLoadType.DecompressOnLoad))
                throw new InvalidDataException(file);
            Debug.Log($"MASTER {clip.name} {clip.samples}x{clip.channels} {s.loadType} {s.compressionFormat}");
            ++count;
        }
        if(count<42)throw new InvalidDataException("Incomplete sound shelves");
        Debug.Log($"SOUND verified {count} clips");
    }
}
