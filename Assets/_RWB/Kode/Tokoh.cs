using System.Collections.Generic;using System.Linq;using UnityEngine;
namespace RWB{
/// Satu tokoh: pose lembar karakter, benda di tangan, dan urutan perhitungan tiap gambar. Badan ada di TokohGerak.cs, raut dan gestur di TokohRasa.cs.
public partial class Tokoh:MonoBehaviour{
 public DataTokoh data;public Transform[] tulang;public SkinnedMeshRenderer kepala;public GameObject[] tangan;
 [System.NonSerialized]public Transform tatap;[System.NonSerialized]public bool bicara,duduk,menunduk;[System.NonSerialized]public string barangKa,barangKi,bentukKa; // barang pengganti; "" = tangan kosong
 public string Eks{get;private set;}="diam";public float Laju{get;private set;}
 const int PINGGUL=1,BADAN=2,DADA=3,KEPALA=4,LKI=5,HKI=6,TKI=7,LKA=8,HKA=9,TKA=10,PKI=11,BKI=12,KKI=13,PKA=14,BKA=15,KKA=16;
 static readonly string[] TEGAK={"kopi","kotak","papan","kunci","senter","lap","map","buku"};
 DataTokoh.Pose pose;Dictionary<string,int> bentuk;float[] berat;readonly Dictionary<string,GameObject> bawa=new();
 Transform kursi,tongkat,jalan,payung;Transform[] roda;float putarRoda,acak;bool siap;
 public bool Kursi=>data.kursi;bool samar;
 /// Disembunyikan sementara saat berdiri tepat di depan kamera.
 public void Samar(bool y){if(y==samar)return;samar=y;foreach(var r in GetComponentsInChildren<Renderer>(true))r.forceRenderingOff=y;}
 void Awake(){Siapkan();}
 void Siapkan(){if(siap)return;siap=true;acak=Random.value*10;pose=data.pose[0];
  var m=kepala.sharedMesh;bentuk=Enumerable.Range(0,m.blendShapeCount).ToDictionary(i=>m.GetBlendShapeName(i),i=>i);berat=new float[m.blendShapeCount];
  if(data.kursi){kursi=Barang("kursiRoda",transform);roda=new[]{Barang("roda0",transform),Barang("roda1",transform)};}
  if(data.jalan){jalan=Barang("alatJalan",transform);jalan.localPosition=new Vector3(0,0,.3f);}
  SiapkanGerak();SiapkanRasa();Pasang();}
 static Transform Barang(string n,Transform induk){var a=Pustaka.Ini.alat.transform.Find(n);if(!a)a=Pustaka.Ini.bencana.transform.Find(n);var g=Instantiate(a.gameObject,induk,false);g.name=n;return g.transform;}
 /// Mengubah raut dan sikap; nama ekspresi umum (Senang, Sedih, …) atau khas tokoh (mikir, tegas, …).
 public void Ekspresi(string n){Siapkan();if(string.IsNullOrEmpty(n))n="diam";if(n==Eks)return;Eks=n;pose=data.pose.FirstOrDefault(p=>p.nama==n)??data.pose[0];Pijakan();Pasang();}
 string AlatKi=>barangKi??pose.alatKi??"";string AlatKa=>barangKa??pose.alatKa??"";
 public void Pasang(){string ki=barangKi??pose.alatKi,ka=barangKa??pose.alatKa;foreach(var g in tangan){var s=g.name.Split('_');string w=s[0]=="tanganKi"?pose.ki:pose.ka;if(w=="tunjuk")w="genggam";if((s[0]=="tanganKi"?barangKi:barangKa)=="")w="rileks";if(s[0]=="tanganKa"&&bentukKa!=null)w=bentukKa;if(w is not("rileks" or "genggam" or "buka" or "pegang"))w="rileks";g.SetActive(s[1]==w);}
  foreach(var b in bawa.Values)b.SetActive(false);tongkat=payung=null;Pegang(ki,TKI);Pegang(ka,TKA);}
 void Pegang(string n,int t){if(string.IsNullOrEmpty(n))return;string k=n+t;if(!bawa.TryGetValue(k,out var g)){bool bebas=n=="tongkat"||n.StartsWith("payung");g=Barang(n,bebas?transform:tulang[t]).gameObject;bawa[k]=g;
   if(!bebas){var q=Quaternion.identity;for(int i=t;i>=0;i=Induk[i])q=pose.Q(i)*q;var r=Quaternion.identity;
    if(TEGAK.Contains(n)){r=Quaternion.Euler(0,n=="papan"?20:n is "map" or "buku"?6:0,0)*Quaternion.Euler(n=="papan"?-31.5f:n is "map" or "buku"?-7:0,0,0)*Quaternion.Euler(0,0,n=="kunci"?-14:0);g.transform.localRotation=Quaternion.Inverse(q)*r;}
    var z=n switch{"papan"=>new Vector3(0,-.095f,.064f),"kopi"=>new Vector3(0,-.052f,.036f),"map" or "buku"=>new Vector3(0,-.06f,.05f),"kotak"=>new Vector3(0,-.06f,.022f),_=>TEGAK.Contains(n)?new Vector3(0,-.055f,.024f):Vector3.zero};
    if(n is "map" or "buku")z+=Quaternion.Inverse(q)*new Vector3(0,.095f,.012f);g.transform.localPosition=z;}}
  g.SetActive(true);if(n=="tongkat")tongkat=g.transform;else if(n.StartsWith("payung"))payung=g.transform;}
 static readonly int[] Induk={-1,0,1,2,3,3,5,6,3,8,9,1,11,12,1,14,15};
 static Quaternion X(float d)=>Quaternion.Euler(d,0,0);
 void LateUpdate(){float dt=Time.deltaTime;if(dt<=0)return;var c=UnityEngine.Camera.main;float jauh=c?(c.transform.position-transform.position).sqrMagnitude:0;
  Tubuh(dt,jauh);Wajah(dt,jauh);}
 /// Payung tetap tegak mengikuti tangan, condong melawan angin, dan sesekali tersentak.
 void Payung(){if(!payung)return;float t=Time.time+acak,s=Mathf.PerlinNoise(t*1.7f,3)*Mathf.PerlinNoise(t*.5f,8);payung.position=tulang[TKA].TransformPoint(0,-.055f,.024f)+Vector3.up*.10f;payung.rotation=Quaternion.Euler(0,transform.eulerAngles.y,0)*Quaternion.Euler(9+s*26,0,7+Mathf.Sin(t*2.3f)*4+s*14);}
 void Tongkat(float s,float w){if(!tongkat)return;var h=tulang[TKA].TransformPoint(0,-.055f,.024f);var u=transform.TransformPoint(.12f+(s*.34f-.06f)*w,0.01f+Mathf.Abs(Mathf.Cos(fase*Mathf.PI*2))*.02f*w,.82f);var d=u-h;tongkat.position=h;tongkat.rotation=Quaternion.FromToRotation(Vector3.down,d.normalized);tongkat.localScale=new Vector3(1,d.magnitude/.93f,1);}
}}
