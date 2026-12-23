using UnityEditor;
using UnityEngine;

public sealed class StationeryImport : AssetPostprocessor
{
    public const string Root="Assets/Studio/Resources/Stationery/";

    void OnPreprocessTexture()
    {
        if(!assetPath.StartsWith(Root,System.StringComparison.Ordinal))return;
        var stock=(TextureImporter)assetImporter;
        stock.textureType=TextureImporterType.Default;
        stock.npotScale=TextureImporterNPOTScale.None;
        stock.mipmapEnabled=true;
        stock.mipmapFilter=TextureImporterMipFilter.KaiserFilter;
        stock.filterMode=FilterMode.Trilinear;
        stock.wrapMode=TextureWrapMode.Clamp;
        stock.alphaSource=TextureImporterAlphaSource.FromInput;
        stock.alphaIsTransparency=true;
        stock.sRGBTexture=true;
        stock.maxTextureSize=4096;
        stock.isReadable=false;
        stock.textureCompression=assetPath.EndsWith("Streets.png",System.StringComparison.Ordinal)
            ?TextureImporterCompression.CompressedHQ:TextureImporterCompression.Uncompressed;
    }
}
