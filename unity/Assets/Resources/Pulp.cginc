#include "UnityCG.cginc"
#include "Lighting.cginc"
#include "AutoLight.cginc"
#ifdef BOUND_SHEET
#include "TurnPaper.cginc"
#endif

sampler2D _MainTex, _LakeMirror;
half _InkDepth, _Distortion;
float4 _MainTex_ST;
half4 _Color;
half _Grain, _Roughness, _Transmit, _Brass, _Opacity, _Glow, _Water, _Wind, _Mask;
float4 _Reader, _Friend;
half _Evening, _Sunset, _Reading;
float4 _ReadingRoom, _Heliotropes;
half _Morning;
// Per-renderer bounced light on fitted interior paper. Unset on outdoor stock.
half _RoomLight;
// x..w are spring, summer, autumn, winter. Weather is snow, rain, diffuse light, walk active.
half4 _WalkSeason, _WalkWeather;
float4 _WalkMist, _WalkOrigin;
half4 _Shaft;

float3 windOffset(float3 position, float3 local, float force)
{
    float pulse = dot(position.xz,float2(.61,.87)) + _Time.y*1.54;
    float wave = sin(pulse)*.78 + .22*sin(pulse*2.17);
    float gust = .075*force*saturate((position.y-.1)*.68);
    return gust * float3(wave,.36*wave,.46*cos(pulse));
}

struct Page
{
    float4 pos : SV_POSITION;
    float2 uv : TEXCOORD0;
    float3 world : TEXCOORD1;
    half3 normal : TEXCOORD2;
    fixed4 dye : COLOR;
    UNITY_FOG_COORDS(3)
    SHADOW_COORDS(4)
    float4 projected:TEXCOORD5;
    UNITY_VERTEX_OUTPUT_STEREO
};

Page vert(appdata_full v)
{
    Page o;
    UNITY_SETUP_INSTANCE_ID(v);
    UNITY_INITIALIZE_OUTPUT(Page,o);
    UNITY_INITIALIZE_VERTEX_OUTPUT_STEREO(o);
    #ifdef BOUND_SHEET
        TurnPaper(v.vertex,v.normal);
    #endif
    o.world=mul(unity_ObjectToWorld,v.vertex).xyz;
    if (_Wind>0)
    {
        if(_WalkSeason.w>.5 && o.world.y>2.2 && _Wind>.9)
        {
            float3 core=unity_ObjectToWorld._m03_m13_m23;
            float2 offset=o.world.xz-core.xz;
            float radius=length(offset);
            o.world.xz-=offset*.145*smoothstep(2.2,4.4,o.world.y)*(1-smoothstep(3,5.6,radius));
        }
        o.world+=windOffset(o.world,v.vertex.xyz,_Wind);
        v.vertex=mul(unity_WorldToObject,float4(o.world,1));
    }
    o.pos=UnityObjectToClipPos(v.vertex);
    o.projected=ComputeScreenPos(o.pos);
    o.normal=UnityObjectToWorldNormal(v.normal);
    o.uv=TRANSFORM_TEX(v.texcoord,_MainTex);
    o.dye=v.color*_Color;
    if(_WalkWeather.w>.5 && _Wind>.9)
    {
        half f=dot(v.color.rgb,half3(.34,.51,.15));
        half foliage=saturate((o.world.y-.44)*.7);
        half3 blossom=lerp(half3(.57,.88,.44),half3(1.095,.72,.779),smoothstep(.59,.86,f));
        half3 summer=lerp(half3(.15,.43,.29),half3(.68,.91,.38),f);
        half3 amber=lerp(half3(.86,.35,.11),half3(1.09,.94,.31),f);
        half3 winter=lerp(half3(.31,.47,.49),half3(.77,.87,.86),f);
        half3 garden=blossom*_WalkSeason.x+summer*_WalkSeason.y+amber*_WalkSeason.z+winter*_WalkSeason.w;
        if(_Wind>1.2)
        {
            // Keep the printed cherry petals in spring. In winter they read as folded buds.
            winter=lerp(half3(.48,.62,.68),half3(.94,.96,1),f);
            o.dye.rgb=o.dye.rgb*_WalkSeason.x+summer*_WalkSeason.y+amber*_WalkSeason.z+winter*_WalkSeason.w;
        }
        else o.dye.rgb=lerp(o.dye.rgb,garden*(.58+f*.59),.47+.43*foliage);
    }
    TRANSFER_SHADOW(o);
    UNITY_TRANSFER_FOG(o,o.pos);
    return o;
}

float gapInCover(float4 actor,float2 pixel,float depth)
{
    float2 delta=(pixel-actor.xy)/max(1,actor.w);
    delta.y*=.81;
    return saturate((1-dot(delta,delta))*1.74)*saturate((actor.z-depth-.49)*2);
}

fixed4 frag(Page p, fixed side : VFACE) : SV_Target
{
    float2 uv=p.uv;
    float2 flicker=float2(sin(p.world.z*7.2+_Time.y),cos(p.world.x*3.6-_Time.y));
    uv+=_Water*(flicker*.015+_Time.y*float2(.045,.012));
    half3 weave=tex2D(_MainTex,uv).rgb-.5;
    half fiber=(weave.r*.92+weave.g*1.45+weave.b*.33)*_Grain;
    half3 pigment=p.dye.rgb;
    half alpha=_Opacity*p.dye.a;
    // The lantern cutout reaches in front of the feet in a close view.
    // Keep the full walking surface below the architectural section lip.
    bool floorPaper = _WalkWeather.w > .5 && p.world.y <= _WalkOrigin.y;
    if(_Mask>.5 && _Reader.w>0 && !floorPaper)
    {
        float eye=unity_OrthoParams.w>.5?-mul(UNITY_MATRIX_V,float4(p.world,1)).z:LinearEyeDepth(p.pos.z);
        float window=max(gapInCover(_Reader,p.pos.xy,eye),gapInCover(_Friend,p.pos.xy,eye));
        // A soft torn edge rotates with the sheet. The face outside the cut remains in place.
        #ifdef PAPER_LINTEL
            // Blend only the piece between the reader and the lens. All other
            // fragments keep their original depth, lighting and cast shadow.
            alpha*=1-.935*smoothstep(.025,.79,window);
        #else
            clip(.53-window+.34*weave.b);
        #endif
    }
    half3 n=normalize(p.normal)*(side<0?-1:1);
    half3 light=normalize(_WorldSpaceLightPos0.xyz+float3(.00001,.00001,0));
    half tilt=dot(n,light);
    half bounce=saturate(n.y*.52+.51);
    half lightness=saturate(.16+.81*tilt)+saturate(-tilt)*_Transmit*.37;
    half visibility=SHADOW_ATTENUATION(p);
    half3 skylight=lerp(half3(.68,.55,.48),half3(.74,.76,.8),bounce);
    half3 sky=lerp(skylight,half3(.34,.42,.61)+.12*bounce,_Evening);
    half3 sunlight=_LightColor0.rgb * (lightness*.37+.04)*lerp(half3(.37,.23,.22),half3(1,1,1),visibility);
    half3 shade=sky+sunlight;
    shade*=lerp(half3(.9,.84,.8),half3(1,1,1),visibility);
    half3 sight=normalize(_WorldSpaceCameraPos-p.world);
    half rim=1-saturate(dot(n,sight));
    half shine=_Brass*(.14+.29*rim+(.63-_Roughness*.5)*saturate(dot(sight,normalize(n+light+half3(.001,0,0)))));
    half3 rgb=(pigment+fiber*(pigment*.55+.37))*shade;
    rgb+=shine*lerp(half3(.94,.66,.29),half3(.84,.97,1),saturate(pigment.b-pigment.r+.4));
    if(_RoomLight>0)
    {
        half ceiling=saturate(-n.y);
        half3 diffuse=half3(.109,.135,.153)+ceiling*half3(.086,.167,.221);
        diffuse+=_Evening*half3(.251,.154,.027);
        rgb+=pigment*diffuse*_RoomLight;
        // The diffuser and the printed window panes use different glow grades.
        rgb=lerp(rgb,half3(1,.976,.849)+fiber*.24,step(.96,_Glow)*_RoomLight);
    }
    if(_Morning<1.0)
    {
        float2 field=p.world.xz-_Heliotropes.xz;
        half crop=saturate((7.9-abs(field.x))*.81)*saturate((5.38-abs(field.y))*1.19);
        half wave=smoothstep(-1.1,1.5,field.y-6.6+_Morning*13.7+.21*sin(field.x*1.56));
        rgb*=lerp(half3(1,1,1),half3(.84,.865,.919),crop*(1-wave));
        rgb+=half3(.108,.067,.021)*crop*saturate(1-abs(2*wave-1));
    }
    if(_Evening>0)
    {
        float2 local=p.world.xz-_ReadingRoom.xz;
        half inside=saturate((5.3-abs(local.y))*1.7)*saturate((7.7-abs(local.x))*1.18);
        half warmth=inside*saturate((4.1-p.world.y)*.65);
        float2 table=float2(abs(local.x)-2.25,local.y+1.35);
        half nearLamp=saturate(1.2-.38*dot(table,table)-.34*abs(p.world.y-1.35));
        rgb+=_Evening*warmth*pigment*(half3(.49,.33,.155)+nearLamp*half3(.31,.24,.092));
        rgb=lerp(rgb,half3(1,.82,.39)+fiber*.62,saturate(_Glow*_Evening*(1.25+.18*sin(floor(p.world.x)*5.36+floor(p.world.y)*7.4))));
    }
    if(_Water>0)
    {
        float2 screen=p.projected.xy/p.projected.w;
        screen+=_Distortion*float2(.007*flicker.x+.002*sin(p.world.z*31+_Time.y*1.64),weave.b*.019+.008*cos(p.world.z*10.41+_Time.y));
        half3 reflection=tex2D(_LakeMirror,screen).rgb;
        rgb=lerp(rgb,reflection*half3(.77,.96,.95),_InkDepth*(.54+.42*rim));
        alpha+=_InkDepth*.176;
        float u=p.world.z*8.3+p.world.x*.67+flicker.y*.73+_Time.y*.56;
        float fold=saturate(sin(u)*11.0-9.96)*saturate(.86*cos(p.world.x*3.6+flicker.x+_Time.y*.4));
        rgb+=half3(.44,.54,.48)*_Distortion*fold*(1-.63*_Evening);
    }
    if(_WalkWeather.w>.5)
    {
        half upward=smoothstep(.54,.94,n.y);
        half roof=smoothstep(2.16,3.18,p.world.y);
        half frost=upward*roof*(1-saturate(_Water+_Glow))*_WalkWeather.x;
        half edge=saturate(frost*(.92+weave.r*.33));
        rgb=lerp(rgb,half3(.978,.986,1.03)*shade+fiber*.46,edge);
        rgb*=1-_WalkWeather.y*upward*(.051+.036*weave.r);
        rgb*=lerp(half3(1,1,1),half3(.55,.68,.83),_Evening*_Water);
        half overcast=_WalkWeather.z;
        half diffuse=dot(rgb,half3(.234,.61,.156));
        half3 grey=lerp(rgb,diffuse*half3(.925,.994,1.055),.24);
        grey*=lerp(half3(.85,.91,.99),half3(.95,1,1.05),_Evening);
        grey+=half3(.015,.024,.029)*(1-.52*_Evening);
        rgb=lerp(rgb,grey,overcast*(1-saturate(_Glow*_Evening)));
    }
    half3 shoulder=max(rgb-.9,0);
    rgb-=shoulder*.51;
    fixed4 result=fixed4(rgb,alpha);
    UNITY_APPLY_FOG(p.fogCoord,result);
    if(_WalkMist.w>.5)
    {
        float range=length(p.world.xz-_WalkMist.xy);
        half bank=smoothstep(1.56,14.08,range)*.75 + smoothstep(10,29,range)*.25;
        half3 haze=lerp(half3(.842,.89,.899),half3(.408,.52,.618),_Evening);
        result.rgb=lerp(result.rgb,haze,bank*_WalkMist.z*(1-.23*saturate(_Glow*_Evening)));
    }
    return result;
}
