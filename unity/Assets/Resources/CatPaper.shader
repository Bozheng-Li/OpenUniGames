Shader "Foldbook/Turning paper"
{
Properties
{
    _Color ("Pigment", Color) = (1,1,1,1)
    _MainTex ("Warp and weft", 2D) = "gray" {}
    _Grain ("Fibre relief", Range(0, .45))=.13
    _Roughness ("Absorption", Range(0, 1))=.86
    _Transmit ("Backlighting", Range(0, 1))=.04
    _Brass ("Burnished ridges", Range(0, 1))=0
    _Glow ("Light at night", Range(0, 1))=0
    _Opacity ("Opacity", Range(0, 1))=1
    _Distortion ("Fold displacement", Range(0, 1))=.68
    [Toggle] _Water ("Water folds", Float)=0
    [Toggle] _Wind ("Loose leaves", Float)=0
    [Toggle] _Mask ("Open in front of the reader", Float)=1
}
SubShader
{
    Tags { "RenderType"="Opaque" }
    Cull Off
    Pass
    {
        Tags { "LightMode"="ForwardBase" }
        CGPROGRAM
        #pragma target 3.0
        #pragma vertex vert
        #pragma fragment frag
        #pragma multi_compile_fwdbase nolightmap nodirlightmap nodynlightmap novertexlight
        #pragma multi_compile_fog
        #pragma multi_compile_instancing
        #define BOUND_SHEET
        #include "Pulp.cginc"
        ENDCG
    }
    Pass
    {
        Name "CAST"
        Tags { "LightMode"="ShadowCaster" }
        ZWrite On
        ZTest LEqual
        CGPROGRAM
        #pragma target 3.0
        #pragma vertex shadow
        #pragma fragment shade
        #pragma multi_compile_shadowcaster
        #pragma multi_compile_instancing
        #include "UnityCG.cginc"
        #include "TurnPaper.cginc"
        struct Shadow { V2F_SHADOW_CASTER; };
        Shadow shadow(appdata_base v)
        {
            Shadow o;
            UNITY_SETUP_INSTANCE_ID(v);
            TurnPaper(v.vertex,v.normal);
            TRANSFER_SHADOW_CASTER_NORMALOFFSET(o)
            return o;
        }
        float4 shade(Shadow i):SV_Target
        {
            SHADOW_CASTER_FRAGMENT(i)
        }
        ENDCG
    }
}
}
