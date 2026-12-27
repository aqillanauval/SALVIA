using System;using System.Collections.Generic;using System.Linq;using UnityEngine;using UnityEngine.UIElements;using RWB.Aturan;
namespace RWB{
/// Tangkai bunga salvia yang tumbuh selama bermain: bunga untuk keputusan yang langsung tepat, daun untuk yang ditemukan setelah mencoba lagi. Bentuknya berbeda, jadi tidak bergantung pada warna.
public class Tangkai:VisualElement{
 readonly List<(bool bunga,float t0)> S=new();readonly bool kecil;int pilih=-1;IVisualElementScheduledItem gerak;public int Pilih{get=>pilih;set{pilih=value;MarkDirtyRepaint();}}
 public Tangkai(bool kecil=true){this.kecil=kecil;AddToClassList(kecil?"tangkai":"tangkaibesar");pickingMode=PickingMode.Ignore;generateVisualContent+=Gambar;}
 static bool Diam=>Permainan.Ini.setelan.kurangiGerak||Antarmuka.Otomatis!=null;
 public void Tumbuh(bool bunga,float tunda=0){S.Add((bunga,Diam?-9:Time.unscaledTime+tunda));gerak??=schedule.Execute(MarkDirtyRepaint).Every(16);gerak.Resume();if(Diam)MarkDirtyRepaint();schedule.Execute(()=>{if(S.All(s=>Time.unscaledTime-s.t0>.8f)){MarkDirtyRepaint();gerak.Pause();}}).ExecuteLater((long)(tunda*1000)+900);}
 float Jarak=>Mathf.Min(kecil?24:62,(contentRect.width-(kecil?26:70))/Mathf.Max(1,S.Count));
 float Y(float x)=>contentRect.height*.54f+Mathf.Sin(x/(kecil?34f:88f))*contentRect.height*.07f;
 /// Tempat bunga atau daun ke-i, dipakai juga untuk menaruh tombolnya di layar hasil.
 public Vector2 Letak(int i){float x=(kecil?14:38)+Jarak*i;return new(x,Y(x)+(i%2==0?-1:1)*contentRect.height*.22f);}
 void Gambar(MeshGenerationContext m){if(S.Count==0||!(contentRect.width>1))return;var p=m.painter2D;bool k=Permainan.Ini.setelan.kontras;Color batang=k?Color.white:new(.05f,.44f,.36f),daun=k?Color.white:new(.12f,.64f,.46f),urat=k?Color.black:new(.04f,.36f,.28f),kelopak=k?new(1,.87f,.25f):new(.55f,.36f,.93f),putik=k?Color.black:new(1,.72f,.30f);
  float U(int i)=>Mathf.Clamp01((Time.unscaledTime-S[i].t0)/.6f);static float Balik(float u){float a=u-1;return 1+2.7f*a*a*a+1.7f*a*a;}float r=Mathf.Clamp(Jarak*.44f,kecil?4.5f:9,kecil?10:22),akhir=(kecil?14:38)+Jarak*(S.Count-1+Mathf.Clamp01(U(S.Count-1)*2)-.5f);
  p.strokeColor=batang;p.lineWidth=kecil?3:6;p.lineCap=LineCap.Round;p.BeginPath();p.MoveTo(new(2,Y(2)));for(float x=6;x<akhir;x+=5)p.LineTo(new(x,Y(x)));p.LineTo(new(akhir,Y(akhir)));p.Stroke();
  for(int i=0;i<S.Count;i++){float u=U(i);if(u<=0)continue;float s=r*Balik(u);var c=Letak(i);var a=new Vector2(c.x-Jarak*.28f,Y(c.x-Jarak*.28f));p.strokeColor=batang;p.lineWidth=kecil?2:4;p.BeginPath();p.MoveTo(a);p.LineTo(Vector2.Lerp(a,c,Mathf.Clamp01(u*2)));p.Stroke();
   if(i==pilih){p.strokeColor=k?Color.white:new(1,.55f,.16f);p.lineWidth=4;p.BeginPath();p.Arc(c,s*1.5f,0,360);p.Stroke();}
   if(S[i].bunga){p.fillColor=kelopak;for(int q=0;q<5;q++){float w=q*Mathf.PI*.4f-Mathf.PI/2;p.BeginPath();p.Arc(c+new Vector2(Mathf.Cos(w),Mathf.Sin(w))*s*.56f,s*.50f,0,360);p.Fill();}p.fillColor=putik;p.BeginPath();p.Arc(c,s*.32f,0,360);p.Fill();}
   else{var d=(c-a).normalized;var n=new Vector2(-d.y,d.x);var ujung=c+d*s*1.05f;var pangkal=c-d*s*.95f;p.fillColor=daun;p.BeginPath();p.MoveTo(pangkal);p.QuadraticCurveTo(c+n*s*1.05f,ujung);p.QuadraticCurveTo(c-n*s*1.05f,pangkal);p.Fill();p.strokeColor=urat;p.lineWidth=kecil?1.3f:2.4f;p.BeginPath();p.MoveTo(pangkal);p.LineTo(Vector2.Lerp(pangkal,ujung,.82f));p.Stroke();}}}
}
/// Kelopak yang bertaburan sekali dari satu elemen, lalu hilang sendiri.
public class Tabur:VisualElement{
 static readonly Color[] W={new(.62f,.44f,.95f),new(.98f,.55f,.25f),new(1,.82f,.35f),new(.20f,.75f,.68f),new(.93f,.48f,.62f)};readonly (Vector2 v,float a,float r)[] K;readonly float t0=Time.unscaledTime;readonly Vector2 o;const float LAMA=1.15f;
 Tabur(Vector2 o,int n){this.o=o;AddToClassList("penuh");pickingMode=PickingMode.Ignore;K=Enumerable.Range(0,n).Select(_=>{float q=UnityEngine.Random.Range(-2.9f,-.25f),v=UnityEngine.Random.Range(180f,470f);return(new Vector2(Mathf.Cos(q),Mathf.Sin(q))*v,UnityEngine.Random.value*6.28f,UnityEngine.Random.Range(6f,12f));}).ToArray();generateVisualContent+=Gambar;schedule.Execute(MarkDirtyRepaint).Every(16);schedule.Execute(RemoveFromHierarchy).ExecuteLater((long)(LAMA*1000));}
 public static void Di(VisualElement wadah,VisualElement di,int n=18){if(Permainan.Ini.setelan.kurangiGerak||Antarmuka.Otomatis!=null)return;wadah.Add(new Tabur(wadah.WorldToLocal(di.worldBound.center),n));}
 void Gambar(MeshGenerationContext m){var p=m.painter2D;float t=Time.unscaledTime-t0,u=Mathf.Clamp01(t/LAMA);for(int i=0;i<K.Length;i++){var(v,a,r)=K[i];var c=o+v*t+Vector2.up*420*t*t;float w=a+t*5;var d=new Vector2(Mathf.Cos(w),Mathf.Sin(w))*r;var n=new Vector2(-d.y,d.x)*.7f;var warna=W[i%W.Length];warna.a=1-u*u;p.fillColor=warna;p.BeginPath();p.MoveTo(c-d);p.QuadraticCurveTo(c+n,c+d);p.QuadraticCurveTo(c-n,c-d);p.Fill();}}
}
/// Dua foto tempat yang sama, dibandingkan dengan menggeser garisnya (seret, atau panah pada penggesernya).
public class Banding:VisualElement{
 public Banding(Texture sebelum,Texture sesudah){AddToClassList("banding");var a=Antarmuka.El("fotobanding");a.style.backgroundImage=Background.FromRenderTexture((RenderTexture)sesudah);var potong=Antarmuka.El("potongbanding");var b=Antarmuka.El("isibanding");b.style.backgroundImage=Background.FromRenderTexture((RenderTexture)sebelum);potong.Add(b);var garis=Antarmuka.El("garisbanding");foreach(var e in new[]{potong,garis,Antarmuka.Tx("Sebelum","capbanding kiri"),Antarmuka.Tx("Sesudah","capbanding kanan")}){e.pickingMode=PickingMode.Ignore;a.Add(e);}
  var s=new Slider(0,100){value=50,name="Geser untuk membandingkan sebelum dan sesudah"};s.tooltip=s.name;void Atur(float v){potong.style.width=garis.style.left=Length.Percent(v);}s.RegisterValueChangedCallback(e=>Atur(e.newValue));a.RegisterCallback<GeometryChangedEvent>(_=>{b.style.width=a.contentRect.width;b.style.height=a.contentRect.height;});Atur(50);
  bool tekan=false,sentuh=false;void Ke(Vector2 q){sentuh=true;s.value=Mathf.Clamp(100*q.x/Mathf.Max(1,a.contentRect.width),0,100);}a.RegisterCallback<PointerDownEvent>(e=>{tekan=true;a.CapturePointer(e.pointerId);Ke(e.localPosition);});a.RegisterCallback<PointerMoveEvent>(e=>{if(tekan)Ke(e.localPosition);});a.RegisterCallback<PointerUpEvent>(e=>{tekan=false;a.ReleasePointer(e.pointerId);});
  Add(a);Add(s);if(Permainan.Ini.setelan.kurangiGerak||Antarmuka.Otomatis!=null)return;/* sekali menyapu sendiri supaya jelas bahwa garisnya bisa digeser */float t0=Time.unscaledTime+.9f;s.RegisterCallback<FocusInEvent>(_=>sentuh=true);var g=schedule.Execute(()=>{float u=(Time.unscaledTime-t0)/2.4f;if(u<0||sentuh)return;s.SetValueWithoutNotify(50+Mathf.Sin(Mathf.Clamp01(u)*Mathf.PI*2)*42);Atur(s.value);});g.Every(16).Until(()=>sentuh||Time.unscaledTime>t0+2.5f);}
}
}
