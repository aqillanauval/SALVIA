using System;using System.Collections;using System.Collections.Generic;using System.Linq;using UnityEngine;using UnityEngine.UIElements;using UnityEngine.InputSystem;using UnityEngine.Rendering;using UnityEngine.Rendering.Universal;using RWB.Aturan;
namespace RWB{
/// Kerangka semua mini-game: panel, kamera stasiun, soal pilihan, kartu urutan, dan nilai. Turunannya hanya mengisi Main.
public abstract class MiniGame:MonoBehaviour{
 protected RuangLab lab;protected DataMini d;protected PanelLab pn;protected bool lanjutan;protected Permainan P=>Permainan.Ini;protected Tokoh Tuan=>P.hadir[d.tokoh];
 public readonly List<int> paham=new(),terap=new(),putus=new();public bool batal,selesai;public readonly List<Jejak> jejak=new();/** Foto tempat yang sama sebelum dan sesudah diperbaiki; null bila mini-game ini tidak mengubah ruangan. */public RenderTexture sebelum,sesudah;
 /// Uji otomatis: jawaban keliru ditekan semua dulu sebelum yang benar, supaya akibatnya ikut teruji.
 public static bool UjiKeliru;
 /// Uji otomatis: menekan tombol yang benar untuk keadaan sekarang.
 public Action Kunci{get;protected set;}
 public NilaiLab Nilai=>new(){id=d.id,paham=NilaiLab.Rerata(paham),terap=NilaiLab.Rerata(terap),putus=NilaiLab.Rerata(putus)};
 public void Siap(RuangLab lab,DataMini d,bool lanjutan){this.lab=lab;this.d=d;this.lanjutan=lanjutan;}
 public IEnumerator Mulai(){P.ui.Hud(false);Tata();pn=P.ui.BukaLab(d,()=>batal=true);pn.saatGanti=Urung;yield return null;var c=StartCoroutine(Jalankan());while(!selesai&&!batal)yield return null;StopAllCoroutines();Urung();Kunci=null;P.ui.TutupLapis();Bersih();Pulangkan();Aku.duduk=false;Aku.tahan=null;Aku.bicara=false;P.ui.Cabut(tv);foreach(var x in tulisan)P.ui.Cabut(x.t);tulisan.Clear();if(panggung)Destroy(panggung.gameObject);if(sisa<1)Listrik(true);P.pemain.Tetap(null,null);P.ui.Hud(true);}
 IEnumerator Jalankan(){yield return Main();selesai=true;}
 protected abstract IEnumerator Main();/** Menata benda dan orang sebelum mulai. */protected virtual void Tata(){}/** Mengembalikan stasiun seperti semula. */protected virtual void Bersih(){}
 protected virtual void Update(){if(Kendali.Jeda.WasPressedThisFrame()&&pn?.akar.panel!=null&&pn.akar.enabledInHierarchy)Antarmuka.Tekan(pn.akar.Query<Button>().Where(b=>b.text=="Keluar").First());}
 // ---- kamera: titik yang dilihat berada di tengah bagian layar yang tidak tertutup panel
 Vector3 dari,ke;bool adaKam;Coroutine jKam;/** Terangnya lampu yang mengikuti pandangan kamera; 0 = tanpa lampu tambahan. */protected virtual float Panggung=>5.5f;Light panggung;
 void Sorot(Vector3 a,Vector3 b){if(Panggung<=0)return;if(!panggung){panggung=new GameObject("lampu panggung").AddComponent<Light>();panggung.type=LightType.Point;panggung.range=7;panggung.color=new(1,.93f,.82f);panggung.shadows=LightShadows.None;}var d=a-b;d.y=0;panggung.intensity=Panggung*sisa;panggung.transform.position=b+d.normalized*1.7f+Vector3.up*1.8f;}
 /** Bagian lampu panggung yang tersisa saat listrik padam atau malam. */float sisa=1;protected void Listrik(bool nyala,float tinggal=.3f){sisa=nyala?1:tinggal;P.cuaca.Atur(0,0,!nyala);if(panggung)panggung.intensity=Panggung*sisa;}
 protected void Kamera(Vector3 a,Vector3 b,float lama=1.1f){Sorot(a,b);if(jKam!=null)StopCoroutine(jKam);jKam=StartCoroutine(J());IEnumerator J(){var kam=P.pemain.kam.transform;var a0=adaKam?dari:kam.position;var b0=adaKam?ke:kam.position+kam.forward*3;float f=pn.akar.resolvedStyle.width/Mathf.Max(1,pn.akar.parent.resolvedStyle.width);if(!(f>.1f&&f<.8f))f=.42f;float geser=Mathf.Atan(f*Mathf.Tan(25*Mathf.Deg2Rad)*P.pemain.kam.aspect)*Mathf.Rad2Deg;var b1=a+Quaternion.AngleAxis(geser,Vector3.up)*(b-a);
   if(!adaKam||P.setelan.kurangiGerak||Antarmuka.Otomatis!=null)lama=0;for(float t=0;t<1&&lama>0;t+=Time.unscaledDeltaTime/lama){float k=t*t*(3-2*t);P.pemain.Tetap(dari=Vector3.Lerp(a0,a,k),ke=Vector3.Lerp(b0,b1,k),false);yield return null;}P.pemain.Tetap(dari=a,ke=b1,!adaKam);adaKam=true;jKam=null;}}
 /// Kamera maju sedikit lalu kembali, menegaskan jawaban yang tepat.
 void Denyut(){if(P.setelan.kurangiGerak||Antarmuka.Otomatis!=null||!adaKam||jKam!=null)return;jKam=StartCoroutine(J());IEnumerator J(){for(float t=0;t<1;t+=Time.unscaledDeltaTime/.7f){P.pemain.Tetap(Vector3.Lerp(dari,ke,Mathf.Sin(t*Mathf.PI)*.07f),ke,false);yield return null;}P.pemain.Tetap(dari,ke,false);jKam=null;}}
 // ---- akibat jawaban di ruangan: benda, gerak, dan ucapan yang tinggal sampai pemain memilih lagi
 readonly List<GameObject> coba=new();Coroutine jPeran;Antarmuka.Tanda balon;Coroutine jBalon;/** Mengembalikan keadaan sebelum jawaban yang barusan. */protected Action pulih;
 /// Menaruh benda yang hanya ada selama jawaban ini berlaku.
 protected GameObject Coba(GameObject g){coba.Add(g);foreach(var c in g.GetComponentsInChildren<Collider>())Destroy(c);Timbul(g);return g;}
 /// Menjalankan peragaan satu jawaban; yang sebelumnya berhenti.
 protected void Peran(IEnumerator e){if(jPeran!=null)StopCoroutine(jPeran);jPeran=StartCoroutine(e);}
 protected void Urung(){if(jPeran!=null)StopCoroutine(jPeran);jPeran=null;foreach(var g in coba)if(g)Destroy(g);coba.Clear();var p=pulih;pulih=null;p?.Invoke();TutupBalon();}
 protected void TutupBalon(){if(jBalon!=null)StopCoroutine(jBalon);jBalon=null;P.ui.Cabut(balon);balon=null;}
 /// Benda baru mendarat dengan pantulan kecil supaya perubahannya terlihat.
 protected void Timbul(GameObject g){if(!g||P.setelan.kurangiGerak||Antarmuka.Otomatis!=null)return;StartCoroutine(J());IEnumerator J(){var t=g.transform;var p=t.position;var s=t.localScale;for(float u=0;u<1;u+=Time.unscaledDeltaTime/.42f){if(!t)yield break;float a=u-1,k=1+2.7f*a*a*a+1.7f*a*a;t.localScale=s*Mathf.LerpUnclamped(.5f,1,k);t.position=p+Vector3.up*Mathf.Max(0,(1-k)*.16f);yield return null;}if(t){t.localScale=s;t.position=p;}}}
 /// Balon ucapan singkat di atas seseorang atau bidaknya.
 protected void Kata(Func<Vector3> di,string teks,float lama=3.4f){TutupBalon();balon=P.ui.Pasang(di,teks,"ucapan",null,99);balon.selalu=true;jBalon=StartCoroutine(J());IEnumerator J(){yield return new WaitForSecondsRealtime(lama);P.ui.Cabut(balon);balon=null;jBalon=null;}}
 protected void Kata(Tokoh t,string teks,float lama=3.4f)=>Kata(()=>t?t.tulang[4].position+Vector3.up*.42f:Vector3.zero,teks,lama);
 /// Vicent melangkah ke satu tempat, lewat titik-titik antara bila ada, lalu menghadap ke lihat.
 protected IEnumerator Melangkah(Vector3 tuju,Vector3 lihat,float laju=1.7f,params Vector3[] lewat){static float Arah(Vector3 d)=>Mathf.Atan2(d.x,d.z)*Mathf.Rad2Deg;var t=P.pemain.transform;if(P.setelan.kurangiGerak||Antarmuka.Otomatis!=null){P.pemain.Pindah(tuju,Arah(lihat-tuju));yield break;}
  foreach(var q in lewat.Append(tuju)){var a=t.position;var p=new Vector3(q.x,a.y,q.z);float L=Vector3.Distance(a,p);if(L>.05f)for(float s=0;s<L;){s+=Time.deltaTime*laju*Mathf.Clamp01(Mathf.Min(s,L-s)*4+.3f);t.SetPositionAndRotation(Vector3.Lerp(a,p,s/L),Quaternion.RotateTowards(t.rotation,Quaternion.Euler(0,Arah(p-a),0),Time.deltaTime*460));yield return null;}}
  var r=Quaternion.Euler(0,Arah(lihat-tuju),0);while(Quaternion.Angle(t.rotation,r)>2){t.rotation=Quaternion.RotateTowards(t.rotation,r,Time.deltaTime*360);yield return null;}}
 protected static Penggerak G(Tokoh t)=>t.GetComponent<Penggerak>();protected Tokoh Aku=>P.pemain.tokoh;
 // ---- orang tambahan yang hanya hadir selama permainan ini
 readonly List<string> undangan=new();protected Tokoh Undang(string id,Vector3 p,float arah){undangan.Add(id);return P.Hadirkan(id,p,arah);}
 protected void Pulangkan(){foreach(var id in undangan)if(P.hadir.Remove(id,out var t)&&t)Destroy(t.gameObject);undangan.Clear();}
 /// Menyatukan beberapa bentuk jadi satu benda supaya muncul dan hilang bersama.
 protected GameObject Rakit(Vector3 p,params GameObject[] g){var o=lab.Titip(new GameObject("Rakitan"));o.transform.position=p;foreach(var x in g){foreach(var c in x.GetComponentsInChildren<Collider>())Destroy(c);x.transform.SetParent(o.transform,true);}return o;}
 protected GameObject Balok(Vector3 p,Vector3 u,Color w,Quaternion? r=null)=>lab.Bentuk(PrimitiveType.Cube,p,u,w,r);protected static readonly Color KAYU=new(.62f,.42f,.26f),GELAP=new(.13f,.12f,.16f),KUNING=new(.98f,.78f,.16f),PUTIH=new(.96f,.95f,.92f),LOGAM=new(.80f,.83f,.86f);
 /// Papan kecil berdiri dengan potret tokoh di dua sisinya.
 protected Transform BidakDi(string id,Vector3 p,float besar=1.25f){var g=lab.Ambil("m_bidak",p);foreach(var c in g.GetComponentsInChildren<Collider>())Destroy(c);foreach(int s in new[]{-1,1}){var q=lab.Bentuk(PrimitiveType.Quad,Vector3.zero,Vector3.one,Color.white);Destroy(q.GetComponent<Collider>());q.GetComponent<MeshRenderer>().sharedMaterial=lab.Gambar("t_"+id);q.transform.SetParent(g.transform,false);q.transform.localPosition=new(0,.100f,.0062f*s);q.transform.localRotation=Quaternion.Euler(0,s<0?0:180,0);q.transform.localScale=new(.114f,.144f,1);}g.transform.localScale=Vector3.one*besar;return g.transform;}
 /// Kursi kecil untuk duduk berhadapan.
 protected GameObject Kursi(Vector3 p)=>Rakit(p,new[]{Balok(p+Vector3.up*.44f,new(.42f,.04f,.42f),KAYU)}.Concat(new[]{(-1,-1),(-1,1),(1,-1),(1,1)}.Select(k=>Balok(p+new Vector3(k.Item1*.17f,.21f,k.Item2*.17f),new(.045f,.42f,.045f),KAYU))).ToArray());
 /// Benda yang dikenakan di kepala, misalnya masker; hilang saat pemain memilih lagi. Letaknya dari pangkal leher.
 protected GameObject Kenakan(Tokoh t,params (PrimitiveType jenis,Vector3 p,Vector3 u,Color w)[] B)=>Kenakan(t,false,B);
 protected GameObject Kenakan(Tokoh t,bool tetap,params (PrimitiveType jenis,Vector3 p,Vector3 u,Color w)[] B){var o=lab.Titip(new GameObject("Dikenakan"));o.transform.SetParent(t.tulang[4],false);foreach(var(j,p,u,w)in B){var g=lab.Bentuk(j,p,u,w);Destroy(g.GetComponent<Collider>());g.transform.SetParent(o.transform,false);}if(!tetap)coba.Add(o);return o;}
 /// Memotret ruangan tanpa panel dan tulisan, untuk perbandingan sebelum dan sesudah di layar hasil.
 protected void Potret(bool akhir,Vector3 a,Vector3 b){var kam=P.pemain.kam;var r=akhir?sesudah:sebelum;if(r)r.Release();r=new RenderTexture(960,540,24){name="Foto lab"};if(akhir)sesudah=r;else sebelum=r;var(p,q)=(kam.transform.position,kam.transform.rotation);kam.transform.SetPositionAndRotation(a,Quaternion.LookRotation(b-a));kam.aspect=16/9f;var m=new UniversalRenderPipeline.SingleCameraRequest{destination=r};if(RenderPipeline.SupportsRenderRequest(kam,m))RenderPipeline.SubmitRenderRequest(kam,m);kam.ResetAspect();kam.transform.SetPositionAndRotation(p,q);}
 /// Mencatat satu keputusan yang sudah selesai: bunga bila langsung tepat, daun bila ditemukan setelah mencoba.
 protected void Ingat(string dulu,string akibat,string jadi,int coba,string judul=null){jejak.Add(new(){judul=judul??pn.Judul,dulu=dulu,akibat=akibat,jadi=jadi,coba=coba});pn.tangkai.Tumbuh(coba<=1);}
 /// Tulisan di televisi stasiun Mika. Hurufnya mengecil sendiri sampai muat di layarnya.
 /// Tulisan pada kartu kuning di papan. Hilang bersama kartunya; teks null berarti dicabut.
 readonly List<(GameObject k,Antarmuka.Tanda t)> tulisan=new();protected void Tulisi(GameObject k,string teks,float tinggi=.084f){for(int i=tulisan.Count;i-->0;)if(!tulisan[i].k||tulisan[i].k==k){if(teks!=null&&tulisan[i].k==k){tulisan[i].t.teks.text=teks;tulisan[i].t.tinggi=tinggi;return;}P.ui.Cabut(tulisan[i].t);tulisan.RemoveAt(i);}if(teks==null||!k)return;
  var t=P.ui.Pasang(()=>k.transform.position,teks,"layarlab kartulab",null,99);t.selalu=true;t.kartu=k.transform;t.tinggi=tinggi;tulisan.Add((k,t));}
 protected void Layar(string t){if(tv==null){tv=P.ui.Pasang(()=>new(-5.24f,2.33f,11.74f),"","layarlab",null,99);tv.selalu=true;tv.ujung=new(-3.36f,1.46f,11.74f);}tv.teks.text=t;}Antarmuka.Tanda tv;
 protected static void Bunyi(bool y)=>Permainan.Ini.suara.Bunyi(y?"aman":"terhalang",.5f);
 protected static bool Angka(int i)=>Keyboard.current!=null&&(Keyboard.current[Key.Digit1+i].wasPressedThisFrame||Keyboard.current[Key.Numpad1+i].wasPressedThisFrame);
 protected static T[] Kocok<T>(IEnumerable<T> L)=>L.OrderBy(_=>UnityEngine.Random.value).ToArray();
 protected IEnumerator Utama(string t){bool ya=false;pn.Utama(t,()=>ya=true);Kunci=()=>Antarmuka.Tekan(pn.utama);while(!ya)yield return null;Kunci=null;}
 /// Soal pilihan. Yang salah boleh dicoba lagi; nilainya berkurang sebanyak pilihan yang sudah gugur.
 protected IEnumerator Pilih(string[] o,int benar,string[] umpan,List<int> nilai,Action<int> dipilih=null,bool acak=true){pn.isi.Clear();pn.isi.EnableInClassList("dua",o.Length>5);var urut=acak?Kocok(Enumerable.Range(0,o.Length)):Enumerable.Range(0,o.Length).ToArray();var B=new Button[o.Length];int salah=0;bool ya=false;string dulu=null,akibat=null;
  void Jawab(int k){if(ya||!B[k].enabledSelf)return;bool y=ya=k==benar;B[k].AddToClassList(y?"tepat":"keliru");Antarmuka.Tandai(B[k],y);if(!y){salah++;B[k].SetEnabled(false);dulu??=o[k];akibat??=umpan[k];}Urung();pn.Umpan(y,umpan[k]);Bunyi(y);dipilih?.Invoke(k);if(y){Tabur.Di(pn.akar,B[k]);Denyut();}}
  for(int i=0;i<o.Length;i++){int k=urut[i];B[k]=Antarmuka.Tb($"{i+1}.  {o[k]}",()=>Jawab(k),"opsilab");pn.isi.Add(B[k]);}B[urut[0]].schedule.Execute(()=>B[urut[0]].Focus()).ExecuteLater(60);Kunci=()=>{int k=UjiKeliru?Array.FindIndex(B,b=>b!=B[benar]&&b.enabledSelf):-1;Antarmuka.Tekan(B[k<0?benar:k]);};
  while(!ya){for(int i=0;i<o.Length;i++)if(Angka(i))Jawab(urut[i]);yield return null;}nilai?.Add(Mathf.RoundToInt(100f*(o.Length-1-salah)/(o.Length-1)));Ingat(dulu,akibat,o[benar],salah+1);yield return Utama("Lanjut");}
 /// Soal pilihan dengan sesuatu di atasnya, misalnya kartu atau batang.
 protected IEnumerator Soal(string[] o,int benar,string[] umpan,List<int> nilai,VisualElement atas,Action<int> dipilih=null,bool acak=true){var c=StartCoroutine(Pilih(o,benar,umpan,nilai,dipilih,acak));pn.isi.Insert(0,atas);yield return c;}
 /// Deretan kartu kata: glos isyarat atau papan gambar.
 protected static VisualElement Glos(IEnumerable<string> k)=>Antarmuka.El("gloss",k.Select(x=>(VisualElement)Antarmuka.Tx(x,"")).ToArray());
 /// Kartu yang diberi nomor urut dengan memilihnya satu per satu. periksa mengembalikan tempat salah pertama (-1 = tepat) beserta penjelasannya.
 protected IEnumerator Urutkan(string[] kartu,Func<List<int>,(int i,string kata)> periksa,string tepat,List<int> nilai,Action<List<int>> ubah=null){pn.isi.Clear();var urut=Kocok(Enumerable.Range(0,kartu.Length));var B=new Button[kartu.Length];var pilih=new List<int>();int coba=1;bool ya=false;string dulu=null,akibat=null;
  void Segar(){for(int k=0;k<B.Length;k++){int i=pilih.IndexOf(k);B[k].text=(i<0?"–":(i+1).ToString())+"   "+kartu[k];B[k].EnableInClassList("pilih",i>=0);}bool penuh=pilih.Count==kartu.Length;pn.Utama(penuh?"Periksa urutan":null,Periksa);ubah?.Invoke(pilih);}
  void Klik(int k){if(ya)return;pn.Basi();if(!pilih.Remove(k))pilih.Add(k);P.suara.Bunyi("pasang",.4f);Segar();}
  void Periksa(){var(i,kata)=periksa(pilih);ya=i<0;Bunyi(ya);if(!ya){coba++;dulu??=$"{kartu[pilih[i]]} pada urutan ke-{i+1}";akibat??=kata;pilih.RemoveRange(i,pilih.Count-i);Segar();}pn.Umpan(ya,ya?tepat:kata);Tuan.Reaksi(ya?"Senang":"bingung",2.4f,.9f,ya?"angguk":null);if(ya)Tabur.Di(pn.akar,pn.utama);}
  foreach(int k in urut){int q=k;B[k]=Antarmuka.Tb("",()=>Klik(q),"opsilab");pn.isi.Add(B[k]);}Segar();B[urut[0]].schedule.Execute(()=>B[urut[0]].Focus()).ExecuteLater(60);
  Kunci=()=>{if(pilih.Count<kartu.Length)Antarmuka.Tekan(B[pilih.Count]);else Antarmuka.Tekan(pn.utama);};while(!ya){for(int i=0;i<kartu.Length;i++)if(Angka(i))Klik(urut[i]);yield return null;}
  nilai.Add(NilaiLab.Coba(coba));Ingat(dulu,akibat,tepat,coba);foreach(var b in B)b.SetEnabled(false);yield return Utama("Lanjut");}
 /// Baris nilai dengan tombol kurang dan tambah, bisa dipakai tanpa mouse.
 protected VisualElement Atur(string nama,Func<string> isi,Action<int> ubah){var l=Antarmuka.Tx(isi(),"besar tebal");l.style.width=150;l.style.unityTextAlign=TextAnchor.MiddleCenter;var n=Antarmuka.Tx(nama,"sela lipat");n.style.flexShrink=1;void K(int s){ubah(s);l.text=isi();P.suara.Bunyi("klik",.5f);Pembaca.Ucap(nama+" "+isi());}var a=new RepeatButton(()=>K(-1),350,70){text="–"};var b=new RepeatButton(()=>K(1),350,70){text="+"};foreach(var x in new[]{a,b}){x.AddToClassList("tombol");x.AddToClassList("bulat");x.RegisterCallback<NavigationSubmitEvent>(e=>{K(x==a?-1:1);e.StopPropagation();});}var g=Antarmuka.El("setel",n,a,l,b);g.name=nama;return g;}
 protected VisualElement Saklar(string nama,Func<bool> isi,Action<bool> ubah){Button t=null;void Isi(){t.text=isi()?"Ada":"Belum";t.EnableInClassList("pilih",isi());}t=Antarmuka.Tb("",()=>{ubah(!isi());Isi();},"");Isi();t.style.width=130;var l=Antarmuka.Tx(nama,"lipat sela");l.style.flexShrink=1;var g=Antarmuka.El("setel",l,t);g.name=nama;return g;}
 protected static Vector3 L(float x,float z,float y=0)=>new(x,y,z);
 /// Baris pengaturan: tiap baris punya beberapa pilihan yang diputar dengan tombol kiri dan kanan. Selesai saat tombol utama ditekan. p = pilihan tiap baris (-1 = belum dipilih), kunci = jawaban untuk uji otomatis.
 int[] sudahKeliru;/** Penguji sudah mengirim susunan asal-asalan ini sekali. */protected IEnumerator Setel((string nama,string[] o)[] B,int[] p,string tombol,int[] kunci,Action<int> ubah=null){pn.isi.Clear();pn.isi.SetEnabled(true);bool ya=false;var maju=new Button[B.Length];void Utama()=>pn.Utama(p.Any(x=>x<0)?null:tombol,()=>ya=true,false);
  for(int i=0;i<B.Length;i++){int k=i,n=B[i].o.Length;var l=Antarmuka.Tx(p[k]<0?"Belum dipilih":B[k].o[p[k]],"nilaidaur lipat");void Putar(int s){p[k]=p[k]<0?(s>0?0:n-1):(p[k]+s+n)%n;l.text=B[k].o[p[k]];l.RemoveFromClassList("kosong");P.suara.Bunyi("klik",.5f);pn.Basi();Pembaca.Ucap(B[k].nama+": "+l.text);ubah?.Invoke(k);Utama();var lihat=pn.isi[Mathf.Min(k+1,B.Length-1)];pn.Gulung(lihat);}
   l.EnableInClassList("kosong",p[k]<0);var a=Antarmuka.Tb("\u2039",()=>Putar(-1),"bulat");var b=maju[k]=Antarmuka.Tb("\u203a",()=>Putar(1),"bulat");a.name="Sebelumnya, "+B[k].nama;b.name="Berikutnya, "+B[k].nama;pn.isi.Add(Antarmuka.El("daur",Antarmuka.Tx(B[k].nama,"kecil teal tebal lipat"),Antarmuka.El("baris",a,l,b)));}
  Utama();maju[0].schedule.Execute(()=>maju[0].Focus()).ExecuteLater(60);Kunci=()=>{if(UjiKeliru&&sudahKeliru!=p){int j=Array.IndexOf(p,-1);if(j<0)sudahKeliru=p;Antarmuka.Tekan(j<0?pn.utama:maju[j]);return;}for(int i=0;i<B.Length;i++)if(p[i]!=kunci[i]){Antarmuka.Tekan(maju[i]);return;}Antarmuka.Tekan(pn.utama);};while(!ya)yield return null;Kunci=null;pn.isi.SetEnabled(false);pn.Utama(null,null);}
 /// Kartu materi bersumber yang dibaca sebelum satu tingkat dicoba. i = nomor catatan milik mini-game ini.
 protected IEnumerator Baca(int ke,int dari,string judul,string teks,params int[] i){pn.Tingkat(ke,dari,judul,teks);foreach(int k in i)pn.isi.Add(Antarmuka.KartuMateri(Materi.Semua[d.id][k]));yield return Utama("Sekarang coba");}
 /// Setel yang diulang sampai semua baris tepat. Baris pertama yang keliru dijelaskan lewat sebab. uji = peragaan sebelum dinilai, menerima nomor baris yang keliru (-1 = tepat).
 protected IEnumerator SetelTepat((string nama,string[] o)[] B,string tombol,int[] kunci,string[] sebab,string tepat,List<int> nilai,Action<int[]> ubah=null,Func<int,IEnumerator> uji=null){var p=Enumerable.Repeat(-1,B.Length).ToArray();string dulu=null,akibat=null;for(int coba=1;;coba++){yield return Setel(B,p,tombol,kunci,_=>ubah?.Invoke(p));int i=Array.FindIndex(Enumerable.Range(0,p.Length).ToArray(),k=>p[k]!=kunci[k]);pn.Umpan(null,null);if(uji!=null)yield return uji(i);Bunyi(i<0);Tuan.Reaksi(i<0?"Senang":"bingung",2.4f,.9f,i<0?"angguk":null);pn.Umpan(i<0,i<0?tepat:$"{B[i].nama}: {sebab[i]}");if(i>=0){dulu??=B[i].o[p[i]];akibat??=$"{B[i].nama}: {sebab[i]}";continue;}Tabur.Di(pn.akar,pn.utama);nilai.Add(NilaiLab.Coba(coba));Ingat(dulu,akibat,tepat,coba);yield return Utama("Lanjut");yield break;}}
 /// Berjalan ke satu titik dan menunggu sampai tiba.
 protected IEnumerator Jalan(Vector3 p,float laju=1.2f,Tokoh t=null){t??=Tuan;t.duduk=false;var g=t.GetComponent<Penggerak>();g.hadap=null;g.Ke(new[]{p},Antarmuka.Otomatis!=null?6:laju);for(float w=0;w<12&&!g.Sampai;w+=Time.deltaTime)yield return null;}
 protected static WaitForSecondsRealtime Jeda(float s)=>new(Antarmuka.Otomatis!=null?.05f:s);
}}
