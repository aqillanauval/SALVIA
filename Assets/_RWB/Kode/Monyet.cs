#if UNITY_EDITOR || DEVELOPMENT_BUILD
using System;using System.Collections;using System.Collections.Generic;using System.Linq;using UnityEngine;using UnityEngine.InputSystem;using UnityEngine.InputSystem.LowLevel;using UnityEngine.UIElements;
namespace RWB{
/// Uji acak: bermain sembarangan (menekan tombol apa saja, memakai benda apa saja, menjeda, dan keluar di tengah jalan) untuk mencari galat dan keadaan buntu.
public class Monyet:MonoBehaviour{
 public static readonly List<string> C=new();public static bool Berjalan;static Monyet ini;static readonly Queue<string> jejak=new();int misi;float detik;string stasiun,setelan;System.Random r;Permainan P=>Permainan.Ini;
 /// misi 0-5; stasiun = potongan label interaksi yang diutamakan, misalnya "Main bersama Mika".
 public static void Mulai(int misi,float detik,int benih,string stasiun=null){C.Clear();jejak.Clear();if(ini)Destroy(ini.gameObject);Simpanan.Uji=Application.runInBackground=true;Antarmuka.Otomatis=null;InputSystem.settings.backgroundBehavior=InputSettings.BackgroundBehavior.IgnoreFocus;
#if UNITY_EDITOR
  InputSystem.settings.editorInputBehaviorInPlayMode=InputSettings.EditorInputBehaviorInPlayMode.AllDeviceInputAlwaysGoesToGameView;
#endif
  Application.logMessageReceived-=Galat;Application.logMessageReceived+=Galat;var g=new GameObject("Monyet");DontDestroyOnLoad(g);ini=g.AddComponent<Monyet>();ini.misi=misi;ini.detik=detik;ini.stasiun=stasiun;ini.r=new(benih);ini.setelan=JsonUtility.ToJson(Permainan.Ini.setelan);Berjalan=true;}
 void OnDestroy(){if(!P)return;JsonUtility.FromJsonOverwrite(setelan,P.setelan);P.ui.Terapkan();}
 static void Galat(string t,string s,LogType j){if(!Berjalan||j is not(LogType.Error or LogType.Exception or LogType.Assert))return;string k="GALAT "+t+" | "+string.Join(" < ",s.Split('\n').Where(x=>x.Contains("_RWB")).Take(3));if(!C.Contains(k)){C.Add(k);C.Add($"  misi {(Permainan.Ini.misi?Permainan.Ini.misi.GetType().Name:"-")}, adegan {Permainan.Ini.adegan}, sesudah: "+string.Join(" > ",jejak));}}
 static void Jejak(string t){jejak.Enqueue(t.Length>40?t[..40]:t);if(jejak.Count>9)jejak.Dequeue();}
 static IEnumerator Tekan(Key k){InputSystem.QueueStateEvent(Keyboard.current,new KeyboardState(k));yield return null;yield return null;InputSystem.QueueStateEvent(Keyboard.current,new KeyboardState());yield return null;}
 static bool Tampak(VisualElement e){for(;e!=null;e=e.parent)if(e.resolvedStyle.display==DisplayStyle.None)return false;return true;}
 IEnumerator Start(){yield return new WaitUntil(()=>P&&P.ui);if(P.misi)P.StartCoroutine(P.KeMenu());float w0=Time.realtimeSinceStartup;while(!P.ui.DiMenu||P.ui.TabirPenuh){if(Time.realtimeSinceStartup-w0>25){C.Add("BUNTU: menu utama tidak muncul");Berjalan=false;yield break;}yield return null;}P.simpan=new(){mulai=true,misi=Mathf.Min(misi,4),terbuka=4};P.setelan.awal=true;var akar=P.ui.GetComponent<UIDocument>().rootVisualElement;if(misi==5)P.MulaiLab();else P.MulaiMisi(misi);yield return new WaitUntil(()=>P.misi&&P.misi.nomor==misi);
  float a=Time.realtimeSinceStartup,macet=a;string dulu="";int n=0,pakai=0;var pernah=new HashSet<string>();var mini=new HashSet<string>();
  while(Time.realtimeSinceStartup-a<detik){var B=P.memuat||P.ui.TabirPenuh?new():akar.Query<Button>().Where(b=>b.enabledInHierarchy&&b.focusable&&Tampak(b)&&b.text!="Buka"&&(b.text!=""||b.name!="Keluar")).ToList();
   string kini=$"{P.adegan}|{P.ui.Terbuka}|{P.ui.Bicara}|{P.jeda}|{B.Count}|{string.Join(",",B.Select(b=>b.text))}|{akar.Query<Label>().ToList().Sum(l=>l.text?.Length??0)}|{pakai}";if(kini!=dulu){dulu=kini;macet=Time.realtimeSinceStartup;}
   if(Time.realtimeSinceStartup-macet>30){C.Add($"BUNTU 30 dtk: adegan {P.adegan}, bebas {P.Bebas}, lapis {P.ui.Terbuka}, bicara {P.ui.Bicara}, jeda {P.jeda}, memuat {P.memuat}, tujuan '{(P.misi?P.misi.TujuanKini:"-")}', tombol [{string.Join(", ",B.Select(b=>b.text))}] sesudah: {string.Join(" > ",jejak)}");break;}
   if(P.misi is RuangLab{main:{}m0})mini.Add(m0.GetType().Name);
   if(B.Count>0){/* tombol keluar dan menu dibuat jarang supaya isinya sempat terjelajah */var b=B[r.Next(B.Count)];if(b.text is"Keluar"or"Ke menu utama"or"Ulangi misi"or"Panggil tim penyelamat"&&r.Next(misi==5?14:8)>0)continue;Jejak(b.text==""?"("+b.name+")":b.text);pernah.Add(b.text);Antarmuka.Tekan(b);n++;if(r.Next(12)==0){Antarmuka.Tekan(b);Jejak("(dua kali)");}}
   else if(P.ui.Bicara)yield return Tekan(Key.Space);
   else if(P.Bebas&&P.pemain){int d=r.Next(14);if(d<4){var k=new[]{Key.Escape,Key.Tab,Key.M,Key.Q}[d];Jejak(k.ToString());yield return Tekan(k);}else{var L=Interaksi.Semua.Where(i=>i&&i.aksi!=null).ToList();if(stasiun!=null&&L.Any(i=>i.label.Contains(stasiun)))L=L.Where(i=>i.label.Contains(stasiun)).ToList();if(L.Count>0){var i=L[r.Next(L.Count)];Dekat(i.transform.position);Jejak("pakai "+i.label);pernah.Add(i.label);P.Mulai(i.aksi());pakai++;n++;}}}
   else if(r.Next(40)==0){Jejak("Escape");yield return Tekan(Key.Escape);}
   yield return new WaitForSecondsRealtime(.04f);}
  C.Add($"SELESAI misi {misi}: {n} tekanan, {pernah.Count} tombol dan benda berbeda, {Time.realtimeSinceStartup-a:0} dtk; dimainkan: {string.Join(", ",mini)}; tamat: {string.Join(", ",P.simpan.lab.Select(x=>$"{x.id} {x.paham:0}/{x.terap:0}/{x.putus:0}"))}");Berjalan=false;Destroy(gameObject);}
 void Dekat(Vector3 p){for(int i=0;i<12;i++){var q=p+Quaternion.Euler(0,i*30,0)*Vector3.forward*1.1f;if(Physics.Raycast(q+Vector3.up*1.2f,Vector3.down,out var h,2.6f,~(1<<2),QueryTriggerInteraction.Ignore)&&!Physics.CheckCapsule(h.point+Vector3.up*.62f,h.point+Vector3.up*1.42f,.25f,~(1<<2),QueryTriggerInteraction.Ignore)){P.pemain.Pindah(h.point,Quaternion.LookRotation(p-q).eulerAngles.y);return;}}}
}}
#endif
