using System;using System.Collections;using System.Collections.Generic;using System.Linq;using UnityEngine;using RWB.Aturan;
namespace RWB{
/// Dasar semua misi: percakapan, tujuan, benda yang bisa dipakai, dan perpindahan tempat.
public abstract class Misi:MonoBehaviour{
 public int nomor;protected Permainan P=>Permainan.Ini;protected Antarmuka UI=>P.ui;protected Simpanan Sm=>P.simpan;public string TujuanKini{get;private set;}
 public virtual string Judul=>(nomor==3?"Jeda":"Misi "+(nomor>3?3:nomor))+": "+Permainan.JudulMisi[nomor];protected readonly HashSet<string> tanda=new();protected int PerFase(int dasar)=>dasar+(P.setelan.santai?1:0);
 public abstract IEnumerator Jalan();public virtual IEnumerable<(string ikon,Color w,string t)> Ringkasan(){yield break;}
 public virtual IEnumerable<(string ikon,Color w,string t)> Alat(){yield return("ukur",Ikon.Teal,"PetaAkses di ponsel: mengukur, tidak menyimpulkan");yield return("alat",Ikon.Redup,"Alat tim akan tersedia saat rencana dimulai");}
 /// Peta bebas: melihat kampus dan pindah cepat tanpa memakan langkah.
 public virtual void BukaPeta(){if(!P.diKampus){UI.Toast("Peta kampus baru bisa dibuka setelah kamu keluar dari gedung.","tanya");return;}UI.PetaBesar("Peta kampus",e=>{e.Add(Antarmuka.Tx("Pilih lokasi untuk langsung pergi ke sana. Tenang saja, berjalan-jalan tidak memakan langkah.","lipat redup"));foreach(var c in Sm.catatan.Take(6)){var l=Antarmuka.Tx("• "+c,"lipat");l.style.marginTop=8;e.Add(l);}},GayaPeta,k=>PergiKe(k));}
 protected virtual (Color,bool,string) GayaPeta(string r)=>(new Color(1,1,1,.8f),false,null);
 protected virtual bool BolehPergi=>true;
 public void PergiKe(string k){UI.TutupLapis();if(!BolehPergi)return;P.Mulai(J());IEnumerator J(){yield return UI.Tutup();var p=Rute.Titik[k];P.pemain.Pindah(p+new Vector3(1.6f,0,-1.2f),k switch{"F"=>10,"G"=>-80,"K"=>200,"V"=>180,"L"=>300,"B"=>40,"R"=>80,_=>0});SetelahPindah(k);yield return new WaitForSeconds(.15f);yield return UI.Buka(.35f);}}
 protected virtual void SetelahPindah(string k){}
 protected void Tujuan(string t,Vector3? di=null){TujuanKini=t;P.Tujuan(t,di);}protected void Tujuan(string t,string titik)=>Tujuan(t,Rute.Titik[titik]);
 protected Tokoh T(string id)=>P.hadir.TryGetValue(id,out var t)?t:null;protected Penggerak G(string id)=>T(id)?.GetComponent<Penggerak>();
 protected Tokoh Hadir(string id,Vector3 p,float arah,string raut=null)=>P.Hadirkan(id,p,arah,raut);
 /// Kondisi sementara seseorang di misi ini; null berarti seperti biasa.
 public virtual string Kondisi(string id)=>null;
 protected Tokoh HadirDi(string id,string titik,string raut=null,bool duduk=false){var(p,a)=P.Tempat(titik);var t=P.Hadirkan(id,p,a,raut);t.duduk=duduk;return t;}
 protected GameObject Benda(string n,Vector3 p,float arah=0){var g=Pustaka.Ini.Benda(n);g.transform.SetPositionAndRotation(p,Quaternion.Euler(0,arah,0));return g;}
 /// Benda pada ruas: u 0–1, geser ke kanan jalan (meter).
 protected GameObject BendaRuas(string n,string ruas,float u,float geser=0,float putar=0,float naik=0){var(p,d)=Rute.Pada(Rute.Garis[ruas],u);return Benda(n,p+Vector3.Cross(Vector3.up,d)*geser+Vector3.up*(.06f+naik),Quaternion.LookRotation(d).eulerAngles.y+putar);}
 protected Interaksi Pakai(string label,Vector3 p,Func<IEnumerator> a,float r=2.4f,bool ikon=true){var i=Interaksi.Baru(label,p,a,r);if(ikon)i.tanda=UI.Pasang(()=>i.Letak+Vector3.up*.3f,label,"",null,14);return i;}
 protected Interaksi AjakBicara(string id,Func<IEnumerator> a,string label=null){var t=T(id);foreach(var lama in t.GetComponentsInChildren<Interaksi>())Destroy(lama.gameObject);var i=Interaksi.Baru(label??"Bicara dengan "+Permainan.Nama[id],Vector3.zero,a,2.8f,t.transform);i.transform.localPosition=Vector3.zero;float h=(t.Kursi?1.45f:1.85f)*t.data.tinggi;i.tanda=UI.Pasang(()=>t.transform.position+Vector3.up*h,Permainan.Nama[id],"","tulis",16);return i;}
 protected Interaksi Ukur(string label,Vector3 p,Action selesai,string catatan,params string[] isi){var i=Interaksi.Baru(label,p,null,4.2f);i.ukur=isi;i.tinggi=1;i.terukur=()=>{Sm.Catat(catatan);if(i.tanda!=null)i.tanda.teks.text=isi[0];selesai?.Invoke();};i.tanda=UI.Pasang(()=>i.Letak+Vector3.up*.4f,"Bisa diukur","ukur","ukur",26);return i;}
 // ---- percakapan
 /// Menjalankan satu bagian naskah. Tanda ">>" masuk ke himpunan `tanda`.
 protected IEnumerator Bicara(string bagian){if(!Naskah.Bagian.TryGetValue(bagian,out var L)){Debug.LogError("Naskah tidak ada: "+bagian);yield break;}bool luar=!UI.Bicara;if(luar)UI.MulaiBicara();
  foreach(var b in L){if(b.tanda!=null){tanda.Add(b.tanda);continue;}
   if(b.pilihan!=null){yield return UI.Pilih(bagian,b.teks==""?null:b.teks,b.pilihan.Select(x=>x.teks).ToArray());var ke=b.pilihan[UI.Pilihan].ke;P.pemain?.Bidik(P.pemain.transform,Lawan);if(ke!="")yield return Bicara(ke);continue;}
   var t=b.siapa!=""?T(b.siapa):null;if(t){if(b.raut!="")t.Ekspresi(b.raut);t.tatap=b.siapa=="vicent"?Lawan:P.pemain?.transform;if(b.siapa!="vicent"){Lawan=t.transform;var g=t.GetComponent<Penggerak>();if(g&&!t.duduk&&!t.menunduk&&g.Sampai)g.hadap=P.pemain.transform.position;}P.pemain?.Bidik(t.transform,b.siapa=="vicent"?Lawan:P.pemain.transform);Hadapkan();foreach(var o in P.hadir.Values)if(o&&o!=t&&(o.transform.position-t.transform.position).sqrMagnitude<36)o.Simak(t);}
   yield return UI.Ucap(b.siapa,b.siapa==""?"":Permainan.Nama.TryGetValue(b.siapa,out var n)?n:b.siapa,Naskah.Isi(b.teks),t);if(t)t.bicara=false;}
  if(luar){P.pemain?.Bidik(null,null);UI.SelesaiBicara();foreach(var t in P.hadir.Values)if(t){t.tatap=null;var g=t.GetComponent<Penggerak>();if(g)g.hadap=null;}Lawan=null;}}
 Transform Lawan;void Hadapkan(){if(!Lawan||!P.pemain||P.pemain.tokoh.duduk||P.pemain.tokoh.menunduk)return;var d=Lawan.position-P.pemain.transform.position;d.y=0;if(d.sqrMagnitude>.05f)P.pemain.transform.rotation=Quaternion.LookRotation(d);P.pemain.tokoh.tatap=Lawan;}
 protected WaitUntil Tunggu(string t)=>new(()=>tanda.Contains(t));
 protected IEnumerator Pilih(string kunci,string tanya,params string[] opsi){bool luar=!UI.Bicara;if(luar)UI.MulaiBicara();yield return UI.Pilih(kunci,tanya,opsi);if(luar)UI.SelesaiBicara();}
 protected static void Hapus(params Component[] c){foreach(var x in c)if(x)Destroy(x.gameObject);}
 /// Pintu menuju tempat lain.
 protected Interaksi Pintu(string label,Vector3 p,string t){return Pakai(label,p,()=>{tanda.Add(t);return Kosong();},2.6f);}
 protected static IEnumerator Kosong(){yield break;}
 protected void Kenalkan(string id){if(!Sm.profil.Contains(id)){Sm.profil.Add(id);UI.Toast($"Profil {Permainan.Nama[id]} terisi. Lihat di dasbor ({Kendali.Tombol(Kendali.Dasbor)}).","orang");}}
 protected void Figuran(params (string id,float x,float z,float a)[] L){foreach(var f in L)Hadir(f.id,new(f.x,0,f.z),f.a);}
 /// Orang lewat yang mondar-mandir di satu garis.
 protected IEnumerator Lalu(string id,Vector3[] g,float laju=1.3f){var t=Hadir(id,g[0],0);var k=t.GetComponent<Penggerak>();while(t){k.Ke(g,laju);yield return new WaitUntil(()=>!t||k.Sampai);yield return new WaitForSeconds(UnityEngine.Random.Range(1f,5f));g=g.Reverse().ToArray();}}
 /// Hambatan kampus yang selalu ada, sesuai perbaikan yang sudah dipilih.
 protected readonly Dictionary<string,GameObject> pasang=new();
 protected void TataKampus(bool dahan=false){pasang.Clear();void B(string k,GameObject g)=>pasang[k]=g;
  B("trotoar",Benda("trotoar",new(134,.06f,-20)));B("tangga",Benda("tanggapintas",new(129.4f,.06f,-4.5f),90));B("kantin",Benda("kantin",new(129.1f,.04f,-43),-90));B("selokan",Benda("selokan",new(131.5f,.05f,-20)));
  foreach(var x in new[]{127f,129.2f,131.4f})Benda("pagarproyek",new(x,.06f,5.6f),0);B("papanrumah",Benda("papanrumah",new(130.6f,.05f,47),-90));B("duga",Benda("dugaair",new(112.6f,.05f,-119),180));
  Perbarui(Sm.perbaikan,dahan);}
 protected void Perbarui(ICollection<string> sudah,bool dahan){void S(string k,bool y,Func<GameObject> f){if(pasang.TryGetValue(k,out var g)&&g){if(!y){Destroy(g);pasang.Remove(k);}}else if(y)pasang[k]=f();}
  S("ramp1",sudah.Contains("ramp"),()=>Benda("ramp",new(134,.06f,-27.05f)));S("ramp2",sudah.Contains("ramp"),()=>Benda("ramp",new(134,.06f,-12.95f),180));S("sumbat",!sudah.Contains("selokan"),()=>Benda("sumbatan",new(131.5f,.05f,-20)));S("dahan",dahan&&!sudah.Contains("dahan"),()=>Benda("dahan",new(134,.05f,-9.2f)));
  var u=Rute.Hambatan["FL"];S("motorsempit",!sudah.Contains("motor"),()=>BendaRuas("motorsempit","FL",u));S("motorrapi",sudah.Contains("motor"),()=>BendaRuas("motorrapi","FL",u));var q=Rute.Hambatan["LB"];S("portal",!sudah.Contains("portal"),()=>BendaRuas("portal","LB",q));S("portalbuka",sudah.Contains("portal"),()=>BendaRuas("portalbuka","LB",q));
  S("lampu1",sudah.Contains("lampu"),()=>LampuDarurat("FL",.52f));S("lampu2",sudah.Contains("lampu"),()=>LampuDarurat("FL",.72f));S("lampu3",sudah.Contains("lampu"),()=>LampuDarurat("LB",.5f));}
 GameObject LampuDarurat(string r,float u){var g=BendaRuas("lampudarurat",r,u,-2.1f,90);var l=new GameObject("sinar").AddComponent<Light>();l.transform.SetParent(g.transform,false);l.transform.localPosition=new(0,2.2f,0);l.type=LightType.Point;l.range=13;l.intensity=9;l.color=new(1,.93f,.78f);l.shadows=LightShadows.None;return g;}
}
/// Misi yang memakai langkah dan fase (misi 2 dan misi 3).
public abstract class MisiLapangan:Misi{
 protected Medan m;protected Keadaan s;public readonly List<string> rombongan=new();protected readonly HashSet<string> dijemput=new(),setuju=new(),pesan=new(),siap=new(),pernahBerangkat=new(),terhalang=new();protected int lolos,gagal,tibaAkhir;readonly List<(Keadaan s,int tiba,string nama)> riwayat=new();protected bool berjalan;
 public string Titik(string id)=>s.letak[id];protected abstract string NamaTitik(string x);protected abstract IEnumerator FaseBaru(int f);protected abstract string KetFase();protected virtual void Selaras(){}
 protected IEnumerable<string> Belum=>s.letak.Where(x=>x.Value!=m.tujuan).Select(x=>x.Key);protected bool Beres=>s!=null&&!Belum.Any();protected int Sisa=>m.batas-s.t;
 protected void Mulai0(Medan m,Keadaan s){this.m=m;this.s=s;berjalan=true;foreach(var n in s.letak.Keys)if(!s.belumTahu.Contains(n))pesan.Add(n);Segarkan();}
 protected void Ingat(string nama)=>riwayat.Add((s.Salin(),tibaAkhir,nama));
 public void Segarkan(){if(s==null)return;int f=m.Fase(s.t);UI.Fase(f,4,m.SisaFase(s.t),m.perFase,KetFase());UI.Orang(s.letak.Keys.Select(n=>{var(ik,w,t)=Status(n);return(n,Permainan.Nama[n],ik,w,t);}));}
 public (string,Color,string) Status(string n)=>dijemput.Contains(n)?("cek",Ikon.Hijau,"Dijemput tim penyelamat"):s.letak[n]==m.tujuan?("cek",Ikon.Hijau,"Aman"):rombongan.Contains(n)?("jalan",Ikon.Teal,"Bersamamu"):s.belumTahu.Contains(n)?("tanya",Ikon.Redup,"Belum menerima kabar"):terhalang.Contains(n)?("tunggu",Ikon.Kuning,"Menunggu dukungan"):!setuju.Contains(n)?("tulis",Ikon.Redup,"Sudah tahu, "+NamaTitik(s.letak[n])):("orang",Ikon.Teal,"Siap, "+NamaTitik(s.letak[n]));
 public override IEnumerable<(string,Color,string)> Ringkasan(){if(s==null)yield break;yield return("tunggu",Ikon.Oranye,$"Fase {m.Fase(s.t)}, sisa {Sisa} langkah sebelum tim penyelamat menjemput");foreach(var n in s.letak.Keys){var(i,w,t)=Status(n);yield return(i,w,Permainan.Nama[n]+": "+t);}}
 protected IEnumerator Langkah(int n){for(int i=0;i<n;i++){int f=m.Fase(s.t);s.t++;Segarkan();P.suara.Bunyi("langkah",.6f);int g=m.Fase(s.t);if(g!=f&&s.t<m.batas){P.suara.Bunyi("fase");yield return FaseBaru(g);}}Selaras();Segarkan();if(s.t>=m.batas&&!Beres)yield return Jemput();}
 protected IEnumerator Tindakan(string a){if(!m.BolehTindakan(a,s))yield break;Ingat(a);s.sudah.Add(a);terhalang.Clear();yield return Langkah(m.biaya[a]);Selaras();Segarkan();}
 protected IEnumerator Kabari(string n){Ingat("kabari "+n);s.belumTahu.Remove(n);pesan.Add(n);yield return Langkah(1);}
 protected virtual Halangan Cek(Ruas r,string n)=>m.Periksa(r,n,s,s.t,rombongan,true);
 /// Orang yang tidak bisa lewat berhenti dan menjelaskan sebabnya. Mengembalikan true bila masih ada yang bisa jalan.
 protected IEnumerator PeriksaRombongan(Ruas r){foreach(var n in rombongan.ToArray()){var h=Cek(r,n);if(h==Halangan.Tidak){siap.Add(n);continue;}gagal++;rombongan.Remove(n);terhalang.Add(n);if(G(n))G(n).Ikuti(null,0);P.suara.Bunyi("terhalang");yield return Bicara(Naskah.Bagian.ContainsKey($"h.{n}.{h}")?$"h.{n}.{h}":$"h.{h}");TerhentiDi(n,r,h);Segarkan();}}
 protected virtual void TerhentiDi(string n,Ruas r,Halangan h){}
 protected IEnumerator Tiba(Ruas r){Ingat($"antar {string.Join("+",rombongan)} lewat {r.nama}");lolos+=rombongan.Count;foreach(var n in rombongan){pernahBerangkat.Add(n);m.Pindahkan(n,r,s);}var L=rombongan.ToArray();yield return Langkah(r.langkah);tibaAkhir=Mathf.Max(tibaAkhir,s.t);foreach(var n in L)if(s.letak[n]==m.tujuan)yield return Aman(n,false);Segarkan();}
 protected virtual IEnumerator Aman(string n,bool mandiri){rombongan.Remove(n);if(G(n))G(n).Ikuti(null,0);UI.Toast($"{Permainan.Nama[n]} sudah aman{(mandiri?", berangkat sendiri":"")}.","cek",Ikon.Hijau);P.suara.Bunyi("aman");yield break;}
 protected IEnumerator Mandiri(string n){var r=m.Mandiri(n,s);if(r==null||r.tiba>m.batas){gagal++;terhalang.Add(n);Segarkan();yield break;}Ingat(n+" berangkat sendiri");lolos++;siap.Add(n);pernahBerangkat.Add(n);setuju.Add(n);rombongan.Remove(n);tibaAkhir=Mathf.Max(tibaAkhir,r.tiba);yield return Berangkat(n,r);s.letak[n]=m.tujuan;yield return Aman(n,true);}
 protected virtual IEnumerator Berangkat(string n,Aturan.Rute r){yield break;}
 /// Rintangan pertama yang menahan n pada rute terpendek; untuk menjelaskan kenapa belum bisa berangkat sendiri.
 protected (Ruas r,Halangan h) Sebab(string n){foreach(var r in m.ruas.Where(r=>r.dari==s.letak[n]||r.ke==s.letak[n]).OrderBy(r=>r.langkah)){var h=m.Periksa(r,n,s,s.t,new[]{n},false);if(h!=Halangan.Tidak)return(r,h);}return(null,Halangan.Tidak);}
 public IEnumerator Jemput(){var L=Belum.ToArray();if(L.Length==0)yield break;Ingat("panggil tim penyelamat");foreach(var n in L){dijemput.Add(n);rombongan.Remove(n);if(G(n))G(n).Ikuti(null,0);}yield return UI.Tutup("Tim penyelamat BPBD menjemput "+string.Join(", ",L.Select(n=>Permainan.Nama[n]))+".");yield return new WaitForSecondsRealtime(Antarmuka.Otomatis!=null?.1f:2.2f);foreach(var n in L){s.letak[n]=m.tujuan;if(T(n))T(n).gameObject.SetActive(false);}Segarkan();yield return UI.Buka();}
 protected Nilai Hitung(){int N=s.letak.Count;var n=new Nilai{k=Nilai.Persen(N-dijemput.Count,N),a=Nilai.Persen(lolos,lolos+gagal),c=Nilai.Persen(s.letak.Keys.Count(x=>pesan.Contains(x)&&setuju.Contains(x)),N),d=Nilai.Persen(siap.Count(x=>s.letak.ContainsKey(x)),N)};Sm.SetNilai(new(){misi=nomor,k=(int)n.k,a=(int)n.a,c=(int)n.c,d=(int)n.d});Sm.Simpan();return n;}
 /// Mencari satu keputusan yang paling menambah waktu, dihitung dengan simulasi yang sama dengan permainannya.
 protected IEnumerator Banding(Action<string> hasil){var R=riwayat.ToArray();var akhir=s.Salin();int ta=Mathf.Max(tibaAkhir,s.t);var M=m;var t=System.Threading.Tasks.Task.Run(()=>{var w=System.Diagnostics.Stopwatch.StartNew();bool B()=>w.ElapsedMilliseconds>9000;var L=R.Select(x=>M.Tercepat(x.s,x.tiba,B)).ToList();if(B())return null;int rugi=0,k=-1;for(int i=0;i<L.Count;i++){int b=i+1<L.Count?(L[i+1].Bisa?L[i+1].tercepat:99):dijemput.Count>0?99:ta;int a=L[i].Bisa?L[i].tercepat:99;if(b-a>rugi){rugi=b-a;k=i;}}return k<0?"":rugi>50?$"Sebelum {Ucapkan(R[k].nama)}, semua orang masih bisa sampai tanpa dijemput. Contohnya: {Ucapkan(L[k].urutan[0])} dulu.":$"Kalau {Ucapkan(L[k].urutan[0])} dulu, bukan {Ucapkan(R[k].nama)}, semua orang bisa sampai {rugi} langkah lebih cepat.";});
  while(!t.IsCompleted)yield return null;if(t.IsFaulted)Debug.LogException(t.Exception);hasil(t.IsFaulted||t.Result==null?null:t.Result==""?"Rencanamu sudah yang paling cepat untuk keadaan ini.":t.Result);}
 static readonly Dictionary<string,string> Kata=new(){["ramp"]="ramp dipasang",["selokan"]="selokan dibersihkan",["motor"]="motor di jalur belakang dipindah",["portal"]="portal motor dibuka",["lampu"]="lampu darurat dipasang",["dahan"]="dahan disingkirkan",["kursi"]="kursi evakuasi diambil",["latih"]="penolong dilatih",["loker"]="loker disingkirkan",["motorRamp"]="motor di ramp dipindah",["panggil tim penyelamat"]="tim penyelamat dipanggil"};
 static string Ucapkan(string x){if(Kata.TryGetValue(x,out var k))return k;foreach(var(i,n)in Permainan.Nama)x=System.Text.RegularExpressions.Regex.Replace(x,$@"\b{i}\b",n);x=x.Replace("+"," dan ").Replace(" mandiri"," berangkat sendiri");if(x.StartsWith("kabari "))x=x[7..]+" dikabari";if(x.StartsWith("kawal ")||x.StartsWith("antar ")){x=x[6..];if(!x.Contains(" lewat "))foreach(var r in Permainan.Ini.misi is MisiLapangan q?q.m.ruas:new())x=x.Replace(" "+r.nama," lewat "+r.nama);x+=" diantar";int i=x.IndexOf(" lewat ");x=x[..i]+" diantar"+x[i..^8];}return x;}
}}
