Shader "Foldbook/Passage"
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
    Tags { "RenderType"="Opaque" "Queue"="AlphaTest+18" }
    Cull Off
    Blend SrcAlpha OneMinusSrcAlpha
    ZWrite On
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
        #define PAPER_LINTEL
        #include "Pulp.cginc"
        ENDCG
    }
    UsePass "Foldbook/Fibres/CAST"
}
}
