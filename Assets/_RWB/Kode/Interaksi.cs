using System;using System.Collections;using System.Collections.Generic;using UnityEngine;
namespace RWB{
/// Sesuatu yang bisa dipakai dengan tombol E, atau diukur dengan PetaAkses (F).
public class Interaksi:MonoBehaviour{
 public static readonly List<Interaksi> Semua=new();public string label;public Func<IEnumerator> aksi;public float r=2.4f,tinggi=1.2f;public string[] ukur;public Action terukur;public bool sudahUkur;/** Hanya sapaan: selalu kalah dari hal penting di dekatnya. */public bool ringan;
 public Antarmuka.Tanda tanda;void OnEnable()=>Semua.Add(this);void OnDisable(){Semua.Remove(this);}void OnDestroy(){if(tanda!=null&&Permainan.Ini)Permainan.Ini.ui.Cabut(tanda);}
 public Vector3 Letak=>transform.position+Vector3.up*tinggi;
 public static Interaksi Baru(string label,Vector3 p,Func<IEnumerator> aksi,float r=2.4f,Transform induk=null){var g=new GameObject("i: "+label);g.transform.SetParent(induk,false);g.transform.position=p;var i=g.AddComponent<Interaksi>();i.label=label;i.aksi=aksi;i.r=r;return i;}
 public static Interaksi Terdekat(Vector3 p,Vector3 depan,bool ukur){Interaksi b=null;float s=1e9f;foreach(var i in Semua){if(ukur?i.ukur==null:i.aksi==null)continue;var d=i.transform.position-p;if(Mathf.Abs(d.y)>2.2f)continue;d.y=0;float j=d.magnitude;if(j>i.r)continue;float n=j-(j>.05f?Vector3.Dot(d/j,depan):1)*2.3f+(i.GetComponentInParent<Penggerak>()is{ikut:not null}?1.6f:0)+(i.ringan?3:0);if(n<s){s=n;b=i;}}return b;}
}}
