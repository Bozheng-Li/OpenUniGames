#ifndef FOLDBOOK_WALKER_LIGHT
#define FOLDBOOK_WALKER_LIGHT

// Both the bulb and the reconstructed paper are in the walk camera's +Z eye space.
float4 _WalkerLampEye;
float4 _WalkerFrustum;

half3 WalkerLight(half3 paper, float2 uv, float depth)
{
    if (_WalkerLampEye.w <= 0) return paper;
    float3 surface = float3((uv - .5) * _WalkerFrustum.xy * depth, depth);
    float3 toward = _WalkerLampEye.xyz - surface;
    float squared = dot(toward, toward);
    float3 face = cross(ddx(surface), ddy(surface));
    float facing = abs(dot(toward, face)) * rsqrt(max(1e-12, dot(face, face) * squared));
    float reach = saturate(1 - squared * _WalkerFrustum.z);
    // A little transmitted light keeps both sides of folded petals readable.
    float pool = reach * reach * (.57 + .43 * saturate(facing)) / (1 + .39 * squared);
    half3 tint = half3(1, .54, .135) * _WalkerLampEye.w * pool;
    half3 ink = saturate(paper * 2.35 + .115);
    return paper + tint * ink * saturate(1 - paper * .79);
}

#endif
