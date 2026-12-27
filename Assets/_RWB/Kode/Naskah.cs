using System;using System.Collections.Generic;using System.Linq;using UnityEngine;
namespace RWB{
/// Naskah percakapan dari berkas teks di Resources/naskah.
///   == nama          mulai bagian
///   tokoh:raut| teks ucapan (raut boleh kosong). Baris "| teks" = keterangan tanpa pembicara
///   ? pertanyaan     diikuti pilihan:  - teks -> bagian lanjutan (boleh kosong)
///   >> tanda         menyalakan tanda untuk kode misi
public class Naskah{
 public class Baris{public string siapa,raut,teks,tanda;public List<(string teks,string ke)> pilihan;}
 public static readonly Dictionary<string,List<Baris>> Bagian=new();public static readonly Dictionary<string,string> Ganti=new(); // {kunci} di dalam teks
 public static string Isi(string t){foreach(var(a,b)in Ganti)t=t.Replace("{"+a+"}",b);return t;}
 public static void Muat(IEnumerable<TextAsset> L){Bagian.Clear();foreach(var a in L)Urai(a.text,a.name);foreach(var(n,b)in Bagian)foreach(var x in b)if(x.pilihan!=null)foreach(var(t,ke)in x.pilihan)if(ke!=""&&!Bagian.ContainsKey(ke))Debug.LogError($"Naskah {n}: tujuan '{ke}' tidak ada");}
 public static void Urai(string isi,string berkas){List<Baris> kini=null;int no=0;foreach(var mentah in isi.Split('\n')){no++;var s=mentah.Trim();if(s==""||s[0]=='#')continue;
   if(s.StartsWith("==")){var n=s[2..].Trim();if(Bagian.ContainsKey(n))Debug.LogError($"{berkas}:{no} bagian kembar {n}");Bagian[n]=kini=new();continue;}if(kini==null)throw new FormatException($"{berkas}:{no} isi sebelum '=='");
   if(s.StartsWith(">>")){kini.Add(new(){tanda=s[2..].Trim()});continue;}
   if(s[0]=='?'){kini.Add(new(){teks=s[1..].Trim(),pilihan=new()});continue;}
   if(s[0]=='-'){var p=kini.LastOrDefault()?.pilihan??throw new FormatException($"{berkas}:{no} pilihan tanpa '?'");int i=s.LastIndexOf("->");p.Add(i<0?(s[1..].Trim(),""):(s[1..i].Trim(),s[(i+2)..].Trim()));continue;}
   int k=s.IndexOf('|');if(k<0)throw new FormatException($"{berkas}:{no} baris tidak dikenal: {s}");var kepala=s[..k].Split(':');kini.Add(new(){siapa=kepala[0].Trim(),raut=kepala.Length>1?kepala[1].Trim():"",teks=s[(k+1)..].Trim()});}}
}}
