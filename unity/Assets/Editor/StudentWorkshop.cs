using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using Object=UnityEngine.Object;

// Snapshot the original animated mesh coordinates for Blender without touching an artist's .blend file.
public static class StudentWorkshop
{
    [Serializable] sealed class Assembly { public List<Piece> pieces=new(); }
    [Serializable] sealed class Piece
    {
        public string name, owner;
        public Vector3 position,scale;
        public Quaternion rotation;
        public Vector3[] vertices;
        public Vector2[] uv;
        public Color32[] colours;
        public int[] triangles;
    }
    [MenuItem("Foldbook/Export student pattern for Blender")]
    public static void Export()
    {
        var root=Letter.PrintStudent(true);
        var data=new Assembly();
        try
        {
            foreach(var t in root.GetComponentsInChildren<Transform>(true))
            {
                if(t==root.transform)continue;
                if(data.pieces.Any(p=>p.name==t.name))throw new InvalidDataException("Duplicate student joint "+t.name);
                var mesh=t.TryGetComponent<MeshFilter>(out var filter)?filter.sharedMesh:null;
                data.pieces.Add(new Piece{name=t.name,owner=t.parent==root.transform?"":t.parent.name,
                    position=t.localPosition,rotation=t.localRotation,scale=t.localScale,vertices=mesh?.vertices,
                    triangles=mesh?.triangles,uv=mesh?.uv,colours=mesh?.colors32});
            }
            Directory.CreateDirectory("Build");
            File.WriteAllText("Build/Student.json",JsonUtility.ToJson(data));
            Debug.Log("CHECK Student pattern parts="+data.pieces.Count);
        }
        finally
        {
            foreach(var part in root.GetComponentsInChildren<MeshFilter>(true))
                if(!AssetDatabase.Contains(part.sharedMesh))Object.DestroyImmediate(part.sharedMesh);
            Object.DestroyImmediate(root);
        }
    }
    public static void Check()
    {
        var source=Letter.PrintStudent(true);
        var result=Letter.PrintStudent();
        try
        {
            var model=PaperCase.Read.student;
            if(!model)throw new InvalidDataException("No Blender student master");
            foreach(var filter in result.GetComponentsInChildren<MeshFilter>(true))
            {
                var node=model.Part(filter.name);
                var original=source.GetComponentsInChildren<MeshFilter>(true).Single(t=>t.name==filter.name).sharedMesh;
                var mesh=filter.sharedMesh;
                if(node.GetComponent<MeshFilter>().sharedMesh!=mesh || mesh.triangles.Length!=original.triangles.Length ||
                    Vector3.Distance(mesh.bounds.center,original.bounds.center)>.001f ||
                    Vector3.Distance(mesh.bounds.size,original.bounds.size)>.001f || mesh.colors32.Length!=mesh.vertexCount)
                    throw new InvalidDataException("Student joint did not round trip: "+filter.name);
            }
            Debug.Log("CHECK Blender student mesh references, bounds, faces and inks verified");
        }
        finally
        {
            foreach(var part in source.GetComponentsInChildren<MeshFilter>(true))
                if(!AssetDatabase.Contains(part.sharedMesh))Object.DestroyImmediate(part.sharedMesh);
            Object.DestroyImmediate(source);Object.DestroyImmediate(result);
        }
    }
}
