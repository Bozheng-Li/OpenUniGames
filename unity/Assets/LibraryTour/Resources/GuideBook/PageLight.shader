Shader "Foldbook/Light through paper"
{
    Properties { _MainTex ("Camera",2D)="white" {} }
    SubShader
    {
        Cull Off ZWrite Off ZTest Always
        CGINCLUDE
        #include "UnityCG.cginc"
        sampler2D _MainTex,_Soft,_Sheet;
        UNITY_DECLARE_DEPTH_TEXTURE(_CameraDepthTexture);
        float4 _MainTex_TexelSize, _Print, _Visibility;
        float4 _WordsUV,_WordsBox,_NameUV,_NameBox;
        struct Frame {float4 pos:SV_POSITION;float2 uv:TEXCOORD0;float2 depth:TEXCOORD1;};
        Frame Read(appdata_img v)
        {
            Frame o;
            o.pos=UnityObjectToClipPos(v.vertex);
            o.uv=v.texcoord;
            o.depth=o.uv;
            #if UNITY_UV_STARTS_AT_TOP
            if(_MainTex_TexelSize.y<0)o.depth.y=1-o.depth.y;
            #endif
            return o;
        }
        half4 Expose(Frame i):SV_Target
        {
            float2 uv=i.uv;
            float z=LinearEyeDepth(SAMPLE_DEPTH_TEXTURE(_CameraDepthTexture,i.depth));
            float coc=saturate(abs(z-_Print.x)/max(.21,z)*1.72-.17)*_Print.y;
            float2 d=abs(_MainTex_TexelSize.xy)*min(19,_MainTex_TexelSize.w*.012)*max(.23,coc);
            half3 film=tex2D(_MainTex,uv).rgb;
            half3 blur=tex2D(_Soft,uv).rgb*2;
            blur+=tex2D(_Soft,uv+d*float2(-.961,-.326)).rgb;
            blur+=tex2D(_Soft,uv+d*float2(.734,.086)).rgb;
            blur+=tex2D(_Soft,uv+d*float2(.128,-.776)).rgb;
            blur+=tex2D(_Soft,uv+d*float2(-.442,.837)).rgb;
            blur+=tex2D(_Soft,uv+d*float2(.438,.699)).rgb;
            blur+=tex2D(_Soft,uv+d*float2(-.309,-.227)).rgb;
            blur*=.125;
            float night=step(_Print.z,-.5);
            half3 c=lerp(film,blur,smoothstep(0,1,coc)*.96);
            float2 pos=uv-.5;
            half vign=saturate(dot(pos,pos)*1.29-.041);
            half lum=dot(c,half3(.253,.62,.127));
            half3 shadows=half3(-.012,.009,.031)*(1-lum);
            half3 warm=half3(.035,.012,-.022)*saturate(_Print.z)*lum;
            c=saturate((c-.49)*1.035+.49+shadows+warm);
            c+=max(0,blur-.762)*(.108+.23*night);
            c*=1-vign*(.218+_Print.y*.21);
            return half4(c,1);
        }
        half4 Sheet(float2 uv,float4 area,float4 region)
        {
            float2 q=(uv-area.xy)/max(float2(.0001,.0001),area.zw);
            float inside=step(0,min(min(q.x,q.y),min(1-q.x,1-q.y)));
            half4 pigment=tex2D(_Sheet,region.xy+q*region.zw);
            pigment.a*=inside;
            return pigment;
        }
        half4 Letterpress(Frame i):SV_Target
        {
            float2 uv=i.uv;
            half3 paper=tex2D(_MainTex,uv).rgb;
            half4 words=Sheet(uv,_WordsBox,_WordsUV);
            half4 name=Sheet(uv,_NameBox,_NameUV);
            float base=_Visibility.w<.83?.276:.239;
            float shade=(1-smoothstep(.021,base,uv.y))*saturate(_Visibility.x+.32)*.69;
            float sky=smoothstep(.642,1,uv.y)*_Visibility.y*_Visibility.z*.41;
            float corner=(1-smoothstep(.0,.481,uv.x))*smoothstep(.77,1,uv.y);
            shade=max(shade,corner*_Visibility.y*.61*step(24,_Print.w)*step(_Print.w,83));
            paper=lerp(paper,half3(.046,.098,.162),max(shade,sky));
            paper=lerp(paper,words.rgb,words.a*_Visibility.x);
            return half4(lerp(paper,name.rgb,name.a*_Visibility.y),1);
        }
        half4 Gather(Frame i):SV_Target
        {
            float2 d=abs(_MainTex_TexelSize.xy)*1.18;
            float2 k=d*float2(1,-1);
            return (tex2D(_MainTex,i.uv-d)+tex2D(_MainTex,i.uv+d)+tex2D(_MainTex,i.uv-k)+tex2D(_MainTex,i.uv+k))*.25;
        }
        ENDCG
        Pass
        {
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex Read
            #pragma fragment Expose
            ENDCG
        }
        Pass
        {
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex Read
            #pragma fragment Letterpress
            ENDCG
        }
        Pass
        {
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex Read
            #pragma fragment Gather
            ENDCG
        }
    }
}
