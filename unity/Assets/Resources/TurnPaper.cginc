// Arc length x on the flat sheet becomes an angle k*x. Each layer follows
// its own radius 1/k-z about the same spine. Avoid subtraction at k=0.
float4x4 _FromWorld, _ToWorld;
float4 _Arc;
float _Coil;

// The edges concertina towards the belly. Wind the long axis from the
// ankles upwards, keeping the bottom tangent on the track.
void WindScroll(inout float3 p,inout float3 n)
{
    float amount=smoothstep(0,1,_Coil);
    float wing=max(abs(p.x)-.292,0);
    float side=sign(p.x);
    float turn=1.535*smoothstep(0,.68,_Coil);
    float fold=frac(wing/.272)*.272;
    float s,c;
    sincos(turn,s,c);
    float slope=wing>.00001?side*sign(.136-fold):0;
    if(wing>.00001)
    {
        p.x=side*(.292+wing*c)-p.z*s*slope;
        p.z=s*(.136-abs(fold-.136))+p.z*c;
        n.xz=float2(n.x*c-n.z*s*slope,n.x*s*slope+n.z*c);
    }
    float k=2.778*amount;
    if(k<.0003)return;
    float pivot=-1.5707963*amount;
    float theta=pivot+k*p.y;
    sincos(theta,s,c);
    float startSin,startCos;
    sincos(pivot,startSin,startCos);
    float y=(s-startSin)/k-p.z*s;
    float z=(startCos-c)/k+p.z*c;
    float inside=1-p.z*k;
    n.y/=max(.12,inside);
    n.yz=float2(n.y*c-n.z*s,n.y*s+n.z*c);
    p.yz=float2(y+.072*amount,z);
}

void TurnPaper(inout float4 vertex,inout float3 normal)
{
    float3 p=mul(_FromWorld,mul(unity_ObjectToWorld,vertex)).xyz;
    float3 n=mul(UnityObjectToWorldNormal(normal),(float3x3)_ToWorld);
    float x=p.x;
    float curl=_Arc.x;
    float k=_Arc.y;
    float flap=_Arc.z;
    float depthFactor=_Arc.w;
    float ear=max(0,p.y-1.12);
    float wave=x*ear*flap;
    float angle=k*x;
    float s,c;
    sincos(angle,s,c);
    float inverseRadius=1/max(.0001,k);
    float nearZero=step(k,.0002);
    float xr=lerp(s*inverseRadius,x,nearZero);
    // (1-cos(angle))/k rewritten around the half-angle.
    float chord=sin(angle*.5);
    float zr=2*chord*chord*inverseRadius;
    float travel=1-p.z*k;
    float3 dx=float3(c*travel,1.002*x*curl+ear*flap*.13,s*travel+ear*flap*.119*depthFactor);
    float tilt=step(1.12,p.y)*x*flap;
    float3 dy=float3(0,1+tilt*.13,tilt*.119*depthFactor);
    float3 dz=float3(-s,0,c);
    n=n.x*cross(dy,dz)+n.y*cross(dz,dx)+n.z*cross(dx,dy);
    p=float3(xr-s*p.z,p.y+.501*x*x*curl+wave*.13,zr+c*p.z+.119*wave*depthFactor);
    if(_Coil>0)WindScroll(p,n);
    vertex=mul(unity_WorldToObject,mul(_ToWorld,float4(p,1)));
    normal=normalize(mul(mul(n,(float3x3)_FromWorld),(float3x3)unity_ObjectToWorld));
}
