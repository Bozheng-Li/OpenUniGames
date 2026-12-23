using System;
using System.Collections.Generic;
using UnityEngine;
using static Paper;
using static UnityEngine.Mathf;
using Object = UnityEngine.Object;

[Serializable]
internal sealed class LibraryScript
{
    [Serializable] public sealed class Cue
    {
        public float start, end;
        public string title, narration;
    }
    public string[] signs;
    public Cue[] segments;
    public string mark;

    public int Chapter(float second)
    {
        for (int i = 0; i < segments.Length; i++)
            if (second < segments[i].end) return i;
        return segments.Length - 1;
    }
    public static LibraryScript Read() =>
        JsonUtility.FromJson<LibraryScript>(Resources.Load<TextAsset>("GuideBook/Script").text);
}

// Each leaf is a real set. Only one set is open at a time. The host game
// keeps its scene, player, camera and saved route while this chapter is open.
internal sealed partial class ReadingStage : IDisposable
{
    internal const int Layer = 28;
    const string Birch = "efbd80", Marine = "194862", Pewter = "536c79", Pine = "226650";
    const string Pearl = "f4eee0", Jade = "52b195", Ribbon = "c73d31", Shell = "f4d7ad";
    const string Wave = "79c2ce", NightInk = "192f4c", Plum = "943047";
    const float ClockZ = -1.65f;
    internal readonly Transform root;
    internal readonly Camera lens;
    readonly Transform[] leaves = new Transform[7];
    readonly LibraryScript copy;
    readonly Light key;
    readonly Material sky;
    readonly Yeye guide;
    readonly List<Material> coatings = new();
    readonly List<Transform> travellers = new();
    readonly List<Transform> sparks = new();
    readonly List<Transform> birds = new();
    readonly List<Transform> sails = new();
    Transform secondHand, minuteHand, night, day;
    int page = -1;
    int lightMode = -1;
    internal int Page => page;
    internal Transform Guide => guide.root;
    internal string Name(int index) => copy.signs[index];

    internal ReadingStage(LibraryScript script)
    {
        copy = script;
        root = Group(null,title:"Campus reading room");
        lens = Group(root,title:"Reader's camera").gameObject.AddComponent<Camera>();
        lens.enabled = false;
        lens.clearFlags = CameraClearFlags.Skybox;
        lens.nearClipPlane = .046f;
        lens.farClipPlane = 220;
        lens.allowMSAA = true;
        lens.allowHDR = false;
        lens.cullingMask = 1 << Layer;
        lens.renderingPath = RenderingPath.Forward;
        key = Group(root,title:"Book light").gameObject.AddComponent<Light>();
        key.type = LightType.Directional;
        key.shadows = LightShadows.Soft;
        key.shadowStrength = .83f;
        key.shadowBias = .044f;
        key.shadowNormalBias = .23f;
        key.shadowNearPlane = .08f;
        key.cullingMask = 1 << Layer;
        sky = new Material(Resources.Load<Shader>("Sky"));
        sky.mainTexture = Resources.Load<Material>("Stocks/Stationery").mainTexture;
        guide = new Yeye();
        guide.root.SetParent(root,false);
        Bind(root);
        Open(0);
    }

    static void Bind(Transform branch)
    {
        foreach (var item in branch.GetComponentsInChildren<Transform>(true))
            item.gameObject.layer = Layer;
    }

    internal void Open(int next)
    {
        if (next == page) return;
        if (page >= 0) leaves[page].gameObject.SetActive(false);
        page = next;
        if (leaves[next] == null)
        {
            var set = leaves[next] = Group(root,title:next == 0 ? "Moon dial" : "Inside " + next);
            if (next == 0) Plaza(set);
            else BindInside(set, next);
            Bind(set);
        }
        leaves[next].gameObject.SetActive(true);
    }

    internal void LightRoom(int mode)
    {
        if (mode == lightMode && RenderSettings.sun == key) return;
        lightMode = mode;
        RenderSettings.skybox = sky;
        RenderSettings.sun = key;
        bool dusk = mode == 1, dark = mode == 2, room = mode == 3;
        day.gameObject.SetActive(!dark);
        night.gameObject.SetActive(dark);
        key.transform.rotation = Quaternion.Euler(room ? 35 : dusk ? 26 : dark ? 44 : 47,
                                                 room ? 31 : dusk ? 41 : dark ? -23 : 29, 0);
        key.color = Dye(dark ? "aec5ff" : dusk ? "ffca90" : room ? "fff2d7" : "fff4de");
        key.intensity = dark ? .62f : room ? 1.28f : dusk ? 1.44f : 1.15f;
        Shader.SetGlobalFloat("_Morning",1);
        Shader.SetGlobalFloat("_Evening", dark ? 1 : dusk ? .27f : 0);
        Shader.SetGlobalFloat("_Sunset",dusk ? 1 : 0);
        Shader.SetGlobalVector("_ReadingRoom", V(500,0,500));
        RenderSettings.fog = true;
        RenderSettings.fogMode = FogMode.Linear;
        RenderSettings.fogStartDistance = room ? 14 : 52;
        RenderSettings.fogEndDistance = room ? 50 : 120;
        var haze = Dye(dark ? "405786" : dusk ? "ffcb9c" : room ? "ffecd0" : "fff0cf");
        RenderSettings.fogColor = haze;
        sky.SetColor("_Horizon",haze);
        sky.SetColor("_High",Dye(dark ? "111939" : dusk ? "698bc3" : "57b5dc"));
    }

    internal void View(Vector3 eye,Vector3 aim,float angle)
    {
        lens.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(aim-eye,Vector3.up));
        lens.fieldOfView = angle;
    }

    internal void Cat(Vector3 at, float size, Yeye.Pose pose, float distance, float leap = 0)
    {
        guide.root.gameObject.SetActive(size > 0);
        if (size <= 0) return;
        guide.root.localScale = Vector3.one * size;
        guide.Act(pose);
        guide.Draw(at,lens.transform.rotation,leap,0,distance,false,false);
        guide.ReadAloud(words);
    }

    internal void Move(float t)
    {
        Stride(t);
        if (page > 0) { RoomAction(t); return; }
        secondHand.localRotation = Quaternion.Euler(0,t*6+104,0);
        minuteHand.localRotation = Quaternion.Euler(0,248+t*.1f,0);
        for (int i = 0; i < travellers.Count; ++i)
        {
            var actor = travellers[i];
            float span = Repeat(t*(.83f+.046f*i)+8.613f*i+13,58);
            float s = PingPong(span,29);
            float z = i%2==0 ? 5.05f+i*.162f : -7.5f+i*.293f;
            actor.localPosition = V((s-15)*(i%2==0?1:-1),.024f+Abs(Sin(t*5+i))*.031f,z);
            actor.localEulerAngles = V(0,(i%2==0?-75:73)*(span<29?1:-1),Sin(t*5+i)*3);
        }
        for (int i = 0; i < birds.Count; ++i)
        {
            var b = birds[i];
            b.localPosition = V(-25+Repeat(t*1.56f+i*1.36f,53),16.8f+Sin(i*1.8f)+.5f*Sin(t*1.1f+i),17+i*1.5f);
            b.localEulerAngles = V(0,20,12*Sin(t*3.7f+i));
        }
        for (int i = 0; i < sails.Count; ++i)
        {
            sails[i].localPosition = V(-34-i*3.4f,-1.58f+.08f*Sin(t*2+i),-16+Repeat(t*.42f+11*i,31));
            sails[i].localEulerAngles = V(0,38+4*Sin(t*.39f),7*Sin(t+i));
        }
        for (int i = 0; i < sparks.Count; ++i)
        {
            float a = t*.28f + i*2.4f;
            float r = 6 + i%11;
            sparks[i].localPosition = V(r*Sin(a),.12f+Repeat(i*1.6f-t*(.32f+i%5*.08f),7),r*Cos(a)-2);
            sparks[i].localEulerAngles = V(30+t*24+i*5,110*t+i*34,10*t+i*23);
        }
    }

    partial void BindInside(Transform set,int floor);
    partial void RoomAction(float t);

    // Fit a real typeset mesh against its plaque, even if the OS picks a fallback font.
    static Transform Type(Transform parent,string text,Vector3 at,float width,float height,string color=Blue,float yaw=0)
    {
        var sign = Label(parent,text,at.x,at.y,at.z,1,color);
        var r = sign.GetComponent<MeshRenderer>();
        var size = r.localBounds.size;
        float factor = Min(width / Max(.01f,size.x),height / Max(.01f,size.y));
        sign.localScale = Vector3.one * Min(factor,height*1.45f);
        sign.localRotation = Quaternion.Euler(0,yaw,0);
        r.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
        return sign;
    }

    public void Dispose()
    {
        CloseCinema();
        CloseReader();
        guide.Dispose();
        foreach (var mat in coatings) if (mat) Object.Destroy(mat);
        if (sky) Object.Destroy(sky);
        foreach (var leaf in leaves)
            if (leaf) foreach (var filter in leaf.GetComponentsInChildren<MeshFilter>(true))
                if (filter.sharedMesh && filter.sharedMesh.name.StartsWith("Cut/"))
                    Object.Destroy(filter.sharedMesh);
        if (root) Object.Destroy(root.gameObject);
    }
}
