using System;
using UnityEngine;
using UnityEngine.InputSystem;
using static UnityEngine.Mathf;

// IMGUI paint and pointer coordinates share the 1280 x 720 typesetting grid of Envelope.
internal sealed class ExploreJournal : IDisposable
{
    internal static readonly Color PaperWhite = Paper.Dye(Paper.Cream), Navy = Paper.Dye(Paper.Blue);
    internal static readonly Color Ink = Paper.Dye(Paper.Ink), Gold = Paper.Dye(Paper.Gold);
    internal static readonly Color Seal = Paper.Dye("b53023"), Rust = Paper.Dye("88492e");
    internal static readonly Color Wheat = Paper.Dye("f6dcab"), Fawn = Paper.Dye("e9be82");
    internal static readonly Color Teal = Paper.Dye("246769"), Rule = Paper.Dye("e8d7bc");
    internal static readonly Color Shadow = Alpha(Paper.Dye("754431"), .42f);
    internal static readonly Rect Pocket = new(1060, 22, 196, 44);
    const float Width = 1280, Height = 720;
    const int Diameter = 48;
    readonly Texture2D round;
    GUIStyle type;
    Matrix4x4 prior;
    Vector2 origin, cursor, down;
    float ratio;
    bool held, released;

    internal ExploreJournal()
    {
        round = new Texture2D(Diameter, Diameter, TextureFormat.RGBA32, false)
        {
            name = "Round postmark",
            wrapMode = TextureWrapMode.Clamp
        };
        float r = Diameter * .5f;
        for (int y = 0; y < Diameter; ++y)
        for (int x = 0; x < Diameter; ++x)
        {
            float distance = new Vector2(x + .5f - r, y + .5f - r).magnitude;
            round.SetPixel(x, y, Alpha(Color.white, Clamp01(r - distance)));
        }
        round.Apply(false, true);
    }

    internal static Color Alpha(Color color, float value)
    {
        color.a = value;
        return color;
    }

    internal bool Scenic { get; private set; }

    internal void Read(Mouse mouse, bool scenic=false)
    {
        Scenic=scenic;
        ratio = PaperViewport.Scale;
        origin = PaperViewport.Offset;
        cursor = scenic || mouse == null ? Vector2.negativeInfinity : Local(mouse.position.ReadValue());
        held = mouse != null && mouse.leftButton.isPressed;
        released = mouse != null && mouse.leftButton.wasReleasedThisFrame;
        if (mouse != null && mouse.leftButton.wasPressedThisFrame) down = cursor;
    }

    internal Vector2 Cursor => cursor;
    internal bool Held => held;
    internal bool Released => released;
    internal Vector2 Press => down;
    internal bool OnPocket => Over(Pocket) || Over(PocketMap.Window);
    internal bool Over(Rect rect) => rect.Contains(cursor);
    internal bool Hit(Rect rect) => released && Over(rect) && rect.Contains(down);
    internal Vector2 Local(Vector2 p) => (new Vector2(p.x, Screen.height - p.y) - origin) / ratio;

    internal void Begin()
    {
        type ??= new GUIStyle(GUI.skin.label)
        {
            font = Paper.font, alignment = TextAnchor.MiddleCenter, wordWrap = false, richText = false,
            padding = new RectOffset(), margin = new RectOffset()
        };
        prior = GUI.matrix;
        GUI.matrix = Matrix4x4.TRS(origin, Quaternion.identity, new Vector3(ratio, ratio, 1));
    }

    internal void End()
    {
        GUI.matrix = prior;
        GUI.color = Color.white;
    }

    internal void Box(Rect rect, Color color, Texture texture = null)
    {
        GUI.color = color;
        GUI.DrawTexture(rect, texture ? texture : Texture2D.whiteTexture);
        GUI.color = Color.white;
    }

    internal void Crop(Rect rect, Texture ink, Rect area)
    {
        GUI.color = Color.white;
        GUI.DrawTextureWithTexCoords(rect, ink, area, true);
    }

    internal void Dim() => Box(new Rect(-origin / ratio, new Vector2(Screen.width, Screen.height) / ratio),
        Alpha(Navy, .53f));

    internal void Tab(Rect rect, Color color)
    {
        Box(new Rect(rect.x + 2, rect.y + 3, rect.width, rect.height), Shadow);
        Box(rect, color);
    }

    internal void Dot(Vector2 at, float radius, Color color) =>
        Box(new Rect(at.x - radius, at.y - radius, 2 * radius, 2 * radius), color, round);

    internal void Stroke(Vector2 a, Vector2 b, float thickness, Color color)
    {
        var keep = GUI.matrix;
        Vector2 delta = b - a;
        // Rotate in paper coordinates before the screen scale and letterbox offset.
        var turn = Quaternion.AngleAxis(Atan2(delta.y, delta.x) * Rad2Deg, Vector3.forward);
        GUI.matrix = keep * Matrix4x4.TRS(a, turn, Vector3.one);
        Box(new Rect(0, -thickness * .5f, delta.magnitude, thickness), color);
        GUI.matrix = keep;
    }

    internal void Text(string value, Rect area, int size, Color color, TextAnchor align = TextAnchor.MiddleCenter)
    {
        type.fontSize = size;
        type.alignment = align;
        type.normal.textColor = color;
        GUI.Label(area, value, type);
    }

    internal void Button(string value, Rect rect, bool selected = false, int size = 18)
    {
        bool under = Over(rect);
        bool pressed = held && under && rect.Contains(down);
        bool hot = selected || under;
        if (pressed) rect.y += 2;
        Box(rect, pressed ? Seal : hot ? Navy : Wheat);
        if (selected) Box(new Rect(rect.x, rect.y, 4, rect.height), Gold);
        Text(value, rect, size, hot ? PaperWhite : Ink);
    }

    public void Dispose() => UnityEngine.Object.Destroy(round);
}
