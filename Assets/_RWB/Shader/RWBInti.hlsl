#ifndef RWB_INTI
#define RWB_INTI
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Lighting.hlsl"
TEXTURE2D(_BaseMap); SAMPLER(sampler_BaseMap);
TEXTURE2D(_Tenun); SAMPLER(sampler_Tenun);
CBUFFER_START(UnityPerMaterial)
float4 _BaseMap_ST; half4 _BaseColor; half _Cutoff,_Nyala,_Goyang,_Jepit,_KuatTenun,_Kilap,_Permukaan,_Hadap,_Acak;
CBUFFER_END
half _Basah; float4 _Angin;                 // global: hujan 0..1, angin (arah xz, kuat, -)
#ifdef _SALIN
struct Salin{float3 p;float a;float3 s;uint w;};
StructuredBuffer<Salin> _DataSalin; StructuredBuffer<uint> _UrutSalin; int _Awal;
#endif
struct Masuk{float3 p:POSITION;half3 n:NORMAL;half4 t:TANGENT;half4 c:COLOR;float2 uv:TEXCOORD0;float2 lm:TEXCOORD1;float2 uk:TEXCOORD2;
#ifdef _SALIN
uint id:SV_InstanceID;
#else
UNITY_VERTEX_INPUT_INSTANCE_ID
#endif
};
half3 KeLinear(half3 c){return c*(c*(c*0.305306011h+0.682171111h)+0.012522878h);}
struct Titik{float3 p;half3 n;half3 t;half4 c;};
Titik Susun(Masuk i){Titik o;o.c=half4(KeLinear(i.c.rgb),i.c.a);
#ifdef _SALIN
 Salin s=_DataSalin[_UrutSalin[_Awal+i.id]];float sn,cs;sincos(s.a,sn,cs);float3 q=i.p*s.s;o.p=float3(cs*q.x+sn*q.z,q.y,cs*q.z-sn*q.x)+s.p;
 float3 m=i.n/max(s.s,1e-3);o.n=SafeNormalize(float3(cs*m.x+sn*m.z,m.y,cs*m.z-sn*m.x));o.t=half3(1,0,0);

#ifndef _TEKSTUR
 if(i.uv.y>-.5) // nyala -1: bagian yang tidak ikut warna butir (ban, jok, lampu motor)
#endif
 o.c.rgb*=KeLinear(half3(s.w&255,(s.w>>8)&255,(s.w>>16)&255)/255.h)*2;
 float gy=q.y;
 if(_Hadap>.5){ // pohon jauh: satu bidang yang menghadap kamera, juga dari atas; berputar di tengah tajuk. Pengali warna diukur dengan AgentScripts/Rincian.cs supaya sama terang dengan pohon dekat
  float t=s.s.y*.52;float3 z=_WorldSpaceCameraPos-s.p-float3(0,t,0);z=normalize(z+float3(1e-4,0,0));float3 x=normalize(float3(-z.z,0,z.x)),y=cross(z,x);y*=y.y<0?-1:1;
  o.p=s.p+float3(0,t,0)+x*q.x+y*(q.y-t);o.n=normalize(z*.55+x*i.p.x*.55+float3(0,.75,0));o.c.rgb*=lerp(.87,1.5,saturate(z.y*2.8));}
 if(_Acak>.5){float h=frac(sin(dot(floor(s.p*7.3),float3(12.9898,78.233,37.719)))*43758.5453);o.c.rgb=h>.86?half3(.584,.533,.413):h>.7?half3(.153,.242,.283):h>.35?half3(.050,.089,.109):half3(.025,.042,.054);}
#else
 o.p=TransformObjectToWorld(i.p);o.n=TransformObjectToWorldNormal(i.n);o.t=TransformObjectToWorldDir(i.t.xyz);float gy=i.p.y;
#endif
 if(_Goyang>0){float k=(_Goyang>5?saturate(gy*5)*.055:_Goyang*saturate((gy-.6)/5.))*(.35+_Angin.z);float3 f=o.p*.35;float w=sin(_Time.y*1.3+f.x+f.z)*.6+sin(_Time.y*2.7+f.x*2.3-f.z*1.7+f.y)*.25;o.p.xz+=(_Angin.xy*(.5+w)+float2(w,sin(_Time.y*1.7+f.z*2.1))*.25)*k;}
 return o;}
/// Letak di layar. Putih mata (uv.x = -1, ditandai ImporRWB) kedalamannya mundur 4 mm: saat mata melirik, iris bisa sedikit tenggelam ke bola mata dan dulu hilang di baliknya.
float4 KeLayar(float3 p,float2 uv){float4 h=TransformWorldToHClip(p);
#ifndef _TEKSTUR
 if(uv.x<-.5){float4 k=TransformWorldToHClip(p+normalize(p-GetCameraPositionWS())*.004);h.z=k.z/k.w*h.w;}
#endif
 return h;}
half4 Gambar(float2 uv){
#ifdef _TEKSTUR
 if(_Jepit>.5)uv=saturate(uv);return SAMPLE_TEXTURE2D(_BaseMap,sampler_BaseMap,uv*_BaseMap_ST.xy+_BaseMap_ST.zw);
#else
 return 1;
#endif
}
void Potong(float2 uv){
#ifdef _ALPHATEST_ON
 clip(Gambar(uv).a*_BaseColor.a-_Cutoff);
#endif
}
#endif
