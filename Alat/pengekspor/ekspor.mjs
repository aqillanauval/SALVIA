// node ekspor.mjs <folder keluaran> <muatan> [muatan…]  -> <folder>/<nama>.rwb + <folder>/tekstur/*.png
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import os from 'node:os';import {spawn} from 'node:child_process';
const dir=import.meta.dirname,[keluar,...args]=process.argv.slice(2),chrome='C:/Program Files/Google/Chrome/Application/chrome.exe';
fs.mkdirSync(path.join(keluar,'tekstur'),{recursive:true});
const T={'.html':'text/html','.js':'text/javascript','.png':'image/png','.json':'application/json'},tunggu={};let gagal=0;
const srv=http.createServer((q,r)=>{const u=new URL(q.url,'http://x'),n=path.basename(u.searchParams.get('n')||'');
 if(q.method==='POST'){const b=[];q.on('data',d=>b.push(d));q.on('end',()=>{const B=Buffer.concat(b);
  if(u.pathname==='/log'){console.log(n,B.toString().slice(0,1500));tunggu[n]?.('GALAT')}else if(u.pathname==='/info')console.log(' ',B.toString());
  else if(u.pathname==='/tekstur'){const f=path.join(keluar,'tekstur',n+'.png');if(!fs.existsSync(f))fs.writeFileSync(f,B)}
  else if(u.pathname==='/berkas'){fs.writeFileSync(path.join(keluar,n),B);console.log(' ',n,(B.length/1048576).toFixed(2)+' MB')}
  else if(u.pathname==='/selesai')tunggu[n]?.('ok');r.end()});return}
 const f=path.join(dir,path.normalize(u.pathname));if(!f.startsWith(dir)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}
 r.writeHead(200,{'content-type':T[path.extname(f)]||'application/octet-stream','cache-control':'no-store'});fs.createReadStream(f).pipe(r)});
srv.listen(0,'127.0.0.1',async()=>{const p=srv.address().port;for(const a of args){const t0=Date.now(),prof=fs.mkdtempSync(path.join(os.tmpdir(),'rwb-'));
  const c=spawn(chrome,['--headless=new','--user-data-dir='+prof,'--no-first-run','--window-size=400,300',`http://127.0.0.1:${p}/ekspor.html?a=${encodeURIComponent(a)}`],{stdio:'ignore'});
  const m=await Promise.race([new Promise(k=>tunggu[a]=k),new Promise(k=>setTimeout(()=>k('WAKTU HABIS'),200000))]);c.kill();if(m!=='ok')gagal=1;console.log(a,m,((Date.now()-t0)/1000).toFixed(1)+'s');
  if(c.exitCode===null&&c.signalCode===null)await new Promise(k=>c.on('exit',k));try{fs.rmSync(prof,{recursive:true,force:true,maxRetries:5,retryDelay:200})}catch{}}
 srv.close();process.exit(gagal)});
