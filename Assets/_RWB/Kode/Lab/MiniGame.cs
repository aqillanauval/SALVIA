using System;using System.Collections;using System.Collections.Generic;using System.Linq;using UnityEngine;using UnityEngine.UIElements;using UnityEngine.InputSystem;using RWB.Aturan;
namespace RWB{
/// Kerangka semua mini-game: panel, kamera stasiun, soal pilihan, kartu urutan, dan nilai. Turunannya hanya mengisi Main.
public abstract class MiniGame:MonoBehaviour{
 protected RuangLab lab;protected DataMini d;protected PanelLab pn;protected bool lanjutan;protected Permainan P=>Permainan.Ini;protected Tokoh Tuan=>P.hadir[d.tokoh];
 public readonly List<int> paham=new(),terap=new(),putus=new();public bool batal,selesai;
 /// Uji otomatis: menekan tombol yang benar untuk keadaan sekarang.
 public Action Kunci{get;protected set;}
 public NilaiLab Nilai=>new(){id=d.id,paham=NilaiLab.Rerata(paham),terap=NilaiLab.Rerata(terap),putus=NilaiLab.Rerata(putus)};
 public void Siap(RuangLab lab,DataMini d,bool lanjutan){this.lab=lab;this.d=d;this.lanjutan=lanjutan;}
 public IEnumerator Mulai(){P.ui.Hud(false);Tata();pn=P.ui.BukaLab(d,()=>batal=true);yield return null;var c=StartCoroutine(Jalankan());while(!selesai&&!batal)yield return null;StopAllCoroutines();Kunci=null;P.ui.TutupLapis();Bersih();P.ui.Cabut(tv);P.pemain.Tetap(null,null);P.ui.Hud(true);}
 IEnumerator Jalankan(){yield return Main();selesai=true;}
 protected abstract IEnumerator Main();/** Menata benda dan orang sebelum mulai. */protected virtual void Tata(){}/** Mengembalikan stasiun seperti semula. */protected virtual void Bersih(){}
 protected virtual void Update(){if(Kendali.Jeda.WasPressedThisFrame()&&pn?.akar.panel!=null&&pn.akar.enabledInHierarchy)Antarmuka.Tekan(pn.akar.Query<Button>().Where(b=>b.text=="Keluar").First());}
 // ---- kamera: titik yang dilihat berada di tengah bagian layar yang tidak tertutup panel
 Vector3 dari,ke;bool adaKam;protected void Kamera(Vector3 a,Vector3 b,float lama=1.1f){StartCoroutine(J());IEnumerator J(){var kam=P.pemain.kam.transform;var a0=adaKam?dari:kam.position;var b0=adaKam?ke:kam.position+kam.forward*3;float f=pn.akar.resolvedStyle.width/Mathf.Max(1,pn.akar.parent.resolvedStyle.width);if(!(f>.1f&&f<.8f))f=.42f;float geser=Mathf.Atan(f*Mathf.Tan(25*Mathf.Deg2Rad)*P.pemain.kam.aspect)*Mathf.Rad2Deg;var b1=a+Quaternion.AngleAxis(geser,Vector3.up)*(b-a);
   if(!adaKam||P.setelan.kurangiGerak||Antarmuka.Otomatis!=null)lama=0;for(float t=0;t<1&&lama>0;t+=Time.unscaledDeltaTime/lama){float k=t*t*(3-2*t);P.pemain.Tetap(dari=Vector3.Lerp(a0,a,k),ke=Vector3.Lerp(b0,b1,k),false);yield return null;}P.pemain.Tetap(dari=a,ke=b1,!adaKam);adaKam=true;}}
 /// Tulisan di televisi stasiun Mika. Hurufnya mengecil sendiri sampai muat di layarnya.
 protected void Layar(string t){if(tv==null){tv=P.ui.Pasang(()=>new(-5.24f,2.33f,11.74f),"","layarlab",null,99);tv.selalu=true;tv.ujung=new(-3.36f,1.46f,11.74f);}tv.teks.text=t;}Antarmuka.Tanda tv;
 protected static void Bunyi(bool y)=>Permainan.Ini.suara.Bunyi(y?"aman":"terhalang",.5f);
 protected static bool Angka(int i)=>Keyboard.current!=null&&(Keyboard.current[Key.Digit1+i].wasPressedThisFrame||Keyboard.current[Key.Numpad1+i].wasPressedThisFrame);
 protected static T[] Kocok<T>(IEnumerable<T> L)=>L.OrderBy(_=>UnityEngine.Random.value).ToArray();
 protected IEnumerator Utama(string t){bool ya=false;pn.Utama(t,()=>ya=true);Kunci=()=>Antarmuka.Tekan(pn.utama);while(!ya)yield return null;Kunci=null;}
 /// Soal pilihan. Yang salah boleh dicoba lagi; nilainya berkurang sebanyak pilihan yang sudah gugur.
 protected IEnumerator Pilih(string[] o,int benar,string[] umpan,List<int> nilai,Action<int> dipilih=null,bool acak=true){pn.isi.Clear();pn.isi.EnableInClassList("dua",o.Length>5);var urut=acak?Kocok(Enumerable.Range(0,o.Length)):Enumerable.Range(0,o.Length).ToArray();var B=new Button[o.Length];int salah=0;bool ya=false;
  void Jawab(int k){if(ya||!B[k].enabledSelf)return;bool y=ya=k==benar;B[k].AddToClassList(y?"tepat":"keliru");Antarmuka.Tandai(B[k],y);if(!y){salah++;B[k].SetEnabled(false);}pn.Umpan(y,umpan[k]);Bunyi(y);dipilih?.Invoke(k);}
  for(int i=0;i<o.Length;i++){int k=urut[i];B[k]=Antarmuka.Tb($"{i+1}.  {o[k]}",()=>Jawab(k),"opsilab");pn.isi.Add(B[k]);}B[urut[0]].schedule.Execute(()=>B[urut[0]].Focus()).ExecuteLater(60);Kunci=()=>Antarmuka.Tekan(B[benar]);
  while(!ya){for(int i=0;i<o.Length;i++)if(Angka(i))Jawab(urut[i]);yield return null;}nilai?.Add(Mathf.RoundToInt(100f*(o.Length-1-salah)/(o.Length-1)));yield return Utama("Lanjut");}
 /// Soal pilihan dengan sesuatu di atasnya, misalnya kartu atau batang.
 protected IEnumerator Soal(string[] o,int benar,string[] umpan,List<int> nilai,VisualElement atas,Action<int> dipilih=null,bool acak=true){var c=StartCoroutine(Pilih(o,benar,umpan,nilai,dipilih,acak));pn.isi.Insert(0,atas);yield return c;}
 /// Deretan kartu kata: glos isyarat atau papan gambar.
 protected static VisualElement Glos(IEnumerable<string> k)=>Antarmuka.El("gloss",k.Select(x=>(VisualElement)Antarmuka.Tx(x,"")).ToArray());
 /// Kartu yang diberi nomor urut dengan memilihnya satu per satu. periksa mengembalikan tempat salah pertama (-1 = tepat) beserta penjelasannya.
 protected IEnumerator Urutkan(string[] kartu,Func<List<int>,(int i,string kata)> periksa,string tepat,List<int> nilai,Action<List<int>> ubah=null){pn.isi.Clear();var urut=Kocok(Enumerable.Range(0,kartu.Length));var B=new Button[kartu.Length];var pilih=new List<int>();int coba=1;bool ya=false;
  void Segar(){for(int k=0;k<B.Length;k++){int i=pilih.IndexOf(k);B[k].text=(i<0?"–":(i+1).ToString())+"   "+kartu[k];B[k].EnableInClassList("pilih",i>=0);}bool penuh=pilih.Count==kartu.Length;pn.Utama(penuh?"Periksa urutan":null,Periksa);ubah?.Invoke(pilih);}
  void Klik(int k){if(ya)return;if(!pilih.Remove(k))pilih.Add(k);P.suara.Bunyi("pasang",.4f);Segar();}
  void Periksa(){var(i,kata)=periksa(pilih);ya=i<0;Bunyi(ya);if(!ya){coba++;pilih.RemoveRange(i,pilih.Count-i);Segar();}pn.Umpan(ya,ya?tepat:kata);}
  foreach(int k in urut){int q=k;B[k]=Antarmuka.Tb("",()=>Klik(q),"opsilab");pn.isi.Add(B[k]);}Segar();B[urut[0]].schedule.Execute(()=>B[urut[0]].Focus()).ExecuteLater(60);
  Kunci=()=>{if(pilih.Count<kartu.Length)Antarmuka.Tekan(B[pilih.Count]);else Antarmuka.Tekan(pn.utama);};while(!ya){for(int i=0;i<kartu.Length;i++)if(Angka(i))Klik(urut[i]);yield return null;}
  nilai.Add(NilaiLab.Coba(coba));foreach(var b in B)b.SetEnabled(false);yield return Utama("Lanjut");}
 /// Baris nilai dengan tombol kurang dan tambah, bisa dipakai tanpa mouse.
 protected VisualElement Atur(string nama,Func<string> isi,Action<int> ubah){var l=Antarmuka.Tx(isi(),"besar tebal");l.style.width=150;l.style.unityTextAlign=TextAnchor.MiddleCenter;var n=Antarmuka.Tx(nama,"sela lipat");n.style.flexShrink=1;void K(int s){ubah(s);l.text=isi();P.suara.Bunyi("klik",.5f);Pembaca.Ucap(nama+" "+isi());}var a=new RepeatButton(()=>K(-1),350,70){text="–"};var b=new RepeatButton(()=>K(1),350,70){text="+"};foreach(var x in new[]{a,b}){x.AddToClassList("tombol");x.AddToClassList("bulat");x.RegisterCallback<NavigationSubmitEvent>(e=>{K(x==a?-1:1);e.StopPropagation();});}var g=Antarmuka.El("setel",n,a,l,b);g.name=nama;return g;}
 protected VisualElement Saklar(string nama,Func<bool> isi,Action<bool> ubah){Button t=null;void Isi(){t.text=isi()?"Ada":"Belum";t.EnableInClassList("pilih",isi());}t=Antarmuka.Tb("",()=>{ubah(!isi());Isi();},"");Isi();t.style.width=130;var l=Antarmuka.Tx(nama,"lipat sela");l.style.flexShrink=1;var g=Antarmuka.El("setel",l,t);g.name=nama;return g;}
 protected static Vector3 L(float x,float z,float y=0)=>new(x,y,z);
 /// Baris pengaturan: tiap baris punya beberapa pilihan yang diputar dengan tombol kiri dan kanan. Selesai saat tombol utama ditekan. p = pilihan tiap baris (-1 = belum dipilih), kunci = jawaban untuk uji otomatis.
 protected IEnumerator Setel((string nama,string[] o)[] B,int[] p,string tombol,int[] kunci,Action<int> ubah=null){pn.isi.Clear();pn.isi.SetEnabled(true);bool ya=false;var maju=new Button[B.Length];void Utama()=>pn.Utama(p.Any(x=>x<0)?null:tombol,()=>ya=true,false);
  for(int i=0;i<B.Length;i++){int k=i,n=B[i].o.Length;var l=Antarmuka.Tx(p[k]<0?"Belum dipilih":B[k].o[p[k]],"nilaidaur lipat");void Putar(int s){p[k]=p[k]<0?(s>0?0:n-1):(p[k]+s+n)%n;l.text=B[k].o[p[k]];l.RemoveFromClassList("kosong");P.suara.Bunyi("klik",.5f);Pembaca.Ucap(B[k].nama+": "+l.text);ubah?.Invoke(k);Utama();}
   l.EnableInClassList("kosong",p[k]<0);var a=Antarmuka.Tb("\u2039",()=>Putar(-1),"bulat");var b=maju[k]=Antarmuka.Tb("\u203a",()=>Putar(1),"bulat");a.name="Sebelumnya, "+B[k].nama;b.name="Berikutnya, "+B[k].nama;pn.isi.Add(Antarmuka.El("daur",Antarmuka.Tx(B[k].nama,"kecil teal tebal lipat"),Antarmuka.El("baris",a,l,b)));}
  Utama();maju[0].schedule.Execute(()=>maju[0].Focus()).ExecuteLater(60);Kunci=()=>{for(int i=0;i<B.Length;i++)if(p[i]!=kunci[i]){Antarmuka.Tekan(maju[i]);return;}Antarmuka.Tekan(pn.utama);};while(!ya)yield return null;Kunci=null;pn.isi.SetEnabled(false);pn.Utama(null,null);}
 /// Kartu materi bersumber yang dibaca sebelum satu tingkat dicoba. i = nomor catatan milik mini-game ini.
 protected IEnumerator Baca(int ke,int dari,string judul,string teks,params int[] i){pn.Tingkat(ke,dari,judul,teks);foreach(int k in i)pn.isi.Add(Antarmuka.KartuMateri(Materi.Semua[d.id][k]));yield return Utama("Sekarang coba");}
 /// Setel yang diulang sampai semua baris tepat. Baris pertama yang keliru dijelaskan lewat sebab.
 protected IEnumerator SetelTepat((string nama,string[] o)[] B,string tombol,int[] kunci,string[] sebab,string tepat,List<int> nilai,Action<int[]> ubah=null){var p=Enumerable.Repeat(-1,B.Length).ToArray();for(int coba=1;;coba++){yield return Setel(B,p,tombol,kunci,_=>ubah?.Invoke(p));int i=Array.FindIndex(Enumerable.Range(0,p.Length).ToArray(),k=>p[k]!=kunci[k]);Bunyi(i<0);pn.Umpan(i<0,i<0?tepat:$"{B[i].nama}: {sebab[i]}");if(i>=0)continue;nilai.Add(NilaiLab.Coba(coba));yield return Utama("Lanjut");yield break;}}
 /// Berjalan ke satu titik dan menunggu sampai tiba.
 protected IEnumerator Jalan(Vector3 p,float laju=1.2f,Tokoh t=null){t??=Tuan;t.duduk=false;var g=t.GetComponent<Penggerak>();g.hadap=null;g.Ke(new[]{p},Antarmuka.Otomatis!=null?6:laju);for(float w=0;w<12&&!g.Sampai;w+=Time.deltaTime)yield return null;}
 protected static WaitForSecondsRealtime Jeda(float s)=>new(Antarmuka.Otomatis!=null?.05f:s);
}}
