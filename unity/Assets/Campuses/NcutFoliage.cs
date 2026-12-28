using System.Collections.Generic;
using System.IO;
using UnityEngine;
using UnityEngine.Rendering;

// The garden folio owns the silhouette, shadows, walk volumes and camera sweep.
// Only add folds in the walking camera's neighbourhood. No per-leaf GameObjects.
internal sealed class NcutFoliage : MonoBehaviour
{
    sealed class Batch
    {
        internal Mesh mesh;
        internal float reach;
        internal readonly Matrix4x4[] visible=new Matrix4x4[256];
        internal int count;

        internal void Flush(RenderParams paper)
        {
            if (count==0) return;
            Graphics.RenderMeshInstanced(paper,mesh,0,visible,count);
            count=0;
        }
    }

    readonly struct Sprig
    {
        internal readonly Batch batch;
        internal readonly Vector3 centre;
        internal readonly Matrix4x4 pose;
        internal readonly Bounds bounds;

        internal Sprig(Batch batch, BinaryReader input)
        {
            this.batch=batch;
            centre=new(input.ReadSingle(),input.ReadSingle(),input.ReadSingle());
            float radius=input.ReadSingle(), height=input.ReadSingle(), depth=input.ReadSingle();
            pose=Matrix4x4.TRS(centre,Quaternion.Euler(0,input.ReadSingle(),0),new(radius,height,depth));
            var local=batch.mesh.bounds;
            float half=Mathf.Max(radius,depth)*new Vector2(local.extents.x+Mathf.Abs(local.center.x),
                                            local.extents.z+Mathf.Abs(local.center.z)).magnitude;
            bounds=new Bounds(centre+Vector3.up*(height*local.center.y),
                              new Vector3(half,height*local.extents.y,half)*2+Vector3.one*.2f);
        }
    }

    sealed class Cell
    {
        internal Bounds bounds;
        internal float reach;
        internal readonly List<Sprig> items=new();
    }

    readonly List<Batch> batches=new();
    readonly List<Cell> cells=new();
    readonly Plane[] planes=new Plane[6];
    Camera eye;
    RenderParams paper;
    Material autumn;

    internal void Initialize(Camera cameraEye, PaperModel gardens)
    {
        eye=cameraEye;
        var leaf=gardens.Part("Ginkgo").GetComponent<MeshRenderer>().sharedMaterial;
        // Pulp applies the generic spring tint above .9. Keep the printed
        // autumn pigments and the same breeze on the core and its new folds.
        autumn=new Material(leaf) { name="Ncut autumn paper" };
        autumn.SetFloat("_Wind",.88f);
        foreach (var part in gardens.Parts)
            if (part.TryGetComponent<MeshRenderer>(out var renderer) && renderer.sharedMaterial==leaf)
                renderer.sharedMaterial=autumn;

        if (!SystemInfo.supportsInstancing || !autumn.enableInstancing)
        {
            enabled=false;
            return;
        }
        paper=new RenderParams(autumn) {
            camera=eye, shadowCastingMode=ShadowCastingMode.Off, receiveShadows=true,
            lightProbeUsage=LightProbeUsage.Off
        };
        var grid=new Dictionary<Vector2Int,Cell>();
        var data=Resources.Load<TextAsset>("NcutFoliage");
        using var input=new BinaryReader(new MemoryStream(data.bytes));
        if (input.ReadUInt32()!=0x3146434e) throw new InvalidDataException("Expected NCF1");
        int kinds=input.ReadInt32();
        for (int i=0;i<kinds;i++)
        {
            string kind=input.ReadString();
            var batch=new Batch { reach=input.ReadInt32() };
            batches.Add(batch);
            int vertices=input.ReadInt32(), instances=input.ReadInt32();
            batch.mesh=ReadPaper(input,kind,vertices);
            for (int j=0;j<instances;j++)
            {
                var sprig=new Sprig(batch,input);
                var key=new Vector2Int(Mathf.FloorToInt(sprig.centre.x/16),Mathf.FloorToInt(sprig.centre.z/16));
                if (!grid.TryGetValue(key,out var cell))
                {
                    grid[key]=cell=new Cell { bounds=sprig.bounds };
                    cells.Add(cell);
                }
                cell.bounds.Encapsulate(sprig.bounds);
                cell.reach=Mathf.Max(cell.reach,batch.reach);
                cell.items.Add(sprig);
            }
        }
        Resources.UnloadAsset(data);
    }

    static Mesh ReadPaper(BinaryReader input, string kind, int count)
    {
        var points=new Vector3[count];
        var dye=new Color32[count];
        var uv=new Vector2[count];
        var indices=new int[count];
        for (int i=0;i<count;i++)
        {
            var p=points[i]=new Vector3(input.ReadSingle(),input.ReadSingle(),input.ReadSingle());
            dye[i]=new Color32(input.ReadByte(),input.ReadByte(),input.ReadByte(),input.ReadByte());
            uv[i]=new Vector2(p.x+.43f*p.z,p.y-.64f*p.z);
            indices[i]=i;
        }
        var mesh=new Mesh { name="Ncut "+kind, vertices=points, colors32=dye, uv=uv, triangles=indices };
        mesh.RecalculateNormals();
        mesh.UploadMeshData(true);
        return mesh;
    }

#if CAMPUS_PLAYTEST || UNITY_EDITOR
    internal int VisibleFolds { get; private set; }
#endif

    void LateUpdate()
    {
        if (!eye.isActiveAndEnabled) return;
#if CAMPUS_PLAYTEST || UNITY_EDITOR
        VisibleFolds=0;
#endif
        Vector3 at=eye.transform.position;
        GeometryUtility.CalculateFrustumPlanes(eye,planes);
        foreach (var cell in cells)
        {
            if (cell.bounds.SqrDistance(at)>=cell.reach*cell.reach ||
                !GeometryUtility.TestPlanesAABB(planes,cell.bounds)) continue;
            foreach (var sprig in cell.items)
            {
                var batch=sprig.batch;
                float distance=(at-sprig.centre).sqrMagnitude;
                if (distance>=batch.reach*batch.reach || !GeometryUtility.TestPlanesAABB(planes,sprig.bounds)) continue;
                // Retract into the parent crown before dropping an instance.
                float t=Mathf.Sqrt(distance)/batch.reach;
                float size=Mathf.SmoothStep(1,0,Mathf.InverseLerp(.64f,1,t));
                // At extreme close range, fold back before a leaf can fill the lens.
                float clearance=Mathf.Sqrt(sprig.bounds.SqrDistance(at));
                if (clearance<.48f) size*=Mathf.SmoothStep(.55f,1,clearance/.48f);
                if (size<.02f) continue;
                var pose=sprig.pose;
                if (size<1) pose*=Matrix4x4.Scale(Vector3.one*size);
                batch.visible[batch.count++]=pose;
#if CAMPUS_PLAYTEST || UNITY_EDITOR
                VisibleFolds++;
#endif
                if (batch.count==batch.visible.Length) batch.Flush(paper);
            }
        }
        foreach (var batch in batches) batch.Flush(paper);
    }

    void OnDestroy()
    {
        if (autumn) Destroy(autumn);
        foreach (var batch in batches) if (batch.mesh) Destroy(batch.mesh);
    }
}
