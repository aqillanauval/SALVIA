using System.Collections.Generic;using System.Linq;using UnityEngine;
namespace RWB{
/// Letak delapan lokasi dan garis jalan tiap ruas di kampus (meter, x timur, z utara). Pasangannya: Aturan/MedanKampus.
public static class Rute{
 public static readonly Dictionary<string,Vector3> Titik=new(){["F"]=P(-12,-31),["G"]=P(101,-26.5f),["K"]=P(134,-34),["V"]=P(114.5f,-124),["L"]=P(-49,48),["B"]=P(-22,119.5f),["R"]=P(133.2f,51),["S"]=P(170,87.4f)};
 public static readonly Dictionary<string,Vector3[]> Garis=new(){
  ["FG"]=G(-12,-31,-4,-36,4,-36.4f,12,-34.4f,38,-34.5f,60,-35.8f,76,-36.8f,87,-36.4f,96,-31,101,-26.5f),
  ["GR"]=G(101,-26.5f,105.8f,-22,106.4f,-4.5f,125.4f,-4.5f,133.9f,-4.5f,134.8f,4,135.2f,20,135,40,133.2f,51),
  ["GK"]=G(101,-26.5f,106,-30,124,-31,130,-31.6f,134,-34),
  ["KR"]=G(134,-34,134,-20,134.1f,-6,134.8f,4,135.2f,20,135,40,133.2f,51),
  ["FL"]=G(-12,-31,-34,-24,-43,-14.5f,-58,-12.6f,-69,-12.4f,-79,-11.5f,-70,4,-58,24,-50,31,-45.5f,40,-49,48),
  ["LB"]=G(-49,48,-43.5f,46.5f,-39.6f,57,-34.4f,74,-29.5f,90,-23.2f,108,-22,119.5f),
  ["BR"]=G(-22,119.5f,-3,119.6f,10,118.7f,30,117.4f,70,114.6f,107,112.2f,127,110.6f,128.4f,92,131,76,131.6f,62,133.2f,51),
  ["VK"]=G(114.5f,-124,116.6f,-85,119.6f,-46,122,-35,130,-31.6f,134,-34),
  ["RS"]=G(133.2f,51,131.6f,62,131,76,134,85,142,88.6f,158,88,170,87.4f)};
 /// Letak hambatan pada ruas (0–1 dari titik pertama), tempat orang berhenti bila tidak bisa lewat.
 public static readonly Dictionary<string,float> Hambatan=new(){["FG"]=.55f,["GR"]=.42f,["GK"]=.5f,["KR"]=.10f,["FL"]=.60f,["LB"]=.42f,["BR"]=.35f,["VK"]=.5f,["RS"]=.4f};
 static Vector3 P(float x,float z)=>new(x,0,z);
 static Vector3[] G(params float[] a)=>Enumerable.Range(0,a.Length/2).Select(i=>P(a[i*2],a[i*2+1])).ToArray();
 public static float Panjang(Vector3[] g){float s=0;for(int i=1;i<g.Length;i++)s+=Vector3.Distance(g[i-1],g[i]);return s;}
 /// Titik dan arah pada bagian u (0–1) dari sebuah garis.
 public static (Vector3 p,Vector3 arah) Pada(Vector3[] g,float u){float s=Mathf.Clamp01(u)*Panjang(g);for(int i=1;i<g.Length;i++){float l=Vector3.Distance(g[i-1],g[i]);if(s<=l||i==g.Length-1)return(Vector3.Lerp(g[i-1],g[i],l>0?s/l:0),(g[i]-g[i-1]).normalized);s-=l;}return(g[0],Vector3.forward);}
 /// Jarak p ke garis dan letaknya (0–1).
 public static (float jarak,float u) Dekat(Vector3[] g,Vector3 p){p.y=0;float total=Panjang(g),s=0,jm=1e9f,um=0;for(int i=1;i<g.Length;i++){var d=g[i]-g[i-1];float l=d.magnitude,t=Mathf.Clamp01(Vector3.Dot(p-g[i-1],d)/(l*l)),j=Vector3.Distance(p,g[i-1]+d*t);if(j<jm){jm=j;um=(s+t*l)/total;}s+=l;}return(jm,um);}
 public static Vector3[] Dari(string kode,string asal){var g=Garis[kode];return kode[..1]==asal?g:g.Reverse().ToArray();}
 public static string Terdekat(Vector3 p,out float jarak){string n=null;jarak=1e9f;foreach(var(k,v)in Titik){float d=Vector2.Distance(new(p.x,p.z),new(v.x,v.z));if(d<jarak){jarak=d;n=k;}}return n;}
 /// Batang pohon dan kendaraan yang menutupi jalur misi tidak digambar.
 public static bool Halangi(Vector3 p,float r)=>Garis.Values.Any(g=>Dekat(g,p).jarak<r);}
}
