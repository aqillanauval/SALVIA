using UnityEngine;
namespace RWB{
/// Badan: tiap tulang mengejar tujuannya seperti pegas (lengan dan kepala menyusul badan), kaki menapak dengan perhitungan dua ruas.
public partial class Tokoh{
 /// Pegas implisit: tetap stabil di laju gambar rendah. f = kecepatan (Hz), z = redaman (di bawah 1 = sedikit berayun).
 public static void Pegas(ref Quaternion q,ref Vector3 w,Quaternion tuju,float f,float z,float dt){var e=tuju*Quaternion.Inverse(q);if(e.w<0)e=new(-e.x,-e.y,-e.z,-e.w);e.ToAngleAxis(out float a,out var s);if(float.IsNaN(s.x)||float.IsInfinity(s.x)){a=0;s=Vector3.up;}float o=6.2832f*f;w=(w+dt*o*o*a*Mathf.Deg2Rad*s)/(1+2*z*o*dt+o*o*dt*dt);float l=w.magnitude;if(l>1e-5f)q=Quaternion.AngleAxis(l*dt*Mathf.Rad2Deg,w/l)*q;q.Normalize();}
 public static void Pegas(ref float x,ref float v,float tuju,float f,float z,float dt){float o=6.2832f*f;v=(v+dt*o*o*(tuju-x))/(1+2*z*o*dt+o*o*dt*dt);x+=v*dt;}
 static readonly float[] CEPAT={9,5,4.2f,3.8f,4.2f,3.1f,2.9f,2.8f,3.1f,2.9f,2.8f},REDAM={1,.95f,.8f,.75f,.8f,.62f,.58f,.55f,.62f,.58f,.55f};
 readonly Quaternion[] mau=new Quaternion[17],kini=new Quaternion[17];readonly Vector3[] putar=new Vector3[17];
 float fase,tinggiKini,vTinggi,yHalus,vYHalus,beratKe,laju2,rem,vRem,belok,arahLama,timbang,vTimbang,timbangMau,timbangLagi,ruasA,ruasB,pinggulX;Vector3 lama,vLama;bool baru=true;
 readonly Vector3[] pijak=new Vector3[2],tanah=new Vector3[2];readonly Quaternion[] pijakR=new Quaternion[2];readonly float[] naik=new float[2];readonly bool[] napak=new bool[2];
 public System.Action<int> Tapak; // dipanggil saat tumit menyentuh tanah (0 kiri, 1 kanan)
 /// Arah pandang bebas (derajat, relatif badan) saat tidak menatap siapa pun; diisi Pemain dari arah kamera.
 [System.NonSerialized]public Vector2? lihat;
 void SiapkanGerak(){ruasA=-tulang[BKI].localPosition.y;ruasB=-tulang[KKI].localPosition.y;pinggulX=tulang[PKA].localPosition.x;for(int i=0;i<17;i++)kini[i]=pose.Q(i);tinggiKini=pose.y;arahLama=transform.eulerAngles.y;lama=transform.position;yHalus=lama.y;timbangLagi=Random.Range(1f,5f);Pijakan();}
 /// Letak kedua telapak menurut pose, supaya kaki tetap di tempat saat badan bergerak.
 void Pijakan(){for(int i=0;i<2;i++){int p=i==0?PKI:PKA;var r=pose.Q(PINGGUL);var o=new Vector3(0,pose.y,0)+r*tulang[p].localPosition;r*=pose.Q(p);o+=r*tulang[p+1].localPosition;r*=pose.Q(p+1);o+=r*tulang[p+2].localPosition;r*=pose.Q(p+2);o.y=Mathf.Max(0,o.y);pijak[i]=o;pijakR[i]=Quaternion.Euler(0,r.eulerAngles.y,0);}}
 float Panjang=>(ruasA+ruasB)/.78f;
 void Tubuh(float dt,float jauh){
  var pos=transform.position;var d=pos-lama;lama=pos;if(d.sqrMagnitude>1||baru){d=Vector3.zero;yHalus=pos.y;vYHalus=0;baru=false;arahLama=transform.eulerAngles.y;}d.y=0;
  float halus=1-Mathf.Exp(-12*dt),v=Mathf.Min(d.magnitude/dt,7);Laju=Mathf.Lerp(Laju,v,halus);var vk=d/dt;float maju=Vector3.Dot(vk,transform.forward);Pegas(ref rem,ref vRem,Mathf.Clamp((maju-laju2)*3.2f,-1.6f,1.6f),2.2f,.7f,dt);laju2=Mathf.Lerp(laju2,maju,halus);
  float arah=transform.eulerAngles.y;belok=Mathf.Lerp(belok,Mathf.Clamp(Mathf.DeltaAngle(arahLama,arah)/dt,-400,400),1-Mathf.Exp(-9*dt));arahLama=arah;
  float t=Time.time+acak,w=data.kursi||duduk||menunduk?0:Mathf.Clamp01((Laju-.06f)/.5f),lari=Mathf.InverseLerp(2,4.7f,Laju),diam=1-Mathf.Clamp01(Laju/.8f);
  for(int i=0;i<17;i++)mau[i]=pose.Q(i);float y=pose.y;Vector3 geser=Vector3.zero;
  // napas, berat badan berpindah kaki, dan gerak kecil yang tidak pernah berulang sama
  float napas=Mathf.Sin(t*(1.55f+lari*3+Mathf.Clamp01(takut)*1.6f));float N(float s,float k)=>(Mathf.PerlinNoise(t*s,k+acak)-.5f)*2;
  if((timbangLagi-=dt)<0){timbangLagi=Random.Range(3.5f,8.5f);timbangMau=Random.value<.3f?0:Random.Range(.5f,1f)*(timbangMau>0?-1:1);}Pegas(ref timbang,ref vTimbang,timbangMau*diam*(data.kursi||duduk||menunduk||data.jalan?0:1),.42f,.9f,dt);
  geser.x+=timbang*.026f*Panjang;y-=Mathf.Abs(timbang)*.006f;mau[PINGGUL]*=Quaternion.Euler(0,timbang*2.5f,timbang*3.2f);mau[BADAN]*=Quaternion.Euler(0,0,-timbang*2.4f);mau[DADA]*=Quaternion.Euler(0,-timbang*2,-timbang*2.2f);
  mau[DADA]*=Quaternion.Euler(-napas*1.7f+N(.31f,3)*1.1f,N(.23f,7)*2.6f*diam,0);mau[BADAN]*=Quaternion.Euler(N(.19f,11)*1.2f*diam,0,N(.27f,1)*1.1f*diam);y+=napas*.0022f*diam;
  mau[LKI]*=Quaternion.Euler(N(.37f,21)*2.2f,0,-napas*.9f);mau[LKA]*=Quaternion.Euler(N(.33f,31)*2.2f,0,napas*.9f);mau[HKI]*=X(N(.41f,41)*2.6f);mau[HKA]*=X(N(.43f,51)*2.6f);
  // condong saat mulai jalan, mengerem, dan berbelok
  float cond=Mathf.Clamp(rem*6.5f,-8,10);mau[PINGGUL]*=X(cond*.35f);mau[BADAN]*=Quaternion.Euler(cond*.65f,0,-Mathf.Clamp(belok*Laju*.012f,-9,9));mau[DADA]*=Quaternion.Euler(0,Mathf.Clamp(belok*.055f,-14,14),0);
  if(data.kursi){Kayuh(dt);y=pose.y;}else y=Langkah(dt,t,w,lari,diam,y,ref geser);
  if(menunduk)Tunduk(ref y);else if(duduk){foreach(int p in new[]{PKI,PKA})mau[p]=Quaternion.Euler(-86,p==PKI?-5:5,0);mau[BKI]=mau[BKA]=X(84+N(.2f,61)*3);mau[KKI]=mau[KKA]=Quaternion.identity;y=.50f;}
  Suasana(dt,t,w,ref y,ref geser);if(!menunduk)Isyarat(dt);Menoleh(dt,t);
  for(int i=1;i<=TKA;i++){Pegas(ref kini[i],ref putar[i],mau[i],CEPAT[i]*(1+lari*.5f),REDAM[i],dt);tulang[i].localRotation=kini[i];}
  Pegas(ref tinggiKini,ref vTinggi,y,w>.2f?7:3.4f,.85f,dt);
  // badan naik turun halus di anak tangga walau penggerak fisiknya melompat
  Pegas(ref yHalus,ref vYHalus,pos.y,data.kursi?6:4.5f,1,dt);if(Mathf.Abs(yHalus-pos.y)>.45f)yHalus=pos.y;tulang[0].localPosition=new(0,yHalus-pos.y,0);
  geserHalus=Vector3.Lerp(geserHalus,geser,1-Mathf.Exp(-14*dt));tulang[PINGGUL].localPosition=new Vector3(geserHalus.x,tinggiKini,geserHalus.z);
  beratKe=Mathf.MoveTowards(beratKe,duduk||menunduk||data.kursi?1:0,dt*(data.kursi?99:2.6f));Kaki(dt,w,jauh<240);
  float s=Mathf.Sin(fase*Mathf.PI*2);Tongkat(s,w);Payung();if(jalan)jalan.localPosition=new Vector3(0,Mathf.Max(0,s)*.03f*w,.3f+Mathf.Cos(fase*Mathf.PI*2)*.05f*w);}
 Vector3 geserHalus;
 float Langkah(float dt,float t,float w,float lari,float diam,float y,ref Vector3 geser){float L=Panjang,v=Laju;
  float S=Mathf.Lerp(.66f,1.22f,Mathf.InverseLerp(.25f,1.5f,v));S=Mathf.Lerp(S,1.62f,Mathf.InverseLerp(1.5f,2.7f,v));S=Mathf.Lerp(S,2.7f,Mathf.InverseLerp(2.7f,5.4f,v));S*=L*(data.jalan?.62f:1);
  float tumpu=Mathf.Lerp(.62f,.33f,lari),z0=S*tumpu*.5f,pindah=Mathf.Clamp01((Mathf.Abs(belok)-45)/130)*(1-w)*(duduk||menunduk?0:1);fase=Mathf.Repeat(fase+(v/S*w+Mathf.Abs(belok)/360*2.1f*pindah)*dt,1);
  float atas=9;for(int i=0;i<2;i++){float p=Mathf.Repeat(fase+i*.5f,1),z,h=0,a;bool pijakan=p<tumpu;
    if(pijakan){float u=p/tumpu;z=Mathf.Lerp(z0,-z0,u);a=u<.2f?Mathf.Lerp(-19,0,u/.2f):u<.58f?0:Mathf.Lerp(0,44+lari*14,Mathf.Pow((u-.58f)/.42f,1.5f));if(napak[i]==false&&w>.4f&&p<.3f)Tapak?.Invoke(i);napak[i]=true;}
    else{napak[i]=false;float u=(p-tumpu)/(1-tumpu),m=-2*z0/tumpu*(1-tumpu)*.7f,u2=u*u,u3=u2*u;z=(2*u3-3*u2+1)*-z0+(u3-2*u2+u)*m+(3*u2-2*u3)*z0+(u3-u2)*m;h=Mathf.Lerp(.055f,.24f,lari)*Mathf.Sin(Mathf.PI*Mathf.Pow(u,.8f))*L*(data.jalan?.5f:1);a=Mathf.Lerp(44+lari*34,-19,u*u*(3-2*u));}
    float r=a*Mathf.Deg2Rad,uj=.115f*L;h+=a>0?uj*Mathf.Sin(r):.045f*L*Mathf.Sin(-r);z+=(a>0?uj*(1-Mathf.Cos(r)):0)+lari*.03f;
    var ke=new Vector3((i==0?-1:1)*pinggulX*Mathf.Lerp(.95f,.6f,lari),h,z);float injak=Mathf.Max(0,Mathf.Sin(p*Mathf.PI*2))*.06f*pindah;
    telapak[i]=Vector3.Lerp(pijak[i]+Vector3.up*injak,ke,w);telapakR[i]=Quaternion.Slerp(pijakR[i],Quaternion.Euler(a,i==0?-4:4,0),w);
    if(pijakan||w<.5f){float dz=telapak[i].z,dx=telapak[i].x-(i==0?-1:1)*pinggulX,R=(ruasA+ruasB)*.992f;atas=Mathf.Min(atas,telapak[i].y+Mathf.Sqrt(Mathf.Max(.05f,R*R-dz*dz-dx*dx))+.02f*L);}}
  if(w<.01f)return Mathf.Min(y,atas);
  float ka=(fase+.5f)*Mathf.PI*2,ck=Mathf.Cos(ka),tp=Mathf.Cos(ka-tumpu*Mathf.PI); // ck: kaki kanan di depan; tp: bertumpu di kanan
  geser.x+=tp*.019f*L*w*(1-lari*.5f);mau[PINGGUL]*=Quaternion.Euler(lari*5*w,-ck*(6+lari*4)*w,tp*2.6f*w);mau[BADAN]*=Quaternion.Euler(Mathf.Lerp(1.5f,8,lari)*w,ck*3*w,-tp*2.2f*w);mau[DADA]*=Quaternion.Euler(0,ck*(9+lari*7)*w,-tp*1.2f*w);mau[KEPALA]=Quaternion.Euler(-lari*7*w+Mathf.Cos(ka*2)*1.3f*w,-ck*(5+lari*3)*w,0)*mau[KEPALA];
  if(!data.jalan){float A=Mathf.Lerp(21,44,lari);void Ayun(int l,float a,bool isi){float k=(isi?.3f:1)*w;int z=l==LKI?-1:1;mau[l]=Quaternion.Slerp(mau[l],Quaternion.Euler(-A*a+Mathf.Lerp(3,12,lari),0,z*(6+lari*5)),k*.92f);mau[l+1]=Quaternion.Slerp(mau[l+1],Quaternion.Euler(-Mathf.Lerp(17,84,lari)-Mathf.Max(0,a)*Mathf.Lerp(16,14,lari),-z*lari*16,0),k*.92f);mau[l+2]=Quaternion.Slerp(mau[l+2],Quaternion.Euler(-a*9,mau[l+2].eulerAngles.y,0),k*.5f);}
   Ayun(LKI,ck,AlatKi!="");Ayun(LKA,-ck,tongkat||AlatKa!="");}
  else foreach(var(l,z)in new[]{(LKI,-1f),(LKA,1f)}){mau[l]=Quaternion.Slerp(mau[l],Quaternion.Euler(-17-ck*z*3,0,z*9),w);mau[l+1]=Quaternion.Slerp(mau[l+1],X(-29+ck*z*4),w);mau[l+2]=Quaternion.Slerp(mau[l+2],Quaternion.identity,w);} // kedua tangan memegang alat bantu jalan
  float yj=Mathf.Min(y-.012f*L,atas),yl=y-.055f*L+.032f*L*Mathf.Cos(4*Mathf.PI*(fase-(tumpu+.5f)*.5f));return Mathf.Lerp(Mathf.Min(y,atas),Mathf.Lerp(yj,Mathf.Min(yl,atas+.03f),lari),w);}
 readonly Vector3[] telapak=new Vector3[2];readonly Quaternion[] telapakR=new Quaternion[2];
 /// Kaki dua ruas: pinggul boleh bergerak ke mana saja, telapak tetap di titiknya dan mengikuti anak tangga.
 void Kaki(float dt,float w,bool rinci){var P0=tulang[PINGGUL].localPosition;var R0=kini[PINGGUL];float dasar=yHalus;
  for(int i=0;i<2;i++){int p=i==0?PKI:PKA;var fkP=mau[p];var fkB=mau[p+1];var fkK=mau[p+2];if(beratKe<.999f){var ke=telapak[i];
    if(rinci&&beratKe<.5f){var dunia=transform.TransformPoint(new(ke.x,0,ke.z));dunia.y=dasar;float g=Physics.Raycast(dunia+Vector3.up*.42f,Vector3.down,out var kena,.8f,~(1<<2),QueryTriggerInteraction.Ignore)?Mathf.Clamp(kena.point.y-dasar,-.3f,.36f):0;naik[i]=Mathf.Lerp(naik[i],g,1-Mathf.Exp(-16*dt));}else naik[i]=Mathf.Lerp(naik[i],0,1-Mathf.Exp(-8*dt));
    ke.y+=naik[i];var h=P0+R0*tulang[p].localPosition;var a=ke-h;float l=Mathf.Clamp(a.magnitude,Mathf.Abs(ruasA-ruasB)+.02f,(ruasA+ruasB)*.9985f);var ar=a.normalized;float c=Mathf.Acos(Mathf.Clamp((ruasA*ruasA+l*l-ruasB*ruasB)/(2*ruasA*l),-1,1))*Mathf.Rad2Deg;
    var depan=telapakR[i]*Vector3.forward;depan.y=0;depan=Vector3.Slerp(Vector3.forward,depan.normalized,.5f);var sumbu=Vector3.Cross(ar,depan).normalized;var paha=Quaternion.AngleAxis(c,sumbu)*ar;var lutut=h+paha*ruasA;var kaki=h+ar*l;var betis=(kaki-lutut).normalized;
    Quaternion Arah(Vector3 bawah)=>Quaternion.LookRotation(Vector3.Cross(sumbu,bawah),-bawah);var qp=Arah(paha);var qb=Arah(betis);var lp=Quaternion.Inverse(R0)*qp;var lb=Quaternion.Inverse(qp)*qb;var lk=Quaternion.Inverse(qb)*telapakR[i];float b=Mathf.SmoothStep(0,1,beratKe);
    fkP=Quaternion.Slerp(lp,fkP,b);fkB=Quaternion.Slerp(lb,fkB,b);fkK=Quaternion.Slerp(lk,fkK,b);}
   tulang[p].localRotation=fkP;tulang[p+1].localRotation=fkB;tulang[p+2].localRotation=fkK;}}
 /// Kursi roda: tangan mendorong dari belakang ke depan lalu kembali santai; badan ikut memberi tenaga.
 void Kayuh(float dt){float m=laju2*dt/.30f*Mathf.Rad2Deg;putarRoda+=m;for(int i=0;i<2;i++)roda[i].localRotation=X(putarRoda);float w=Mathf.Clamp01((Laju-.05f)/.5f);fase=Mathf.Repeat(fase+dt*Mathf.Lerp(.55f,1.15f,Laju/3.5f)*(w>.02f?1:0),1);if(w<.02f)return;
  float u=fase<.45f?Mathf.SmoothStep(0,1,fase/.45f):1-Mathf.SmoothStep(0,1,(fase-.45f)/.55f),lepas=fase>.45f?Mathf.Sin((fase-.45f)/.55f*Mathf.PI):0;
  foreach(var(l,z)in new[]{(LKI,-1f),(LKA,1f)}){mau[l]=Quaternion.Slerp(mau[l],Quaternion.Euler(Mathf.Lerp(40,-14,u)+lepas*7,0,z*(15+lepas*13)),w);mau[l+1]=Quaternion.Slerp(mau[l+1],X(Mathf.Lerp(-72,-34,u)-lepas*13),w);}
  mau[BADAN]*=X(Mathf.Lerp(1,10,u)*w);mau[DADA]*=X(Mathf.Lerp(-2,5,u)*w);mau[KEPALA]=X(-Mathf.Lerp(0,9,u)*w)*mau[KEPALA];}
 void Tunduk(ref float y){mau[PKI]=mau[PKA]=X(-112);mau[BKI]=mau[BKA]=X(132);mau[KKI]=mau[KKA]=X(-22);mau[BADAN]=X(34);mau[DADA]=X(18);
  mau[LKI]=Quaternion.Euler(-138,0,-14);mau[LKA]=Quaternion.Euler(-138,0,14);mau[HKI]=Quaternion.Euler(-108,25,0);mau[HKA]=Quaternion.Euler(-108,-25,0);y=.36f*data.tinggi;}
}}
