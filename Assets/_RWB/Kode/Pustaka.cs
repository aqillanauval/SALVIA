using System;using System.Collections.Generic;using System.Linq;using UnityEngine;
namespace RWB{
/// Semua aset yang dipanggil lewat nama. Diisi otomatis oleh AgentScripts/Susun.cs.
public class Pustaka:ScriptableObject{
 public Tokoh[] tokoh;public GameObject alat,benda,bencana,tentang;public AudioClip[] suara;public TextAsset[] naskah;public Texture2D[] gambar;public Material hujan,air,cahayaTanda,garis;
 static Pustaka ini;public static Pustaka Ini=>ini?ini:ini=Resources.Load<Pustaka>("Pustaka");
 Dictionary<string,AudioClip> S;Dictionary<string,Texture2D> G;
 public Tokoh Orang(string id)=>tokoh.FirstOrDefault(t=>t.data.id==id);
 public AudioClip Suara(string n)=>(S??=suara.ToDictionary(x=>x.name)).TryGetValue(n,out var c)?c:null;
 public Texture2D Gambar(string n)=>(G??=gambar.Where(x=>x)/* foto tim tidak ikut di repo publik */.ToDictionary(x=>x.name)).TryGetValue(n,out var c)?c:null;
 public GameObject Benda(string n,Transform induk=null){var a=benda.transform.Find(n);if(!a)a=bencana.transform.Find(n);if(!a)a=tentang.transform.Find(n);if(!a)throw new Exception("benda tidak ada: "+n);var g=Instantiate(a.gameObject,induk,false);g.name=n;g.SetActive(true);return g;}
}}
