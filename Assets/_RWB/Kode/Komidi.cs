using System;using System.Collections.Generic;using System.Linq;using UnityEngine;
namespace RWB{
/// Pulau melayang di halaman Tentang. Isinya melingkar dan bisa diputar dengan tetikus: salvia yang mekar, maket hambatan, benda prinsip, dan angka SDG. Modelnya dari Alat/blender/tentang.py.
public class Komidi:MonoBehaviour{
 public enum Isi{Bunga,Maket,Prinsip,Sdg}
 /// Ukuran yang memantul menuju `mau`; dipakai untuk muncul, membesar saat dipilih, dan mekar.
 class Pegas{public Transform t;public float besar=1,s,v,mau=1;public void Maju(float dt,bool diam){if(diam){s=mau;v=0;}else{v+=((mau-s)*150-v*13)*dt;s+=v*dt;}bool ada=s>.004f||mau>0;if(t.gameObject.activeSelf!=ada)t.gameObject.SetActive(ada);t.localScale=Vector3.one*besar*Mathf.Max(.001f,s);}}
 /// Bidak yang berjalan di maket: `macet` = sejauh mana ia sampai saat lingkungannya menghalangi.
 class Bidak{public Transform t;public Vector3[] jalur;public float macet,u,laju;public int maket;public bool maju;}
 public Action<int> dipilih;public int Pilihan{get;private set;}public int Jumlah=>butir.Count;Isi isi;Transform meja;bool diam;float putar,vPutar,geser,lepas,lahir;readonly List<Transform> butir=new();readonly List<Pegas> pegas=new(),utama=new();readonly List<Pegas>[] halang=new List<Pegas>[3],baik=new List<Pegas>[3];readonly List<Bidak> bidak=new();readonly bool[] beres=new bool[3];Transform motor;
 static Vector3 B(float x,float y,float z)=>new(x,z,y); // sumbu Blender ke Unity
 public static Komidi Buat(Isi isi,Vector3 p,Vector3 arah){var k=new GameObject("Komidi "+isi).AddComponent<Komidi>();arah.y=0;k.transform.SetPositionAndRotation(p,Quaternion.LookRotation(arah));k.Susun(isi);return k;}
 Pegas Taruh(string n,Transform induk,Vector3 p=default,float besar=1,float mau=1){var g=Pustaka.Ini.Benda(n,induk).transform;g.localPosition=p;g.localRotation=Quaternion.identity;var q=new Pegas{t=g,besar=besar,mau=mau};pegas.Add(q);q.Maju(0,diam);return q;}
 void Susun(Isi i){isi=i;diam=Permainan.Ini.setelan.kurangiGerak;lahir=Time.unscaledTime;Taruh("tp_pulau",transform).s=.6f;meja=new GameObject("meja").transform;meja.SetParent(transform,false);
  var l=new GameObject("cahaya").AddComponent<Light>();l.transform.SetParent(transform,false);l.transform.localPosition=new(-3.2f,4.2f,-4.4f);l.type=LightType.Point;l.range=13;l.intensity=34;l.color=new(1,.93f,.84f);l.shadows=LightShadows.None;
  if(i==Isi.Bunga){Taruh("tp_batang",meja);for(int k=0;k<6;k++){var w=new GameObject("lingkar"+k).transform;w.SetParent(meja,false);w.localPosition=new(0,.98f+k*.36f,0);float b=1.18f-k*.11f;Taruh("tp_kuncup",w,default,b);utama.Add(Taruh("tp_kuntum",w,default,b,0));w.gameObject.AddComponent<SphereCollider>().radius=.5f*b;w.gameObject.layer=2;butir.Add(w);}Pilihan=-1;return;}
  int n=i==Isi.Maket?3:4;string[] angka={"4","10","11","13"};for(int k=0;k<n;k++){float a=k*360f/n;var w=new GameObject("butir"+k).transform;w.SetParent(meja,false);w.localRotation=Quaternion.Euler(0,a,0);w.localPosition=w.localRotation*Vector3.back*(i==Isi.Maket?1.25f:1.35f);w.gameObject.layer=2;var c=w.gameObject.AddComponent<BoxCollider>();c.center=new(0,.75f,0);c.size=new(2.1f,1.6f,2.1f);butir.Add(w);utama.Add(new Pegas{t=w,mau=.5f});pegas.Add(utama[k]);
   if(i==Isi.Prinsip)Taruh("tp_nilai"+k,w);
   if(i==Isi.Sdg){Taruh("tp_sdg"+k,w);var A=angka[k].Select(q=>Taruh("h_"+q,w,default,1.12f)).ToArray();float[] L=A.Select(q=>q.t.GetComponentInChildren<MeshFilter>().sharedMesh.bounds.size.x*1.12f+.05f).ToArray();float x=-L.Sum()/2;for(int q=0;q<A.Length;q++){var b=A[q].t.GetComponentInChildren<MeshFilter>().sharedMesh.bounds;A[q].t.localPosition=new(x-b.min.x*1.12f,.12f-b.min.y*1.12f,.22f);x+=L[q];}}
   if(i==Isi.Maket){Taruh("tp_maket"+k,w);halang[k]=new();baik[k]=new();if(k!=0)halang[k].Add(Taruh($"tp_maket{k}a",w));baik[k].Add(Taruh($"tp_maket{k}b",w,default,1,0));}}
  if(i==Isi.Maket){void P(int m,string n0,float besar,float macet,params Vector3[] T){var q=Taruh(n0,butir[m],T[0],besar);bidak.Add(new Bidak{t=q.t,jalur=T,maket=m,macet=macet});}
   P(0,"tp_pionroda",.72f,.17f,B(-.42f,-.62f,.10f),B(-.42f,-.14f,.10f),B(-.42f,-.62f,.10f),B(.05f,-1.18f,.10f),B(.42f,-1.26f,.10f),B(.5f,-1.10f,.10f),B(.5f,.58f,.24f),B(.44f,.80f,.24f),B(.10f,.84f,.24f));
   P(1,"tp_pion0",1,1,B(-.62f,-.12f,.1f),B(.2f,-.1f,.1f),B(.85f,-.62f,.1f));P(1,"tp_pion1",1,1,B(.12f,.30f,.1f),B(.5f,.0f,.1f),B(.98f,-.35f,.1f));P(1,"tp_pion2",1,0,B(-.42f,-.72f,.1f),B(.2f,-.6f,.1f),B(.68f,-.42f,.1f));
   P(2,"tp_pionroda",.72f,.44f,B(-1.12f,0,.124f),B(1.02f,0,.124f));motor=Taruh("tp_motor",butir[2],B(.24f,-.04f,.124f),1.25f).t;foreach(var b in bidak)b.u=b.macet*.5f;}
  Pilih(0);putar=diam?0:-70;}
 /// Titik di dunia untuk label yang menempel pada butir ke-i.
 public Vector3 Titik(int i)=>butir[i].position;
 public void Pilih(int i){Pilihan=i;if(isi==Isi.Bunga){utama[i].mau=1;utama[i].v+=4;return;}for(int k=0;k<utama.Count;k++){utama[k].mau=k==i?1.06f:.5f;}utama[i].v+=2.4f;}
 public bool Mekar(int i)=>isi==Isi.Bunga&&utama[i].mau>0;public int Mekarnya=>utama.Count(u=>u.mau>0);
 public void Rayakan(){for(int k=0;k<utama.Count;k++)utama[k].v+=6;vPutar+=260;}
 /// Memasang atau mencabut perbaikan di maket ke-i.
 public void Ubah(int i,bool y){beres[i]=y;foreach(var h in halang[i])h.mau=y?0:1;foreach(var b in baik[i]){b.mau=y?1:0;if(y)b.v+=3;}}
 public bool Beres(int i)=>beres[i];
 public void Seret(float dx){geser+=dx;lepas=Time.unscaledTime;}
 /// Setelah diseret, butir yang paling depan menjadi pilihan.
 public void Lepas(){if(isi==Isi.Bunga)return;int n=butir.Count;int i=((Mathf.RoundToInt(-(putar)/(360f/n))%n)+n)%n;geser=0;if(i!=Pilihan)dipilih?.Invoke(i);}
 /// Butir di bawah penunjuk tetikus, atau -1. Kotak sentuh butir depan menutupi yang di belakang, jadi yang pusatnya paling dekat dengan penunjuk yang menang.
 public int DiBawah(Ray r)=>Physics.RaycastAll(r,40,1<<2).Select(h=>butir.IndexOf(h.collider.transform)).Where(i=>i>=0).DefaultIfEmpty(-1).OrderBy(i=>i<0?0:Vector3.Cross(r.direction,butir[i].position+Vector3.up*.3f-r.origin).magnitude).First();
 static Vector3 Pada(Vector3[] T,float u,out Vector3 arah){float L=0;for(int i=1;i<T.Length;i++)L+=(T[i]-T[i-1]).magnitude;float s=Mathf.Clamp01(u)*L;for(int i=1;i<T.Length;i++){float l=(T[i]-T[i-1]).magnitude;if(s<=l||i==T.Length-1){arah=T[i]-T[i-1];return Vector3.Lerp(T[i-1],T[i],s/l);}s-=l;}arah=Vector3.back;return T[0];}
 void Update(){float dt=Mathf.Min(Time.unscaledDeltaTime,.033f),t=Time.unscaledTime;foreach(var p in pegas)p.Maju(dt,diam);
  if(isi==Isi.Bunga){vPutar=Mathf.Lerp(vPutar,diam?0:14,1-Mathf.Exp(-1.2f*dt));putar+=vPutar*dt+geser;geser=0;meja.localRotation=diam?Quaternion.Euler(0,putar,0):Quaternion.Euler(Mathf.Sin(t*.8f)*1.6f,putar,Mathf.Sin(t*1.1f)*2.2f);}
  else{float mau=-Pilihan*360f/butir.Count+geser;if(!diam&&t-lepas>.4f)mau+=Mathf.Sin(t*.55f)*7;putar=diam?mau:Mathf.SmoothDampAngle(putar,mau,ref vPutar,geser!=0?.06f:.34f,900,dt);meja.localRotation=Quaternion.Euler(0,putar,0);}
  if(!diam)transform.position+=Vector3.up*(Mathf.Cos(t*.9f)*.055f*dt);
  foreach(var b in bidak){float mau=beres[b.maket]?1:b.macet;if(diam)b.u=mau;else if(t-lahir>.9f&&(b.maket==Pilihan)){float d=mau-b.u;b.laju=Mathf.Lerp(b.laju,Mathf.Clamp(d*3,-.34f,.34f),1-Mathf.Exp(-6*dt));b.u+=b.laju*dt;if(Mathf.Abs(d)>.01f)b.maju=d>0;}var p=Pada(b.jalur,b.u,out var arah);bool jalan=Mathf.Abs(b.laju)>.03f;b.t.localPosition=p+Vector3.up*(jalan&&!diam&&!b.t.name.EndsWith("roda")?Mathf.Abs(Mathf.Sin(t*11))*.05f:0);arah.y=0;if(arah.sqrMagnitude>1e-6f)b.t.localRotation=Quaternion.Slerp(b.t.localRotation,Quaternion.LookRotation(b.maju||diam?-arah:arah),diam?1:1-Mathf.Exp(-8*dt));}
  if(motor){var ke=beres[2]?B(-.02f,-.92f,.116f):B(.24f,-.04f,.124f);var q=Quaternion.Euler(0,beres[2]?0:62,0);float k=diam?1:1-Mathf.Exp(-4*dt);motor.localPosition=Vector3.Lerp(motor.localPosition,ke,k);motor.localRotation=Quaternion.Slerp(motor.localRotation,q,k);}
  if(!diam&&isi==Isi.Maket&&halang[1][0].s>.5f)halang[1][0].t.localScale*=1+.03f*Mathf.Sin(t*9);}
}}
