Shader "Foldbook/Printed type"
{
    Properties { _MainTex ("Glyphs",2D)="white" {} _Color ("Ink",Color)=(1,1,1,1) }
    SubShader
    {
        Tags { "Queue"="Transparent+4" "RenderType"="Transparent" "IgnoreProjector"="True" }
        Lighting Off
        Cull Back
        ZWrite Off
        ZTest LEqual
        Blend SrcAlpha OneMinusSrcAlpha
        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile_fog
            #include "UnityCG.cginc"
            sampler2D _MainTex;
            half4 _Color;
            float4 _Reader, _Friend;
            float foreground(float4 at,float2 pixel,float depth)
            {
                float2 delta=(pixel-at.xy)/max(1,at.w);
                delta.y*=.8;
                return saturate((1-dot(delta,delta))*1.8)*saturate((at.z-depth-.33)*2);
            }
            struct TextPage
            {
                float4 pos:SV_POSITION;
                float2 uv:TEXCOORD0;
                fixed4 ink:COLOR;
                UNITY_FOG_COORDS(1)
            };
            TextPage vert(appdata_full v)
            {
                TextPage o;
                o.pos=UnityObjectToClipPos(v.vertex);
                o.ink=v.color*_Color;
                o.uv=v.texcoord.xy;
                UNITY_TRANSFER_FOG(o,o.pos);
                return o;
            }
            fixed4 frag(TextPage i):SV_Target
            {
                fixed4 c=i.ink;
                c.a*=tex2D(_MainTex,i.uv).a;
                if(_Reader.w>0)
                {
                    float d=LinearEyeDepth(i.pos.z);
                    c.a*=1-max(foreground(_Reader,i.pos.xy,d),foreground(_Friend,i.pos.xy,d));
                }
                UNITY_APPLY_FOG(i.fogCoord,c);
                return c;
            }
            ENDCG
        }
    }
}
