// Logo SALVIA: tiap huruf dua lapis (tepi stiker dan isi) supaya bisa dianimasikan sendiri-sendiri.
const W=1940,H=860,S=1; // kanvas gambar
const NAVY='#15263f',PUTIH='#fff8ea';
const WARNA={kuning:['#fff3c4','#ffcf4d','#f3a52b'],toska:['#8ff0df','#25b5a6','#0d7f7b'],jingga:['#ffc27a','#ff8a3d','#e2572b'],ungu:['#cdb6ff','#8d63e0','#5c3bb0']};
// x = tengah huruf, y = garis dasar, r = putar, s = besar, w = warna
const HURUF=[
 {h:'S',x:215,y:628,r:-6,s:1.04,w:'kuning'},{h:'A',x:532,y:638,r:3,s:1.0,w:'toska'},{h:'L',x:820,y:634,r:-3,s:1.0,w:'kuning'},
 {h:'V',x:1082,y:640,r:1,s:1.0,w:'jingga'},{h:'I',x:1378,y:634,r:3,s:1.0,w:'toska'},{h:'A',x:1652,y:630,r:6,s:1.04,w:'kuning'}];
const F=px=>`${px}px Erica`;
function kan(){const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.lineJoin=g.lineCap='round';g.textAlign='center';return[c,g]}
function di(g,q,f){g.save();g.translate(q.x,q.y);g.rotate(q.r*Math.PI/180);g.scale(q.s,q.s);g.font=F(430);f(g);g.restore()}
// V digambar sebagai tanda centang: lengan kanan lebih panjang
function bentukV(g){g.beginPath();g.moveTo(-142,-212);g.lineTo(-34,-262);g.lineTo(6,-150);g.lineTo(108,-372);g.lineTo(226,-318);g.lineTo(62,-6);g.quadraticCurveTo(4,34,-42,-14);g.closePath()}
const isi=(g,q)=>q.h=='V'?(bentukV(g),g.fill()):g.fillText(q.h,0,0),garis=(g,q)=>q.h=='V'?(bentukV(g),g.stroke()):g.strokeText(q.h,0,0);
function tepi(q){const[c,g]=kan();for(const[lebar,warna,turun]of[[84,PUTIH,30],[84,PUTIH,0],[52,NAVY,26],[52,NAVY,13],[52,NAVY,0]])di(g,q,g=>{g.strokeStyle=g.fillStyle=warna;g.lineWidth=lebar;g.translate(0,turun);garis(g,q);isi(g,q)});return c}
function depan(q){const[c,g]=kan();const[a,b,d]=WARNA[q.w];
 di(g,q,g=>{const t=g.createLinearGradient(0,-330,0,20);t.addColorStop(0,a);t.addColorStop(.42,b);t.addColorStop(1,d);g.fillStyle=g.strokeStyle=t;g.lineWidth=10;garis(g,q);isi(g,q)});
 g.globalCompositeOperation='source-atop';
 // pantulan cahaya di bagian atas dan bayang di bawah
 di(g,q,g=>{g.fillStyle='rgba(255,255,255,.30)';g.beginPath();g.ellipse(-20,-330,300,118,-.10,0,7);g.fill();g.fillStyle=d;g.globalAlpha=.40;g.fillRect(-300,-26,600,80)});
 // garis rute putus-putus yang menyambung semua huruf
 g.setLineDash([26,24]);g.lineWidth=15;g.strokeStyle='rgba(255,255,255,.82)';g.beginPath();g.moveTo(90,558);g.bezierCurveTo(330,458,560,598,820,558);g.bezierCurveTo(1010,528,1130,640,1330,560);g.bezierCurveTo(1480,500,1640,560,1840,500);g.stroke();
 return c}
// bunga salvia: bulir ungu dengan kelopak berbibir dan dua daun
function kelopak(g,x,y,r,s){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);const t=g.createLinearGradient(0,-40,0,30);t.addColorStop(0,'#d9c6ff');t.addColorStop(.5,'#9a6cf0');t.addColorStop(1,'#6a3fc4');g.fillStyle=t;g.beginPath();g.moveTo(0,26);g.bezierCurveTo(-34,14,-30,-30,-6,-46);g.bezierCurveTo(4,-30,10,-30,22,-44);g.bezierCurveTo(40,-20,30,16,0,26);g.fill();g.fillStyle='rgba(255,255,255,.45)';g.beginPath();g.ellipse(-8,-14,6,14,.3,0,7);g.fill();g.restore()}
function daun(g,x,y,r,s){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);const t=g.createLinearGradient(0,-110,0,0);t.addColorStop(0,'#a9ec9a');t.addColorStop(1,'#3b9b5c');g.fillStyle=t;g.beginPath();g.moveTo(0,0);g.bezierCurveTo(-52,-40,-38,-96,0,-132);g.bezierCurveTo(38,-96,52,-40,0,0);g.fill();g.strokeStyle='rgba(20,80,50,.55)';g.lineWidth=5;g.beginPath();g.moveTo(0,-6);g.quadraticCurveTo(6,-60,0,-112);g.stroke();g.restore()}
const BULIR=[];for(let i=0;i<6;i++){const y=-i*37,l=46-i*6.4;BULIR.push([-l,y,-.75+i*.07,1.02-i*.09],[l,y-14,.75-i*.07,1.02-i*.09],[0,y-8,(i%2?.1:-.1),1.06-i*.09])}BULIR.push([0,-222,0,.52]);
function bunga(){const[c,g]=kan();const D=(g)=>{g.save();g.translate(1752,262);g.rotate(.30);g.scale(.84,.84);daun(g,-8,44,-1.16,1.02);daun(g,10,46,1.2,.96);for(const b of BULIR)kelopak(g,...b);g.restore()};
 const[c2,g2]=kan();D(g2);for(const[r,w]of[[30,PUTIH],[15,NAVY]]){const[c3,g3]=kan();for(let i=0;i<48;i++)g3.drawImage(c2,Math.cos(i/48*6.2832)*r,Math.sin(i/48*6.2832)*r);g3.globalCompositeOperation='source-in';g3.fillStyle=w;g3.fillRect(0,0,W,H);g.drawImage(c3,0,0)}g.drawImage(c2,0,0);return c}
// pita slogan
function pita(){const[c,g]=kan();const t='EVERY LIFE DESERVES SAFETY';g.font='800 58px InterX';g.letterSpacing='7px';const l=g.measureText(t).width/2+58,cx=950,y=782;
 const B=(e,w)=>{g.fillStyle=g.strokeStyle=w;g.lineWidth=e;g.beginPath();g.roundRect(cx-l,y-46,l*2,92,46);g.fill();if(e)g.stroke()};B(34,PUTIH);B(14,NAVY);const m=g.createLinearGradient(cx-l,0,cx+l,0);m.addColorStop(0,'#1c3a5e');m.addColorStop(1,'#224d73');B(0,m);g.fillStyle='#fff3d0';g.textBaseline='middle';g.fillText(t,cx+3,y+4);return c}
// bingkai pohon gelap di tepi layar halaman utama: batang, dahan, dan gerumbul daun dengan sedikit cahaya senja di tepinya
function bingkai(){const c=document.createElement('canvas');c.width=860;c.height=1120;const g=c.getContext('2d');g.lineCap='round';let b=7;const r=()=>(b=(b*16807)%2147483647)/2147483647;
 const G='#241233',dahan=(p,l)=>{g.strokeStyle=G;for(let i=1;i<p.length;i++){g.lineWidth=l*(1-(i-1)/p.length*.75);g.beginPath();g.moveTo(...p[i-1]);g.lineTo(...p[i]);g.stroke()}};
 dahan([[-30,1140],[2,900],[-12,640],[18,420],[10,200],[60,-20]],150);dahan([[10,430],[120,330],[260,270],[420,235],[560,150]],58);dahan([[6,260],[150,150],[330,90],[520,40]],50);dahan([[0,640],[90,560],[180,540]],34);
 const daun=(x,y,s,a,w)=>{g.save();g.translate(x,y);g.rotate(a);g.scale(s,s);g.fillStyle=w;g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(10,-12,30,0);g.quadraticCurveTo(10,12,0,0);g.fill();g.restore()};
 const G2=[[40,60,190,150],[230,40,200,120],[430,40,170,95],[600,50,130,80],[110,220,150,110],[330,190,150,85],[500,190,110,70],[60,420,110,80],[180,520,95,60],[20,560,80,90],[700,20,90,50]];
 for(const[x,y,rx,ry]of G2)for(let i=0;i<rx*2.6;i++){const a=r()*6.283,q=Math.sqrt(r());const px=x+Math.cos(a)*q*rx,py=y+Math.sin(a)*q*ry;daun(px,py,.9+r()*.9,r()*6.283,['#1f0f2d','#2a1538','#351a42','#401f49'][Math.floor(r()*4)])}
 for(const[x,y,rx,ry]of G2)for(let i=0;i<rx*.20;i++){const a=-.5+r()*2.1;daun(x+Math.cos(a)*rx*(.84+r()*.18),y+Math.sin(a)*ry*(.84+r()*.18),.7+r()*.6,r()*6.283,r()<.5?'rgba(233,112,84,.78)':'rgba(248,168,92,.72)')}
 return c}
function potong(c){const W=c.width,H=c.height,g=c.getContext('2d'),d=g.getImageData(0,0,W,H).data;let x0=W,y0=H,x1=0,y1=0;for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(d[(y*W+x)*4+3]>2){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}x0=Math.max(0,x0-2);y0=Math.max(0,y0-2);const w=Math.min(W,x1+3)-x0,h=Math.min(H,y1+3)-y0,o=document.createElement('canvas');o.width=w;o.height=h;o.getContext('2d').drawImage(c,-x0,-y0);return{x:x0,y:y0,w,h,png:o.toDataURL('image/png').slice(22)}}
(async()=>{const T=await Promise.all([new FontFace('Erica',`url(data:font/ttf;base64,${FONT})`).load(),new FontFace('InterX',`url(data:font/ttf;base64,${INTER})`,{weight:'800'}).load()]);T.forEach(f=>document.fonts.add(f));
 const L={};HURUF.forEach((q,i)=>{L['logo_t'+i]=tepi(q);L['logo_d'+i]=depan(q)});L.logo_bunga=bunga();L.logo_pita=pita();
 const[u,g]=kan();for(let i=0;i<6;i++)g.drawImage(L['logo_t'+i],0,0);for(let i=0;i<6;i++)g.drawImage(L['logo_d'+i],0,0);g.drawImage(L.logo_bunga,0,0);g.drawImage(L.logo_pita,0,0);L.logo=u;L.bingkai=bingkai();
 const o={};for(const k in L)o[k]=potong(L[k]);const p=document.createElement('pre');p.id='hasil';p.textContent=JSON.stringify(o);document.body.appendChild(p)})();
