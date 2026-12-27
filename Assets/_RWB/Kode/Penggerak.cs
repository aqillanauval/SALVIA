using System.Collections;using System.Collections.Generic;using UnityEngine;
namespace RWB{
/// Menjalankan tokoh lain: mengikuti jejak Vicent, atau berjalan menyusuri garis.
public class Penggerak:MonoBehaviour{
 public Tokoh tokoh;readonly List<Vector3> jalur=new();public Pemain ikut;public float jarakIkut=1.5f,laju=1.45f;Vector3 catat;float lajuKini,vLaju,putar,vPutar,miring;public Vector3? hadap;
 public bool Sampai=>jalur.Count==0;public static float Tanah(Vector3 p,float lama){return Physics.Raycast(p+Vector3.up*.65f,Vector3.down,out var h,2.8f,~(1<<2),QueryTriggerInteraction.Ignore)?h.point.y:lama;}
 public void Ikuti(Pemain p,float jarak){ikut=p;jarakIkut=jarak;jalur.Clear();if(p){catat=p.transform.position;jalur.Add(catat);}}
 public void Ke(IEnumerable<Vector3> g,float v=1.45f){ikut=null;jalur.Clear();jalur.AddRange(g);laju=v;}
 /// Menyisipkan satu titik di depan supaya melingkari orang lain.
 public void Minggir(Vector3 p)=>jalur.Insert(0,p);
 public void Pindah(Vector3 p,float arah){jalur.Clear();p.y=Tanah(p,p.y);transform.SetPositionAndRotation(p,Quaternion.Euler(0,arah,0));putar=arah;hadap=null;vPutar=lajuKini=vLaju=0;if(ikut){catat=ikut.transform.position;jalur.Add(catat);}}
 bool balik;void Putar(float ke,float lama,float dt)=>putar=Mathf.SmoothDampAngle(putar,ke,ref vPutar,lama,tokoh.Kursi?230:400,dt);
 void OnEnable(){putar=transform.eulerAngles.y;}
 float Sisa(){float s=0;var a=transform.position;foreach(var b in jalur){s+=Vector2.Distance(new(a.x,a.z),new(b.x,b.z));a=b;}return s;}
 void Update(){float dt=Time.deltaTime;if(dt<=0)return;if(ikut){var q=ikut.transform.position;if((q-catat).sqrMagnitude>.09f){jalur.Add(q);catat=q;}}
  float sisa=Sisa(),mau=0;if(ikut)mau=sisa>jarakIkut?Mathf.Clamp((sisa-jarakIkut)*1.6f+.4f,0,sisa>9?5.2f:Mathf.Max(3f,ikut.Laju*1.12f)):0;else if(jalur.Count>0)mau=Mathf.Min(laju,.4f+sisa*2);
  if(!ikut&&jalur.Count>0){var d0=jalur[0]-transform.position;d0.y=0;if(d0.sqrMagnitude>.05f)mau*=Mathf.Lerp(1,.35f,Mathf.InverseLerp(50,150,Vector3.Angle(transform.forward,d0)));} // melambat saat harus berbelok tajam
  lajuKini=Mathf.SmoothDamp(lajuKini,mau,ref vLaju,mau>lajuKini?.24f:.14f,99,dt);while(jalur.Count>1&&(new Vector2(jalur[0].x-transform.position.x,jalur[0].z-transform.position.z)).sqrMagnitude<.18f)jalur.RemoveAt(0); // memotong sudut sedikit supaya jalurnya melengkung
  float maju=lajuKini*dt;var p=transform.position;Vector3 arah=Vector3.zero;
  while(maju>0&&jalur.Count>0){var d=jalur[0]-p;d.y=0;float l=d.magnitude;if(l<=maju+.02f){p=new(jalur[0].x,p.y,jalur[0].z);maju-=l;jalur.RemoveAt(0);if(l>.01f)arah=d;}else{p+=d/l*maju;arah=d;maju=0;}}
  p.y=Mathf.Lerp(p.y,Tanah(p,p.y),1-Mathf.Exp(-14*dt));transform.position=p;
  if(arah.sqrMagnitude>1e-6f&&lajuKini>.15f)Putar(Quaternion.LookRotation(arah).eulerAngles.y,tokoh.Kursi?.24f:.15f,dt);
  else if(hadap is Vector3 h){var d=h-p;d.y=0;if(d.sqrMagnitude>.04f)Putar(Quaternion.LookRotation(d).eulerAngles.y,.24f,dt);}
  else if(ikut&&sisa<jarakIkut+.4f&&lajuKini<.1f){var d=ikut.transform.position-p;d.y=0;float beda=Mathf.DeltaAngle(putar,Quaternion.LookRotation(d+Vector3.forward*1e-4f).eulerAngles.y);if(Mathf.Abs(beda)>50)balik=true;else if(Mathf.Abs(beda)<8)balik=false;if(balik)Putar(putar+beda,.30f,dt);}
  if(tokoh.Kursi){var f=Quaternion.Euler(0,putar,0)*Vector3.forward*.35f;miring=Mathf.Lerp(miring,Mathf.Clamp(Mathf.Atan2(Tanah(p-f,p.y)-Tanah(p+f,p.y),.7f)*Mathf.Rad2Deg,-14,14),1-Mathf.Exp(-9*dt));} // kursi roda ikut miring di ramp
  transform.rotation=Quaternion.Euler(miring,putar,0);}
}}
