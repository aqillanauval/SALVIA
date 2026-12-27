Shader "RWB/Langit"{
Properties{_Tex("Panorama",2D)="white"{} _Terang("Terang",Float)=1 _Mendung("Mendung",Range(0,1))=0 _WarnaMendung("Warna mendung",Color)=(.50,.55,.60,1) _Malam("Gelap",Range(0,1))=0 [NoScaleOffset]_Bawah("Kampus dari halaman",2D)="black"{} [NoScaleOffset]_Atas("Kampus dari lantai 4",2D)="black"{} _Kampus("Pakai kampus, putar, tinggi, -",Vector)=(0,0,0,0) _Senja("Senja",Range(0,1))=0 _Surya("Arah matahari",Vector)=(0,0,1,0)}
SubShader{Tags{"Queue"="Background" "RenderType"="Background" "PreviewType"="Skybox"} Cull Off ZWrite Off
Pass{HLSLPROGRAM
#pragma vertex V
#pragma fragment F
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
TEXTURE2D(_Tex);SAMPLER(sampler_Tex);TEXTURE2D(_Bawah);TEXTURE2D(_Atas);SAMPLER(sampler_Bawah);
CBUFFER_START(UnityPerMaterial) half4 _WarnaMendung;float4 _Kampus,_Surya;float _Terang,_Mendung,_Malam,_Senja; CBUFFER_END
float _Kilat;float4 _Petir; // global: terang kilat 0..1; arah (radian), benih, ada batangnya
struct A{float4 h:SV_POSITION;float3 d:TEXCOORD0;};
A V(float3 p:POSITION){A o;o.h=TransformObjectToHClip(p);o.d=p;return o;}
float ns(float2 p){float2 i=floor(p),f=frac(p);f=f*f*(3-2*f);float4 h=frac(sin(float4(dot(i,float2(127.1,311.7)),dot(i+float2(1,0),float2(127.1,311.7)),dot(i+float2(0,1),float2(127.1,311.7)),dot(i+1,float2(127.1,311.7))))*43758.5);return lerp(lerp(h.x,h.y,f.x),lerp(h.z,h.w,f.x),f.y);}
half4 F(A i):SV_Target{float3 d=normalize(i.d);float2 u=float2(atan2(d.x,-d.z)/6.2831853+.5,asin(clamp(d.y,-1,1))/3.14159265+.5);half3 c=SAMPLE_TEXTURE2D_LOD(_Tex,sampler_Tex,u,0).rgb;
 if(_Senja>0){ // langit senja: kuning di cakrawala, jingga, merah muda, lalu ungu; matahari rendah dan awan tipis yang tersinari dari bawah
  float h=saturate(d.y),cs=dot(d,_Surya.xyz),dekat=pow(saturate(cs*.5+.5),4);half3 s=lerp(half3(1.10,.60,.20),half3(1.02,.27,.13),smoothstep(0,.15,h));s=lerp(s,half3(.80,.27,.34),smoothstep(.10,.40,h));s=lerp(s,half3(.36,.22,.48),smoothstep(.34,.95,h));s*=lerp(.78,1.12,dekat);
  float2 w=d.xz/max(h+.10,.07);w=float2(w.x*.55+w.y*.2,w.y*1.5)+_Time.y*.004;float a2=ns(w)*.55+ns(w*2.3+7)*.3+ns(w*5.1+2)*.15;s=lerp(s,lerp(half3(.40,.12,.27),half3(1.35,.52,.22),dekat),smoothstep(.50,.74,a2)*smoothstep(.02,.12,h)*.72);
  s+=half3(1,.42,.12)*pow(saturate(cs),18)*.55+half3(1.2,.7,.3)*pow(saturate(cs),160)*.6;s=lerp(s,half3(2.6,1.9,.95),smoothstep(.9988,.9993,cs));c=lerp(c,s,_Senja);}
 float2 q=d.xz/max(d.y+.12,.08)*1.4+_Time.y*.012;float a=ns(q)*.5+ns(q*2.1+3)*.3+ns(q*4.3+9)*.2;half3 m=_WarnaMendung.rgb*lerp(1.12,.72+.5*a,saturate(d.y*3));m=lerp(m,m*.62,saturate(-d.y*4));
 if(_Kilat>0){ // awan menyala dari dalam, dan batang petir yang patah-patah menyambar ke cakrawala
  float ar=atan2(d.x,d.z)-_Petir.x;ar-=6.2831853*round(ar/6.2831853);float el=max(d.y,0);m+=half3(.50,.60,.85)*_Kilat*(.25+1.1*a*a)*(.35+.9*exp(-ar*ar*1.6));
  float b=_Petir.y,x=(ns(float2(el*5+b,1.7))-.5)*.42+(ns(float2(el*17+b,5.1))-.5)*.13+(ns(float2(el*60+b,9.3))-.5)*.03,g=.0016/(abs(ar-x)*sqrt(max(1-el*el,.01))+.0009);
  float x2=x+(.42-el)*(.55+.4*ns(float2(b,3)))+(ns(float2(el*31+b,2.2))-.5)*.09;g+=step(el,.42)*step(.16,el)*.0007/(abs(ar-x2)+.0008);m+=half3(.75,.85,1.1)*min(g,2.2)*_Kilat*_Petir.z*smoothstep(.72,.5,el)*step(0,d.y);}
 c=lerp(c,m,_Mendung);
 if(_Kampus.x>.5){ // potret kampus melingkar: -18 sampai 49,5 derajat; alfa = ada benda
  float2 w=float2(frac(atan2(d.x,d.z)/6.2831853+_Kampus.y),(degrees(asin(clamp(d.y,-1,1)))+18)/67.5);
  if(w.y>0&&w.y<1){half4 k=lerp(SAMPLE_TEXTURE2D_LOD(_Bawah,sampler_Bawah,w,0),SAMPLE_TEXTURE2D_LOD(_Atas,sampler_Bawah,w,0),saturate((_WorldSpaceCameraPos.y-_Kampus.z)*.5));c=lerp(c,k.rgb*lerp(1,.62,_Mendung),k.a);}}
 return half4(c*_Terang*(1-.9*_Malam),1);}
ENDHLSL}}}
