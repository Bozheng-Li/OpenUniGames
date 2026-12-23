Shader "Foldbook/WeatherCuts"
{
    SubShader
    {
        Tags { "Queue"="Transparent+15" "RenderType"="Transparent" "IgnoreProjector"="True" }
        Cull Off
        ZWrite Off
        ZTest LEqual
        Blend SrcAlpha OneMinusSrcAlpha
        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            struct Drop { float4 pos:SV_POSITION; fixed4 paper:COLOR; };
            Drop vert(appdata_full v)
            {
                Drop o;
                o.pos=UnityObjectToClipPos(v.vertex);
                o.paper=v.color;
                return o;
            }
            fixed4 frag(Drop i):SV_Target { return i.paper; }
            ENDCG
        }
    }
}
