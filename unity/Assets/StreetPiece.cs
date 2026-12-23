using UnityEngine;

/// <summary>Editable anchor for each seating group, newsstand, board and cycle port.</summary>
[DisallowMultipleComponent]
public sealed class StreetPiece : MonoBehaviour
{
    public enum Kind { CycleShelter, Parasol, Newsstand, Noticeboard, VineBench }
    public Kind kind;
    public Transform[] seats,approaches;
    public Transform looseLeaf;
}
