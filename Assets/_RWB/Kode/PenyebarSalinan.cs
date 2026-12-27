using System.Linq;using UnityEngine;using UnityEngine.Rendering;using UnityEngine.Rendering.Universal;
namespace RWB{
/// Menggambar DataSalinan langsung dari GPU. Rincian (sampai 3 tingkat) dipilih per benda menurut jarak ke kamera.
[ExecuteAlways]public class PenyebarSalinan:MonoBehaviour{
 public DataSalinan data;[Range(.3f,2)]public float mutu=1;
 public static float MutuGlobal=1;
 GraphicsBuffer bButir,bUrut;uint[] urut,padat;int[] cacah,kel;bool[] lihat,teduh;Vector3 terakhir;float mutuLama;int lanjut;MaterialPropertyBlock mpb;readonly Plane[] bid=new Plane[6];uint[][] sisa;
 static readonly int IdAwal=Shader.PropertyToID("_Awal"),IdData=Shader.PropertyToID("_DataSalin"),IdUrut=Shader.PropertyToID("_UrutSalin");
 void OnEnable(){if(!data||data.butir==null||data.butir.Length==0)return;int n=data.butir.Length;bButir=new GraphicsBuffer(GraphicsBuffer.Target.Structured,n,32);bButir.SetData(Bersihkan());bUrut=new GraphicsBuffer(GraphicsBuffer.Target.Structured,n,4);urut=new uint[n];padat=new uint[n];kel=Enumerable.Range(0,data.petak.Length).OrderBy(k=>data.petak[k].jenis).ToArray();lihat=new bool[kel.Length];teduh=new bool[kel.Length];sisa=new[]{new uint[n],new uint[n]};cacah=new int[data.petak.Length*3];terakhir=Vector3.one*1e9f;mpb=new();}
 /// Jalur misi bebas dari batang pohon, semak, dan kendaraan: butir yang menghalangi diturunkan ke bawah tanah.
 DataSalinan.Butir[] Bersihkan(){var b=(DataSalinan.Butir[])data.butir.Clone();if(!data.jalur)return b;foreach(var e in data.petak){var n=data.jenis[e.jenis].nama;float r=n.StartsWith("p-")?1.7f:n is"mobil"?2.9f:n.StartsWith("motor")||n is"pagar"or"pagarhijau"or"bangkubatu"?1.9f:n.StartsWith("semak")||n is"lampu"or"lentera"or"lampusurya"or"bunga"or"pakis"or"pot"?1.35f:0;if(r==0)continue;for(int i=e.mulai;i<e.mulai+e.n;i++)if(b[i].p.y<2.5f&&Rute.Halangi(b[i].p,r))b[i].p.y=-60;}return b;}
 void OnDisable(){bButir?.Dispose();bUrut?.Dispose();bButir=bUrut=null;}
 void Urutkan(Vector3 c,float q,int dari,int sampai){
  for(int k=dari;k<sampai;k++){ref var e=ref data.petak[k];var r=data.jenis[e.jenis].batas;int L=r.Length,k3=k*3;cacah[k3]=cacah[k3+1]=cacah[k3+2]=0;if(e.batas.SqrDistance(c)>r[L-1]*r[L-1]*q*q)continue;
   float r0=r[0]*r[0]*q*q,r1=L>1?r[1]*r[1]*q*q:0,r2=L>2?r[2]*r[2]*q*q:0;int a=0,b=0,z=0,m=e.mulai;
   for(int i=0;i<e.n;i++){float d=(data.butir[m+i].p-c).sqrMagnitude;if(d<r0)urut[m+a++]=(uint)(m+i);else if(d<r1)sisa[0][b++]=(uint)(m+i);else if(d<r2)sisa[1][z++]=(uint)(m+i);}
   System.Array.Copy(sisa[0],0,urut,m+a,b);System.Array.Copy(sisa[1],0,urut,m+a+b,z);cacah[k3]=a;cacah[k3+1]=b;cacah[k3+2]=z;}}
 public void LateUpdate(){if(bButir==null)return;var cam=UnityEngine.Camera.main;Vector3 c=cam?cam.transform.position:Vector3.zero;float q=mutu*MutuGlobal;
  // berjalan: dicicil 85 petak per gambar supaya tidak ada gambar yang tersendat; pindah tempat: langsung semua
  int N=data.petak.Length;float jauh=(c-terakhir).sqrMagnitude;if(q!=mutuLama||jauh>400){terakhir=c;mutuLama=q;lanjut=N;Urutkan(c,q,0,N);}else{if(lanjut>=N&&jauh>9){terakhir=c;lanjut=0;}if(lanjut<N){int s=Mathf.Min(N,lanjut+85);Urutkan(terakhir,q,lanjut,s);lanjut=s;}}
  mpb.SetBuffer(IdData,bButir);mpb.SetBuffer(IdUrut,bUrut);if(cam)GeometryUtility.CalculateFrustumPlanes(cam,bid);
  float bj=QualitySettings.renderPipeline is UniversalRenderPipelineAsset u?u.shadowDistance:80;
  for(int k=0;k<N;k++){ref var e=ref data.petak[k];bool by=data.jenis[e.jenis].bayang;teduh[k]=by&&e.batas.SqrDistance(c)<bj*bj;lihat[k]=cacah[k*3]+cacah[k*3+1]+cacah[k*3+2]>0;
   if(lihat[k]&&cam&&Application.isPlaying){var g=e.batas;g.Expand(by?30:3);/* bayangan bisa jatuh dari luar layar; yang tanpa bayangan tidak perlu */lihat[k]=GeometryUtility.TestPlanesAABB(bid,g);}}
  // petak yang terlihat disatukan per jenis dan rincian: panggilan gambar turun jauh dibanding satu panggilan per petak
  int p=0;for(int a=0,z;a<N;a=z){int J=data.petak[kel[a]].jenis;for(z=a;z<N&&data.petak[kel[z]].jenis==J;)z++;var j=data.jenis[J];
   for(int l=0;l<j.batas.Length;l++)for(int s=0;s<2;s++){int p0=p;Bounds bt=default;
    for(int i=a;i<z;i++){int k=kel[i],k3=k*3,n=cacah[k3+l];if(n==0||!lihat[k]||(teduh[k]&&l<2)!=(s==0))continue;ref var e=ref data.petak[k];System.Array.Copy(urut,e.mulai+(l>0?cacah[k3]:0)+(l>1?cacah[k3+1]:0),padat,p,n);if(p==p0)bt=e.batas;else bt.Encapsulate(e.batas);p+=n;}
    Gambar(j,l,bt,p0,p-p0,s==0);}}
  if(p>0)bUrut.SetData(padat,0,0,p);}
 void Gambar(DataSalinan.Jenis j,int b,Bounds bt,int awal,int n,bool bayang){if(n<=0)return;var m=j.bentuk[b];mpb.SetInteger(IdAwal,awal);
  for(int s=0;s<m.subMeshCount;s++){var r=new RenderParams(j.bahan[j.mulaiBahan[b]+s]){worldBounds=bt,matProps=mpb,shadowCastingMode=bayang?ShadowCastingMode.On:ShadowCastingMode.Off,receiveShadows=true,layer=gameObject.layer};Graphics.RenderMeshPrimitives(r,m,s,n);}}
}}
