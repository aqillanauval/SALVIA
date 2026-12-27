using System.Collections.Generic;using UnityEngine;
namespace RWB{
/// Membuat semua tokoh yang hadir menanggapi keadaan saat itu juga: gempa, hujan, gelap, bunyi penting, berhasil, terhalang, dan kedatangan Vicent.
public class Sekitar:MonoBehaviour{
 Permainan P=>Permainan.Ini;float lagi;readonly HashSet<Tokoh> kenal=new();
 /// Dipanggil setiap kali permainan membunyikan sesuatu. Mika tidak mendengar, jadi menyusul setelah melihat reaksi orang lain.
 public void Dengar(string n){switch(n){
   case"guntur":Semua("takut",1.2f,.55f,null);break;case"sirene":case"alarm":Semua("takut",2.6f,.7f,"toleh");break;case"fase":Semua("takut",1.8f,.5f,null,false);break;
   case"aman":Semua("lega",2.8f,1,"senang",false,14);break;case"selesai":Semua("lega",3.4f,1,"senang",false,20);break;case"pasang":Semua("lega",1.8f,.6f,"angguk",false,8);break;
   case"terhalang":Semua("pikir",2.6f,.85f,"geleng",false,8);break;}}
 void Semua(string raut,float lama,float kuat,string gerak,bool bunyi=true,float dekat=60){var v=P.pemain?P.pemain.transform.position:Vector3.zero;foreach(var t in P.hadir.Values){if(!t||P.pemain&&(t.transform.position-v).sqrMagnitude>dekat*dekat)continue;string g=gerak=="senang"?(Random.value<.45f?"sorak":Random.value<.5f?"angguk":"dada"):gerak!=null&&Random.value<.6f?gerak:null;t.Reaksi(raut,lama*Random.Range(.8f,1.25f),kuat,g,Random.Range(0,.45f)+(bunyi&&t.data.id=="mika"?1.1f:0));}}
 void Update(){if((lagi-=Time.deltaTime)>0||P.memuat)return;lagi=.15f;float gempa=P.cuaca.Goyang,hujan=P.diKampus?P.cuaca.HujanKini:0;bool gelap=P.cuaca.Padam&&!P.diKampus;kenal.RemoveWhere(t=>!t);
  foreach(var t in P.hadir.Values){if(!t)continue;if(gempa>.05f)t.SuasanaHati("takut",.95f,Mathf.Clamp01(gempa*1.6f));else if(gelap&&t.data.id!="luna")t.SuasanaHati("takut",.4f);else if(hujan>.25f)t.SuasanaHati("prihatin",.3f*hujan,0,hujan);else t.SuasanaHati(null,0);
   if(!P.pemain||t==P.pemain.tokoh||P.ui.Bicara)continue;var a=P.pemain.transform;var d=a.position-t.transform.position;d.y=0;float j=d.magnitude;bool depan=Vector3.Dot(d/Mathf.Max(j,.01f),t.transform.forward)>-.25f;
   if(t.tatap==a){if(j>4.6f||!depan||t.Laju>.5f)t.tatap=null;}else if(!t.tatap&&j<3.5f&&depan&&t.Laju<.3f&&gempa<.05f){t.tatap=a;if(kenal.Add(t))t.Reaksi("ramah",2,.65f,t.data.pose.Length>1&&Random.value<.6f?"lambai":"angguk",.2f);else t.Reaksi("ramah",1.4f,.4f,null,.15f);}}}
}}
