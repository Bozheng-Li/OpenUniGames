Shader "Foldbook/Backdrop"
{
    Properties
    {
        _Horizon ("Horizon",Color)=(1,.902,.843,1)
        _High ("Zenith",Color)=(.45,.77,.87,1)
        _MainTex ("Sky paper",2D)="gray" {}
    }
    SubShader
    {
        Tags { "Queue"="Background" "RenderType"="Background" "PreviewType"="Skybox" }
        Cull Off
        ZWrite Off
        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            half4 _Horizon,_High;
            sampler2D _MainTex;
            half _Evening;
            struct Sky
            {
                float4 pos:SV_POSITION;
                float3 direction:TEXCOORD0;
            };
            Sky vert(appdata_base v)
            {
                Sky o;
                o.pos=UnityObjectToClipPos(v.vertex);
                o.direction=v.vertex.xyz;
                return o;
            }
            fixed4 frag(Sky s):SV_Target
            {
                float3 q=normalize(s.direction);
                half up=smoothstep(-.15,.63,q.y);
                half3 rgb=lerp(_Horizon.rgb,_High.rgb,up);
                float angle=atan2(q.x,q.z)*.15915494;
                half2 pulp=tex2D(_MainTex,float2(angle*19,q.y*3.6)).rg-.5;
                rgb+=(pulp.r+pulp.g)*.037;
                float2 uv=float2(angle*13,q.y*1.983);
                float scallop=sin(uv.x*4+.42*sin(uv.x*11))*.026+sin(uv.x*2.733)*.064;
                float first=.092+scallop;
                half ribbon=smoothstep(first+.004,first,q.y);
                rgb=lerp(rgb,_Horizon.rgb*half3(.82,.893,.89),.37*ribbon);
                float second=.042+sin(uv.x*7.4+.35)*.026+sin(uv.x*2)*.043;
                rgb=lerp(rgb,_Horizon.rgb*half3(.73,.83,.81),.36*smoothstep(second+.005,second,q.y));
                return fixed4(rgb,1);
            }
            ENDCG
        }
    }
}
