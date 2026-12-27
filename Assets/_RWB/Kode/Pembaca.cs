using System.Linq;using UnityEngine;using UnityEngine.Accessibility;using UnityEngine.UIElements;
namespace RWB{
/// Jembatan ke pembaca layar milik sistem (Narrator di Windows). Diam bila pembaca layarnya mati.
/// shortcut: hanya mengumumkan teks dan tombol yang disorot, pakai AccessibilityHierarchy bila pemain netra ikut merancang navigasinya.
public static class Pembaca{
 public static bool Hidup=>AssistiveSupport.isScreenReaderEnabled;
 public static void Ucap(string t){if(Hidup&&!string.IsNullOrEmpty(t))AssistiveSupport.notificationDispatcher.SendAnnouncement(System.Text.RegularExpressions.Regex.Replace(t,"<[^>]+>",""));}
 /// Nama elemen yang sedang disorot, ditambah nama barisnya di halaman setelan.
 public static string Sebut(VisualElement e){if(e==null)return null;string isi=e is Button b&&b.text!=""?b.text:string.Join(", ",e.Query<Label>().ToList().Select(l=>l.text).Where(x=>x!=""));for(var p=e.parent;p!=null;p=p.parent)if(p.ClassListContains("setel")){var n=p.Q<Label>();if(n!=null&&n.text!=isi)isi=n.text+": "+(e is Slider s?Mathf.RoundToInt(s.value*100)+"%":isi);break;}return e is Button&&!e.enabledInHierarchy?isi+", belum bisa dipilih":isi;}
}}
