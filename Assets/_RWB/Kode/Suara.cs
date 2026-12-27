using System.Collections.Generic;using UnityEngine;
namespace RWB{
/// Semua bunyi: musik, suasana (hujan, kampus, ruangan), dan efek. Volume terpisah. Percakapan sengaja tanpa suara: teks, raut, dan gestur yang bercerita.
public class Suara:MonoBehaviour{
 AudioSource efek;readonly Dictionary<string,(AudioSource s,float mau,bool musik)> putar=new();Permainan P=>Permainan.Ini;
 void Awake(){efek=gameObject.AddComponent<AudioSource>();}
 float V(bool musik)=>P.setelan.utama*(musik?P.setelan.musik:P.setelan.efek);
 public void Bunyi(string n,float k=1,float nada=1){P.sekitar?.Dengar(n);var c=Pustaka.Ini.Suara(n);if(!c)return;efek.pitch=nada*Random.Range(.97f,1.03f);efek.PlayOneShot(c,k*V(false)*(P.setelan.modeTenang&&n is "gempa" or "sirene" or "guntur"?.4f:1));}
 /// Lonceng kayu pada nada tertentu (logo dan petunjuk urutan). Sumbernya sendiri supaya nadanya tidak mengubah bunyi lain.
 public void Nada(float nada,float k=.5f){var c=Pustaka.Ini.Suara("lonceng");if(!c)return;var s=gameObject.AddComponent<AudioSource>();s.pitch=nada;s.PlayOneShot(c,k*V(false));Destroy(s,2.2f/nada);}
 /// Bunyi berulang yang datang dari satu arah: pan -1 kiri sampai 1 kanan, jernih 0 (teredam, dari belakang) sampai 1. Pemanggil yang membuangnya.
 public AudioSource Arah(string n,float pan,float jernih,float k,float nada=1){var g=new GameObject("Arah "+n);g.transform.SetParent(transform,false);var s=g.AddComponent<AudioSource>();s.clip=Pustaka.Ini.Suara(n);s.loop=true;s.spatialBlend=0;s.pitch=nada;s.panStereo=pan;s.volume=k*V(false);var f=g.AddComponent<AudioLowPassFilter>();f.cutoffFrequency=Mathf.Lerp(700,20000,jernih*jernih);s.Play();return s;}
 public void Di(string n,Vector3 p,float k=1){var c=Pustaka.Ini.Suara(n);if(c)AudioSource.PlayClipAtPoint(c,p,k*V(false));}
 /// Bunyi berulang; kuat 0 = memudar habis.
 public void Latar(string n,float kuat,bool musik=false){if(!putar.TryGetValue(n,out var x)){if(kuat<=0)return;var c=Pustaka.Ini.Suara(n);if(!c)return;var s=gameObject.AddComponent<AudioSource>();s.clip=c;s.loop=true;s.volume=0;s.Play();x=(s,0,musik);}putar[n]=(x.s,kuat*(P.setelan.modeTenang&&n=="sirene"?.35f:1),musik||x.musik);}
 public void Musik(string n,float kuat=.7f){foreach(var k in new List<string>(putar.Keys))if(putar[k].musik&&k!=n)Latar(k,0);if(!string.IsNullOrEmpty(n))Latar(n,kuat,true);}
 public void HentikanLatar(){foreach(var k in new List<string>(putar.Keys))if(!putar[k].musik)Latar(k,0);}
 readonly List<string> kunci=new();void Update(){kunci.Clear();kunci.AddRange(putar.Keys);foreach(var k in kunci){var x=putar[k];x.s.volume=Mathf.MoveTowards(x.s.volume,x.mau*V(x.musik),Time.unscaledDeltaTime*.55f);if(x.mau<=0&&x.s.volume<=0){Destroy(x.s);putar.Remove(k);}}}
}}
