using System;
using System.Collections.Generic;
using UnityEngine;
using static UnityEngine.Mathf;

// Movement uses continuous incline volumes. Pose the articulated shoes,
// coat and hanging light on the actual paper above those inclines.
// In exploration the bindings and snow leaves are fully open before indexing.
internal sealed class ExploreTreads
{
    const float Cell = .48f;
    readonly Dictionary<Vector2Int, List<Face>> cells = new();

    static Vector2 Plan(Vector3 p) => new(p.x, p.z);
    static Vector2Int CellAt(Vector2 p) => new(FloorToInt(p.x / Cell), FloorToInt(p.y / Cell));
    static float Side(Vector2 a, Vector2 b) => a.x * b.y - a.y * b.x;

    readonly struct Face
    {
        readonly Vector2 a, b, c, gradient;
        readonly float y;
        internal readonly Vector2 low, high;
        internal readonly float top;

        internal Face(Vector3 first, Vector3 second, Vector3 third, Vector3 normal)
        {
            a = Plan(first);
            b = Plan(second);
            c = Plan(third);
            if (Side(b-a, c-a) < 0) (b, c) = (c, b);
            low = Vector2.Min(a, Vector2.Min(b, c));
            high = Vector2.Max(a, Vector2.Max(b, c));
            y = first.y;
            top = Max(y, Max(second.y, third.y));
            gradient = Plan(normal) / -normal.y;
        }

        static Vector2 OnEdge(Vector2 point, Vector2 p, Vector2 q)
        {
            var span = q - p;
            return p + span * Clamp01(Vector2.Dot(point - p, span) / span.sqrMagnitude);
        }

        internal float Level(Vector2 p, float radius, float floor, float limit)
        {
            if (top <= floor || p.x < low.x-radius || p.x > high.x+radius ||
                p.y < low.y-radius || p.y > high.y+radius) return floor;
            if (Side(b-a, p-a) < 0 || Side(c-b, p-b) < 0 || Side(a-c, p-c) < 0)
            {
                var near = OnEdge(p, a, b);
                var bc = OnEdge(p, b, c);
                var ca = OnEdge(p, c, a);
                if ((bc-p).sqrMagnitude < (near-p).sqrMagnitude) near = bc;
                if ((ca-p).sqrMagnitude < (near-p).sqrMagnitude) near = ca;
                if ((near-p).sqrMagnitude > radius * radius) return floor;
                p = near;
            }
            float h = Min(top, y + Vector2.Dot(gradient, p-a) + radius * gradient.magnitude);
            return h <= limit ? Max(h, floor) : floor;
        }
    }

    static bool IsTread(string name) => name is "Apron" or "FoyerSteps" or "WestFlight" or
        "SouthFlight" or "StudioStair" or "Pilotis" or "SouthSteps" or "PorcelainFloor" or
        "ResidenceCeramics" or "PressedCourtyard" or "SnowBookmark" or
        "Cinder" or "Sideline" or "Forecourt" or "LobbyFloor" or "CourtyardFlight" or "LowerFlight" ||
        name.StartsWith("SnowFold", StringComparison.Ordinal) ||
        name.StartsWith("Leaf", StringComparison.Ordinal) && name.Length > 4 && char.IsDigit(name[4]);

    internal ExploreTreads(Transform keeper)
    {
        var points = new List<Vector3>();
        var indices = new List<int>();
        foreach (var model in UnityEngine.Object.FindObjectsByType<PaperModel>())
        {
            if (model.gameObject.scene != keeper.gameObject.scene) continue;
            foreach (var part in model.Parts)
            {
                if (!part || !IsTread(part.name) || !part.TryGetComponent<MeshFilter>(out var filter)) continue;
                var mesh = filter.sharedMesh;
                if (!mesh || !mesh.isReadable) continue;
                mesh.GetVertices(points);
                var frame = part.localToWorldMatrix;
                for (int i = 0; i < points.Count; ++i) points[i] = frame.MultiplyPoint3x4(points[i]);
                for (int s = 0; s < mesh.subMeshCount; ++s)
                {
                    mesh.GetTriangles(indices, s);
                    for (int i = 0; i < indices.Count; i += 3)
                        Index(points[indices[i]], points[indices[i+1]], points[indices[i+2]]);
                }
            }
        }
    }

    void Index(Vector3 a, Vector3 b, Vector3 c)
    {
        var normal = Vector3.Cross(b-a, c-a);
        // Keep either winding, discard upright cuts and narrow stitching.
        if (Abs(normal.y) < .001f || normal.y * normal.y < .4f * normal.sqrMagnitude) return;
        var face = new Face(a, b, c, normal);
        var low = CellAt(face.low);
        var high = CellAt(face.high);
        for (int z = low.y; z <= high.y; ++z)
        for (int x = low.x; x <= high.x; ++x)
        {
            var key = new Vector2Int(x,z);
            if (!cells.TryGetValue(key, out var faces)) cells.Add(key, faces = new());
            faces.Add(face);
        }
    }

    internal float Height(Vector3 point, float radius, float floor, float limit)
    {
        var p = Plan(point);
        var extent = Vector2.one * radius;
        var low = CellAt(p-extent);
        var high = CellAt(p+extent);
        for (int z = low.y; z <= high.y; ++z)
        for (int x = low.x; x <= high.x; ++x)
        {
            if (!cells.TryGetValue(new Vector2Int(x,z), out var faces)) continue;
            foreach (var face in faces) floor = face.Level(p, radius, floor, limit);
        }
        return floor;
    }
}
