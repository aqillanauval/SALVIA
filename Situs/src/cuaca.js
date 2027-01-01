/** Langit, hujan, kelopak, awan, dan burung. Semuanya digerakkan di GPU lewat satu penghitung waktu. */
import * as THREE from 'three';
import { waktu } from './bahan.js';

const DERAU = 'float acak(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float derau(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(acak(i),acak(i+vec2(1,0)),f.x),mix(acak(i+vec2(0,1)),acak(i+vec2(1,1)),f.x),f.y);} float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*derau(p);p=p*2.03+7.1;a*=.5;}return s;}';

export function langit() {
  const m = new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false, uniforms: { atas: { value: new THREE.Color() }, tengah: { value: new THREE.Color() }, bawah: { value: new THREE.Color() }, bintang: { value: 0 }, kilat: { value: 0 }, waktu },
    vertexShader: 'varying vec3 a;void main(){a=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `varying vec3 a;uniform vec3 atas,tengah,bawah;uniform float bintang,kilat,waktu;${DERAU}
      void main(){vec3 d=normalize(a);float h=d.y;vec3 w=mix(bawah,tengah,smoothstep(-.1,.1,h));w=mix(w,atas,smoothstep(.04,.34,h));w=mix(w,mix(bawah,tengah,.55),smoothstep(0.,-.35,h));
      vec2 q=vec2(atan(d.x,-d.z)*2.2,h*7.);float k=fbm(q+vec2(waktu*.012,0.))*smoothstep(-.5,.02,h)*smoothstep(.5,.06,h);w=mix(w,mix(bawah,vec3(1),.45),smoothstep(.42,.75,k)*.5);
      vec2 s=vec2(atan(d.x,-d.z)*90.,h*100.);float b=step(.975,acak(floor(s)))*smoothstep(.17,.04,length(fract(s)-.5));w+=b*bintang*smoothstep(.12,.5,h)*(.6+.4*sin(waktu*1.3+acak(floor(s))*30.));
      w+=kilat*vec3(.55,.6,.8);gl_FragColor=vec4(w,1.);
      #include <colorspace_fragment>
      }`,
  });
  const o = new THREE.Mesh(new THREE.SphereGeometry(100, 40, 24), m); o.renderOrder = -10; o.frustumCulled = false; return o;
}

export function hujan(n = 1100) {
  const p = new Float32Array(n * 6), u = new Float32Array(n * 2); for (let i = 0; i < n; i++) { const x = (Math.random() - .5) * 26, y = Math.random() * 18, z = -Math.random() * 22; p.set([x, y, z, x, y, z], i * 6); u.set([0, 1], i * 2); }
  const g = new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(p, 3)).setAttribute('u', new THREE.BufferAttribute(u, 1));
  const o = new THREE.LineSegments(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { waktu, kuat: { value: 0 } }, vertexShader: 'attribute float u;uniform float waktu;varying float k;void main(){vec3 q=position;q.y=mod(q.y-waktu*15.,18.)-9.;q.y+=u*.55;q.x+=u*.07;k=u;gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.);}', fragmentShader: 'uniform float kuat;varying float k;void main(){gl_FragColor=vec4(.8,.88,1.,kuat*.42*k);}' }));
  o.frustumCulled = false; return o;
}

export function kelopak(n = 170) {
  const b = new THREE.PlaneGeometry(.13, .07, 2, 1); { const p = b.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, Math.abs(p.getX(i)) * .5); }
  const g = new THREE.InstancedBufferGeometry(); g.index = b.index; g.attributes.position = b.attributes.position; const a = new Float32Array(n * 4); for (let i = 0; i < n; i++) a.set([(Math.random() - .5) * 34, Math.random() * 12, -Math.random() * 148 + 10, Math.random()], i * 4); g.setAttribute('letak', new THREE.InstancedBufferAttribute(a, 4)); g.instanceCount = n;
  const o = new THREE.Mesh(g, new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { waktu }, vertexShader: 'attribute vec4 letak;uniform float waktu;varying float w;void main(){float t=waktu*(.5+letak.w*.6)+letak.w*50.;float c=cos(t*1.7),s=sin(t*1.7),d=cos(t*1.1),e=sin(t*1.1);vec3 q=position;q.xy=mat2(c,s,-s,c)*q.xy;q.yz=mat2(d,e,-e,d)*q.yz;q+=letak.xyz;q.y=mod(letak.y-waktu*(.22+letak.w*.3),12.)-2.5;q.x+=sin(t*.6)*.9;w=letak.w;gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.);}', fragmentShader: 'varying float w;void main(){vec3 k=w<.62?vec3(.44,.25,.86):w<.85?vec3(.72,.52,1.):vec3(1.,.5,.2);gl_FragColor=vec4(k*k,1.);\n#include <colorspace_fragment>\n}' }));
  o.frustumCulled = false; return o;
}

export function awan(n = 30) {
  const m = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 3), new THREE.MeshStandardMaterial({ roughness: 1, emissive: '#ffffff', emissiveIntensity: .12 }), n * 5), x = new THREE.Matrix4(), q = new THREE.Quaternion(); let k = 0;
  const r = ((s) => () => (s = (s * 16807) % 2147483647) / 2147483647)(77);
  for (let i = 0; i < n; i++) { const z = 6 - i / n * 160 + r() * 4, sisi = i % 2 ? 1 : -1, cx = sisi * (7 + r() * 12) + 3, cy = -5.5 + r() * 4 - (i % 5 === 0 ? 0 : 1.5), s = 1 + r() * 1.3; for (let j = 0; j < 5; j++) { const t = (j - 2) * .95, u = s * (1.05 - Math.abs(j - 2) * .22); m.setMatrixAt(k++, x.compose(new THREE.Vector3(cx + t * s, cy + r() * .3, z + r() * .6), q, new THREE.Vector3(u, u * .62, u * .8))); } }
  m.frustumCulled = false; return m;
}

export function burung(n = 9) {
  const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, 0, -.12, -.42, 0, .06, 0, 0, .12, 0, 0, -.12, 0, 0, .12, .42, 0, .06]), 3)); const a = new Float32Array(n * 4); for (let i = 0; i < n; i++) { const b = Math.ceil(i / 2) * (i % 2 ? 1 : -1); a.set([b * .75, Math.random() * .4, Math.abs(b) * .7, Math.random()], i * 4); } g.setAttribute('letak', new THREE.InstancedBufferAttribute(a, 4)); g.instanceCount = n;
  const o = new THREE.Mesh(g, new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { waktu }, vertexShader: 'attribute vec4 letak;uniform float waktu;void main(){vec3 q=position;q.y+=abs(q.x)*sin(waktu*7.+letak.w*6.3)*.75;float l=mod(waktu*1.1,46.)-23.;q=vec3(q.z,q.y,-q.x)+vec3(l-letak.z,6.2+letak.y+sin(waktu*.5+letak.w*4.)*.3,-14.+letak.x);gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.);}', fragmentShader: 'void main(){gl_FragColor=vec4(.16,.07,.3,1.);}' }));
  o.frustumCulled = false; return o;
}
