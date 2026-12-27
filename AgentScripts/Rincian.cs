using System.Linq;using UnityEngine;using RWB;
/// Mode Play: memaksa semua pohon memakai satu tingkat rincian (0 dekat, 1 sedang, 2 jauh) untuk membandingkan warnanya; "asal" mengembalikan.
public static class Rincian{
 public static string Paksa(string a){foreach(var s in Object.FindObjectsByType<PenyebarSalinan>(FindObjectsSortMode.None))foreach(var j in s.data.jenis)if(j.nama.StartsWith("p-"))j.batas=a=="asal"?new[]{36f,125,4000}:Enumerable.Range(0,3).Select(z=>z>=int.Parse(a)?4000f:0f).ToArray();PenyebarSalinan.MutuGlobal=a=="asal"?.75f:1+int.Parse(a)*.001f;return a;}
 /// Kamera tetap: "x,z,h,xt,zt,ht,fov"; menghentikan pemandangan menu dan menyembunyikan antarmuka.
 public static string Kamera(string a){var f=a.Split(',').Select(x=>float.Parse(x,System.Globalization.CultureInfo.InvariantCulture)).ToArray();var P=Permainan.Ini;P.StopAllCoroutines();P.ui.GetComponent<UnityEngine.UIElements.UIDocument>().rootVisualElement.style.display=UnityEngine.UIElements.DisplayStyle.None;var c=Camera.main;c.transform.position=new(f[0],f[2],f[1]);c.transform.LookAt(new Vector3(f[3],f[5],f[4]));c.fieldOfView=f[6];return "ok";}
 /// Rata-rata warna linear titik hijau dalam gambar Screenshots/<a>.png.
 public static string Terang(string a){var t=new Texture2D(2,2);t.LoadImage(System.IO.File.ReadAllBytes("Screenshots/"+a+".png"));double r=0,g=0,b=0;int n=0;foreach(var x in t.GetPixels())if(x.g>x.r*1.12f&&x.g>x.b*1.25f){var l=x.linear;r+=l.r;g+=l.g;b+=l.b;n++;}Object.Destroy(t);return $"{a}: {n} titik, r {r/n:0.000} g {g/n:0.000} b {b/n:0.000}";}}
