using System;
using System.Collections.Generic;
using UnityEngine;

/// <summary>A named, editable Blender assembly. Use model.Part("Hinge") to animate its scored fold.</summary>
[DisallowMultipleComponent]
public sealed class PaperModel : MonoBehaviour
{
    public string document;
    public IReadOnlyList<Transform> Parts=>pivots;
    [SerializeField] Transform[] pivots;
    Dictionary<string,Transform> index;

    public void Record(Transform[] nodes)
    {
        pivots=nodes;
        index=null;
    }

    public bool Find(string part,out Transform found)
    {
        if(index==null)
        {
            index=new Dictionary<string,Transform>(pivots.Length,StringComparer.Ordinal);
            foreach(var node in pivots)
            {
                if(!node) continue;
                if(!index.TryAdd(node.name,node)) throw new InvalidOperationException($"Repeated hinge {node.name} in {document}");
            }
        }
        return index.TryGetValue(part,out found) && found;
    }

    public Transform Part(string part)
    {
        if(Find(part,out var node)) return node;
        throw new InvalidOperationException($"Missing hinge {document}/{part}");
    }
}
