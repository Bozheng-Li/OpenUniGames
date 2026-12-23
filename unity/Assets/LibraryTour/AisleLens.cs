using System;
using UnityEngine;
using static UnityEngine.Mathf;
using static Paper;

[Serializable]
internal sealed class LibraryTrack
{
    [Serializable]
    public sealed class Move
    {
        public float begin,end;
        public int room;
        public float[] eye,aim,guide;
        public float height,wide,narrow;
        public string pose;
        public Vector3 At(float[] points,int view,float u)
        {
            int n=points.Length==12 ? view*6 : 0;
            return Vector3.Lerp(V(points[n],points[n+1],points[n+2]),
                                V(points[n+3],points[n+4],points[n+5]),u);
        }
    }
    public Move[] cuts;
}

internal sealed partial class ReadingStage
{
    LibraryTrack tracks = JsonUtility.FromJson<LibraryTrack>(Resources.Load<TextAsset>("GuideBook/Routes").text);
    internal void ReadRoute(string json) => tracks=JsonUtility.FromJson<LibraryTrack>(json);

    partial void InsideShot(float t)
    {
        foreach(var cut in tracks.cuts)
        {
            if (t<cut.begin || t>=cut.end) continue;
            Open(cut.room);
            LightRoom(3);
            grid[page].gameObject.SetActive(true);
            if(entrances[page]) entrances[page].gameObject.SetActive(true);
            if(newsCopy)newsCopy.gameObject.SetActive(false);
            if(terminalPage)terminalPage.gameObject.SetActive(false);
            float u=Glide((t-cut.begin)/(cut.end-cut.begin));
            int portrait=lens.aspect<1 ? 1 : 0;
            View(cut.At(cut.eye,portrait,u),cut.At(cut.aim,portrait,u),portrait>0?cut.narrow:cut.wide);
            var action=Enum.Parse<Yeye.Pose>(cut.pose);
            Cat(cut.At(cut.guide,portrait,u),cut.height,action,t*7);
            device=page switch
            {
                1=>t-27.44f,2=>t-38,4=>t-57.64f,5=>t-67.31f,6=>t-77.4f,_=>-1
            };
            Move(t);
            return;
        }
        throw new InvalidOperationException("Unmapped interior time "+t);
    }
}
