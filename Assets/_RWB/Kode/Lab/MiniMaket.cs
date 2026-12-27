using System;using System.Collections;using System.Collections.Generic;using System.Linq;using UnityEngine;
namespace RWB{
/// Dasar mini-game di meja maket: papan, benda kecil, bidak bergambar tokoh, garis jalan, dan nama tempat. Koordinatnya meter di atas meja (x -1,1 sampai 1,1; z -0,7 sampai 0,7).
public abstract class MiniMaket:MiniGame{
 protected override float Panggung=>2.2f;
 static readonly Vector3 O=new(3.4f,.78f,6.7f);const float ALAS=.024f;readonly List<Antarmuka.Tanda> nama=new();protected static readonly Color JALAN=new(.93f,.90f,.84f),PILIH=new(.10f,.62f,.57f);
 protected static Vector3 W(float x,float z,float y=0)=>O+new Vector3(x,ALAS+y,z);protected static Vector3 W(Vector2 p,float y=0)=>W(p.x,p.y,y);
 protected override void Tata(){P.pemain.Pindah(new(5.3f,0,6.3f),270);Tuan.duduk=false;Tuan.GetComponent<Penggerak>().Pindah(new(3.0f,0,7.95f),180);Tuan.tatap=null;Isi();}
 /// Menyusun isi papan; dipanggil sekali sebelum mulai.
 protected abstract void Isi();
 protected override void Bersih(){foreach(var n in nama)P.ui.Cabut(n);nama.Clear();lab.Bereskan();Tuan.tatap=null;}
 protected void Alas(string n){var g=lab.Ambil("m_alas_"+n,O);foreach(var c in g.GetComponentsInChildren<Collider>())Destroy(c);}
 protected GameObject Taruh(string n,float x,float z,float arah=0,float besar=1,float y=0){var g=lab.Ambil("m_"+n,W(x,z,y),arah);g.transform.localScale=Vector3.one*besar;foreach(var c in g.GetComponentsInChildren<Collider>())Destroy(c);return g;}
 /// Pita tipis antara dua titik: jalan, lorong, atau dinding rendah.
 protected GameObject Pita(Vector2 a,Vector2 b,float lebar,Color w,float tebal=.004f,float y=0){var d=b-a;var g=lab.Bentuk(PrimitiveType.Cube,W((a+b)/2,y+tebal/2),new(lebar,tebal,d.magnitude+(tebal<.02f?lebar*.5f:0)),w,Quaternion.LookRotation(new(d.x,0,d.y)));Destroy(g.GetComponent<Collider>());return g;}
 protected Antarmuka.Tanda Nama(string t,float x,float z,float y=.12f,string kelas=""){var n=P.ui.Pasang(()=>W(x,z,y),t,("mini "+kelas).Trim(),null,99);n.selalu=true;nama.Add(n);return n;}
 protected void HapusNama(){foreach(var n in nama)P.ui.Cabut(n);nama.Clear();}
 /// Bidak berdiri dengan potret tokoh di dua sisinya.
 protected Transform Bidak(string id,Vector2 p)=>BidakDi(id,W(p));/** Mengembalikan bidak ke satu tempat, tegak lagi. */protected static void Tegak(Transform b,Vector2 p){if(b)b.SetPositionAndRotation(W(p),Quaternion.identity);}
 /// Letak satu benda di papan.
 protected static Vector2 Di(Transform b)=>new(b.position.x-O.x,b.position.z-O.z);
 /// Memotret seluruh papan untuk perbandingan di layar hasil.
 protected void Foto(bool akhir)=>Potret(akhir,O+new Vector3(0,1.22f,-1.62f),O+new Vector3(0,0,.02f));
 /// Ucapan di atas bidak.
 protected void Ujar(Transform b,string t,float lama=3.4f)=>Kata(()=>b?b.position+Vector3.up*.27f:Vector3.zero,t,lama);
 /// Menggerakkan bidak menyusuri titik-titik, sedikit melompat seperti dipindahkan tangan.
 protected IEnumerator Geser(Transform b,IEnumerable<Vector2> titik,float laju=.42f,Action<Vector2> lewat=null){if(Antarmuka.Otomatis!=null)laju=9;float langkah=0;foreach(var t in titik){var a=b.position;var k=W(t);float L=Vector3.Distance(new(a.x,0,a.z),new(k.x,0,k.z)),y0=k.y;for(float s=0;s<L;){s+=Time.deltaTime*laju;langkah+=Time.deltaTime*laju;var p=Vector3.Lerp(new(a.x,y0,a.z),k,Mathf.Clamp01(s/Mathf.Max(L,1e-4f)));if(!P.setelan.kurangiGerak)p.y+=Mathf.Abs(Mathf.Sin(langkah*26))*.012f;b.position=p;lewat?.Invoke(new(p.x-O.x,p.z-O.z));yield return null;}b.position=k;}}
 /// Bidak menggeleng di tempat: tidak bisa lewat.
 protected IEnumerator Geleng(Transform b,bool bunyi=true){if(bunyi)Bunyi(false);if(P.setelan.kurangiGerak||Antarmuka.Otomatis!=null)yield break;var r=b.rotation;for(float t=0;t<.7f;t+=Time.deltaTime){b.rotation=r*Quaternion.Euler(0,Mathf.Sin(t*22)*16*(1-t/.7f),0);yield return null;}b.rotation=r;}
 protected void Bidik(float x=0,float z=.05f,float dekat=0,float lama=1.1f)=>Kamera(O+new Vector3(x*.8f,1.62f-dekat*.62f,-2.62f+z*.5f+dekat*1.17f),O+new Vector3(x,.04f,z),lama);
}
}
