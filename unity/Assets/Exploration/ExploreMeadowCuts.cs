using System;
using System.Collections.Generic;
using UnityEngine;

// The studio press writes one vertex per Blender loop, retaining the order and pigment
// of each cut even when triangles are grouped into different stock materials.
internal sealed partial class ExplorePopups
{
    enum Plant { Sunflower, WildSun, Rim, Bud, Clump, Reed, Pad, Lotus, Grass }

    readonly struct Cut
    {
        internal readonly int first, end;
        internal readonly Plant plant;
        internal Cut(Plant plant, int first, int end)
        {
            this.plant = plant;
            this.first = first;
            this.end = end;
        }
    }

    static class GardenCuts
    {
        // Profile of garden.py's shallow planters. A blade has eight triangular faces,
        // a rod has two cap loops and four side corners per facet.
        const int Blade = 8 * 3, FlowerCentre = 7 * 6, Petal = 2 * (4 + 5);
        const int Flower = 4 * 6 + 2 * Blade + FlowerCentre;
        const int Planter = 32 * (6 + 16 + 16 + 6);
        const int Lily = 17 * (2 * 3 + 3 * 4) + 8 * 3;
        const int Blossom = 5 * 6 + 9 * 3 * Petal + FlowerCentre + 9 * Blade + 11 * 6;
        const int Rush = 6 * (Blade + 2 * 24) + 2 * (4 + 6 + 5) * 6;
        const int Pebble = 8 * (3 + 4);
        const int Stem = 0x619557, LilyEdge = 0x3a9673, Catkin = 0xa76335;
        const int Fern = 0x347349, Bed = 0x82503f, Crown = 0x68904e;
        const float StemBase = .123f, ShoreLine = .09f;
        internal const int StemCap = 6;

        static int Dye(Color32 c) => c.r << 16 | c.g << 8 | c.b;

        static bool Sunflowers(List<Cut> parts, Vector3[] points, Color32[] ink, bool wild)
        {
            int first = -1;
            for (int i = 0; i < points.Length; ++i)
            {
                if (Dye(ink[i]) != Fern || points[i].y > StemBase || i > 0 && Dye(ink[i - 1]) == Fern)
                    continue;
                if (first >= 0) parts.Add(new Cut(wild ? Plant.WildSun : Plant.Sunflower, first, i));
                first = i;
            }
            if (first >= 0) parts.Add(new Cut(wild ? Plant.WildSun : Plant.Sunflower, first, points.Length));
            return parts.Count == (wild ? 6 : 8) && parts[0].first == 0;
        }

        static bool Bank(List<Cut> parts, Vector3[] points, Color32[] ink)
        {
            int i = 0;
            while (i < ink.Length)
            {
                int color = Dye(ink[i]);
                if (color is 0xb89a84 or 0xc4b693 or 0x8d8c7c or 0xa48e78)
                {
                    i += Pebble; // leave the torn stones pinned to the shoreline
                    continue;
                }
                if (color == LilyEdge)
                {
                    parts.Add(new Cut(Plant.Pad, i, i + Lily));
                    i += Lily;
                    if (i >= ink.Length || Dye(ink[i]) != Stem || points[i].y < ShoreLine) continue;
                    parts.Add(new Cut(Plant.Lotus, i, i + Blossom));
                    i += Blossom;
                    continue;
                }
                if (color == Stem)
                {
                    int next = i + Flower + 6 * Petal;
                    parts.Add(new Cut(Plant.Grass, i, next));
                    i = next;
                    continue;
                }
                int tip = i + Blade + 2 * 24 + 4 * 6;
                bool reed = tip < ink.Length && Dye(ink[tip]) == Catkin;
                int end = i + (reed ? Rush : 6 * Blade);
                parts.Add(new Cut(reed ? Plant.Reed : Plant.Grass, i, end));
                i = end;
            }
            return i == ink.Length;
        }

        static bool Beds(List<Cut> parts, Color32[] ink, int end)
        {
            int i = 0;
            while (i < end)
            {
                if (Dye(ink[i]) != Bed) return false;
                parts.Add(new Cut(Plant.Rim, i, i + Planter));
                i += Planter;
                while (i < end && Dye(ink[i]) != Bed)
                {
                    int next = i + (Dye(ink[i]) == Stem ? Flower + 5 * Petal : 5 * Blade);
                    parts.Add(new Cut(Plant.Bud, i, next));
                    i = next;
                }
            }
            return i == end;
        }

        static bool Shrubs(List<Cut> parts, Color32[] ink)
        {
            int first = 0;
            for (int i = 1; i < ink.Length; ++i)
            {
                if (Dye(ink[i]) != Crown || Dye(ink[i - 1]) == Crown) continue;
                parts.Add(new Cut(Plant.Clump, first, i));
                first = i;
            }
            parts.Add(new Cut(Plant.Clump, first, ink.Length));
            return parts.Count == 11;
        }

        internal static bool Read(Mesh mesh, string kind, Vector3[] points, List<Cut> parts)
        {
            var ink = mesh.colors32;
            if (ink.Length != points.Length || points.Length == 0) return false;
            bool ok = kind switch
            {
                "Stems" or "Strip" => Sunflowers(parts, points, ink, kind == "Strip"),
                "ReedBanks" => Bank(parts, points, ink),
                "Parterre" => Shrubs(parts, ink),
                // Loose petals in the entrance garden use a final submesh of their own.
                "SpringBorders" => mesh.subMeshCount == 4 && Beds(parts, ink, mesh.GetSubMesh(3).firstVertex),
                _ => Beds(parts, ink, points.Length)
            };
            if (!ok || parts.Count == 0) return false;

            // An updated export may change its topology. Never pull a triangle across
            // two hinges or deform a new model using offsets from the old layout.
            var owner = new int[points.Length];
            for (int i = 0; i < parts.Count; ++i)
            {
                var part = parts[i];
                if (part.end > owner.Length || part.end - part.first < StemCap) return false;
                Array.Fill(owner, i + 1, part.first, part.end - part.first);
            }
            var triangles = mesh.triangles;
            for (int i = 0; i < triangles.Length; i += 3)
            {
                int cut = owner[triangles[i]];
                if (cut != owner[triangles[i + 1]] || cut != owner[triangles[i + 2]]) return false;
            }
            return true;
        }
    }
}
