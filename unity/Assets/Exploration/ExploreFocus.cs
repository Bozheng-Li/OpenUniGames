using UnityEngine;

// A depth-dependent miniature focus in the built-in pipeline. Attached only to the walk camera.
[DisallowMultipleComponent]
internal sealed class ExploreFocus : MonoBehaviour
{
    static readonly int Plane = Shader.PropertyToID("_FocusPlane");
    static readonly int Soft = Shader.PropertyToID("_SoftPaper");
    Material filter;

    void Awake()
    {
        if (Application.isBatchMode) return;
        var shader = Resources.Load<Shader>("ExploreFocus");
        if (!shader || !shader.isSupported)
        {
            Debug.LogWarning("Exploration focus unavailable on this renderer.");
            return;
        }
        GetComponent<Camera>().depthTextureMode |= DepthTextureMode.Depth;
        filter = new Material(shader);
    }

    internal void SetPlane(float depth, float strength)
    {
        if (filter) filter.SetVector(Plane, new Vector4(depth, strength, 0, 0));
    }

    void OnRenderImage(RenderTexture source, RenderTexture target)
    {
        if (!filter)
        {
            Graphics.Blit(source, target);
            return;
        }

        int height = Mathf.Max(1, Mathf.Min(420, source.height / 2));
        int width = Mathf.Max(1, source.width * height / source.height);
        var blurred = RenderTexture.GetTemporary(width, height, 0, source.format);
        try
        {
            blurred.filterMode = FilterMode.Bilinear;
            Graphics.Blit(source, blurred, filter, 0);
            filter.SetTexture(Soft, blurred);
            Graphics.Blit(source, target, filter, 1);
        }
        finally
        {
            filter.SetTexture(Soft, null);
            RenderTexture.ReleaseTemporary(blurred);
        }
    }

    void OnDestroy()
    {
        if (filter) Destroy(filter);
    }
}
