using System.Collections.Generic;
using UnityEngine;

/// <summary>Oriented face bounds travel with the pop-up hinges. These affect photography only.</summary>
public sealed partial class Campus
{
    readonly List<SightLine> covers=new();
    readonly struct SightLine
    {
        readonly Transform hinge;
        readonly Bounds face;
        readonly float depth;

        public SightLine(Transform sheet,Bounds outline)
        {
            hinge=sheet;
            face=outline;
            depth=outline.extents.magnitude+1;
        }

        public float Limit(Vector3 start,Vector3 axis,float reach)
        {
            if(!hinge.gameObject.activeInHierarchy)return reach;
            var inv=hinge.worldToLocalMatrix;
            var local=inv.MultiplyPoint3x4(start);
            if((local-face.center).sqrMagnitude>(reach+depth)*(reach+depth)||face.Contains(local))return reach;
            var dir=inv.MultiplyVector(axis);
            if(!face.IntersectRay(new Ray(local,dir),out float entry))return reach;
            return Mathf.Min(reach,Mathf.Max(.42f,entry/dir.magnitude-.226f));
        }
    }

    readonly List<Bounds> studios=new();

    void RecordCovers()
    {
        foreach(var location in CampusAtlas.Current.places)
        {
            if(location.floors<2||!models.ContainsKey(location.id))continue;
            float height=location.floors*CampusScale.Read.storey;
            float baseY=2.41f;
            studios.Add(new Bounds(location.origin+Paper.V(0,(height+baseY)*.5f),
              Paper.V(location.width+.77f,height-baseY+.37f,location.depth+.82f)));
        }
        var halls=new HashSet<string>{"GraduateSouth","GraduateLodge","GraduateNorth"};
        foreach(var item in CampusAtlas.Current.details)
            if(item.sector==6)halls.Add(item.id);
        foreach(var model in models.Values)
        {
            foreach(var node in model.Parts)
            {
                if(!node.TryGetComponent<MeshFilter>(out var geometry))continue;
                // The upper storeys span an open arcade. Keep access at street
                // level while blocking the camera at the actual rotated slab.
                if(halls.Contains(node.name))
                {
                    var upper=geometry.sharedMesh.bounds;
                    var bottom=upper.min;
                    bottom.y=Mathf.Max(bottom.y,2.48f-node.position.y);
                    if(upper.max.y>bottom.y)
                    {
                        upper.SetMinMax(bottom,upper.max);
                        upper.Expand(.13f);
                        covers.Add(new SightLine(node,upper));
                    }
                }
                if(node.name is "FlaredWings" or "SkyOffice" or "Crown" or "RoofPanel" or "WesternFin"
                    or "BackRange" or "EndDrum" or "Shoulder-1" or "Shoulder1" or "CurvedStacks" or "RoofVeranda" or "TeachingWing"
                    or "RearGallery" or "GlassRotunda" or "FoldedStoreys" or "HibiscusBalcony"
                    || node.name.StartsWith("Mullion",System.StringComparison.Ordinal))
                {
                    var bounds=geometry.sharedMesh.bounds;
                    bounds.Expand(.136f);
                    covers.Add(new SightLine(node,bounds));
                }
            }
        }
    }

    public float VisibleReach(Vector3 start,Vector3 axis,float reach)
    {
        var ray=new Ray(start,axis);
        foreach(var block in studios)
        {
            var relative=start-block.center;
            var half=block.extents;
            if(Mathf.Abs(relative.x)<half.x+.61f&&Mathf.Abs(relative.z)<half.z+.85f)continue;
            if(block.IntersectRay(ray,out float hit))reach=Mathf.Min(reach,Mathf.Max(.42f,hit-.193f));
        }
        foreach(var panel in covers)reach=panel.Limit(start,axis,reach);
        return reach;
    }
}
