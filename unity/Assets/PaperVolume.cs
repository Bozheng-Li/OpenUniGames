using UnityEngine;

/// <summary>Editable paper obstacle or walkable surface. Height and direction come from the local axes.</summary>
[DisallowMultipleComponent,RequireComponent(typeof(BoxCollider))]
public sealed class PaperVolume : MonoBehaviour
{
    public enum Use { Wall, Table, Trunk, Ramp, Deck, Water, Planter, Pavilion, Rail, Threshold, Bench, Crease, Seat }
    public Use purpose;
    public float rise;
    public bool IsFloor => purpose is Use.Ramp or Use.Deck or Use.Threshold;
    void OnDrawGizmosSelected()
    {
        var box=GetComponent<BoxCollider>();
        Gizmos.matrix=transform.localToWorldMatrix;
        Gizmos.color=IsFloor?new Color(.16f,.74f,.56f,.3f):new Color(.99f,.4f,.12f,.25f);
        Gizmos.DrawCube(box.center,box.size);
        Gizmos.matrix=Matrix4x4.identity;
    }
}
