using System;
using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;

/// <summary>Install near and far meshes at the garden pivots. Rebinding only runs
/// when the author explicitly imports Grounds, never as part of Bind.Print.</summary>
public static class Orchard
{
    static PaperModel Stock(string label)
    {
        var path=$"{Press.Studio}/Prefabs/{label}.prefab";
        var paper=AssetDatabase.LoadAssetAtPath<GameObject>(path);
        if(!paper)throw new FileNotFoundException("Import the street stock first",path);
        return paper.GetComponent<PaperModel>();
    }

    static MeshRenderer Layer(Transform parent,Transform master)
    {
        var filter=parent.gameObject.AddComponent<MeshFilter>();
        filter.sharedMesh=master.GetComponent<MeshFilter>().sharedMesh;
        var source=master.GetComponent<MeshRenderer>();
        var r=parent.gameObject.AddComponent<MeshRenderer>();
        r.sharedMaterials=source.sharedMaterials;
        r.shadowCastingMode=source.shadowCastingMode;
        r.lightProbeUsage=LightProbeUsage.Off;
        r.reflectionProbeUsage=ReflectionProbeUsage.Off;
        r.receiveShadows=source.receiveShadows;
        return r;
    }

    public static void Bind(Transform[] nodes)
    {
        var tree=Stock("Saplings");
        var street=Stock("StreetKit");
        int trees=0,pieces=0;
        foreach(var t in nodes)
        {
            string[] tags=t.name.Split('_');
            if(tags.Length!=3||tags[0] is not ("Tree" or "Shrub" or "Porch" or "Border"))continue;
            bool tall=tags[0]=="Tree";
            bool planted=tall||tags[0]=="Shrub";
            PaperModel source=planted?tree:street;
            string key=tags[1];
            var near=Layer(t,source.Part(key));
            var far=new GameObject(t.name+"_Far").transform;
            far.SetParent(t,false);
            var away=Layer(far,source.Part(key+"Far"));
            var lod=t.gameObject.AddComponent<LODGroup>();
            var paper=t.Find("Leaf_"+t.name);
            var front=paper?new Renderer[]{near,Layer(paper,street.Part("NoticeLeaf"))}:new Renderer[]{near};
            float threshold=tall?.285f:tags[0]=="Porch"?.163f:.105f;
            float cull=tall?.063f:tags[0]=="Porch"?.041f:.028f;
            lod.SetLODs(new[]{new LOD(threshold,front),new LOD(cull,new Renderer[]{away})});
            lod.RecalculateBounds();
            if(tall)trees++;
            if(tags[0]=="Porch")
            {
                pieces++;
                var site=t.gameObject.AddComponent<StreetPiece>();
                site.kind=Enum.Parse<StreetPiece.Kind>(key);
                site.looseLeaf=paper;
                int capacity=t.Find("Seat0_"+t.name)?2:0;
                site.seats=new Transform[capacity];
                site.approaches=new Transform[capacity];
                for(int j=0;j<capacity;j++)
                {
                    site.seats[j]=t.Find($"Seat{j}_"+t.name);
                    site.approaches[j]=t.Find($"Step{j}_"+t.name);
                    if(!site.seats[j]||!site.approaches[j])throw new InvalidDataException("Missing rest point "+t.name);
                }
            }
        }
        Debug.Log($"ARBOR {trees} trees, {pieces} furnishings");
    }
}
