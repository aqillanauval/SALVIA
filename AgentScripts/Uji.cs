using UnityEngine.InputSystem;using UnityEngine.InputSystem.LowLevel;using System.Linq;using UnityEngine;using UnityEngine.UIElements;using RWB;
/// Dipakai saat mode Play: menjalankan Robot dan membaca catatannya.
public static class Uji{
 public static string Main(string a){if(!Permainan.Ini.misi)Permainan.Ini.ui.MenuUtama();var p=a.Split(',');if(Permainan.Ini&&Permainan.Ini.misi)Permainan.Ini.StartCoroutine(Permainan.Ini.KeMenu());Time.timeScale=p.Length>2?float.Parse(p[2]):1;Robot.Potret=p.Length>3&&p[3]!=""?"Screenshots/"+p[3]:null;Robot.Hanya=p.Length>4?p[4]:null;Robot.Main(int.Parse(p[0]),int.Parse(p[1]));return "mulai";}
 public static string Baca(string dari){int n=int.Parse(dari);return (Robot.Berjalan?"BERJALAN ":"BERHENTI ")+Robot.Catatan.Count+" fps "+(1/Time.smoothDeltaTime).ToString("0")+"\n"+string.Join("\n",Robot.Catatan.Skip(n).Take(60));}
 /// Uji acak: "misi,detik,benih,skala[,stasiun]" atau "baca".
 public static string Acak(string a){if(a=="baca")return (Monyet.Berjalan?"BERJALAN\n":"SELESAI\n")+string.Join("\n",Monyet.C);var p=a.Split(',');Time.timeScale=float.Parse(p[3]);Monyet.Mulai(int.Parse(p[0]),float.Parse(p[1]),int.Parse(p[2]),p.Length>4?p[4]:null);return "mulai";}
 public static string Tekan(string a){if(a=="mulai"){UjiTombol.Mulai();return a;}return (UjiTombol.Selesai?"SELESAI\n":"BERJALAN\n")+string.Join("\n",UjiTombol.C);}
 public static string Simpan(string n){Simpanan.Uji=true;var s=Permainan.Ini.simpan;s.mulai=true;s.misi=s.terbuka=int.Parse(n);Permainan.Ini.ui.MenuUtama();return "ok";}
 public static string Siap(string _)=>Permainan.Ini&&Permainan.Ini.ui&&Permainan.Ini.ui.DiMenu&&!Permainan.Ini.ui.TabirPenuh?"SIAP":"belum";
 public static string Foto(string n){ScreenCapture.CaptureScreenshot("Screenshots/"+n+".png",2);return Screen.width+"x"+Screen.height;}
 /// Menekan tombol yang tulisannya memuat t, atau "?" untuk melihat daftar tombol.
 public static string Klik(string t){var B=Permainan.Ini.ui.GetComponent<UIDocument>().rootVisualElement.Query<Button>().ToList();if(t=="?")return string.Join(" | ",B.Select(b=>b.text));var x=B.FirstOrDefault(b=>b.text.Contains(t));if(x==null)return "tidak ada";using(var e=NavigationSubmitEvent.GetPooled()){e.target=x;x.SendEvent(e);}return "ok";}
 /// Main tanpa robot: matikan jawaban otomatis, lalu jalankan interaksi yang tulisannya memuat t.
 public static string Pakai(string t){Simpanan.Uji=true;Antarmuka.Otomatis=null;var P=Permainan.Ini;var i=Interaksi.Semua.FirstOrDefault(x=>x.aksi!=null&&x.label.Contains(t));if(!i)return "tidak ada: "+string.Join("; ",Interaksi.Semua.Select(x=>x.label));P.pemain.Pindah(i.transform.position+i.transform.forward*1.3f,i.transform.eulerAngles.y+180);P.Mulai(i.aksi());return "ok";}
 /// Menekan tombol papan ketik satu per satu, misal "Space,Space,Enter". "Space*8" mengulang.
 public static string Ketik(string a){Simpanan.Uji=true;Antarmuka.Otomatis=null;InputSystem.settings.backgroundBehavior=InputSettings.BackgroundBehavior.IgnoreFocus;InputSystem.settings.editorInputBehaviorInPlayMode=InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;Permainan.Ini.StartCoroutine(J());return "ok";
  System.Collections.IEnumerator J(){foreach(var b in a.Split(',')){var q=b.Split('*');var k=(Key)System.Enum.Parse(typeof(Key),q[0]);for(int i=0;i<(q.Length>1?int.Parse(q[1]):1);i++){InputSystem.QueueStateEvent(Keyboard.current,new KeyboardState(k));yield return new WaitForSecondsRealtime(.07f);InputSystem.QueueStateEvent(Keyboard.current,new KeyboardState());yield return new WaitForSecondsRealtime(.25f);}}}}
 public static string Misi(string n){Simpanan.Uji=true;Antarmuka.Otomatis=null;Time.timeScale=1;Permainan.Ini.MulaiMisi(int.Parse(n));return "ok";}
 /// Memanggil layar UI menurut nama, misal "Dasbor,2".
 public static string Peta(string _){Permainan.Ini.misi.BukaPeta();return "ok";}
 public static string Layar(string a){var p=a.Split(',');var u=Permainan.Ini.ui;var m=u.GetType().GetMethods(System.Reflection.BindingFlags.Instance|System.Reflection.BindingFlags.Public|System.Reflection.BindingFlags.NonPublic).First(x=>x.Name==p[0]&&x.GetParameters().Length==p.Length-1);var q=m.GetParameters();m.Invoke(u,p.Skip(1).Select((x,i)=>q[i].ParameterType==typeof(int)?(object)int.Parse(x):x).ToArray());return "ok";}
}
