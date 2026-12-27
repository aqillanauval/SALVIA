using System;using System.Collections;using System.Collections.Generic;using System.Linq;using UnityEngine;using RWB.Aturan;
namespace RWB{
/// ACCESS LAB: ruang belajar di antara misi. Mengatur tuan rumah tiap stasiun, menjalankan mini-game, menaruh lencana, dan mengantar pemain kembali ke cerita.
public class RuangLab:Misi{
 public static int Lanjut=-1;/** Misi yang dituju sesudah keluar; -1 = menu utama. */public static string Saran;public MiniGame main;Transform model;readonly Dictionary<string,GameObject> medali=new();readonly List<GameObject> keluaran=new();
 public override string Judul=>"ACCESS LAB";protected override bool BolehPergi=>false;
 public override IEnumerable<(string ikon,Color w,string t)> Ringkasan(){foreach(var l in DataLencana.Semua){bool y=Sm.Lencana(l.tokoh);yield return(y?"bintang":"tanya",y?Ikon.Kuning:Ikon.Redup,$"{Permainan.Nama[l.tokoh]}: {Bintang(l.tokoh)}, {(y?$"lencana {l.nama} sudah didapat":"lencananya menunggu")}");}}
 public override IEnumerable<(string ikon,Color w,string t)> Alat(){yield return("ukur",Ikon.Teal,"PetaAkses di ponsel mengukur keadaan, sedangkan kesimpulannya tetap dari kamu");foreach(var d in DataMini.Semua)if(Sm.Bintang(d.id))yield return("cek",Ikon.Hijau,d.info[0]);}
 string Bintang(string t)=>$"{Sm.JumlahBintang(t)} dari {DataMini.Milik(t).Length} bintang";static bool Lengkap=>DataLencana.Semua.All(l=>Permainan.Ini.simpan.Lencana(l.tokoh));static bool Penuh=>Permainan.Ini.simpan.JumlahBintang()==DataMini.Semua.Length;
 public override void BukaPeta()=>UI.PapanLencana();
 public override IEnumerator Jalan(){yield return P.Masuk("AccessLab","pintu",Susun);P.suara.Musik("santai",.45f);Arahkan();if(Sm.lab.Count==0){yield return P.Kunci(Bicara("lab.sambut"));}yield return Tunggu("keluar");if(Lanjut>=0)P.MulaiMisi(Lanjut);else P.StartCoroutine(P.KeMenu());}
 void Susun(){model=FindAnyObjectByType<Denah>().transform;foreach(Transform a in model)if(a.name.StartsWith("lab_")&&a.name!="lab_ruang")a.gameObject.SetActive(false);
  HadirDi("naya","naya","Senang");AjakBicara("naya",()=>Bicara(Penuh?"lab.bintang":Lengkap?"lab.penuh":Sm.lab.Count==0?"lab.sambut":"lab.lagi"));foreach(var l in DataLencana.Semua){HadirDi(l.tokoh,l.tokoh);papanNama[l.tokoh]=AjakBicara(l.tokoh,()=>Tamu(l.tokoh),"Main bersama "+Permainan.Nama[l.tokoh]).tanda;}Papan();
  Pakai("Lihat lencana",P.Tempat("meja").p-Vector3.up*.5f,()=>{UI.PapanLencana();return Kosong();},2.3f);Pintu(Lanjut>=0?$"Lanjut ke {(Lanjut==3?"Jeda":"Misi "+(Lanjut>3?3:Lanjut))}: {Permainan.JudulMisi[Lanjut]}":"Kembali ke menu utama",P.Tempat("keluar").p,"keluar");foreach(var l in DataLencana.Semua)if(Sm.Lencana(l.tokoh))Pajang(l.tokoh,false);if(Lengkap)Umbul();}
 readonly Dictionary<string,Antarmuka.Tanda> papanNama=new();void Papan(){foreach(var(t,n)in papanNama)n.teks.text=$"{Permainan.Nama[t]}, {Bintang(t)}";}
 void Arahkan(){var d=DataMini.Semua.FirstOrDefault(x=>x.id==Saran&&!Sm.Bintang(x.id));if(d!=null)Tujuan($"Ajak bicara {Permainan.Nama[d.tokoh]}. {d.judul} paling berguna untuk misi berikutnya.",P.Tempat(d.tokoh).p);else Tujuan(Penuh?"Semua bintang sudah kamu kumpulkan. Setiap permainan boleh diulang kapan saja.":$"Ajak bicara siapa saja untuk bermain. Kamu sudah mengumpulkan {Sm.JumlahBintang()} dari {DataMini.Semua.Length} bintang.");}
 // ---- menjalankan mini-game
 IEnumerator Tamu(string t){yield return Bicara($"lab.{t}.{(DataMini.Milik(t).All(d=>Sm.Lab(d.id)==null)?"kenal":"lagi")}");DataMini d=null;bool lanjutan=false;yield return UI.PilihMini(t,(x,y)=>(d,lanjutan)=(x,y));if(d==null)yield break;
  if(Sm.Lab(d.id)==null)yield return Bicara($"lab.{d.id}.kenal");
  for(bool ulang=true;ulang;){ulang=false;var(p0,a0)=(P.pemain.transform.position,P.pemain.transform.eulerAngles.y);main=(MiniGame)gameObject.AddComponent(d.pengendali);main.Siap(this,d,lanjutan);yield return main.Mulai();bool batal=main.batal;P.pemain.Pindah(p0,a0);var(tp,ta)=P.Tempat(t);T(t).duduk=false;G(t).Pindah(tp,ta);
   if(batal){Destroy(main);main=null;yield break;}foreach(var k in new[]{"k1","k2"}){tanda.Remove("benar");yield return Bicara($"lab.{d.id}.{k}");main.putus.Add(tanda.Contains("benar")?100:0);}
   var h=main.Nilai;Destroy(main);main=null;bool dulu=Sm.Bintang(d.id),punya=Sm.Lencana(t);Sm.SetLab(h);bool baru=!dulu&&Sm.Bintang(d.id),lencana=!punya&&Sm.Lencana(t);if(baru)foreach(var i in d.info)Sm.Catat(i);Sm.Simpan();Papan();if(baru){P.suara.Bunyi("selesai",.7f);T(t).Reaksi("Senang",3,1,"sorak");}
   yield return UI.HasilLab(d,h,baru,lencana,y=>ulang=y);if(baru){ulang=false;yield return Bicara($"lab.{d.id}.selesai");}if(lencana){Pajang(t,true);yield return Bicara($"lab.{t}.lencana");if(Lengkap){Umbul();P.suara.Bunyi("selesai");yield return Bicara("lab.penuh");}}if(baru&&Penuh)yield return Bicara("lab.bintang");}
  Arahkan();}
 // ---- benda
 /// Menyalin benda dari model ruang. Semua salinan dibuang bersama lewat Bereskan.
 public GameObject Ambil(string n,Vector3 p,float arah=0){var g=Instantiate(model.Find("lab_"+n).gameObject);g.name=n;g.transform.SetPositionAndRotation(p,Quaternion.Euler(0,arah,0));g.SetActive(true);keluaran.Add(g);return g;}
 public T Titip<T>(T g)where T:UnityEngine.Object{if(g is GameObject o)keluaran.Add(o);return g;}
 public void Bereskan(){foreach(var g in keluaran)if(g)Destroy(g);keluaran.Clear();}
 Material polos;readonly Dictionary<Color,Material> cat=new();
 /// Bahan polos berwarna, meniru bahan benda di ruang ini.
 public Material Cat(Color w){if(cat.TryGetValue(w,out var m)&&m)return m;polos??=model.Find("lab_kartu").GetComponentInChildren<MeshRenderer>(true).sharedMaterial;m=new Material(polos);m.SetColor("_BaseColor",w);m.SetFloat("_Smoothness",.12f);m.SetFloat("_Metallic",0);return cat[w]=m;}
 readonly Dictionary<string,Material> cetak=new();
 /// Bahan bergambar, misalnya potret tokoh di bidak maket.
 public Material Gambar(string n){if(cetak.TryGetValue(n,out var m)&&m)return m;m=new Material(Cat(Color.white)){name=n};m.SetTexture("_BaseMap",Pustaka.Ini.Gambar(n));return cetak[n]=m;}
 public GameObject Bentuk(PrimitiveType t,Vector3 p,Vector3 u,Color w,Quaternion? r=null){var g=GameObject.CreatePrimitive(t);g.transform.SetPositionAndRotation(p,r??Quaternion.identity);g.transform.localScale=u;g.GetComponent<MeshRenderer>().sharedMaterial=Cat(w);keluaran.Add(g);return g;}
 void Pajang(string t,bool baru){if(medali.ContainsKey(t))return;int i=Array.FindIndex(DataLencana.Semua,l=>l.tokoh==t);float q=Mathf.PI/2+(i-2)*2*Mathf.PI/5;var g=Instantiate(model.Find("lab_lencana_"+t).gameObject);g.SetActive(true);g.transform.position=P.Tempat("meja").p+new Vector3(.78f*Mathf.Cos(q),.002f,.78f*Mathf.Sin(q));g.transform.rotation=Quaternion.Euler(0,-q*Mathf.Rad2Deg+90,0);medali[t]=g;if(baru)StartCoroutine(Muncul(g.transform));}
 IEnumerator Muncul(Transform t){if(P.setelan.kurangiGerak)yield break;var r=t.rotation;for(float u=0;u<1;u+=Time.deltaTime/1.1f){float k=1-Mathf.Pow(1-u,3);t.localScale=Vector3.one*(k+Mathf.Sin(u*Mathf.PI)*.25f);t.rotation=r*Quaternion.Euler(0,360*k,0);yield return null;}t.localScale=Vector3.one;t.rotation=r;}
 /// Hiasan setelah kelima lencana lengkap: tiga untai bendera kecil di bawah plafon.
 void Umbul(){Color[] W={new(.18f,.44f,.71f),new(.94f,.53f,.12f),new(.08f,.56f,.53f),new(.18f,.56f,.36f),new(.72f,.33f,.30f)};var P0=new List<Vector3>();var T0=W.Select(_=>new List<int>()).ToArray();void Untai(Vector3 a,Vector3 b){int n=Mathf.RoundToInt(Vector3.Distance(a,b)/.42f);for(int i=0;i<n;i++){float u=(i+.5f)/n;Vector3 c=Vector3.Lerp(a,b,u)+Vector3.down*(4*u*(1-u)*.42f),s=(b-a).normalized*.14f;int k=P0.Count;P0.AddRange(new[]{c-s,c+s,c+Vector3.down*.30f});T0[i%W.Length].AddRange(new[]{k,k+1,k+2,k,k+2,k+1});}}
  Untai(new(-9.7f,3.45f,2.6f),new(9.7f,3.45f,2.6f));Untai(new(-9.7f,3.45f,7.8f),new(9.7f,3.45f,7.8f));var m=new Mesh{subMeshCount=W.Length};m.SetVertices(P0);for(int i=0;i<W.Length;i++)m.SetTriangles(T0[i],i);m.RecalculateNormals();var g=new GameObject("Umbul-umbul",typeof(MeshFilter),typeof(MeshRenderer));g.GetComponent<MeshFilter>().sharedMesh=m;g.GetComponent<MeshRenderer>().sharedMaterials=W.Select(Cat).ToArray();}
}}
