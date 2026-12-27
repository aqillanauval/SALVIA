import * as T from 'three';
import {Kemas,info} from './kemas.js';
const A=new URLSearchParams(location.search).get('a'),[apa,isi]=A.split(':'),E={},I4=new T.Matrix4();
const larik=(e)=>{const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(e.P,3));q.setAttribute('normal',new T.Float32BufferAttribute(e.N,3));q.setAttribute('uv',new T.Float32BufferAttribute(e.U,2));q.setAttribute('color',new T.Float32BufferAttribute(e.C,3));return q};
E.kampus=async()=>{const Kp=await import('./kampus.js'),Ik=await import('./ikon.js'),D=await(await fetch('peta/kampus.json')).json(),{K,info:G}=Kp.susunKampus(D,Ik.ATURAN),GI=Ik.pasangIkon(K,D),B=Kp.bahanKampus(),Z=new Kemas('kampus'),tanah=/rumput|paving|aspal|air|polos/,sel=new Map();
 // lapisan tanah diratakan supaya kaki tidak tenggelam; petak besar 300 m di luar kampus
 for(const[k,e]of K.k){const[b,ix,iy]=k.split('|'),t=tanah.test(b);if(t)for(let i=1;i<e.P.length;i+=3)if(Math.abs(e.P[i])<.15)e.P[i]*=.35;const n=(t?'tanah':'bangun')+'_'+ix+'_'+iy;(sel.get(n)||sel.set(n,[]).get(n)).push([b,e])}
 for(const[n,L]of sel){const J=Z.mulai(n,{bayang:n[0]==='b'});for(const[b,e]of L)Z.geo(J,larik(e),B[b],I4,{jenis:b==='air'?'air':undefined});Z.tutup(J)}
 GI.updateMatrixWorld(true);GI.children.forEach((c,i)=>{const J=Z.mulai('khusus_'+i,{bayang:true});Z.objek(J,c);const r=Z.tutup(J);if(r){const b=new T.Box3().setFromObject(c),p=b.getCenter(new T.Vector3());r.pusat=[+p.x.toFixed(1),+(-p.z).toFixed(1)];r.kotak=b.getSize(new T.Vector3()).toArray().map(v=>+v.toFixed(1))}});
 if(K.tanda.length){const J=Z.mulai('papan_nama',{bayang:false});Z.objek(J,Kp.papanNama(K.tanda));Z.tutup(J)}
 // bentuk satuan untuk salinan
 const{g}=Kp.jadikan(K,B),bentuk={};g.traverse(m=>{if(!m.isInstancedMesh)return;const j=m.userData.j;const a=bentuk[j]??=[];if(!a.some(x=>x.g===m.geometry))a.push({g:m.geometry,m:m.material})});
 // satuan: hanya geometri pertama tiap jenis yang diperlukan
 Z.data.salin=[];for(const j in bentuk){bentuk[j].forEach((x,i)=>{const J=Z.mulai('s_'+j.replace(':','-')+'_'+i,{satuan:true});Z.geo(J,x.g,x.m,I4,{jenis:x.m===B.pohon?'daun':x.m===B.kacaI?'kaca':undefined,las:true});Z.tutup(J)})}
 let ns=0;const C=new T.Color();for(const[k,e]of K.i){const[j,ix,iy]=k.split('|'),F=new Float32Array(e.L.length*10);e.L.forEach(([x,y,h,a,sx,sy,sz,c],i)=>{Array.isArray(c)?C.setRGB(...c):C.set(c);F.set([x,h,y,-a,sx,sy,sz,C.r,C.g,C.b],i*10)});ns+=e.L.length;Z.data.salin.push({j:j.replace(':','-'),ix:+ix,iy:+iy,n:e.L.length,o:Z.tulis(F)})}
 // penabrak: dinding dari denah, batang pohon, kendaraan, pagar
 const kol=new Map(),kot=(x,y)=>{const k=Math.floor(x/150)+'_'+Math.floor(y/150);return kol.get(k)||kol.set(k,{P:[],I:[]}).get(k)},seg4=(q,a,b,c,d)=>{const n=q.P.length/3;q.P.push(...a,...b,...c,...d);q.I.push(n,n+1,n+2,n,n+2,n+3)},prisma=(x0,y0,p,h0,h1,atas)=>{const q=kot(x0,y0);for(let i=0;i<p.length;i++){const a=p[i],b=p[(i+1)%p.length];seg4(q,[a[0],h0,a[1]],[a[0],h1,a[1]],[b[0],h1,b[1]],[b[0],h0,b[1]])}if(atas&&p.length===4)seg4(q,[p[0][0],h1,p[0][1]],[p[3][0],h1,p[3][1]],[p[2][0],h1,p[2][1]],[p[1][0],h1,p[1][1]])};
 const lewat=new Set(['FILKOM F','Samantha Krida','Pos Gerbang Veteran']);for(const g of[...D.gedung,...D.kota]){if(lewat.has(g.n)||g.b==='roof'||g.b==='garage')continue;const p=Kp.pasang(g.p);prisma(p[0][0],p[0][1],p,-1,14);for(const h of g.h||[])prisma(p[0][0],p[0][1],Kp.pasang(h),-1,14)}
 const kotak=(x,y,w,d,a,h)=>{const c=Math.cos(a),s=Math.sin(a);prisma(x,y,[[-w,-d],[w,-d],[w,d],[-w,d]].map(([u,v])=>[x+u*c-v*s,y+u*s+v*c]),-1,h,1)};
 for(const e of K.i.values())for(const[x,y,,a,sx,sy,sz]of e.L){if(e.j.startsWith('p:'))kotak(x,y,.05*sx+.08,.05*sx+.08,a,3);else if(e.j==='motor')kotak(x,y,.24,.85,a,1.1);else if(e.j==='mobil')kotak(x,y,.85,2.1,a,1.6);else if(e.j==='lampu')kotak(x,y,.12,.12,a,3);else if(e.j==='pagar')kotak(x,y,1.25*sx,.12,a,2.4);else if(/^bangku/.test(e.j))kotak(x,y,.8,.25,a,.5);else if(/^rumah/.test(e.j))kotak(x,y,.42*sx,.42*sz,a,6)}
 Z.data.tabrak=[...kol].map(([k,q])=>({k,nv:q.P.length/3,ni:q.I.length,p:Z.tulis(new Float32Array(q.P)),i:Z.tulis(new Uint32Array(q.I))}));
 // penanda tempat
 Z.data.tempat=G.filter(g=>g.n).map(g=>({n:g.n,x:+g.x.toFixed(1),y:+g.y.toFixed(1),h:+(Ik.PUNCAK[g.n]||g.h).toFixed(1),l:g.l}));Z.data.pintu=K.tanda.map(t=>({n:t.t,x:+t.x.toFixed(2),y:+t.y.toFixed(2),a:+t.an.toFixed(3)}));
 await info('salinan '+ns+', petak '+sel.size);await Z.selesai()};
E.langit=async()=>{const Kp=await import('./kampus.js');const m=Kp.langitKampus(),k=m.material.map.image,b=await new Promise(r=>k.toBlob(r,'image/png'));await fetch('/tekstur?n=langit',{method:'POST',body:b})};
// kain: peta tinggi tenunan -> normal
E.kain=async()=>{const H=await import('./halus.js');for(const j of['katun','wol','denim','rib','rajut']){const t=H.kain(j,'#fff').bumpMap,c=t.image,n=c.width,x=c.getContext('2d'),d=x.getImageData(0,0,n,n).data,o=document.createElement('canvas');o.width=o.height=n;const y=o.getContext('2d'),e=y.createImageData(n,n),h=(i,k)=>d[(((k+n)%n)*n+(i+n)%n)*4]/255,s={katun:1.1,wol:1.2,denim:1.4,rib:2.6,rajut:5}[j]*n/256;for(let k=0;k<n;k++)for(let i=0;i<n;i++){const a=(h(i-1,k)-h(i+1,k))*s,b=(h(i,k+1)-h(i,k-1))*s,l=Math.hypot(a,b,1),q=(k*n+i)*4;e.data[q]=(a/l*.5+.5)*255;e.data[q+1]=(b/l*.5+.5)*255;e.data[q+2]=(1/l*.5+.5)*255;e.data[q+3]=128+h(i,k)*127}y.putImageData(e,0,0);await fetch('/tekstur?n=kain_'+j,{method:'POST',body:await new Promise(r=>o.toBlob(r,'image/png'))})}};
const T2=await(async()=>{try{return await import('./ekspor-tokoh.js')}catch(e){if(/tokoh/.test(apa))throw e;return{}}})();Object.assign(E,T2.E);
const D2=await(async()=>{try{return await import('./dalam.js')}catch(e){if(/dalam/.test(apa))throw e;return{}}})();Object.assign(E,D2.E);
await E[apa](isi);await fetch('/selesai?n='+encodeURIComponent(A),{method:'POST'});
