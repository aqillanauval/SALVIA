using System.Collections.Generic;using System.Linq;using UnityEngine;
namespace RWB{
/// Raut berlapis yang berubah seketika: dasar dari naskah, suasana dari keadaan sekitar, dan reaksi sesaat dari kejadian. Juga mata, bibir, dan gestur.
public partial class Tokoh{
 // Tiap tokoh bereaksi dengan rautnya sendiri: nama pertama yang dia punya yang dipakai.
 static readonly Dictionary<string,string[]> JENIS=new(){["takut"]=new[]{"panik","khawatir","waspada","bising","kaget","ragu","Kaget"},["lega"]=new[]{"lega","tenang","tulus","bangga","ceria","menenangkan","usil","yakin","Senang"},["pikir"]=new[]{"mikir","fokus","menyimak","teliti","bingung","ragu","tanya","serius","Berpikir"},
  ["semangat"]=new[]{"semangat","yakin","ceria","Senang"},["prihatin"]=new[]{"khawatir","haru","salah","sadar","Sedih"},["ramah"]=new[]{"Senang"}};
 static readonly Dictionary<string,string> RUMPUN=new[]{("lega","Senang Tertawa senang lega yakin ngakak bangga semangat ceria tulus usil menenangkan tenang cerita"),("takut","Kaget panik waspada bising khawatir kaget"),("prihatin","Sedih haru letih salah sadar lapar"),("pikir","Marah protes ngomel tegas serius Berpikir mikir fokus menyimak teliti ragu bingung tanya")}.SelectMany(x=>x.Item2.Split(' ').Select(n=>(n,x.Item1))).ToDictionary(x=>x.n,x=>x.Item1);
 float[] tuju;string rautSuasana;float kuatSuasana,suasanaKini,takut,hujan,takutMau,hujanMau;string kilat;float kilatU=9,kilatLama,kilatKuat;readonly List<(float saat,string raut,float lama,float kuat,string gerak)> antre=new();
 float kedip=9,kedipLama=.2f,kedipBerikut=2,bibir,bibirMau,tolehX,tolehY,vTolehX,vTolehY,miring,lirikX,lirikY,lirikGeserX,lirikGeserY,lirikLagi,anggukU=9,anggukKuat,gelengU=9,gelengKuat;
 string gerak;float gerakU,gerakLama,isengLagi;[System.NonSerialized]public string tahan; // gestur yang ditahan selama diisi, misal "ponsel"
 int iKa=-1,iKi=-1,iBawah=-1,iAtas=-1,iKedip=-1,iBicara=-1;bool Netra=>data.id=="luna";
 string Cari(string n){if(n==null)return null;if(bentuk.ContainsKey(n))return n;if(JENIS.TryGetValue(n,out var L)||RUMPUN.TryGetValue(n,out var r)&&JENIS.TryGetValue(r,out L))foreach(var x in L)if(bentuk.ContainsKey(x))return x;return null;}
 void SiapkanRasa(){tuju=new float[berat.Length];int I(string n)=>bentuk.TryGetValue(n,out int i)?i:-1;iKa=I("LirikKanan");iKi=I("LirikKiri");iBawah=I("LirikBawah");iAtas=I("LirikAtas");iKedip=I("Kedip");iBicara=I("Bicara");kedipBerikut=Random.Range(.5f,4f);isengLagi=Random.Range(3f,12f);}
 /// Raut yang bertahan selama keadaannya bertahan (hujan, gelap, gempa). kuat 0 = kembali biasa.
 public void SuasanaHati(string raut,float kuat,float takut=0,float hujan=0){Siapkan();if(kuat>0)rautSuasana=Cari(raut);kuatSuasana=kuat;takutMau=takut;hujanMau=hujan;}
 /// Raut sesaat yang muncul cepat lalu memudar, boleh disertai gestur dan jeda supaya orang tidak bergerak serempak.
 public void Reaksi(string raut,float lama=1.8f,float kuat=.9f,string gerak=null,float tunda=0){Siapkan();antre.Add((Time.time+tunda,raut,lama,kuat,gerak));}
 public void Gerak(string n,float lama=0){if(gerak!=null&&gerakU<.7f&&n==gerak)return;gerak=n;gerakU=0;gerakLama=lama>0?lama:n switch{"ketik"=>3.6f,"ponsel"=>3.2f,"toleh"=>2.6f,"tengkuk"=>2.2f,"regang"=>2.4f,"lambai"=>1.9f,"sorak"=>1.7f,"dada"=>2f,"telinga"=>2.3f,"bahu"=>1.5f,"tunjuk"=>1.6f,_=>1.35f};}
 public void Angguk(float kuat=1){anggukU=0;anggukKuat=kuat;}public void Geleng(float kuat=1){gelengU=0;gelengKuat=kuat;}
 /// Satu huruf dari teks yang sedang tampil: bibir mengikuti hurufnya, tanda baca memicu gestur dan raut.
 public void Huruf(string teks,int k){if(k<1||k>teks.Length)return;char c=char.ToLowerInvariant(teks[k-1]);bool tulis=data.id=="mika";if(tulis){if(gerak!="ketik"&&(k<4||k%40==0))Gerak("ketik");}else bibirMau=c switch{'a'or'o'=>1,'e'=>.72f,'i'or'u'=>.5f,'m'or'b'or'p'=>0,' 'or','or'.'or'?'or'!'=>.04f,_=>char.IsLetter(c)?.3f:.05f};
  if(k==2&&!tulis&&teks.Length>18&&Random.value<.75f)Gerak(Random.value<.5f?"jelas":"jelas2");if(c is'.'or'?'or'!'or','&&k<teks.Length-2){if(c=='?')Reaksi("pikir",1.1f,.4f);else if(c=='!')Reaksi("semangat",.9f,.35f);if(!tulis&&c!=','&&Random.value<.7f)Gerak(c=='?'?"bahu":Random.value<.5f?"jelas":"jelas2");else if(Random.value<.4f)Angguk(.45f);kedipBerikut=Mathf.Min(kedipBerikut,.05f);}
  if(c==' '||k==1){int a=c==' '?k:0;int b=a;while(b<teks.Length&&char.IsLetter(teks[b]))b++;switch(teks[a..b].ToLowerInvariant()){case"enggak":case"jangan":case"bukan":case"tidak":Geleng(.55f);break;case"iya":case"ya":case"oke":case"siap":case"betul":case"benar":case"setuju":Angguk(.8f);break;case"makasih":case"terima":case"bagus":case"keren":Reaksi("lega",1.8f,.6f,tulis?null:"dada");break;case"maaf":Reaksi("prihatin",1.8f,.6f);break;case"awas":case"cepat":case"gempa":case"bahaya":Reaksi("takut",1.4f,.6f);break;case"kenapa":case"gimana":case"bagaimana":Reaksi("pikir",1.6f,.5f);break;case"haha":case"hehe":Reaksi("Tertawa",1.6f,.9f);break;}}}
 /// Ikut menyimak: menatap pembicara, lalu ikut merasakan rautnya beberapa saat kemudian.
 public void Simak(Tokoh s){if(s==this||!s)return;tatap=s.transform;if(RUMPUN.TryGetValue(s.Eks,out var r))Reaksi(r,2.6f,r=="pikir"?.35f:.55f,null,Random.Range(.35f,1.1f));else if(Random.value<.5f)Reaksi("ramah",1.6f,.22f,null,Random.Range(.4f,1.4f));if(Random.value<.4f)antre.Add((Time.time+Random.Range(1f,2.4f),null,0,0,"angguk"));}
 void Suasana(float dt,float t,float w,ref float y,ref Vector3 geser){for(int i=antre.Count-1;i>=0;i--)if(Time.time>=antre[i].saat){var a=antre[i];antre.RemoveAt(i);if(a.raut!=null&&Cari(a.raut)is string n){kilat=n;kilatU=0;kilatLama=a.lama;kilatKuat=a.kuat;}if(a.gerak=="angguk")Angguk(.8f);else if(a.gerak=="geleng")Geleng(.8f);else if(a.gerak!=null)Gerak(a.gerak);}
  takut=Mathf.MoveTowards(takut,takutMau,dt*(takutMau>takut?5:.7f));hujan=Mathf.MoveTowards(hujan,hujanMau,dt*.6f);if(menunduk){if(takut>.01f)geser.x+=(Mathf.PerlinNoise(t*9,2)-.5f)*.03f*takut;return;}
  if(takut>.01f){float k=takut,g=(Mathf.PerlinNoise(t*7,acak)-.5f)*2;y-=.085f*k*(data.kursi?0:1)*(1-w);geser.x+=g*.035f*k;mau[PINGGUL]*=Quaternion.Euler(0,0,g*4*k);mau[BADAN]*=Quaternion.Euler(9*k,0,-g*6*k);mau[KEPALA]=Quaternion.Euler(-5*k,g*13*k,0)*mau[KEPALA];float q=k*.75f*(1-w);LenganKe(true,q*Boleh(true),new(-24-g*9,0,-34),new(-52,16,0));LenganKe(false,q*Boleh(false),new(-24+g*9,0,34),new(-52,-16,0));}
  if(hujan>.01f){float k=hujan;mau[BADAN]*=X(5*k);mau[DADA]*=X(7*k);mau[KEPALA]=X(9*k)*mau[KEPALA];float q=k*.45f;LenganKe(true,q*Boleh(true)*(1-w*.6f),new(-20,0,5),new(-74,34,0));LenganKe(false,q*Boleh(false)*(1-w*.6f),new(-20,0,-5),new(-74,-34,0));}
  float turun=(RUMPUN.TryGetValue(Eks,out var r)&&r=="prihatin"?1:0)*(1-w);if(turun>0){mau[DADA]*=X(4);mau[KEPALA]=X(4)*mau[KEPALA];}}
 /// Lengan yang memegang tongkat, kotak, atau papan tidak dipakai bergerak lebar.
 float Boleh(bool ki)=>(ki?AlatKi:AlatKa)switch{""=>1,"ponsel"or"hp2"=>.95f,"kopi"or"kunci"or"senter"=>.3f,_=>0};
 void LenganKe(bool ki,float w,Vector3 lengan,Vector3 hasta){if(w<=0)return;int l=ki?LKI:LKA;mau[l]=Quaternion.Slerp(mau[l],Quaternion.Euler(lengan),w);mau[l+1]=Quaternion.Slerp(mau[l+1],Quaternion.Euler(hasta),w);}
 static readonly Dictionary<string,string[]> ISENG=new(){["vicent"]=new[]{"ponsel","tengkuk","toleh"},["alex"]=new[]{"regang","toleh","bahu"},["mika"]=new[]{"ketik","toleh"},["luna"]=new[]{"simak"},["raka"]=new[]{"telinga","toleh"},["naya"]=new[]{"toleh","dada"},["bima"]=new[]{"regang","toleh"},["sekar"]=new[]{"regang","toleh","bahu"},["reno"]=new[]{"tengkuk","toleh"},["sari"]=new[]{"toleh"},["rendra"]=new[]{"toleh"},["darto"]=new[]{"toleh"}};
 void Isyarat(float dt){if(gerak==null&&tahan==null&&!bicara&&!tatap&&takut<.05f&&Laju<.15f&&(isengLagi-=dt)<0){isengLagi=Random.Range(7f,16f);Gerak(ISENG.TryGetValue(data.id,out var L)?L[Random.Range(0,L.Length)]:"toleh");}
  string n=tahan??gerak;if(n==null)return;if(tahan!=null)gerakU=Mathf.MoveTowards(gerakU,.5f,dt*3);else{gerakU+=dt/gerakLama;if(gerakU>=1){gerak=null;gerakU=0;return;}}
  float u=gerakU,k=Mathf.SmoothStep(0,1,u/.2f)*Mathf.SmoothStep(0,1,(1-u)/.28f)*(n is"lindung"or"payung"?1:(1-takut)*(Laju>.6f&&n is not("ponsel"or"lambai"or"tunjuk")?.35f:1)),g=Mathf.Sin(u*Mathf.PI*3),ka=k*Boleh(false),ki=k*Boleh(true);void Kp(float x,float y=0,float z=0)=>mau[KEPALA]=Quaternion.Euler(x*k,y*k,z*k)*mau[KEPALA];
  switch(n){
   case"jelas":LenganKe(false,ka*.85f,new(-30-g*6,0,17),new(-68-g*11,16+g*8,0));mau[DADA]*=Quaternion.Euler(1.5f*k,-4*k,0);Kp(g*2.5f,0,-2);break;
   case"jelas2":LenganKe(true,ki*.85f,new(-28-g*6,0,-17),new(-66-g*11,-16-g*8,0));LenganKe(false,ka*.35f,new(-24,0,14),new(-60,10,0));mau[DADA]*=Quaternion.Euler(1.5f*k,4*k,0);Kp(-g*2.5f,0,2);break;
   case"bahu":LenganKe(false,ka*.9f,new(-14,0,21),new(-74,44,0));LenganKe(true,ki*.9f,new(-14,0,-21),new(-74,-44,0));mau[DADA]*=X(-3*k);Kp(-2,0,9);break;
   case"tunjuk":LenganKe(false,ka,new(-76,0,9),new(-10,0,0));Kp(0,4);break;
   case"ponsel":LenganKe(false,ka,new(-34,0,3),new(-92,-24,0));Kp(17+g*1.5f,5);break;
   case"ketik":LenganKe(false,ka,new(-32,0,2),new(-94,-30,0));LenganKe(true,ki,new(-32+Mathf.Sin(Time.time*13)*1.6f,0,-2),new(-94+Mathf.Sin(Time.time*17)*3,30,0));Kp(15);break;
   case"toleh":Kp(-2*Mathf.Abs(g),Mathf.Sin(u*Mathf.PI*2)*(acak>5?34:-34));mau[DADA]*=Quaternion.Euler(0,Mathf.Sin(u*Mathf.PI*2)*(acak>5?9:-9)*k,0);break;
   case"simak":Kp(4,-9,13);break;
   case"payung":LenganKe(false,k,new(-46,0,8),new(-88,-10,0));break;
   case"lindung":{float j=Mathf.Sin(Time.time*9+acak)*4;LenganKe(true,k,new(-142+j,0,-30),new(-118,30,0));LenganKe(false,k,new(-142-j,0,30),new(-118,-30,0));mau[BADAN]*=X(9*k);Kp(9);break;}
   case"tengkuk":LenganKe(true,ki,new(-128,0,-24),new(-122+g*7,24,0));LenganKe(false,ka*(AlatKa==""?1:.0f),new(-128,0,24),new(-122+g*7,-24,0));Kp(9,6,5);break;
   case"condong":mau[BADAN]*=X(7*k);mau[DADA]*=X(9*k);Kp(-11);break;
   /* hasta tegak supaya telapak menghadap lawan bicara; rangka ini tidak punya tulang pergelangan */case"setop":LenganKe(false,ka,new(-40,0,30),new(-126,0,0));break;
   case"lambai":{bool kiri=AlatKa!="";LenganKe(kiri,kiri?ki:ka,new(-136,0,kiri?-26:26),new(-34,0,(kiri?-1:1)*Mathf.Sin(Time.time*11)*21));Kp(-3,0,4);break;}
   case"dada":LenganKe(false,ka,new(-30,0,-5),new(-112,-48,0));Kp(5,0,4);break;
   case"sorak":LenganKe(false,ka,new(-146-g*13,0,17),new(-48+g*17,0,0));LenganKe(true,ki,new(-146-g*13,0,-17),new(-48+g*17,0,0));mau[BADAN]*=X(-5*k);Kp(-8);break;
   case"regang":LenganKe(false,ka,new(18,0,34),new(-64,0,0));LenganKe(true,ki,new(18,0,-34),new(-64,0,0));mau[DADA]*=X(-10*k);Kp(-9,g*5);break;
   case"telinga":LenganKe(false,ka,new(-88,0,40),new(-128,-14,0));LenganKe(true,ki*.9f,new(-88,0,-40),new(-128,14,0));Kp(7);break;}}
 /// Mata lebih dulu, kepala menyusul, lalu badan sedikit ikut; seperti orang sungguhan menoleh.
 void Menoleh(float dt,float t){float a=0,b=0;bool ada=tatap;if(ada){var p=transform.InverseTransformPoint(tatap.position)-new Vector3(0,1.42f*data.tinggi-(data.kursi?.3f:0),0);a=Mathf.Atan2(p.x,p.z)*Mathf.Rad2Deg;b=-Mathf.Atan2(p.y,new Vector2(p.x,p.z).magnitude)*Mathf.Rad2Deg;if(Mathf.Abs(a)>110){a=b=0;ada=false;}}else if(lihat is Vector2 l){a=l.x;b=l.y;}
  a=Mathf.Clamp(a,-64,64);b=Mathf.Clamp(b,-24,24);if((lirikLagi-=dt)<0){bool lama=ada&&Random.value<.7f;lirikLagi=Random.Range(.7f,lama?3.2f:2.4f);float k=Netra?0:lama?3:Random.value<.5f?13:7;lirikGeserX=Random.Range(-k,k);lirikGeserY=Random.Range(-k,k)*.45f;if(k>9&&Random.value<.35f)kedipBerikut=Mathf.Min(kedipBerikut,.04f);}
  float mx=a+lirikGeserX,my=b+lirikGeserY;tolehX=Mathf.SmoothDamp(tolehX,a+lirikGeserX*.45f,ref vTolehX,ada?.17f:.24f,420,dt);tolehY=Mathf.SmoothDamp(tolehY,b+lirikGeserY*.4f,ref vTolehY,.2f,300,dt);
  lirikX=Mathf.Lerp(lirikX,Netra?0:Mathf.Clamp(mx-tolehX,-24,data.id=="raka"?8:24),1-Mathf.Exp(-32*dt));lirikY=Mathf.Lerp(lirikY,Netra?0:Mathf.Clamp(my-tolehY,-15,15),1-Mathf.Exp(-32*dt));miring=Mathf.Lerp(miring,ada&&!bicara?Mathf.Sin(t*.37f)*5+(Netra?7:0):Mathf.Sin(t*.29f)*2,1-Mathf.Exp(-2.5f*dt));
  float ang=0,gel=0;if(anggukU<1){anggukU+=dt/.75f;ang=Mathf.Sin(anggukU*Mathf.PI*2*1.5f)*(1-anggukU)*13*anggukKuat;}if(gelengU<1){gelengU+=dt/.95f;gel=Mathf.Sin(gelengU*Mathf.PI*4)*(1-gelengU)*17*gelengKuat;}
  if(bicara){ang+=(Mathf.PerlinNoise(t*2.3f,5)-.5f)*7;gel+=(Mathf.PerlinNoise(t*1.7f,8)-.5f)*8;}if(menunduk)return;mau[BADAN]*=Quaternion.Euler(0,tolehX*.07f,0);mau[DADA]*=Quaternion.Euler(tolehY*.1f,tolehX*.20f,0);mau[KEPALA]=Quaternion.Euler(tolehY*.85f+ang,tolehX*.73f+gel,miring)*mau[KEPALA];}
 void Wajah(float dt,float jauh){if(jauh>900)return;
  kedip+=dt;if((kedipBerikut-=dt)<0){kedip=0;kedipLama=Random.Range(.17f,.27f);kedipBerikut=Random.value<.16f?.32f:Random.Range(1.6f,5.2f)*(takut>.2f?.5f:1);}float kd=kedip<kedipLama?(kedip<kedipLama*.35f?kedip/(kedipLama*.35f):1-(kedip/kedipLama-.35f)/.65f):0;
  bibir=Mathf.Lerp(bibir,(bicara?bibirMau:0)+(lelah>.3f?lelah*(.18f+.14f*Mathf.Sin(Time.time*7)):0),1-Mathf.Exp(-20*dt));
  kilatU+=dt;float r=kilat!=null&&kilatU<kilatLama+.7f?Mathf.SmoothStep(0,1,kilatU/.14f)*(1-Mathf.SmoothStep(0,1,(kilatU-kilatLama)/.7f))*kilatKuat:0;suasanaKini=Mathf.MoveTowards(suasanaKini,kuatSuasana,dt*(kuatSuasana>suasanaKini?3.5f:.8f));float s=suasanaKini*(1-r)*(bicara?.4f:1);
  System.Array.Clear(tuju,0,tuju.Length);void Ke(string n,float v){if(n!=null&&bentuk.TryGetValue(n,out int i))tuju[i]+=v;}Ke(kilat,r);Ke(rautSuasana,s);if(Eks!="diam")Ke(Cari(Eks),(1-r)*(1-s)*(bicara?.74f:.9f)*(.88f+.22f*Mathf.PerlinNoise(Time.time*.7f,acak)));
  float tutup=Eks is"Tertawa"or"ngakak"&&r<.5f||kilat is"Tertawa"or"ngakak"&&r>=.5f?0:1;
  for(int i=0;i<berat.Length;i++){float v=i==iKedip?Mathf.Max(kd,hujan*.22f)*tutup*100:i==iBicara?bibir*100:i==iKa?Mathf.Max(0,lirikX)/.24f:i==iKi?Mathf.Max(0,-lirikX)/.24f:i==iBawah?Mathf.Max(0,lirikY)/.15f:i==iAtas?Mathf.Max(0,-lirikY)/.15f:Mathf.Lerp(berat[i],Mathf.Clamp01(tuju[i])*100,1-Mathf.Exp(-(tuju[i]*100>berat[i]?13:6.5f)*dt));if(Mathf.Abs(v-berat[i])<.02f)continue;berat[i]=v;kepala.SetBlendShapeWeight(i,v);}}
 [System.NonSerialized]public float lelah; // 0–1, naik saat berlari: napas terbuka
}}
