// Shader utama semua model. Warna simpul: rgb = warna bahan, a = kehalusan. Tanpa _TEKSTUR, uv = (logam, nyala).
Shader "RWB/Lit"{
Properties{[MainTexture]_BaseMap("Gambar",2D)="white"{} [MainColor]_BaseColor("Warna",Color)=(1,1,1,1) _Tenun("Tenunan (normal, a = tinggi)",2D)="bump"{} _KuatTenun("Kuat tenunan",Range(0,2))=1 _Cutoff("Batas potong",Range(0,1))=.5
 _Nyala("Nyala gambar",Float)=0 _Goyang("Goyang angin",Float)=0 _Jepit("Jepit uv",Float)=0 _Kilap("Kilap tambahan",Range(-1,1))=0 _Permukaan("Kena hujan",Range(0,1))=1 _Hadap("Menghadap kamera",Float)=0 _Acak("Warna kaca acak",Float)=0
 [NoScaleOffset]_PetaCahaya("Cahaya matang dari Blender",2D)="gray"{}
 [Enum(UnityEngine.Rendering.CullMode)]_Cull("Sisi",Float)=2 [HideInInspector]_SrcBlend("",Float)=1 [HideInInspector]_DstBlend("",Float)=0 [HideInInspector]_ZWrite("",Float)=1}
SubShader{Tags{"RenderPipeline"="UniversalPipeline" "RenderType"="Opaque" "UniversalMaterialType"="Lit"}
HLSLINCLUDE
#pragma target 4.5
#pragma shader_feature_local _TEKSTUR
#pragma shader_feature_local _ALPHATEST_ON
#pragma shader_feature_local _SALIN
#include "RWBInti.hlsl"
ENDHLSL
Pass{Name "ForwardLit" Tags{"LightMode"="UniversalForward"} Blend[_SrcBlend][_DstBlend],One OneMinusSrcAlpha ZWrite[_ZWrite] Cull[_Cull]
HLSLPROGRAM
#pragma vertex V
#pragma fragment F
#pragma shader_feature_local_fragment _ _KAIN _KULIT _RAMBUT
#pragma shader_feature_local_fragment _BENING
#pragma shader_feature_local _PETACAHAYA
#pragma multi_compile _ _MAIN_LIGHT_SHADOWS _MAIN_LIGHT_SHADOWS_CASCADE
#pragma multi_compile _ _ADDITIONAL_LIGHTS
#pragma multi_compile_fragment _ _ADDITIONAL_LIGHT_SHADOWS
#pragma multi_compile_fragment _ _SHADOWS_SOFT _SHADOWS_SOFT_LOW _SHADOWS_SOFT_MEDIUM _SHADOWS_SOFT_HIGH
#pragma multi_compile_fragment _ _SCREEN_SPACE_OCCLUSION
#pragma multi_compile_fragment _ _REFLECTION_PROBE_BLENDING
#pragma multi_compile_fragment _ _REFLECTION_PROBE_BOX_PROJECTION
#pragma multi_compile_fragment _ _REFLECTION_PROBE_ATLAS
#pragma multi_compile _ _CLUSTER_LIGHT_LOOP
#pragma multi_compile _ LIGHTMAP_ON
#pragma multi_compile _ DIRLIGHTMAP_COMBINED
#include_with_pragmas "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Fog.hlsl"
struct Antar{float4 h:SV_POSITION;float3 p:TEXCOORD0;half3 n:TEXCOORD1;half4 c:COLOR;float4 uv:TEXCOORD2;half3 t:TEXCOORD3;DECLARE_LIGHTMAP_OR_SH(lm,sh,4);half kabut:TEXCOORD5;float2 pc:TEXCOORD6;};
TEXTURE2D(_PetaCahaya);SAMPLER(sampler_PetaCahaya);half _Redup; // _Redup: 0 = listrik menyala, 1 = padam
Antar V(Masuk i){Antar o=(Antar)0;
#ifndef _SALIN
 UNITY_SETUP_INSTANCE_ID(i);
#endif
 Titik v=Susun(i);o.h=KeLayar(v.p,i.uv);o.p=v.p;o.n=v.n;o.c=v.c;o.t=v.t;o.uv=float4(i.uv,i.uk);
 OUTPUT_LIGHTMAP_UV(i.lm,unity_LightmapST,o.lm);OUTPUT_SH(v.n,o.sh);o.kabut=ComputeFogFactor(o.h.z);o.pc=i.lm;return o;}
half3 Tegak(half3 n,float3 p,float2 u,half3 m){ // kerangka singgung dari turunan layar
 float3 a=ddx(p),b=ddy(p);float2 c=ddx(u),d=ddy(u);float3 q=cross(b,n),r=cross(n,a);float3 T=q*c.x+r*d.x,B=q*c.y+r*d.y;float s=rsqrt(max(max(dot(T,T),dot(B,B)),1e-20));return normalize(T*s*m.x+B*s*m.y+n*m.z);}
float ns(float2 p){float2 i=floor(p),f=frac(p);f=f*f*(3-2*f);float4 h=frac(sin(float4(dot(i,float2(127.1,311.7)),dot(i+float2(1,0),float2(127.1,311.7)),dot(i+float2(0,1),float2(127.1,311.7)),dot(i+1,float2(127.1,311.7))))*43758.5);return lerp(lerp(h.x,h.y,f.x),lerp(h.z,h.w,f.x),f.y);}
half4 F(Antar i,bool depan:SV_IsFrontFace):SV_Target{
 half4 g=Gambar(i.uv.xy);
#ifdef _ALPHATEST_ON
 clip(g.a*_BaseColor.a-_Cutoff);
#endif
 half3 N=SafeNormalize(i.n);
#ifndef _RAMBUT
 if(_Goyang+_Hadap<.01)N=depan?N:-N; // daun memakai arah normal tajuk, jangan dibalik
#endif
 half3 V=GetWorldSpaceNormalizeViewDir(i.p);SurfaceData s=(SurfaceData)0;s.albedo=g.rgb*i.c.rgb*_BaseColor.rgb;s.smoothness=saturate(i.c.a+_Kilap);s.occlusion=1;s.alpha=_BaseColor.a;s.normalTS=half3(0,0,1);
#ifdef _TEKSTUR
 s.emission=s.albedo*_Nyala;
#else
 s.metallic=saturate(i.uv.x);s.emission=s.albedo*max(0,i.uv.y);
#endif
#ifdef _KAIN
 half4 m=SAMPLE_TEXTURE2D(_Tenun,sampler_Tenun,i.uv.zw);m.xy=(m.xy*2-1)*_KuatTenun;N=Tegak(N,i.p,i.uv.zw,half3(m.xy,m.z*2-1));s.albedo*=lerp(1,.72+m.a*.56,saturate(_KuatTenun));
#endif
#if defined(_TEKSTUR)&&!defined(_PETACAHAYA)&&!defined(_KAIN)&&!defined(_KULIT)&&!defined(_RAMBUT)&&!defined(_ALPHATEST_ON)&&!defined(_SALIN)
 // Permukaan luar: nat dan butiran timbul dibaca dari terang-gelap gambarnya, warnanya tidak rata, dan kaki dinding kusam oleh cipratan.
 // Lebar gambar di dunia (meter) menahan efek ini di benda kecil; pada iris 2 cm arah permukaannya kacau dan mata jadi putih.
 float3 ax=ddx(i.p),ay=ddy(i.p);float2 ux=ddx(i.uv.xy),uy=ddy(i.uv.xy);half lebar=sqrt((dot(ax,ax)+dot(ay,ay))/max(dot(ux,ux)+dot(uy,uy),1e-12));
 half jd=saturate(1-(i.h.w-3)/34)*smoothstep(.25,.7,lebar);if(jd>0){half tg=Luminance(g.rgb);float3 r1=cross(ay,N),r2=cross(N,ax);float dt=dot(ax,r1);N=normalize(abs(dt)*N-lerp(.010,.035,saturate(abs(N.y)*2))*jd*sign(dt)*(ddx(tg)*r1+ddy(tg)*r2));}
 {half nd=ns(i.p.xz*.13+i.p.y*.21)*.6+ns(i.p.xz*.71+i.p.y*.53)*.4;s.albedo*=.80+.36*nd;if(abs(N.y)<.3)s.albedo*=lerp(half3(.66,.62,.56),half3(1,1,1),smoothstep(.02,.75,i.p.y+nd*.5-.2));}
#endif
 half basah=_Basah*_Permukaan*smoothstep(-.1,.75,N.y);s.albedo*=1-.42*basah;s.smoothness=lerp(s.smoothness,max(s.smoothness,.82h),basah*.85);
#if !defined(_KAIN)&&!defined(_KULIT)&&!defined(_RAMBUT)&&!defined(_SALIN)
 if(basah>.5&&i.n.y>.96){half bc=smoothstep(.50,.62,ns(i.p.xz*.42+4)*.7+ns(i.p.xz*1.3)*.3)*basah;N=normalize(lerp(N,half3(0,1,0),bc));s.smoothness=lerp(s.smoothness,.965h,bc);s.albedo*=1-.45*bc;} // becek di cekungan
#endif
#ifdef _RAMBUT
 s.smoothness=.18;s.albedo*=1.25; // kilau rambut dihitung sendiri di bawah, searah helai
#endif
 InputData d=(InputData)0;d.positionWS=i.p;d.positionCS=i.h;d.normalWS=N;d.viewDirectionWS=V;d.shadowCoord=TransformWorldToShadowCoord(i.p);d.fogCoord=InitializeInputDataFog(float4(i.p,1),i.kabut);d.normalizedScreenSpaceUV=GetNormalizedScreenSpaceUV(i.h);
 d.bakedGI=SAMPLE_GI(i.lm,i.sh,N);d.shadowMask=1;
#ifdef _PETACAHAYA
 // Ruang dalam: semua lampu sudah matang di peta cahaya; lampu utama hanya dipakai untuk bayangan tokoh.
 half3 pc=SAMPLE_TEXTURE2D(_PetaCahaya,sampler_PetaCahaya,i.pc).rgb;pc/=1+max(0,Luminance(pc)-.62)*.62;pc*=lerp(half3(1,1,1),half3(.16,.20,.30),_Redup);s.emission*=1-_Redup*.96;
 half gelap=lerp(1,MainLightRealtimeShadow(d.shadowCoord),.42*saturate(N.y*1.5+.25));BRDFData bd;half al=1;InitializeBRDFData(s.albedo,s.metallic,half3(0,0,0),s.smoothness,al,bd);
 AmbientOcclusionFactor ao=GetScreenSpaceAmbientOcclusion(d.normalizedScreenSpaceUV);half3 pj=GlobalIllumination(bd,bd,0,half3(0,0,0),1,d.positionWS,N,V,d.normalizedScreenSpaceUV);
 half4 w=half4(bd.diffuse*pc*gelap*ao.indirectAmbientOcclusion+pj*saturate(Luminance(pc)*2.2+.06)*gelap+s.emission,s.alpha);
#if defined(_ADDITIONAL_LIGHTS)
 InputData inputData=d;uint nL=GetAdditionalLightsCount(); // nama "inputData" dipakai makro LIGHT_LOOP
 LIGHT_LOOP_BEGIN(nL) Light La=GetAdditionalLight(lightIndex,d.positionWS,half4(1,1,1,1));w.rgb+=LightingPhysicallyBased(bd,La,N,V);LIGHT_LOOP_END
#endif
#else
 bool daun=_Goyang+_Hadap>.01;half nv=dot(N,V);if(daun)s.smoothness*=saturate(nv*2);
 half4 w=UniversalFragmentPBR(d,s);
#endif
#if defined(_KULIT)||defined(_RAMBUT)||defined(_KAIN)
 Light L=GetMainLight(d.shadowCoord);half nl=dot(N,L.direction),at=L.shadowAttenuation*L.distanceAttenuation;half3 cl=L.color*at;
 half tepi=pow(1-saturate(dot(N,V)),3.5);w.rgb+=s.albedo*tepi*(d.bakedGI*.9+cl*.25*saturate(nl+.4));
#endif
#ifdef _KULIT
 half bl=saturate((nl+.45)/1.45);w.rgb+=s.albedo*half3(.85,.30,.18)*cl*max(0,bl*bl-saturate(nl))*.75;
#endif
#ifdef _RAMBUT
 half3 T=normalize(i.t);half3 H=normalize(L.direction+V);half a1=dot(normalize(T+N*.10),H),a2=dot(normalize(T-N*.16),H);
 half k1=pow(sqrt(saturate(1-a1*a1)),110),k2=pow(sqrt(saturate(1-a2*a2)),34),dp=saturate(nl*.7+.45);
 w.rgb+=cl*dp*(k1*(s.albedo*1.6+.035)+k2*s.albedo*1.9);w.rgb+=d.bakedGI*pow(sqrt(saturate(1-pow(dot(T,normalize(V+half3(0,1,0))),2))),40)*(.006+s.albedo*1.1);
#endif
#ifndef _PETACAHAYA
 if(_Acak>.5)w.rgb+=GlossyEnvironmentReflection(reflect(-V,N),i.p,.06,1,d.normalizedScreenSpaceUV)*(.13+.55*pow(1-saturate(nv),4)); // kaca jendela memantulkan langit
 if(daun){Light L2=GetMainLight(d.shadowCoord);half tb=saturate(.45-nv)*(.6+.8*pow(saturate(dot(-V,L2.direction)),3));w.rgb+=s.albedo*half3(1.15,1.25,.42)*L2.color*tb*(.35+.65*L2.shadowAttenuation)*.62;} // daun tembus cahaya
#endif
 w.rgb=MixFog(w.rgb,d.fogCoord);
#ifdef _BENING
 half fr=pow(1-saturate(dot(N,V)),4);w.a=saturate(_BaseColor.a+fr*.55);
#else
 w.a=1;
#endif
 return w;}
ENDHLSL}
Pass{Name "ShadowCaster" Tags{"LightMode"="ShadowCaster"} ZWrite On ColorMask 0 Cull[_Cull]
HLSLPROGRAM
#pragma vertex V
#pragma fragment F
#pragma multi_compile_vertex _ _CASTING_PUNCTUAL_LIGHT_SHADOW
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Shadows.hlsl"
float3 _LightDirection,_LightPosition;
struct Antar{float4 h:SV_POSITION;float2 uv:TEXCOORD0;};
Antar V(Masuk i){Antar o;
#ifndef _SALIN
 UNITY_SETUP_INSTANCE_ID(i);
#endif
 Titik v=Susun(i);
#if _CASTING_PUNCTUAL_LIGHT_SHADOW
 float3 l=normalize(_LightPosition-v.p);
#else
 float3 l=_LightDirection;
#endif
 o.h=ApplyShadowClamping(TransformWorldToHClip(ApplyShadowBias(v.p,v.n,l)));o.uv=i.uv;return o;}
half4 F(Antar i):SV_Target{Potong(i.uv);return 0;}
ENDHLSL}
Pass{Name "DepthOnly" Tags{"LightMode"="DepthOnly"} ZWrite On ColorMask R Cull[_Cull]
HLSLPROGRAM
#pragma vertex V
#pragma fragment F
struct Antar{float4 h:SV_POSITION;float2 uv:TEXCOORD0;};
Antar V(Masuk i){Antar o;
#ifndef _SALIN
 UNITY_SETUP_INSTANCE_ID(i);
#endif
 o.h=KeLayar(Susun(i).p,i.uv);o.uv=i.uv;return o;}
half F(Antar i):SV_Target{Potong(i.uv);return i.h.z;}
ENDHLSL}
Pass{Name "DepthNormals" Tags{"LightMode"="DepthNormals"} ZWrite On Cull[_Cull]
HLSLPROGRAM
#pragma vertex V
#pragma fragment F
struct Antar{float4 h:SV_POSITION;float2 uv:TEXCOORD0;half3 n:TEXCOORD1;};
Antar V(Masuk i){Antar o;
#ifndef _SALIN
 UNITY_SETUP_INSTANCE_ID(i);
#endif
 Titik v=Susun(i);o.h=KeLayar(v.p,i.uv);o.uv=i.uv;o.n=v.n;return o;}
half4 F(Antar i,bool depan:SV_IsFrontFace):SV_Target{Potong(i.uv);half3 n=normalize(i.n);return half4(depan?n:-n,0);}
ENDHLSL}
Pass{Name "Meta" Tags{"LightMode"="Meta"} Cull Off
HLSLPROGRAM
#pragma vertex V
#pragma fragment F
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/MetaInput.hlsl"
struct A2{float4 p:POSITION;half4 c:COLOR;float2 uv:TEXCOORD0;float2 lm:TEXCOORD1;float2 l2:TEXCOORD2;};
struct Antar{float4 h:SV_POSITION;float2 uv:TEXCOORD0;half4 c:COLOR;};
Antar V(A2 i){Antar o;o.h=UnityMetaVertexPosition(i.p.xyz,i.lm,i.l2);o.uv=i.uv;o.c=half4(KeLinear(i.c.rgb),i.c.a);return o;}
half4 F(Antar i):SV_Target{half4 g=Gambar(i.uv);
#ifdef _ALPHATEST_ON
 clip(g.a-_Cutoff);
#endif
 UnityMetaInput m=(UnityMetaInput)0;m.Albedo=g.rgb*i.c.rgb*_BaseColor.rgb;
#ifdef _TEKSTUR
 m.Emission=m.Albedo*_Nyala;
#else
 m.Emission=m.Albedo*max(0,i.uv.y);
#endif
 return UnityMetaFragment(m);}
ENDHLSL}
}}
