using System.Collections;using System.Collections.Generic;using System.Linq;using System.Reflection;using UnityEngine;using UnityEngine.UIElements;using RWB;using RWB.Aturan;
/// Memotret layar misi yang sedang berjalan dalam beberapa setelan aksesibilitas.
/// Potret "awalan|layar,layar|setelan,setelan|nomor misi (boleh kosong)" → Screenshots/<awalan>00.png …; layar: peta, tokoh, setel, tes; setelan: biasa, kontras, besar, besarkontras, ringkas.
public static class Lihat{
 const BindingFlags S=BindingFlags.Instance|BindingFlags.NonPublic|BindingFlags.Public;static object Isi(object o,string n)=>o.GetType().GetField(n,S)?.GetValue(o);public static bool Sibuk;
 public static string Potret(string a){var p=a.Split('|');Simpanan.Uji=true;Permainan.Ini.StartCoroutine(Jalan(p[0],p[1].Split(','),p[2].Split(','),p.Length>3?int.Parse(p[3]):-1));return "mulai";}
 /// Setelan tetap untuk dipakai bersama robot: "besar", "besarkontras", "biasa".
 public static string Setel(string x){Simpanan.Uji=true;var s=Permainan.Ini.setelan;s.kontras=x.Contains("kontras");s.teks=x.StartsWith("besar")?2:1;Permainan.Ini.ui.Terapkan();return x;}
 static Button Cari(string t)=>Permainan.Ini.ui.GetComponent<UIDocument>().rootVisualElement.Query<Button>().ToList().FirstOrDefault(b=>b.text.Contains(t)||b.Query<Label>().ToList().Any(l=>l.text.Contains(t)));
 static void Tekan(Button b){if(b==null)return;using var e=NavigationSubmitEvent.GetPooled();e.target=b;b.SendEvent(e);}
 static IEnumerator Jalan(string nama,string[] layar,string[] setel,int misi){var P=Permainan.Ini;if(misi>=0){Antarmuka.Otomatis=(_,_)=>0;P.MulaiMisi(misi);yield return new WaitForSecondsRealtime(1);for(float t=0;t<4;t+=Time.unscaledDeltaTime){if(P.memuat||!P.misi||P.misi.nomor!=misi||!P.Bebas)t=0;yield return null;}Antarmuka.Otomatis=null;yield return new WaitForSecondsRealtime(.6f);}var u=P.ui;var s=P.setelan;int n=0;foreach(var id in new[]{"alex","mika","luna","raka","sari"}){if(!P.simpan.Kenal(id))P.simpan.profil.Add(id);foreach(var f in new[]{"setuju","tanda"})(Isi(P.misi,f) as HashSet<string>)?.Add(id);}
  
  if(Isi(P.misi,"s") is Keadaan k)k.belumTahu.Clear();
  foreach(var x in setel){s.kontras=x.Contains("kontras");s.teks=x.StartsWith("besar")?2:1;s.ringkas=x=="ringkas";u.Terapkan();foreach(var l in layar){u.TutupLapis();yield return null;Coroutine c=null;
    if(l=="peta"){P.misi.BukaPeta();yield return new WaitForSecondsRealtime(.3f);Tekan(Cari("Tanya pendapat tim"));}
    if(l=="tokoh")u.Dasbor(1);if(l=="setel")u.Pengaturan(u.TutupLapis,0);
    if(l=="tes"){c=P.StartCoroutine(u.Skenario("tes_stasiun",DaftarTes.Skenario,_=>{}));yield return new WaitForSecondsRealtime(.4f);Tekan(u.GetComponent<UIDocument>().rootVisualElement.Query<Button>().ToList().FirstOrDefault(b=>b.ClassListContains("opsilab")));}
    yield return new WaitForSecondsRealtime(.9f);ScreenCapture.CaptureScreenshot($"Screenshots/{nama}{n++:00}.png");yield return null;yield return null;if(c!=null)P.StopCoroutine(c);}}
  u.TutupLapis();s.kontras=s.ringkas=false;s.teks=1;u.Terapkan();System.IO.File.WriteAllText($"Screenshots/{nama}.selesai","ok");}}
