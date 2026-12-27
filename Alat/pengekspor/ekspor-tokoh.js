import * as T from 'three';
import {Kemas,info} from './kemas.js';
import * as P from './pemeran.js';
import {orang,kursiRoda,alatJalan,tongkat} from './tokoh.js';
import {kepala,lengkap} from './muka.js';
import {UMUM} from './wajah.js';
import {RAPAT} from './halus.js';
import {RINCI} from './helai.js';
const sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)},I4=new T.Matrix4();
const jenisM=x=>{const m=x.material;return x.geometry.attributes.sisi||x.userData.rambut?'rambut':m.userData?.jk?'kulit':m.isMeshBasicMaterial?'polos':undefined};
const dlm=(a={},b={})=>{const r={...a,...b};for(const k of['hid','mata','alis','mulut','kerut'])if(a[k]||b[k])r[k]={...a[k],...b[k]};return r};
const TL=['akar','pinggul','badan','dada','kepala','lenganKi','hastaKi','tanganKi','lenganKa','hastaKa','tanganKa','pahaKi','betisKi','kakiKi','pahaKa','betisKa','kakiKa'],INDUK=[-1,0,1,2,3,3,5,6,3,8,9,1,11,12,1,14,15];
const NOL={ka:{x:0,z:0,siku:0,telapak:0},ki:{x:0,z:0,siku:0,telapak:0},kka:{x:0,y:0,z:0},kki:{x:0,y:0,z:0}};
const timpa=(o,b)=>Object.defineProperties(o,Object.getOwnPropertyDescriptors(b));
const bulat=(v,n=5)=>+v.toFixed(n);
// simpul kerangka dari susunan orang()
function rangka(g){const hip=g.children[0],b=g.userData.badan,A=g.userData.ki,C=g.userData.ka,[kL,kR]=hip.children.filter(x=>x!==b&&x.children[0]?.position?.y===-.355||x.children?.some?.(c=>c.isGroup&&Math.abs(c.position.y+.355)<1e-6)).slice(-2),kf=k=>k.children.find(c=>c.isGroup&&Math.abs(c.position.y+.355)<1e-6),sp=f=>f.children.find(c=>Math.abs(c.position.y+.425)<1e-6);
 return[g,hip,b,null,g.userData.kepala,A,A.userData.f,A.userData.h,C,C.userData.f,C.userData.h,kL,kf(kL),sp(kf(kL)),kR,kf(kR),sp(kf(kR))]}
const bobotBadan=y=>{const w=sm(.05,.27,y);return[[2,1-w],[3,w]]};
export const E={};
E.tokoh=async isi=>{for(const id of isi.split(',')){const t=P.TOKOH[id]||P.FIGURAN[id],utama=!!P.TOKOH[id],Z=new Kemas('tokoh_'+id,{sumbu:'x'});
 const o0=Object.create(Object.prototype,Object.getOwnPropertyDescriptors(t.o)),mk=eks=>{const m=dlm(o0.muka,eks);m.mulut={...lengkap(m).mulut};m.mulut.buka=Math.max(m.mulut.buka,.0021);m.mulut.lidah=1;m.mulut.gigi=1;m.mulut.gigiB=0;const o=Object.create(Object.prototype,Object.getOwnPropertyDescriptors(o0));o.muka=m;if(t.tinggi)o.tinggi=t.tinggi;return o};
 const M0=lengkap(o0.muka),utuh=(eks)=>mk(eks);
 const isiBadan=(J,g,kepalaIkut)=>{g.updateMatrixWorld(true);const R=rangka(g),inv=R[2].matrixWorld.clone().invert(),hipInv=R[1].matrixWorld.clone().invert(),v=new T.Vector3(),q=new T.Vector3(),idx=new Map(R.map((x,i)=>[x,i]).filter(x=>x[0]));
  g.traverse(x=>{if(!x.isMesh)return;let p=x.parent,di=-1,rok=false;while(p){if(idx.has(p)){di=idx.get(p);break}p=p.parent}if(di===7||di===10)return;if(di===4&&!kepalaIkut)return;const S=x.isSkinnedMesh,sk=S?x.skeleton.bones.map(b=>idx.get(b)):null,a=x.geometry.attributes;
   const f=(i,w)=>{if(S)return[0,1].map(k=>[sk[a.skinIndex.getComponent(i,k)],a.skinWeight.getComponent(i,k)]);q.copy(w).applyMatrix4(inv);
    if(di===2){const n=sm(.47,.58,q.y);return n>0?[[3,1-n],[4,n]]:bobotBadan(q.y)}
    if(di===4){const n=q.y<.46?sm(.46,.34,q.y)*.75:0;return n?[[4,1-n],[3,n]]:[[4,1]]}
    if(di===1){v.copy(w).applyMatrix4(hipInv);const n=sm(.04,-.16,v.y),l=sm(-.055,.055,v.x),b=sm(-.30,-.44,v.y);return[[1,1-n],[11,n*l*(1-b)],[14,n*(1-l)*(1-b)],[12,n*l*b],[15,n*(1-l)*b]]}
    return[[di,1]]};
   Z.geo(J,x.geometry,x.material,x.matrixWorld,{jenis:jenisM(x),tulang:f})})};
 // ---- rincian dekat ----
 RAPAT.k=utama?.44:.34;RINCI.gumpal={ambil:1,ruas:7,lebar:2.0,bulu:utama?3:5};
 let g=orang(mk({}),NOL),J=Z.mulai('badan',{kulit:1});isiBadan(J,g,false);const n1=J.n;Z.tutup(J);
 const R=rangka(g),W=R.map(x=>x?x.getWorldPosition(new T.Vector3()):null);W[3]=new T.Vector3(0,.20,0).applyMatrix4(R[2].matrixWorld);
 Z.data.tulang=TL.map((n,i)=>{const p=W[i].clone().sub(INDUK[i]<0?new T.Vector3():W[INDUK[i]]);return{nama:n,induk:INDUK[i],p:[bulat(-p.x),bulat(p.y),bulat(p.z)]}});
 // kepala dengan bentuk ekspresi
 const JK=Z.mulai('kepala',{kulit:1}),kp=g.userData.kepala,hB=kp,nk=kepala(mk({})).children.length,muka=new Set(kp.children.slice(0,nk)),bagian=[];const inv=R[2].matrixWorld.clone().invert(),q=new T.Vector3();
 kp.traverse(x=>{if(!x.isMesh)return;const m=x.material;if(m.map&&m.userData?.jk&&m.map.image)m.map.image.__awal='w_';let dalam=false,p=x;while(p){if(muka.has(p))dalam=true;p=p.parent}const r=Z.geo(JK,x.geometry,m,x.matrixWorld,{jenis:jenisM(x),tulang:(i,w)=>{q.copy(w).applyMatrix4(inv);const n=q.y<.46?sm(.46,.34,q.y)*.75:0;return n?[[4,1-n],[3,n]]:[[4,1]]}});if(dalam&&r)bagian.push([x,r])});
 const daftar={},khas=t.ekspresi||{},U=n=>UMUM[n](M0,t,id).muka;if(utama){for(const n of['Senang','Sedih','Marah','Kaget','Berpikir','Tertawa'])daftar[n]=U(n);for(const n in khas)daftar[n]=khas[n].muka}else for(const n of['Senang','Kaget'])daftar[n]=U(n);
 daftar.Kedip={mata:{atas:-.30,bawah:.34},mataKi:{},mataKa:{}};daftar.Bicara={mulut:{buka:.0135,sen:M0.mulut.sen*.6,w:M0.mulut.w*.92,gigiT:.42}};
 JK.bentuk=[];const mw=hB.matrixWorld,nm=new T.Matrix3().getNormalMatrix(mw),a=new T.Vector3(),b=new T.Vector3();
 for(const n in daftar){const h=kepala(mk(daftar[n])),L=[];h.updateMatrixWorld(true);h.traverse(x=>x.isMesh&&L.push(x));const D=new Float32Array(JK.n*3),DN=new Float32Array(JK.n*3);let mbase=hB.matrixWorld.clone().invert(),salah=L.length!==bagian.length;
  bagian.forEach(([x,[t0,t1]],k)=>{const y=L[k];if(!y||y.geometry.attributes.position.count!==t1-t0){salah=true;return}const M1=mbase.clone().multiply(x.matrixWorld),M2=y.matrixWorld,s=x.geometry.attributes,u=y.geometry.attributes,N1=new T.Matrix3().getNormalMatrix(x.matrixWorld),N2=new T.Matrix3().getNormalMatrix(mw.clone().multiply(M2)),K1=x.matrixWorld,K2=mw.clone().multiply(M2);
   for(let i=0;i<t1-t0;i++){a.fromBufferAttribute(s.position,i).applyMatrix4(K1);b.fromBufferAttribute(u.position,i).applyMatrix4(K2).sub(a);const o=(t0+i)*3;D[o]=-b.x;D[o+1]=b.y;D[o+2]=b.z;a.fromBufferAttribute(s.normal,i).applyMatrix3(N1).normalize();b.fromBufferAttribute(u.normal,i).applyMatrix3(N2).normalize().sub(a);DN[o]=-b.x;DN[o+1]=b.y;DN[o+2]=b.z}});
  if(salah)await info(`! ${id} ${n}: susunan mesh beda (${L.length}/${bagian.length})`);JK.bentuk.push([n,D,DN])}
 const n2=JK.n;Z.tutup(JK);
 // tangan: beberapa bentuk, menempel di tulang tangan
 for(const mode of['rileks','genggam','buka','pegang']){const h=orang(timpa(mk({}),{lapis:[],rambut:null,kerudung:null}),{...NOL,ka:{...NOL.ka,tangan:mode},ki:{...NOL.ki,tangan:mode}});h.updateMatrixWorld(true);const Rh=rangka(h);for(const[s,i]of[['Ki',7],['Ka',10]]){const Jh=Z.mulai('tangan'+s+'_'+mode,{tulangInduk:i+1,sembunyi:mode!=='rileks'}),c=new T.Matrix4().makeTranslation(...W[i].clone().negate().toArray());Rh[i].traverse(x=>{if(x.isMesh)Z.geo(Jh,x.geometry,x.material,c.clone().multiply(x.matrixWorld),{jenis:'kulit',las:false})});Z.tutup(Jh)}}
 // ---- rincian jauh ----
 RAPAT.k=.20;RINCI.gumpal={ambil:.5,ruas:4,lebar:2.9,bulu:9};g=orang(mk({}),NOL);J=Z.mulai('jauh',{kulit:1});isiBadan(J,g,true);const n3=J.n;Z.tutup(J);
 // ---- pose dari lembar tokoh ----
 const kq=x=>x?[bulat(x.quaternion.x),bulat(-x.quaternion.y),bulat(-x.quaternion.z),bulat(x.quaternion.w)]:[0,0,0,1],pose=[];RAPAT.k=.1;RINCI.gumpal={ambil:.05,ruas:2,lebar:2,bulu:99};
 const ambil=(nama,ganti)=>{const eks=ganti.eks&&(khas[ganti.eks]||UMUM[ganti.eks]?.(M0,t,id)||{}),p={...t.p,...eks?.p,...ganti.p},w=P.tokoh(id,{...ganti,o:{lapis:[],rambut:null,helm:null,peredam:null,kacamata:null}}),g=w.children[0],R=rangka(g);pose.push({nama,judul:khas[ganti.eks]?.judul||'',y:bulat(R[1].position.y*(t.tinggi||1)),q:R.flatMap(kq),ki:p.ki?.tangan||'rileks',ka:p.ka?.tangan||'rileks',alatKi:p.ki?.alat||'',alatKa:p.ka?.alat||''})};
 ambil('diam',{});if(utama)for(const n of[...Object.keys(khas),'Senang','Sedih','Marah','Kaget','Berpikir','Tertawa'])ambil(n,{eks:n});
 Z.data.tokoh={id,nama:t.nama||'',tinggi:t.tinggi||1,kursi:!!t.kursi,jalan:!!t.jalan,pose};
 await info(`${id}: badan ${n1}, kepala ${n2}, jauh ${n3} simpul`);await Z.selesai()}};
// alat bantu dan barang bawaan, satu anak per benda
E.alat=async()=>{RAPAT.k=.42;const Z=new Kemas('alat',{sumbu:'x'}),B={...P.ALAT,tongkat:()=>tongkat(1),alatJalan};for(const n in B){const g=B[n](),J=Z.mulai(n,{letak:[0,0,0]});Z.objek(J,g,x=>({jenis:jenisM(x),las:false}));Z.tutup(J)}
 const k=kursiRoda(),J=Z.mulai('kursiRoda',{letak:[0,0,0]});const roda=k.children.filter(c=>c.isGroup&&Math.abs(Math.abs(c.position.x)-.275)<1e-6);roda.forEach(r=>k.remove(r));Z.objek(J,k,x=>({las:false}));Z.tutup(J);
 roda.forEach((r,i)=>{const p=r.position.clone();r.position.set(0,0,0);const J=Z.mulai('roda'+i,{letak:[-p.x,p.y,p.z]});Z.objek(J,r,x=>({las:false}));Z.tutup(J)});await Z.selesai()};
