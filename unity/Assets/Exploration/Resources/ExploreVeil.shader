Shader "Foldbook/Exploration/Glass behind the street"
{
    Properties
    {
        _Beyond("Keep the original room until its far door", Float) = -999
        _Color("Pigment", Color) = (1,1,1,1)
        _MainTex("Paper grain", 2D) = "gray" {}
        _Grain("Fibre relief", Float) = .13
        _Roughness("Absorption", Float) = .86
        _Transmit("Backlighting", Float) = .04
        _Brass("Burnished ridges", Float) = 0
        _Glow("Window light", Float) = 0
        _Opacity("Opacity", Float) = 1
        _Water("Water folds", Float) = 0
        _Wind("Loose leaves", Float) = 0
        _Mask("Foreground", Float) = 1
    }
    SubShader
    {
        Tags { "RenderType"="Transparent" "Queue"="Transparent" }
        Blend SrcAlpha OneMinusSrcAlpha
        ZWrite Off
        Cull Off
        Pass
        {
            Tags { "LightMode"="ForwardBase" }
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment section
            #pragma multi_compile_fwdbase nolightmap nodirlightmap nodynlightmap novertexlight
            #pragma multi_compile_fog
            #pragma multi_compile_instancing
            #include "ExploreCut.cginc"
            ENDCG
        }
    }
}
