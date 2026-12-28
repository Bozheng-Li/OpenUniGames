Shader "Foldbook/Display case"
{
    Properties
    {
        _MainTex ("Paper",2D)="gray" {}
        _Color ("Stock",Color)=(1,1,1,1)
        _Brass ("Brass",Float)=0
    }
    SubShader
    {
        Cull Off
        Pass
        {
            ZWrite Off
            CGPROGRAM
            #pragma vertex project
            #pragma fragment shadowInk
            #include "UnityCG.cginc"
            float4 project(float4 vertex:POSITION):SV_POSITION
            {
                vertex.xz+=vertex.y*float2(.21,.13);
                vertex.y=-.003;
                return UnityObjectToClipPos(vertex);
            }
            fixed4 shadowInk():SV_Target { return fixed4(.815,.742,.63,1); }
            ENDCG
        }
        Pass
        {
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex;
            fixed4 _Color;
            half _Brass;
            struct Surface {
                float4 pos:SV_POSITION;
                float2 uv:TEXCOORD0;
                half3 normal:TEXCOORD1;
                fixed3 dye:COLOR;
            };
            Surface vert(appdata_full v)
            {
                Surface o;
                o.pos=UnityObjectToClipPos(v.vertex);
                o.normal=UnityObjectToWorldNormal(v.normal);
                o.uv=v.texcoord.xy;
                o.dye=v.color.rgb*_Color.rgb;
                return o;
            }
            fixed4 frag(Surface p,fixed side:VFACE):SV_Target
            {
                half3 n=normalize(p.normal)*(side<0?-1:1);
                half3 toEye=UNITY_MATRIX_V[2].xyz;
                half3 key=normalize(half3(-.58,.88,-.54)+toEye*.36);
                half3 fill=lerp(half3(.60,.51,.44),half3(.72,.78,.84),saturate(n.y*.5+.5));
                half3 direct=saturate(dot(n,key))*half3(.51,.465,.404);
                half grain=dot(tex2D(_MainTex,p.uv).rgb-.5,half3(.117,.18,.046));
                half shine=pow(saturate(dot(n,normalize(key+toEye))),12)*_Brass;
                half3 rgb=(p.dye+grain*(.37+.55*p.dye))*(fill+direct)+shine*half3(.44,.31,.14);
                return fixed4(rgb-max(0,rgb-.9)*.58,1);
            }
            ENDCG
        }
    }
}
