// Garis rute yang menyala di halaman awal dan pembuka: menggambar diri sampai _Ujung, garis putusnya berjalan searah, dan tetap samar terlihat di balik pohon.
Shader "RWB/Garis"{
Properties{[HDR]_Warna("Warna",Color)=(.3,1.6,1.4,1) _Ujung("Ujung (m)",Float)=0 _Pudar("Pudar",Range(0,1))=1 _Waktu("Waktu",Float)=0}
SubShader{Tags{"RenderPipeline"="UniversalPipeline" "RenderType"="Transparent" "Queue"="Transparent+20"} Blend SrcAlpha OneMinusSrcAlpha ZWrite Off Cull Off
HLSLINCLUDE
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
CBUFFER_START(UnityPerMaterial) half4 _Warna;float _Ujung,_Pudar,_Waktu; CBUFFER_END
struct A{float4 h:SV_POSITION;float2 u:TEXCOORD0;};
A V(float3 p:POSITION,float2 u:TEXCOORD0){A o;o.h=TransformObjectToHClip(p);o.u=u;return o;}
half4 G(A i,half k){float d=abs(i.u.y);half inti=1-smoothstep(.20,.34,d),sinar=pow(saturate(1-d),2.2);float s=_Ujung-i.u.x;half ada=smoothstep(0,.6,s);half putus=smoothstep(.12,.2,abs(frac(i.u.x/7-_Waktu*.55)-.5));half kepala=exp(-max(s,0)/5);
 half a=saturate(inti*lerp(.55,1,putus)+sinar*.42+kepala*sinar)*ada*_Pudar*k;return half4(lerp(_Warna.rgb,_Warna.rgb*1.5+.5,saturate(kepala+inti*putus*.35)),a*_Warna.a);}
ENDHLSL
Pass{Tags{"LightMode"="SRPDefaultUnlit"} ZTest Greater
HLSLPROGRAM
#pragma vertex V
#pragma fragment F
half4 F(A i):SV_Target{return G(i,.38);}
ENDHLSL}
Pass{Tags{"LightMode"="UniversalForward"} ZTest LEqual
HLSLPROGRAM
#pragma vertex V
#pragma fragment F
half4 F(A i):SV_Target{return G(i,1);}
ENDHLSL}
}}
