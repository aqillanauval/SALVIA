using System;using System.Collections.Generic;using System.IO;using System.Linq;using System.Runtime.InteropServices;
using UnityEditor;using UnityEditor.AssetImporters;using UnityEngine;using UnityEngine.Rendering;
namespace RWB.Alat{
/// Membaca berkas .rwb buatan Blender (lihat Alat/blender/rwb.py) menjadi prefab berisi jala, bahan, tulang, salinan, dan penabrak.
[ScriptedImporter(13,"rwb",2000)]
public class ImporRWB:ScriptedImporter{
 public const string Tekstur="Assets/_RWB/Model/tekstur/",ShaderLit="Assets/_RWB/Shader/RWBLit.shader",Cahaya="Assets/_RWB/Model/cahaya/";
 [Serializable]class Bahan{public string jenis,tenun,gambar;public bool dua,jepit,hadap;public float potong,nyala,kilap;public float[] warna;}
 [Serializable]class Bentuk{public string nama;public int p,n;}
 [Serializable]class Jala{public string nama,induk;public int nv,ni,p,n,c,u,i,u1,t,b,w,kulit,l,tulangInduk;public int[] sub;public bool tanpaBayang,satuan,lm,tabrak,sembunyi;public Bentuk[] bentuk;public float[] letak;public string peta;}
 [Serializable]class Salin{public string j;public int ix,iy,n,o;}
 [Serializable]class Tabrak{public string k;public int nv,ni,p,i;}
 [Serializable]class Kotak{public float[] c,s;public float r,m;public string t;}
 [Serializable]class Tulang{public string nama;public int induk;public float[] p,q;}
 [Serializable]class Titik{public string n;public float x,y,h,a;public int l;}
 [Serializable]class Lampu{public string t;public float[] p,w,d;public float k,j,s;}
 [Serializable]class Lod{public string j;public float[] r;}
 [Serializable]class Isi{public Lod[] lod;public string nama,sumbu;public Bahan[] bahan;public Jala[] jala;public Salin[] salin;public Tabrak[] tabrak;public Kotak[] kotak;public Tulang[] tulang;public Titik[] tempat,pintu;public Lampu[] lampu;public IsiTokoh tokoh;}
 [Serializable]class IsiTokoh{public string id,nama;public float tinggi;public bool kursi,jalan;public DataTokoh.Pose[] pose;}
 byte[] B;int D;Isi isi;
 T[] Ambil<T>(int o,int n)where T:struct=>MemoryMarshal.Cast<byte,T>(new ReadOnlySpan<byte>(B,D+o,n*Marshal.SizeOf<T>())).ToArray();
 public override void OnImportAsset(AssetImportContext x){
  B=File.ReadAllBytes(x.assetPath);int L=BitConverter.ToInt32(B,0);D=4+L+(4-L%4)%4;var d=isi=JsonUtility.FromJson<Isi>(System.Text.Encoding.UTF8.GetString(B,4,L));
  x.DependsOnSourceAsset(ShaderLit);var akar=new GameObject(d.nama);x.AddObjectToAsset("akar",akar);x.SetMainObject(akar);
  var bh=d.bahan.Select((b,i)=>BuatBahan(x,b,i,"")).ToArray();
  Transform[] tl=null;Matrix4x4[] bp=null;
  if(d.tulang?.Length>0){tl=new Transform[d.tulang.Length];for(int i=0;i<tl.Length;i++){var t=d.tulang[i];tl[i]=new GameObject(t.nama).transform;tl[i].SetParent(t.induk<0?akar.transform:tl[t.induk],false);tl[i].localPosition=V3(t.p);if(t.q?.Length==4)tl[i].localRotation=new Quaternion(t.q[0],t.q[1],t.q[2],t.q[3]);}bp=tl.Select(t=>t.worldToLocalMatrix*akar.transform.localToWorldMatrix).ToArray();}
  var satuan=new Dictionary<string,(Mesh m,Material[] b)>();var kelompok=new Dictionary<string,Transform>();
  foreach(var j in d.jala){var m=BuatJala(j,bp);x.AddObjectToAsset("jala_"+j.nama,m);var bj=Enumerable.Range(0,j.sub.Length/3).Select(k=>j.sub[k*3]).ToArray();
   if(j.satuan){satuan[j.nama]=(m,bj.Select(k=>BuatBahan(x,d.bahan[k],k,"_s")).ToArray());continue;}
   var g=new GameObject(j.nama);Transform induk=akar.transform;if(!string.IsNullOrEmpty(j.induk)&&!kelompok.TryGetValue(j.induk,out induk)){induk=new GameObject(j.induk).transform;induk.SetParent(akar.transform,false);kelompok[j.induk]=induk;}
   if(j.tulangInduk>0)induk=tl[j.tulangInduk-1];g.transform.SetParent(induk,false);if(j.letak?.Length==3)g.transform.localPosition=V3(j.letak);Renderer r;
   if(j.kulit>0){var s=g.AddComponent<SkinnedMeshRenderer>();s.sharedMesh=m;s.bones=tl;s.rootBone=tl[0];var bb=m.bounds;bb.Expand(.7f);s.localBounds=new Bounds(tl[0].InverseTransformPoint(bb.center),bb.size);s.updateWhenOffscreen=false;r=s;}
   else{g.AddComponent<MeshFilter>().sharedMesh=m;var mr=g.AddComponent<MeshRenderer>();mr.receiveGI=j.lm?ReceiveGI.Lightmaps:ReceiveGI.LightProbes;r=mr;if(j.lm){GameObjectUtility.SetStaticEditorFlags(g,StaticEditorFlags.ContributeGI|StaticEditorFlags.BatchingStatic|StaticEditorFlags.OccluderStatic|StaticEditorFlags.OccludeeStatic|StaticEditorFlags.ReflectionProbeStatic);}else if(d.sumbu=="z"&&j.letak==null)GameObjectUtility.SetStaticEditorFlags(g,StaticEditorFlags.ReflectionProbeStatic|StaticEditorFlags.OccludeeStatic);}
   r.sharedMaterials=bj.Select(k=>string.IsNullOrEmpty(j.peta)?bh[k]:BuatBahan(x,d.bahan[k],k,"_c_"+j.peta)).ToArray();r.shadowCastingMode=j.tanpaBayang?ShadowCastingMode.Off:ShadowCastingMode.On;if(j.tabrak)g.AddComponent<MeshCollider>().sharedMesh=m;if(j.sembunyi)g.SetActive(false);}
  if(d.tokoh?.pose?.Length>0)BuatTokoh(x,akar,d.tokoh,tl);
  if(d.salin?.Length>0)BuatSalinan(x,akar,d,satuan);
  if(d.tabrak?.Length>0){var w=Anak(akar,"penabrak");foreach(var t in d.tabrak){var m=new Mesh{name="tabrak_"+t.k,indexFormat=IndexFormat.UInt32};m.SetVertices(Ambil<Vector3>(t.p,t.nv));m.SetTriangles(Ambil<int>(t.i,t.ni),0);x.AddObjectToAsset(m.name,m);Anak(w,m.name).AddComponent<MeshCollider>().sharedMesh=m;}}
  if(d.kotak?.Length>0){var w=Anak(akar,"kotak");int no=0;foreach(var k in d.kotak){var g=Anak(w,(string.IsNullOrEmpty(k.t)?"k":k.t)+no++);g.transform.localPosition=V3(k.c);g.transform.localRotation=Quaternion.Euler(k.m*Mathf.Rad2Deg,k.r*Mathf.Rad2Deg,0);g.AddComponent<BoxCollider>().size=V3(k.s);}}
  if(d.lampu?.Length>0){var w=Anak(akar,"lampu");int no=0;foreach(var k in d.lampu){var g=Anak(w,k.t+no++);g.transform.localPosition=V3(k.p);if(k.d?.Length==3)g.transform.localRotation=Quaternion.LookRotation(V3(k.d));var l=g.AddComponent<Light>();l.type=k.t=="sorot"?LightType.Spot:k.t=="bidang"?LightType.Rectangle:LightType.Point;l.color=new Color(k.w[0],k.w[1],k.w[2]).gamma;l.intensity=k.k;l.range=k.j;if(k.t=="sorot"){l.spotAngle=k.s;l.innerSpotAngle=k.s*.6f;}if(k.t=="bidang")l.areaSize=new Vector2(k.s,k.s*.35f);l.lightmapBakeType=LightmapBakeType.Baked;l.shadows=LightShadows.Soft;}}
  if(d.tempat?.Length>0||d.pintu?.Length>0){var s=ScriptableObject.CreateInstance<DaftarTempat>();s.name="tempat";s.gedung=(d.tempat??new Titik[0]).Select(t=>new DaftarTempat.Titik{nama=t.n,letak=new Vector3(t.x,0,t.y),tinggi=t.h,arah=t.a,lantai=t.l}).ToArray();s.papan=(d.pintu??new Titik[0]).Select(t=>new DaftarTempat.Titik{nama=t.n,letak=new Vector3(t.x,0,t.y),arah=t.a}).ToArray();x.AddObjectToAsset("tempat",s);}
 }
 static void BuatTokoh(AssetImportContext x,GameObject akar,IsiTokoh t,Transform[] tl){
  var a=ScriptableObject.CreateInstance<DataTokoh>();a.name="data";a.id=t.id;a.nama=t.nama;a.tinggi=t.tinggi;a.kursi=t.kursi;a.jalan=t.jalan;a.pose=t.pose;x.AddObjectToAsset("data",a);
  var k=akar.AddComponent<Tokoh>();k.data=a;k.tulang=tl;var R=akar.GetComponentsInChildren<Renderer>(true);k.kepala=(SkinnedMeshRenderer)R.First(r=>r.name=="kepala");k.tangan=R.Where(r=>r.name.StartsWith("tangan")).Select(r=>r.gameObject).ToArray();
  var g=akar.AddComponent<LODGroup>();g.SetLODs(new[]{new LOD(.30f,R.Where(r=>r.name is not("sedang" or "jauh")).ToArray()),new LOD(.10f,R.Where(r=>r.name=="sedang").ToArray()),new LOD(.008f,R.Where(r=>r.name=="jauh").ToArray())});g.RecalculateBounds();}
 static Vector3 V3(float[] a)=>new(a[0],a[1],a[2]);
 static GameObject Anak(GameObject g,string n){var a=new GameObject(n);a.transform.SetParent(g.transform,false);return a;}
 [StructLayout(LayoutKind.Sequential)]struct S{public Vector3 p;public uint n,c;public Vector2 u;}
 Mesh BuatJala(Jala j,Matrix4x4[] bp){var m=new Mesh{name=j.nama};var I=Ambil<int>(j.i,j.ni);var P=Ambil<Vector3>(j.p,j.nv);
  if(j.kulit>0){m.indexFormat=j.nv>65000?IndexFormat.UInt32:IndexFormat.UInt16;m.SetVertices(P);m.SetNormals(Ambil<uint>(j.n,j.nv).Select(Buka).ToArray());m.SetColors(Ambil<Color32>(j.c,j.nv));var U0=Ambil<Vector2>(j.u,j.nv);if(isi.tokoh?.pose?.Length>0)PutihMata(j,P,I,U0);m.SetUVs(0,U0);m.SetUVs(2,Ambil<Vector2>(j.u1,j.nv));m.SetTangents(Ambil<uint>(j.t,j.nv).Select(v=>{var q=Buka(v);return new Vector4(q.x,q.y,q.z,1);}).ToArray());
   var bi=Ambil<byte>(j.b,j.nv*4);var bw=Ambil<byte>(j.w,j.nv*4);var W=new BoneWeight[j.nv];for(int k=0;k<j.nv;k++)W[k]=new BoneWeight{boneIndex0=bi[k*4],boneIndex1=bi[k*4+1],boneIndex2=bi[k*4+2],boneIndex3=bi[k*4+3],weight0=bw[k*4]/255f,weight1=bw[k*4+1]/255f,weight2=bw[k*4+2]/255f,weight3=bw[k*4+3]/255f};m.boneWeights=W;m.bindposes=bp;
   if(j.bentuk!=null)foreach(var f in j.bentuk)m.AddBlendShapeFrame(f.nama,100,Ambil<Vector3>(f.p,j.nv),Ambil<Vector3>(f.n,j.nv),null);if(j.nama=="kepala"){Lirik(m,j,P,I);if(isi.tokoh?.id=="mika")Alis(m,j,P);}}
  else{m.SetVertexBufferParams(j.nv,new VertexAttributeDescriptor(VertexAttribute.Position),new VertexAttributeDescriptor(VertexAttribute.Normal,VertexAttributeFormat.SNorm8,4),new VertexAttributeDescriptor(VertexAttribute.Color,VertexAttributeFormat.UNorm8,4),new VertexAttributeDescriptor(VertexAttribute.TexCoord0,VertexAttributeFormat.Float32,2));if(j.l>0){var at=m.GetVertexAttributes().Append(new VertexAttributeDescriptor(VertexAttribute.TexCoord1,VertexAttributeFormat.Float32,2,1)).ToArray();m.SetVertexBufferParams(j.nv,at);m.SetVertexBufferData(Ambil<Vector2>(j.l,j.nv),0,0,j.nv,1);}
   var N=Ambil<uint>(j.n,j.nv);var C=Ambil<uint>(j.c,j.nv);var U=Ambil<Vector2>(j.u,j.nv);var V=new S[j.nv];for(int k=0;k<j.nv;k++)V[k]=new S{p=P[k],n=N[k],c=C[k],u=U[k]};m.SetVertexBufferData(V,0,0,j.nv);m.indexFormat=j.nv>65000?IndexFormat.UInt32:IndexFormat.UInt16;}
  m.subMeshCount=j.sub.Length/3;for(int k=0;k<m.subMeshCount;k++)m.SetIndices(I,j.sub[k*3+1],j.sub[k*3+2],MeshTopology.Triangles,k,false);m.RecalculateBounds();
  if(j.lm){Unwrapping.GenerateSecondaryUVSet(m,new UnwrapParam{angleError=.08f,areaError=.15f,hardAngle=80,packMargin=.004f});}
  m.Optimize();var so=new SerializedObject(m);so.FindProperty("m_IsReadable").boolValue=j.tabrak;so.ApplyModifiedPropertiesWithoutUndo();return m;}
 /// Mika memperagakan penanda nonmanual, jadi wajahnya punya dua bentuk yang hanya menggerakkan alis. Bahannya dari raut Kaget dan Marah.
 void Alis(Mesh m,Jala j,Vector3[] P){foreach(var(n,dari,kuat)in new[]{("AlisNaik","Kaget",1.2f),("AlisKerut","Marah",1.15f)}){var d=Ambil<Vector3>(j.bentuk.First(f=>f.nama==dari).p,j.nv).ToArray();for(int i=0;i<d.Length;i++)d[i]=P[i].y>1.395f?d[i]*kuat:Vector3.zero;m.AddBlendShapeFrame(n,100,d,new Vector3[j.nv],null);}}
 /// Titik-titik iris (bahan bertekstur yang sedikit menyala), mata kiri lalu kanan.
 IEnumerable<int[]> Iris(Jala j,Vector3[] P,int[] I){int s=Array.FindIndex(Enumerable.Range(0,j.sub.Length/3).ToArray(),k=>isi.bahan[j.sub[k*3]].jenis=="tekstur"&&isi.bahan[j.sub[k*3]].nyala>0);if(s<0)yield break;var V=I.Skip(j.sub[s*3+1]).Take(j.sub[s*3+2]).Distinct().ToArray();foreach(var S in new[]{V.Where(v=>P[v].x<0).ToArray(),V.Where(v=>P[v].x>=0).ToArray()})if(S.Length>=8)yield return S;}
 /// Putih mata ditandai uv.x = -1 supaya shader memundurkan kedalamannya (KeLayar di RWBInti.hlsl); iris hanya 1,2% lebih menonjol daripada bola mata.
 void PutihMata(Jala j,Vector3[] P,int[] I,Vector2[] U){foreach(var S in Iris(j,P,I)){var(c,R)=Bola(P,S);int n=0;if(R>.02f&&R<.045f)for(int k=0;k<j.sub.Length/3;k++)if(isi.bahan[j.sub[k*3]].jenis=="polos")foreach(int v in I.Skip(j.sub[k*3+1]).Take(j.sub[k*3+2])){float d=(P[v]-c).magnitude/R;if(d>.86f&&d<1.004f&&U[v].y<.01f){U[v]=new(-1,0);n++;}}if(n==0)Debug.LogError($"{isi.nama}/{j.nama}: putih mata tidak ditemukan (jari-jari {R})");}}
 /// Empat bentuk tambahan untuk melirik, masing-masing dua tahap supaya iris mengikuti lengkung bola mata: iris diputar pada pusat bola mata.
 void Lirik(Mesh m,Jala j,Vector3[] P,int[] I){var ke=new[]{("LirikKanan",0f,24f),("LirikKiri",0f,-24f),("LirikBawah",15f,0f),("LirikAtas",-15f,0f)};var D=ke.Select(_=>new[]{new Vector3[j.nv],new Vector3[j.nv]}).ToArray();var nol=new Vector3[j.nv];
  foreach(var S in Iris(j,P,I)){var(pusat,R)=Bola(P,S);if(!(R>.02f&&R<.045f)){Debug.LogError($"{isi.nama}: bola mata tidak ditemukan (jari-jari {R})");return;}foreach(var v in S){var q=P[v]-pusat;for(int a=0;a<4;a++)for(int f=0;f<2;f++)D[a][f][v]=Quaternion.Euler(ke[a].Item2*(f+1)/2,ke[a].Item3*(f+1)/2,0)*q*1.003f-q;}}
  for(int a=0;a<4;a++)for(int f=0;f<2;f++)m.AddBlendShapeFrame(ke[a].Item1,50*(f+1),D[a][f],nol,null);}
 /// Pusat dan jari-jari bola yang paling cocok dengan sekumpulan titik.
 static(Vector3,float)Bola(Vector3[] P,int[] S){var t=S.Aggregate(Vector3.zero,(a,v)=>a+P[v])/S.Length;var A=new double[4,5];foreach(var v in S){double qx=(double)P[v].x-t.x,qy=(double)P[v].y-t.y,qz=(double)P[v].z-t.z;var r=new[]{2*qx,2*qy,2*qz,1,qx*qx+qy*qy+qz*qz};for(int y=0;y<4;y++)for(int x=0;x<5;x++)A[y,x]+=r[y]*r[x];}
   for(int g=0;g<4;g++){int z=g;for(int y=g+1;y<4;y++)if(Math.Abs(A[y,g])>Math.Abs(A[z,g]))z=y;for(int x=0;x<5;x++)(A[g,x],A[z,x])=(A[z,x],A[g,x]);for(int y=0;y<4;y++)if(y!=g){double f=A[y,g]/A[g,g];for(int x=g;x<5;x++)A[y,x]-=f*A[g,x];}} // presisi ganda: tudung iris tipis, dengan float pusatnya meleset beberapa milimeter
   var pusat=t+new Vector3((float)(A[0,4]/A[0,0]),(float)(A[1,4]/A[1,1]),(float)(A[2,4]/A[2,2]));return(pusat,(P[S[0]]-pusat).magnitude);}
 static Vector3 Buka(uint v)=>new Vector3((sbyte)(v&255),(sbyte)(v>>8&255),(sbyte)(v>>16&255)).normalized;
 readonly Dictionary<string,Material> lama=new();
 Material BuatBahan(AssetImportContext x,Bahan b,int i,string akhir){string id="bahan_"+i+akhir;if(lama.TryGetValue(id,out var m))return m;
  if(b.jenis=="air"){var sa=AssetDatabase.LoadAssetAtPath<Shader>("Assets/_RWB/Shader/RWBAir.shader");x.DependsOnSourceAsset("Assets/_RWB/Shader/RWBAir.shader");m=new Material(sa){name=id};lama[id]=m;x.AddObjectToAsset(id,m);return m;}
  m=new Material(AssetDatabase.LoadAssetAtPath<Shader>(ShaderLit)){name=b.jenis+"_"+id};lama[id]=m;x.AddObjectToAsset(id,m);
  if(!string.IsNullOrEmpty(b.gambar)){var jl=Tekstur+b.gambar+".png";x.DependsOnArtifact(jl);var t=AssetDatabase.LoadAssetAtPath<Texture2D>(jl);if(!t)x.LogImportWarning("tekstur belum ada: "+jl);m.SetTexture("_BaseMap",t);m.EnableKeyword("_TEKSTUR");m.SetFloat("_Jepit",b.jepit?1:0);m.SetFloat("_Nyala",b.nyala);}
  if(b.potong>0){m.EnableKeyword("_ALPHATEST_ON");m.SetFloat("_Cutoff",Mathf.Min(b.potong,.5f));m.renderQueue=2450;}
  if(b.dua||b.jenis is "daun" or "kain" or "rambut")m.SetFloat("_Cull",0);
  if(b.jenis=="daun"&&!b.hadap)m.SetFloat("_Goyang",.10f);if(b.hadap)m.SetFloat("_Hadap",1);if(b.jenis=="kaca"){m.SetFloat("_Permukaan",0);m.SetFloat("_Acak",1);}if(b.jenis is "kulit" or "rambut" or "kain")m.SetFloat("_Permukaan",.35f);
  if(b.jenis=="kulit")m.EnableKeyword("_KULIT");if(b.jenis=="rambut")m.EnableKeyword("_RAMBUT");m.SetFloat("_Kilap",b.kilap);
  if(b.jenis=="kain"&&!string.IsNullOrEmpty(b.tenun)){var jl=Tekstur+"kain_"+b.tenun+".png";x.DependsOnArtifact(jl);m.SetTexture("_Tenun",AssetDatabase.LoadAssetAtPath<Texture2D>(jl));m.EnableKeyword("_KAIN");}
  if(b.jenis=="bening"){m.EnableKeyword("_BENING");m.SetFloat("_SrcBlend",(int)BlendMode.SrcAlpha);m.SetFloat("_DstBlend",(int)BlendMode.OneMinusSrcAlpha);m.SetFloat("_ZWrite",0);m.renderQueue=3000;m.SetOverrideTag("RenderType","Transparent");m.SetColor("_BaseColor",new Color(1,1,1,b.warna is not{Length:>3}?.35f:b.warna[0]+b.warna[1]+b.warna[2]<=0&&b.warna[3]>=1?.06f:b.warna[3]));m.SetShaderPassEnabled("ShadowCaster",false);m.SetShaderPassEnabled("DepthOnly",false);m.SetShaderPassEnabled("DepthNormals",false);}
  if(akhir=="_s")m.EnableKeyword("_SALIN");else m.enableInstancing=true;
  if(akhir.StartsWith("_c_")){var jl=Cahaya+akhir.Substring(3)+".exr";x.DependsOnArtifact(jl);var t=AssetDatabase.LoadAssetAtPath<Texture2D>(jl);if(!t)x.LogImportWarning("peta cahaya belum ada: "+jl);m.SetTexture("_PetaCahaya",t);m.EnableKeyword("_PETACAHAYA");m.SetFloat("_Permukaan",0);}
  return m;}
 const float PETAK=150;
 void BuatSalinan(AssetImportContext x,GameObject akar,Isi d,Dictionary<string,(Mesh m,Material[] b)> st){
  var a=ScriptableObject.CreateInstance<DataSalinan>();a.name="salinan";var jn=new List<DataSalinan.Jenis>();var idx=new Dictionary<string,int>();var pt=new List<DataSalinan.Petak>();var L=new List<DataSalinan.Butir>();
  foreach(var s in d.salin){if(!idx.TryGetValue(s.j,out int ij)){ij=jn.Count;idx[s.j]=ij;var q=new DataSalinan.Jenis{nama=s.j,bayang=s.j is not("jd" or "jk")};q.batas=d.lod?.FirstOrDefault(v=>v.j==s.j)?.r??new[]{200f};
    var bn=new List<Mesh>();var bb=new List<Material>();var mulai=new List<int>();for(int k=0;st.TryGetValue("s_"+s.j+"_"+k,out var v);k++){mulai.Add(bb.Count);bn.Add(v.m);bb.AddRange(v.b);}q.bentuk=bn.ToArray();q.bahan=bb.ToArray();q.mulaiBahan=mulai.ToArray();
    if(q.bentuk.Length<q.batas.Length)x.LogImportError("bentuk hilang: "+s.j);jn.Add(q);}
   var F=Ambil<float>(s.o,s.n*10);int mu=L.Count;var b=new Bounds();for(int i=0;i<s.n;i++){int o=i*10;var p=new Vector3(F[o],F[o+1],F[o+2]);uint W(int k)=>(uint)Mathf.RoundToInt(Mathf.LinearToGammaSpace(Mathf.Clamp01(F[o+k]*.5f))*255);uint w=W(7)|W(8)<<8|W(9)<<16; // separuh nilai: warna boleh sampai 2x
    L.Add(new DataSalinan.Butir{p=p,a=F[o+3],s=new Vector3(F[o+4],F[o+5],F[o+6]),w=w});float r=jn[ij].bentuk.Length>0?jn[ij].bentuk[0].bounds.extents.magnitude*2*Mathf.Max(F[o+4],F[o+5],F[o+6]):1;var c=new Bounds(p,Vector3.one*r*2);if(i==0)b=c;else b.Encapsulate(c);}
   pt.Add(new DataSalinan.Petak{jenis=ij,mulai=mu,n=s.n,batas=b});}
  a.jenis=jn.ToArray();a.petak=pt.ToArray();a.butir=L.ToArray();x.AddObjectToAsset("salinan",a);Anak(akar,"salinan").AddComponent<PenyebarSalinan>().data=a;}
}
/// Pengaturan tekstur model: mipmap, kompresi, dan ruang warna.
class AturTekstur:AssetPostprocessor{void OnPreprocessTexture(){if(assetPath.StartsWith(ImporRWB.Cahaya)){var c=(TextureImporter)assetImporter;c.sRGBTexture=false;c.mipmapEnabled=false;c.wrapMode=TextureWrapMode.Clamp;c.textureCompression=TextureImporterCompression.CompressedHQ;c.maxTextureSize=4096;c.npotScale=TextureImporterNPOTScale.None;return;}
 if(assetPath.Contains("/Gambar/pulau")||assetPath.Contains("/Gambar/tim")){var g=(TextureImporter)assetImporter;g.alphaIsTransparency=true;g.npotScale=TextureImporterNPOTScale.None;g.mipmapEnabled=true;g.wrapMode=TextureWrapMode.Clamp;g.textureCompression=TextureImporterCompression.CompressedHQ;return;}
 if(!assetPath.StartsWith(ImporRWB.Tekstur))return;var t=(TextureImporter)assetImporter;var n=Path.GetFileNameWithoutExtension(assetPath);bool kain=n.StartsWith("kain_"),langit=n=="langit",wajah=n.StartsWith("w_");
 t.sRGBTexture=!kain;t.mipmapEnabled=!langit;t.anisoLevel=langit?0:4;t.wrapMode=TextureWrapMode.Repeat;t.textureCompression=wajah||kain||langit?TextureImporterCompression.CompressedHQ:TextureImporterCompression.Compressed;t.alphaIsTransparency=!kain&&t.DoesSourceTextureHaveAlpha();t.mipMapsPreserveCoverage=t.alphaIsTransparency;t.alphaTestReferenceValue=.5f;t.maxTextureSize=2048;t.npotScale=TextureImporterNPOTScale.ToNearest;}}
}
