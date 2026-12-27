// Air genangan dan kolam: riak dari dua gelombang, pantulan langit, dan riak tetes saat hujan.
Shader "RWB/Air"{
Properties{_BaseColor("Warna",Color)=(.24,.27,.22,.86) _Riak("Riak",Range(0,1))=.35 _Skala("Skala",Float)=1}
SubShader{Tags{"RenderPipeline"="UniversalPipeline" "RenderType"="Transparent" "Queue"="Transparent-10"}
Pass{Name "Air" Tags{"LightMode"="UniversalForward"} Blend SrcAlpha OneMinusSrcAlpha ZWrite Off Cull Off
HLSLPROGRAM
#pragma target 3.5
#pragma vertex V
#pragma fragment F
#pragma multi_compile _ _MAIN_LIGHT_SHADOWS _MAIN_LIGHT_SHADOWS_CASCADE
#pragma multi_compile_fragment _ _REFLECTION_PROBE_ATLAS
#pragma multi_compile _ _CLUSTER_LIGHT_LOOP
#include_with_pragmas "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Fog.hlsl"
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Lighting.hlsl"
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DeclareDepthTexture.hlsl"
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DeclareOpaqueTexture.hlsl"
CBUFFER_START(UnityPerMaterial) half4 _BaseColor;half _Riak;float _Skala; CBUFFER_END
half _Basah,_Cermin; // _Cermin = 1 selama banjir: gambar layar tersedia untuk dipantulkan
struct A{float4 h:SV_POSITION;float3 p:TEXCOORD0;half4 k:TEXCOORD1;};
A V(float3 p:POSITION,half4 w:COLOR){A o;o.p=TransformObjectToWorld(p);o.h=TransformWorldToHClip(o.p);o.k=half4(ComputeFogFactor(o.h.z),w.a,(w.rg*2-1)*(1-w.b));return o;}
// noise nilai beserta kemiringannya (x = nilai, yz = turunan)
float3 ns(float2 p){float2 i=floor(p),f=frac(p),u=f*f*(3-2*f),e=6*f*(1-f);float4 h=frac(sin(float4(dot(i,float2(127.1,311.7)),dot(i+float2(1,0),float2(127.1,311.7)),dot(i+float2(0,1),float2(127.1,311.7)),dot(i+1,float2(127.1,311.7))))*43758.5);float a=h.x,b=h.y-h.x,c=h.z-h.x,d=h.x-h.y-h.z+h.w;return float3(a+b*u.x+c*u.y+d*u.x*u.y,e*(float2(b,c)+d*u.yx));}
// Arus: riak hanyut searah aliran. Dua lapis bergantian supaya tidak pernah terlihat meregang atau melompat.
float3 arus(float2 p,float2 f){float a=frac(_Time.y*.28),b=frac(a+.5);float3 x=ns(p*.9-f*a*2.4)*float3(.6,.54,.54)+ns(p*2.6-f*a*6.6)*float3(.4,.8,.8),y=ns(p*.9+17-f*b*2.4)*float3(.6,.54,.54)+ns(p*2.6+9-f*b*6.6)*float3(.4,.8,.8);return lerp(x,y,abs(a*2-1));}
float2 ac(float2 p){p=frac(p*float2(.1031,.1030)+.17);p+=dot(p,p.yx+33.33);return frac((p.xx+p.yx)*p.xy);}
half2 tetes(float2 p){half2 r=0;for(int k=0;k<2;k++){float2 q=p*(k?1.7:1.1)+k*7.3,c=floor(q),f=frac(q)-.5;float2 h=ac(c+k*17.);float t=frac(_Time.y*.9+h.x);f-=(h-.5)*.5;float d=length(f),w=sin((d-t*.45)*46.)*exp(-abs(d-t*.45)*22.)*(1-t);r+=f/max(d,.02)*w;}return r;}
float jauhDi(float2 u){return LinearEyeDepth(SAMPLE_TEXTURE2D_X_LOD(_CameraDepthTexture,sampler_PointClamp,u,0).r,_ZBufferParams);}
float3 keLayar(float3 p){float4 h=TransformWorldToHClip(p);return float3(float2(h.x,h.y*_ProjectionParams.x)/max(h.w,.01)*.5+.5,h.w);}
// Pantulan gedung dan orang: telusuri arah pantul di gambar layar, langkahnya makin panjang. a = seberapa yakin.
half4 cermin(float3 p,float3 R,float acak){float s=.22,a=0,b=s*(.4+.6*acak);[loop]for(int k=0;k<15;k++){float3 q=keLayar(p+R*b);if(any(abs(q.xy-.5)>.5)||q.z<.05)return 0;float d=jauhDi(q.xy);
  if(q.z>d&&q.z-d<s*1.5+.35){[loop]for(int n=0;n<4;n++){float m=(a+b)*.5;q=keLayar(p+R*m);if(q.z>jauhDi(q.xy))b=m;else a=m;}q=keLayar(p+R*b);half2 e=saturate((.5-abs(q.xy-.5))*9);return half4(SAMPLE_TEXTURE2D_X_LOD(_CameraOpaqueTexture,sampler_LinearClamp,q.xy,0).rgb,e.x*e.y);}
  a=b;s*=1.36;b+=s;}return 0;}
half4 F(A i):SV_Target{float2 u=i.p.xz*_Skala;float t=_Time.y;half2 g=half2(cos(u.x*1.7+u.y*.6+t*1.1)*.5+cos(u.x*.7-u.y*2.3+t*.8)*.5,cos(u.y*1.9-u.x*.5+t*.9)*.5+cos(u.y*.8+u.x*2.1+t*1.3)*.5)*.035*_Riak;
 g+=tetes(i.p.xz*1.6)*.35*_Basah;half ds=0,bh=0,lp=.5;if(dot(i.k.zw,i.k.zw)>.02){half jh=saturate(1-(i.h.w-6)/46);float3 s0=arus(i.p.xz,i.k.zw);g+=s0.yz*(.045+.10*jh);ds=1;lp=s0.x;bh=smoothstep(.70,.86,s0.x)*jh;}half3 N=normalize(half3(g.x,1,g.y)),V=GetWorldSpaceNormalizeViewDir(i.p);half f=.03+.97*pow(1-saturate(dot(N,V)),5);
 Light L=GetMainLight(TransformWorldToShadowCoord(i.p));half3 R=reflect(-V,N);float2 su=GetNormalizedScreenSpaceUV(i.h);half3 e=GlossyEnvironmentReflection(R,i.p,.05h,1.h,su);
 if(_Cermin>.5){half3 Rc=normalize(half3(R.x,max(R.y,.03),R.z));half4 ce=cermin(i.p,Rc,frac(52.9829*frac(dot(i.h.xy,float2(.06711056,.00583715)))));e=lerp(e,ce.rgb,ce.a);}
 half3 H=normalize(L.direction+V);half sp=pow(saturate(dot(N,H)),320)*3;half3 am=SampleSH(half3(0,1,0));
 float z=LinearEyeDepth(SampleSceneDepth(su),_ZBufferParams)-LinearEyeDepth(i.h.z,_ZBufferParams);half tepi=saturate(z*7);
 half3 lumpur=lerp(_BaseColor.rgb,lerp(half3(.34,.235,.135),half3(.50,.365,.225),lp),ds);f=lerp(f,f*.86+.05,ds); // air banjir berwarna tanah
 half3 c=lumpur*(am+L.color*L.shadowAttenuation*saturate(L.direction.y)*.6);c=lerp(c,e,f)+L.color*L.shadowAttenuation*sp;c+=(1-tepi)*tepi*.35*am;c=lerp(c,half3(.50,.41,.29)*(am+L.color*.25),ds*bh*.30);
 return half4(MixFog(c,InitializeInputDataFog(float4(i.p,1),i.k.x)),saturate(lerp(_BaseColor.a*.55,_BaseColor.a,saturate(z*3))+f*.6)*smoothstep(0,.25,tepi)*i.k.y);}
ENDHLSL}}}
