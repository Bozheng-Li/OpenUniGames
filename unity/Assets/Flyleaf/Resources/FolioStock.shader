Shader "Foldbook/Embossed spread"
{
    Properties { _MainTex ("Cotton", 2D)="gray" {} }
    SubShader
    {
        Tags { "RenderType"="Opaque" "DisableBatching"="True" }
        Pass
        {
            Cull Off
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex;
            struct Leaf
            {
                float4 clip:SV_POSITION;
                float2 uv:TEXCOORD0;
                half3 normal:TEXCOORD1;
                fixed4 colour:COLOR;
            };
            Leaf vert(appdata_full v)
            {
                Leaf o;
                o.clip=UnityObjectToClipPos(v.vertex);
                o.normal=UnityObjectToWorldNormal(v.normal);
                o.colour=v.color;
                o.uv=v.texcoord.xy;
                return o;
            }
            fixed4 frag(Leaf p):SV_Target
            {
                half3 n=normalize(p.normal);
                half dotLight=dot(n,normalize(half3(-.43,.56,-1)));
                half diffuse=.65+.40*max(dotLight,0)+.06*abs(n.z);
                half grain=tex2D(_MainTex,p.uv).r;
                half fibres=tex2D(_MainTex,p.uv*float2(1.8,4.5)).g;
                half3 paper=p.colour.rgb*diffuse;
                return fixed4(paper+(grain-.66)*.136+(fibres-.66)*.068,1);
            }
            ENDCG
        }
    }
}
