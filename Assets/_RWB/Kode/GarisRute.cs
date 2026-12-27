using System.Collections.Generic;using UnityEngine;using UnityEngine.Rendering;
namespace RWB{
/// Pita rute yang menggambar diri di atas jalan kampus. Dipakai halaman awal dan pembuka.
public class GarisRute:MonoBehaviour{
 static readonly int Warna=Shader.PropertyToID("_Warna"),Ujung=Shader.PropertyToID("_Ujung"),Pudar=Shader.PropertyToID("_Pudar"),Waktu=Shader.PropertyToID("_Waktu");
 public Vector3[] titik;public float panjang,ujung,pudar=1;public Color warna=Teal;Material m;public static readonly Color Teal=new(.10f,1.25f,1.05f),Oranye=new(1.9f,.62f,.12f);
 public static GarisRute Buat(string nama,float lebar,params Vector3[][] ruas){var L=new List<Vector3>();foreach(var g in ruas)foreach(var p in g)if(L.Count==0||(L[^1]-p).sqrMagnitude>.01f)L.Add(p);
  for(int k=0;k<3;k++){var H=new List<Vector3>{L[0]};for(int i=0;i<L.Count-1;i++){H.Add(Vector3.Lerp(L[i],L[i+1],.25f));H.Add(Vector3.Lerp(L[i],L[i+1],.75f));}H.Add(L[^1]);L=H;} // sudut jalan dibulatkan
  var r=new GameObject(nama).AddComponent<GarisRute>();r.titik=L.ToArray();r.panjang=Rute.Panjang(r.titik);var v=new List<Vector3>();var u=new List<Vector2>();var t=new List<int>();float s=0;for(int i=0;i<L.Count;i++){if(i>0)s+=Vector3.Distance(L[i-1],L[i]);var d=(L[Mathf.Min(i+1,L.Count-1)]-L[Mathf.Max(i-1,0)]).normalized;var n=Vector3.Cross(Vector3.up,d)*lebar*.5f;v.Add(L[i]-n+Vector3.up*.7f);v.Add(L[i]+n+Vector3.up*.7f);u.Add(new(s,-1));u.Add(new(s,1));if(i>0){int q=i*2;t.AddRange(new[]{q-2,q,q-1,q-1,q,q+1});}}
  var j=new Mesh{name=nama};j.SetVertices(v);j.SetUVs(0,u);j.SetTriangles(t,0);j.RecalculateBounds();r.gameObject.AddComponent<MeshFilter>().sharedMesh=j;var e=r.gameObject.AddComponent<MeshRenderer>();r.m=e.material=new Material(Pustaka.Ini.garis);e.shadowCastingMode=ShadowCastingMode.Off;e.receiveShadows=false;r.LateUpdate();return r;}
 public Vector3 Di(float meter)=>Rute.Pada(titik,meter/panjang).p;
 void LateUpdate(){m.SetColor(Warna,warna);m.SetFloat(Ujung,ujung);m.SetFloat(Pudar,pudar);m.SetFloat(Waktu,Permainan.Ini.setelan.kurangiGerak?0:Time.unscaledTime);}
 void OnDestroy(){Destroy(m);Destroy(GetComponent<MeshFilter>().sharedMesh);}
}}
