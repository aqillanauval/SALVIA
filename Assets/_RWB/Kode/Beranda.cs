using System;using System.Collections;using System.Collections.Generic;using System.Linq;using UnityEngine;using UnityEngine.UIElements;using UnityEngine.InputSystem;
namespace RWB{
/// Latar halaman utama: kampus saat senja. Kamera menyorot tempat-tempat bergantian, tiap tempat dihuni satu sahabat yang sedang beraktivitas dan bisa disapa.
public class Beranda:MonoBehaviour{
 public static Beranda Ini;Permainan P=>Permainan.Ini;UnityEngine.Camera k;VisualElement lapis,silang;readonly VisualElement[] bingkai=new VisualElement[2];RenderTexture rt;readonly List<Pin> pin=new();float mulai,campur;Vector2 gm,vGm;Coroutine laku;Pin balon;Label balonTeks;readonly Dictionary<string,int> giliran=new();
 class Pin{public Func<Vector3> di;public VisualElement el;public bool ada;}
 class Sorotan{public string nama,siapa;public Vector3 a,b,la,lb;public float fov=48,lama=12;/** Sebagian lebar layar yang tertutup panel di kanan. */public float panel;public Komidi.Isi? pulau;}static Vector3 V(float x,float y,float z)=>new(x,y,z);
 static readonly Sorotan[] S={
  new(){nama="Rektorat Universitas Brawijaya",siapa="vicent",a=V(-38.4f,1.05f,147.8f),b=V(-39.0f,1.22f,148.0f),la=V(-68.4f,7,151.8f),lb=V(-68.4f,7.8f,152.6f)},
  new(){nama="Gedung F FILKOM",siapa="alex",a=V(-44.4f,1.5f,-51.2f),b=V(-42.6f,1.65f,-49.6f),la=V(-28.5f,8.4f,-27),lb=V(-28.3f,9.4f,-27),fov=56},
  new(){nama="Bundaran UB",siapa="luna",a=V(-28.8f,1.9f,94),b=V(-27.2f,1.75f,98.5f),la=V(-4.5f,7,140),lb=V(-4,6.6f,140),fov=46},
  new(){nama="Samantha Krida",siapa="raka",a=V(157,1.45f,82.8f),b=V(158,1.55f,83.5f),la=V(173,6.9f,94.6f),lb=V(173,6.7f,95.2f),fov=58},
  new(){nama="Rumah Layanan Disabilitas",siapa="sari",a=V(128.6f,1.5f,36.2f),b=V(129.2f,1.5f,38),la=V(137.5f,3.9f,54),lb=V(137.3f,3.5f,54),fov=52},
  new(){nama="Perpustakaan",siapa="mika",a=V(-28.4f,1.65f,45.2f),b=V(-29.2f,1.55f,43.8f),la=V(-50,6.4f,57.4f),lb=V(-50,6,56.8f),fov=56},
  new(){nama="Seluruh kampus",a=V(-88,40,-74),b=V(-104,62,-70),la=V(40,0,44),lb=V(40,0,50),fov=44,lama=17}};
/// Sepuluh perhentian halaman Tentang. Yang bertema gedung memakai sorotan halaman awal; yang berpulau melayang di atas kampus.
 static Sorotan Lewat(int i)=>new(){nama=S[i].nama,siapa=S[i].siapa,a=S[i].a,b=S[i].b,la=S[i].la,lb=S[i].lb,fov=S[i].fov,lama=20,panel=.46f};
 static Sorotan Melayang(Komidi.Isi p,Vector3 a,Vector3 l)=>new(){nama="",pulau=p,a=a,b=a+V(.25f,.12f,.2f),la=l,lb=l,fov=40,lama=20,panel=.46f};
 static readonly Sorotan[] T={new(){nama="",a=V(-28.8f,3.2f,94),b=V(-27.6f,3.6f,97),la=V(-4.5f,8,140),lb=V(-4,8.4f,140),fov=50,lama=24},Melayang(Komidi.Isi.Bunga,V(-88,58,-74),V(40,45,44)),Melayang(Komidi.Isi.Maket,V(-104,46,150),V(24,6,30)),Lewat(4),Lewat(1),Lewat(0),Melayang(Komidi.Isi.Prinsip,V(176,46,-64),V(40,8,50)),Melayang(Komidi.Isi.Sdg,V(20,48,-150),V(10,8,20)),Lewat(5),new(){nama="",a=V(-88,30,-74),b=V(-108,66,-72),la=V(40,8,44),lb=V(40,0,50),fov=44,lama=22}};
 Sorotan[] D=S;public Komidi Pulau{get;private set;}
 /// Berpindah ke perhentian Tentang ke-i, atau pulang ke sorotan halaman awal.
 public void Bab(int i){if(D==T&&Kini==i)return;Potret();D=T;Pasang(i);}public void Pulang(){if(D==S)return;Potret();D=S;Pasang(0);}
 static readonly Dictionary<string,string[]> Kata=new(){
  ["vicent"]=new[]{"Kalau senja begini, rektorat kelihatan seperti istana. Tapi menurut PetaAkses, istananya punya tujuh anak tangga.","Peta ini sudah kuukur berkali-kali. Tetap saja aku masih salah belok menuju kantin.","Ayo mulai! Teman-teman sudah menunggu kita di bawah."},
  ["alex"]=new[]{"Kursiku baru dipompa bannya. Kalau mau balapan sampai kantin, aku siap kapan saja.","Plaza ini favoritku karena lantainya rata dari ujung ke ujung. Sederhana, tapi jarang ada.","Kalau mau membantu, tanya saja dulu. Aku galak cuma sebelum makan siang."},
  ["luna"]=new[]{"Aku tahu kamu sedang memandangiku, karena langkahmu tadi berhenti tiba-tiba.","Dari sini ke bundaran ada empat puluh dua langkah. Empat puluh tiga kalau ada motor parkir sembarangan.","Katanya senjanya bagus sekali. Coba ceritakan warnanya, aku penasaran kamu pilih kata apa."},
  ["raka"]=new[]{"Aku datang sepuluh menit lebih awal supaya sempat mengenali ruangannya sebelum ramai.","Papan namanya terdiri dari tiga belas huruf. Sudah kuhitung dua kali dan hasilnya sama.","Sore begini kampus lebih tenang. Aku suka."},
  ["sari"]=new[]{"Eh, Nak! Jangan lupa makan dulu. Nasi pecelnya masih ada kalau kamu cepat.","Alat jalan Ibu ini bukan tanda lemah. Ini tanda Ibu masih mau jalan ke mana-mana.","Ibu berjualan di sini sejak dosen-dosenmu masih jadi mahasiswa."},
  ["mika"]=new[]{"(menulis) Lambaianmu kelihatan jelas dari sini. Nah, begitu cara menyapaku.","(menulis) Aku sedang menulis pesan untuk grup. Isinya: siapa yang menghabiskan camilanku?","(menulis) Aku tidak dengar alarm, tapi aku selalu lihat duluan kalau langit mulai aneh."}};
 public int Kini{get;private set;}public static int Jumlah=>S.Length;public string Nama=>D[Kini].nama;public string Siapa=>D[Kini].siapa;
 public static void Buat(){if(Ini)Destroy(Ini.gameObject);Ini=new GameObject("Beranda").AddComponent<Beranda>();}
 void Awake(){k=UnityEngine.Camera.main;lapis=P.ui.vBeranda;lapis.Clear();P.cuaca.senja=1;silang=Antarmuka.El("penuh");silang.pickingMode=PickingMode.Ignore;silang.style.opacity=0;lapis.Add(silang);lapis.Add(new Hiasan());
  for(int i=0;i<2;i++){var b=bingkai[i]=Antarmuka.El("bingkai "+(i==0?"kiri":"kanan"));b.pickingMode=PickingMode.Ignore;b.style.backgroundImage=Pustaka.Ini.Gambar("bingkai");lapis.Add(b);}
  balonTeks=Antarmuka.Tx("","lipat");balon=Tambah(Antarmuka.El("balonsapa",balonTeks),()=>Kepala()+Vector3.up*.34f);Pasang(0);}
 void OnDestroy(){if(Pulau)Destroy(Pulau.gameObject);if(P){P.cuaca.senja=0;P.cuaca.fokus=0;P.TerapkanMutu();foreach(var t in P.hadir.Values.ToArray())if(t)Destroy(t.gameObject);P.hadir.Clear();}lapis?.Clear();if(rt)rt.Release();if(Ini==this)Ini=null;}
 // ---- sorotan
 public void Geser(int d){Potret();Pasang((Kini+d+S.Length)%S.Length);}
 void Pasang(int i){Kini=i;mulai=Time.unscaledTime;var s=D[i];if(Pulau)Destroy(Pulau.gameObject);Pulau=null;if(s.pulau is{}jenis){var arah=(s.la-s.a).normalized;Pulau=Komidi.Buat(jenis,s.a+arah*(jenis==Komidi.Isi.Bunga?8.7f:8.6f)+Vector3.down*(jenis==Komidi.Isi.Bunga?1.6f:.72f),arah);}P.cuaca.fokus=s.pulau==null?0:5.5f;foreach(var t in P.hadir.Values.ToArray())if(t)Destroy(t.gameObject);P.hadir.Clear();foreach(var p in pin.Where(p=>p!=balon).ToArray()){p.el.RemoveFromHierarchy();pin.Remove(p);}foreach(var g in GetComponentsInChildren<GarisRute>())Destroy(g.gameObject);Tunjuk(balon,false);if(laku!=null)StopCoroutine(laku);if(s.siapa==null&&s.pulau==null)P.BayanganJauh();else P.TerapkanMutu();laku=s.siapa!=null?StartCoroutine(Laku(s.siapa)):D==S?StartCoroutine(Cerita()):null;P.ui.IsiSorotan();}
 /// Gambar terakhir disimpan lalu memudar di atas tempat berikutnya.
 void Potret(){int w=Screen.width,h=Screen.height;if(!rt||rt.width!=w||rt.height!=h){if(rt)rt.Release();rt=new RenderTexture(w,h,24);}var l=k.targetTexture;k.targetTexture=rt;k.Render();k.targetTexture=l;silang.style.backgroundImage=Background.FromRenderTexture(rt);campur=1;silang.style.opacity=1;}
 Tokoh Orang(float x,float z,float arah,string raut=null)=>P.Hadirkan(Siapa,V(x,.05f,z),arah,raut);Vector3 Kepala()=>Siapa!=null&&P.hadir.TryGetValue(Siapa,out var t)&&t?t.tulang[4].position:Vector3.zero;
 IEnumerator Laku(string id){WaitForSeconds J(float s)=>new(s);
  switch(id){
   case"vicent":{var t=Orang(-41.1f,147.5f,300);t.tahan="ponsel";while(true){yield return J(4.2f);t.tahan=null;t.lihat=new Vector2(-34,-8);t.Reaksi("semangat",3,.8f);yield return J(4);t.lihat=new Vector2(30,-4);yield return J(2.4f);t.lihat=null;t.tahan="ponsel";}}
   case"alex":{var t=Orang(-38.8f,-45.4f,40,"yakin");var g=t.GetComponent<Penggerak>();while(true){g.Ke(new[]{V(-34.6f,0,-42.6f)},.9f);yield return new WaitUntil(()=>g.Sampai);t.lihat=new Vector2(26,-16);yield return J(3);t.lihat=null;g.Ke(new[]{V(-38.6f,0,-45.2f)},.9f);yield return new WaitUntil(()=>g.Sampai);yield return J(1.5f);}}
   case"luna":{var t=Orang(-25.6f,101.5f,18);var g=t.GetComponent<Penggerak>();while(true){g.Ke(new[]{V(-22.4f,0,111.5f)},.95f);yield return new WaitUntil(()=>g.Sampai);t.Reaksi("ramah",2,.8f);yield return J(3);g.Ke(new[]{V(-25.2f,0,102)},.95f);yield return new WaitUntil(()=>g.Sampai);yield return J(2);}}
   case"raka":{var t=Orang(161.8f,86.4f,236);while(true){yield return J(3);t.Reaksi("fokus",3,.8f,"angguk",.6f);t.lihat=new Vector2(38,-14);yield return J(4);t.lihat=null;yield return J(3);t.Reaksi("lega",2.4f,.8f);}}
   case"sari":{var t=Orang(132,44.4f,200,"ramah");var g=t.GetComponent<Penggerak>();while(true){g.Ke(new[]{V(131.4f,0,42.6f)},.55f);yield return new WaitUntil(()=>g.Sampai);t.lihat=new Vector2(18,-4);yield return J(4);t.lihat=null;t.Reaksi("Senang",3,.8f);g.Ke(new[]{V(132.6f,0,45.6f)},.55f);yield return new WaitUntil(()=>g.Sampai);yield return J(3);}}
   default:{var t=Orang(-32.7f,46.7f,196);t.tahan="ketik";while(true){yield return J(4);t.tahan=null;t.lihat=new Vector2(-30,-6);t.Reaksi("Senang",3,.8f);yield return J(3.4f);t.lihat=null;t.tahan="ketik";}}}}
 /// Tokoh di sorotan ini menyapa balik; kalimatnya bergantian.
 public void Sapa(){if(Siapa==null||!P.hadir.TryGetValue(Siapa,out var t)||!t)return;var L=Kata[Siapa];giliran.TryGetValue(Siapa,out int g);giliran[Siapa]=g+1;balonTeks.text=L[g%L.Length];Pembaca.Ucap(Permainan.Nama[Siapa]+": "+balonTeks.text);Tunjuk(balon,true);P.suara.Nada(LogoSalvia.Tangga[g%6],.3f);t.tahan=null;t.tatap=k.transform;t.Gerak(g%2==0?"lambai":"dada");t.Reaksi("Senang",3.5f,1);mulai=Mathf.Max(mulai,Time.unscaledTime-D[Kini].lama+7);StopCoroutine(nameof(Usai));StartCoroutine(nameof(Usai));}
 IEnumerator Usai(){yield return new WaitForSecondsRealtime(6);Tunjuk(balon,false);if(Siapa!=null&&P.hadir.TryGetValue(Siapa,out var t)&&t)t.tatap=null;}
 public void Klik(){if(Mouse.current!=null&&Physics.Raycast(k.ScreenPointToRay(Mouse.current.position.ReadValue()),out var h,60,1<<2)&&h.collider.GetComponentInParent<Tokoh>())Sapa();}
 public int DiBawahTetikus()=>Pulau&&Mouse.current!=null?Pulau.DiBawah(k.ScreenPointToRay(Mouse.current.position.ReadValue())):-1;
 // ---- penanda di dunia
 Pin Tambah(VisualElement e,Func<Vector3> di){e.AddToClassList("pin");e.AddToClassList("anim");e.AddToClassList("kecilkan");e.pickingMode=PickingMode.Ignore;lapis.Add(e);var p=new Pin{el=e,di=di};pin.Add(p);return p;}
 static void Tunjuk(Pin p,bool y){if(p.ada==y)return;p.ada=y;p.el.EnableInClassList("kecilkan",!y);}
 /// Rute dari Gedung F putus di sebuah undakan, lalu lima sahabat mencari jalan lain sampai Samantha Krida.
 IEnumerator Cerita(){var potong=Rute.Garis["KR"].Take(1).Append(V(134,0,-27)).ToArray();var a=GarisRute.Buat("rute lama",5,Rute.Garis["FG"],Rute.Garis["GK"],potong);var b=GarisRute.Buat("rute baru",5,Rute.Garis["FL"],Rute.Garis["LB"],Rute.Garis["BR"],Rute.Garis["RS"]);a.transform.SetParent(transform);b.transform.SetParent(transform);
  VisualElement Nama(string t,string ikon=null,Color w=default,string kelas=""){var e=Antarmuka.El("pinnama baris "+kelas,ikon==null?null:new Ikon(ikon,w,20),Antarmuka.Tx(t));e.pickingMode=PickingMode.Ignore;return e;}
  var undakan=Tambah(Nama("Undakan 14 cm","undakan",Ikon.Gelap,"awas"),()=>V(134,3,-26));var tiba=Tambah(Nama("Semua sampai","cek",Ikon.Hijau,"tiba"),()=>V(170,16,87));var asal=Tambah(Nama("Gedung F"),()=>V(-12,3,-31));
  var jarak=new float[5];var orang=new[]{"luna","alex","raka","mika","vicent"}.Select((n,i)=>Tambah(Antarmuka.Foto(n,"pinwajah"),()=>b.Di(jarak[i])+Vector3.up*(4+Mathf.Sin(Time.unscaledTime*3+i)*.4f))).ToArray();
  a.ujung=b.ujung=0;a.pudar=b.pudar=1;yield return null;Tunjuk(asal,true);yield return Naik(2.2f,u=>a.ujung=Mathf.Lerp(0,a.panjang,u));Tunjuk(undakan,true);yield return Naik(.6f,u=>a.warna=Color.Lerp(GarisRute.Teal,GarisRute.Oranye,u));
  float total=b.panjang;yield return Naik(9.5f,u=>{a.pudar=Mathf.Lerp(1,.35f,u*4);b.ujung=total*Mathf.Clamp01(u*1.4f)+.5f;for(int i=0;i<5;i++){float v=Mathf.Clamp01((u-.05f-i*.02f)/.85f);jarak[i]=Mathf.Lerp(0,total-i*8,v*v*(3-2*v));Tunjuk(orang[i],v>0);}if(u>.45f)Tunjuk(undakan,false);});Tunjuk(tiba,true);}
 IEnumerator Naik(float s,Action<float> f){if(P.setelan.kurangiGerak)s=.01f;for(float t=0;t<1;t+=Time.unscaledDeltaTime/s){f(t);yield return null;}f(1);}
 void LateUpdate(){if(!k||P.pemain)return;float dt=Mathf.Min(Time.unscaledDeltaTime,.05f);bool diam=P.setelan.kurangiGerak;var s=D[Kini];float t=Time.unscaledTime-mulai;if(!diam&&t>s.lama&&P.ui.DiMenu){Geser(1);s=D[Kini];t=0;}
  float u=diam?1:Mathf.SmoothStep(0,1,t/(s.lama+1.5f));var m=Mouse.current!=null&&!diam?Mouse.current.position.ReadValue():new Vector2(Screen.width,Screen.height)*.5f;gm=Vector2.SmoothDamp(gm,new Vector2(Mathf.Clamp01(m.x/Screen.width)-.5f,Mathf.Clamp01(m.y/Screen.height)-.5f),ref vGm,.5f,9,dt);
  var a=Vector3.Lerp(s.a,s.b,u);var l=Vector3.Lerp(s.la,s.lb,u);var q=Quaternion.LookRotation(l-a)*Quaternion.Euler(-gm.y*2.2f,gm.x*3.4f,0);if(!diam){float n=Time.unscaledTime;a+=q*V((Mathf.PerlinNoise(n*.16f,1)-.5f)*.06f+gm.x*.16f,(Mathf.PerlinNoise(n*.13f,5)-.5f)*.05f,0);}if(s.panel>0){float lebar=P.setelan.teks>1.3f?.66f:s.panel;q=Quaternion.AngleAxis(Mathf.Atan(Mathf.Tan(s.fov*.5f*Mathf.Deg2Rad)*k.aspect*lebar)*Mathf.Rad2Deg,Vector3.up)*q;}k.transform.SetPositionAndRotation(a,q);k.fieldOfView=s.fov;
  if(campur>0){campur=Mathf.MoveTowards(campur,0,dt/(diam?.3f:1.3f));silang.style.opacity=Mathf.SmoothStep(0,1,campur);}
  float ay=diam?0:Mathf.Sin(Time.unscaledTime*.5f)*5;for(int i=0;i<2;i++)bingkai[i].style.translate=new Translate(-gm.x*46+(i==0?ay:-ay),gm.y*26+ay*.5f-6);
  var z=lapis.contentRect;foreach(var p in pin){var v=k.WorldToViewportPoint(p.di());p.el.style.left=v.x*z.width;p.el.style.top=(1-v.y)*z.height;p.el.style.visibility=v.z>0?Visibility.Visible:Visibility.Hidden;}}
}}
