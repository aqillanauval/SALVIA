using System;using System.Collections;using System.Collections.Generic;using System.Linq;using UnityEngine;using UnityEngine.UIElements;using RWB.Aturan;
namespace RWB{
/// Halaman utama, pilih misi, dan bingkai film cerita. Latar kampusnya digambar Beranda, logonya LogoSalvia.
public partial class Antarmuka{
 public VisualElement vBeranda;VisualElement film;Label filmTeks;
 static string NamaMisi(int k)=>k==3?"Jeda":"Misi "+(k>3?3:k);
 readonly List<(VisualElement e,string k,int tunda)> masukMenu=new();VisualElement papanSorot;Label lSorot;Button bSapa;
 /// tirai = isi menu disusun dulu di balik animasi pembuka dan baru masuk lewat MasukMenu().
 public void MenuUtama()=>SusunMenu(false);
 LogoSalvia SusunMenu(bool tirai){Beranda.Ini?.Pulang();var S0=P.simpan;masukMenu.Clear();void M(VisualElement e,string k,int tunda){e.AddToClassList(k);masukMenu.Add((e,k,tunda));}
  var ket=Tx("","ketmenu lipat");var isi=El("isipapan");var papan=El("papanmenu",new Papan(),isi,ket);int urut=0;
  void B(string t,string k,string ikon,Action a){var i=new Ikon(ikon,Color.white,30);var b=Tb(t,a,"pil");b.RemoveFromClassList("tombol");b.Insert(0,i);b.RegisterCallback<PointerEnterEvent>(_=>b.Focus());b.RegisterCallback<FocusInEvent>(_=>ket.text=k);isi.Add(b);M(b,"kanan0",420+urut++*80);}
  if(S0.mulai)B("Lanjutkan",NamaMisi(S0.misi)+": "+Permainan.JudulMisi[S0.misi],"jalan",()=>P.MulaiMisi(S0.misi));
  B("Permainan baru","Mulai dari hari pertama Vicent di Rumah Layanan.","bintang",()=>{if(S0.mulai)Tanya("Mulai dari awal? Simpanan cerita yang sekarang akan diganti, tetapi lencana ACCESS LAB tetap ada.","Mulai dari awal",Baru,MenuUtama);else Baru();});
  if(S0.terbuka>0)B("Pilih misi","Mainkan lagi misi yang sudah pernah kamu buka.","lihat",PilihMisi);
  B("ACCESS LAB",$"{DataMini.Semua.Length} mini-game bersama lima sahabat. Bintangmu {S0.JumlahBintang()} dari {DataMini.Semua.Length}.","alat",()=>P.MulaiLab());
  B("Pengaturan","Atur teks, gerak, kamera, suara, gambar, dan tombol.","gerigi",()=>Pengaturan(MenuUtama));
  var bulat=El("ikonmenu");void I(string t,string ikon,Action a){var b=Tb("",a,"ikonbulat");b.RemoveFromClassList("tombol");b.tooltip=t;b.name=t;b.Add(new Ikon(ikon,Color.white,34));bulat.Add(El("satuikon",b,Tx(t,"tebal kecil")));M(bulat[bulat.childCount-1],"ciut0",760+bulat.childCount*70);}
  I("Film cerita","putar",()=>P.PutarFilm());I("Tentang","tanya",Tentang);I("Keluar","keluar",()=>{
#if UNITY_EDITOR
   UnityEditor.EditorApplication.isPlaying=false;
#else
   Application.Quit();
#endif
  });
  lSorot=Tx("","tebal");bSapa=Tb("",()=>Beranda.Ini?.Sapa(),"sapa");Button P1(string t,int d){var b=Tb(t,()=>Beranda.Ini?.Geser(d),"geser");b.name=d<0?"Tempat sebelumnya":"Tempat berikutnya";return b;}papanSorot=El("sorotan",P1("\u2039",-1),El("isisorot",lSorot,bSapa),P1("\u203a",1));M(papanSorot,"muncul",900);
  var logo=new LogoSalvia();logo.AddToClassList("logomenu");var w=El("penuh menuutama",logo,papan,bulat,papanSorot,Tx("Bentuk kampus © OpenStreetMap contributors. Hambatan di permainan ini rekaan.","kecil sumber"));w.EnableInClassList("sempit",S.teks>1.1f);w.EnableInClassList("padat",S.teks>1.7f);M(papan,"gantung",120);
  w.RegisterCallback<PointerDownEvent>(e=>{if(e.target==w)Beranda.Ini?.Klik();});Lapis(w,false,null,false);DiMenu=true;IsiSorotan();if(tirai)w.SetEnabled(false);else MasukMenu();return logo;}
 public void MasukMenu(){var w=lapis.Q(className:"menuutama");if(w==null)return;w.SetEnabled(true);foreach(var(e,k,t)in masukMenu)Masuk(e,k,t);masukMenu.Clear();w.schedule.Execute(()=>w.Q<Button>(className:"pil")?.Focus()).ExecuteLater(90);}
 public void IsiSorotan(){if(!DiMenu||papanSorot==null||!Beranda.Ini)return;lSorot.text=Beranda.Ini.Nama;var s=Beranda.Ini.Siapa;bSapa.text=s==null?"":"Sapa "+Permainan.Nama[s];Tampil(bSapa,s!=null);Masuk(lSorot,"kiri0");}
 /// Animasi pembuka di atas menu yang sudah tersusun. Tombol menu baru aktif setelah layar terbuka.
 public IEnumerator PembukaanLogo(){var asli=SusunMenu(true);asli.style.opacity=0;var p=new Pembukaan();akar.Add(p);TabirLangsung(false);yield return p.Jalan(()=>akar.WorldToLocal(asli.worldBound),MasukMenu);asli.style.opacity=1;p.RemoveFromHierarchy();}
 static readonly Vector2[] LetakPulau={new(.115f,.63f),new(.305f,.49f),new(.50f,.61f),new(.695f,.41f),new(.885f,.55f)};
 /// Perjalanan Vicent: lima pulau yang melayang, disambung jejak titik. Yang belum terbuka hanya terlihat siluetnya.
 void PilihMisi(){bool lega=S.teks>1.3f;int kini=P.simpan.mulai?Mathf.Min(P.simpan.misi,P.simpan.terbuka):0;var L=El(lega?"baris bungkus rata":"penuh");L.pickingMode=PickingMode.Ignore;if(!lega)L.Add(new JejakPulau(LetakPulau,P.simpan.terbuka));Button fokus=null;
  for(int i=0;i<5;i++){int k=i;bool buka=k<=P.simpan.terbuka;var n=P.simpan.nilai.Find(x=>x.misi==k);var g=El("pulau");if(Pustaka.Ini.Gambar("pulau"+k)is{}t)g.style.backgroundImage=t;var kartu=El("kartupulau",Tx(NamaMisi(k),"nomorpulau"),Tx(buka?Permainan.JudulMisi[k]:"Belum terbuka","judulpulau lipat"),Tx(!buka?"Selesaikan misi sebelumnya":n!=null?$"Nilai terbaikmu {new Nilai{k=n.k,a=n.a,c=n.c,d=n.d}.Total}":k<P.simpan.misi?"Sudah selesai":"Siap dimainkan","kecil redup lipat"));
   var b=Tb("",()=>P.MulaiMisi(k),"petak");b.RemoveFromClassList("tombol");b.name=NamaMisi(k)+": "+Permainan.JudulMisi[k];var ayun=El("ayunpulau",g,buka?null:Tx("?","tanyapulau"),kartu,k==kini?Tx("KAMU DI SINI","disini"):null);b.Add(ayun);foreach(var x in b.Query<VisualElement>().ToList())if(x!=b)x.pickingMode=PickingMode.Ignore;b.SetEnabled(buka);b.EnableInClassList("terkunci",!buka);b.EnableInClassList("gilir1",k%2==1);if(k==kini)fokus=b;
   if(!lega){b.style.position=Position.Absolute;b.style.left=Length.Percent(LetakPulau[k].x*100);b.style.top=Length.Percent(LetakPulau[k].y*100);}if(!S.kurangiGerak)ayun.schedule.Execute(()=>ayun.style.translate=new Translate(0,Mathf.Sin(Time.unscaledTime*.9f+k*1.4f)*9)).Every(33);L.Add(b);Masuk(b,"ciut0",120+k*110);}
  var w=El("penuh jelajah",lega?Gulir(L):L,El("kepalajelajah",Tx("Perjalanan Vicent","judul"),Tx("Setiap pulau adalah satu hari yang mengubah peta kampus.","lipat")),Tb("Kembali",MenuUtama,"polos kembalijelajah"));w.EnableInClassList("legajelajah",lega);Lapis(w,false);fokus?.schedule.Execute(()=>fokus.Focus()).ExecuteLater(160);}
 /// Titik-titik yang menyambung pulau; yang sudah terbuka menyala dan berjalan.
 class JejakPulau:VisualElement{public JejakPulau(Vector2[] T,int terbuka){AddToClassList("penuh");pickingMode=PickingMode.Ignore;bool diam=Permainan.Ini.setelan.kurangiGerak;if(!diam)schedule.Execute(MarkDirtyRepaint).Every(40);generateVisualContent+=m=>{var p=m.painter2D;float w=layout.width,h=layout.height;for(int i=0;i<T.Length-1;i++){Vector2 a=new(T[i].x*w,T[i].y*h),b=new(T[i+1].x*w,T[i+1].y*h),c=new Vector2((a.x+b.x)/2,(i%2==0?Mathf.Max(a.y,b.y)+h*.10f:Mathf.Min(a.y,b.y)-h*.02f)+h*.06f);bool nyala=i<terbuka;const int n=15;for(int j=2;j<n-1;j++){float u=(j+(nyala&&!diam?Time.unscaledTime*.7f%1:0))/n;var q=Vector2.Lerp(Vector2.Lerp(a,c,u),Vector2.Lerp(c,b,u),u);float r=nyala?6.5f:4.5f;p.BeginPath();p.Arc(q+new Vector2(0,3),r+2.5f,0,360);p.fillColor=new(.17f,.08f,.25f,nyala?.75f:.4f);p.Fill();p.BeginPath();p.Arc(q,r,0,360);p.fillColor=nyala?Rupa.Kuning:new Color(1,1,1,.45f);p.Fill();}}};}}
 // ---- film pembuka
 public void Film(bool y){film?.RemoveFromHierarchy();film=null;if(!y)return;filmTeks=Tx("","filmteks lipat gerak muncul");film=El("penuh",El("pita atas"),El("pita bawah",filmTeks),Tx("Memuat adegan tanah bergetar singkat. Tekan tombol apa saja untuk melewati.","kecil filmlewat"));film.pickingMode=PickingMode.Ignore;akar.Insert(akar.IndexOf(tabir),film);film.schedule.Execute(()=>film?.AddToClassList("main")).ExecuteLater(60);}
 /// Sapuan kertas: selesai saat layar tertutup penuh, lalu sisanya membuka sendiri di atas adegan berikutnya.
 public IEnumerator SapuKertas(){if(film==null)yield break;if(S.kurangiGerak){yield return Tutup("",.3f);StartCoroutine(Buka(.4f));yield break;}var e=new SapuanKertas();akar.Insert(akar.IndexOf(film)+1,e);P.suara.Bunyi("kertas",.5f);for(float t=0;t<.30f;t+=Time.unscaledDeltaTime){e.U=t/.30f*.5f;yield return null;}e.U=.5f;yield return null;StartCoroutine(J());IEnumerator J(){yield return null;yield return null;for(float t=0;t<.34f;t+=Mathf.Min(.05f,Time.unscaledDeltaTime)){e.U=.5f+t/.34f*.5f;yield return null;}e.RemoveFromHierarchy();}}
 public void TeksFilm(string t){if(film==null)return;filmTeks.RemoveFromClassList("gerak");filmTeks.text=t;Masuk(filmTeks,"muncul",120);}
 public void JudulFilm(){if(film==null)return;var l=new LogoSalvia();l.AddToClassList("logofilm");var g=El("penuh judulfilm",l);g.pickingMode=PickingMode.Ignore;film.Insert(0,g);}
}
}
