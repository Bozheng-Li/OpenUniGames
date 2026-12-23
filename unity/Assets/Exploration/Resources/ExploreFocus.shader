Shader "Hidden/Foldbook/ExploreFocus"
{
    Properties { _MainTex ("Page", 2D) = "white" {} }
    SubShader
    {
        Cull Off ZWrite Off ZTest Always
        CGINCLUDE
        #include "UnityCG.cginc"
        #include "ExploreWalkerLight.cginc"
        sampler2D _MainTex, _SoftPaper;
        UNITY_DECLARE_DEPTH_TEXTURE(_CameraDepthTexture);
        float4 _MainTex_TexelSize;
        float2 _FocusPlane;

        half4 wash(v2f_img i) : SV_Target
        {
            float2 step = float2(_MainTex_TexelSize.z / _MainTex_TexelSize.w, 1.0);
            float2 radius = 0.0031 / step;
            float2 x = float2(radius.x, 0), y = float2(0, radius.y);
            float2 uv = i.uv;
            half4 c = tex2D(_MainTex, uv) * 4;
            c += (tex2D(_MainTex, uv-x) + tex2D(_MainTex, uv+x)
               +  tex2D(_MainTex, uv-y) + tex2D(_MainTex, uv+y)) * 2;
            c += tex2D(_MainTex, uv-x-y) + tex2D(_MainTex, uv-x+y)
               + tex2D(_MainTex, uv+x-y) + tex2D(_MainTex, uv+x+y);
            return c * .0625;
        }

        half4 focus(v2f_img i) : SV_Target
        {
            float2 uv = i.uv;
            float2 depthUV = uv;
            #if UNITY_UV_STARTS_AT_TOP
            if (_MainTex_TexelSize.y < 0) depthUV.y = 1 - depthUV.y;
            #endif
            float z = LinearEyeDepth(SAMPLE_DEPTH_TEXTURE(_CameraDepthTexture, depthUV));
            half far = smoothstep(.13, .86, (z - _FocusPlane.x) / max(1, _FocusPlane.x));
            half edge = smoothstep(.54, 1, abs(uv.y * 2 - 1));
            half softness = _FocusPlane.y * saturate(far * .93 + edge * .34);
            half4 crisp = tex2D(_MainTex, uv);
            crisp.rgb = WalkerLight(crisp.rgb, depthUV, z);
            half4 blurred = tex2D(_SoftPaper, uv);
            return lerp(crisp, blurred, softness);
        }
        ENDCG

        Pass
        {
            CGPROGRAM
            #pragma vertex vert_img
            #pragma fragment wash
            ENDCG
        }
        Pass
        {
            CGPROGRAM
            #pragma vertex vert_img
            #pragma fragment focus
            ENDCG
        }
    }
}
