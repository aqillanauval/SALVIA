/** Maket kampus: gedung, jalan, pohon, jendela, dan rute yang sama dengan di dalam game. Satuan di dalamnya meter, dikecilkan oleh wadahnya. */
import * as THREE from 'three';
import { jendela, pantul, waktu } from './bahan.js';
import { RUTE } from './isi.js';

const SKALA = .02, PUSAT = [0, 55], V = (x, y, z) => new THREE.Vector3(x, y, z);
/** Titik peta game (x, z Unity) ke ruang maket. */
export const diMaket = (x, z, y = 0) => V((x - PUSAT[0]) * SKALA, y * SKALA, -(z - PUSAT[1]) * SKALA);

/** Semua tumbuh dari tanah, mulai dari Gedung F lalu menjalar ke tepi. */
const TUMBUH = { uTumbuh: { value: 1 }, uAsal: { value: V(0, 0, 0) } };
const RUMUS = 'uniform float uTumbuh; uniform vec3 uAsal; float naik(vec3 w) { float k = clamp(uTumbuh * 1.9 - length(w.xz - uAsal.xz) * .11, 0., 1.); return k * k * (3. - 2. * k) + sin(k * 3.1416) * .16; }';

function bahanTumbuh(m, dasar) {
  const lama = m.onBeforeCompile; m.onBeforeCompile = (s, r) => {
    lama?.(s, r); Object.assign(s.uniforms, TUMBUH, { uDasar: dasar }); s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nuniform float uDasar; ${RUMUS}`)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvec3 wT = (modelMatrix * vec4(transformed, 1.)).xyz; transformed.y += (wT.y - uDasar) * (naik(wT) - 1.) / length(modelMatrix[1].xyz);');
  }; m.customProgramCacheKey = () => 'tumbuh ' + m.name; m.needsUpdate = true; // pembungkusnya sama untuk semua bahan, jadi namanya yang membedakan
}

/** Titik dari berkas model menjadi larik biasa dalam ruang maket. */
function bacaTitik(o, akar) {
  const g = o.geometry, n = g.attributes.position.count, letak = new Float32Array(n * 3), arah = new Float32Array(n * 2), ukur = new Float32Array(n * 2), q = V(0, 0, 0), m = akar.matrixWorld.clone().invert().multiply(o.matrixWorld);
  for (let i = 0; i < n; i++) { q.fromBufferAttribute(g.attributes.position, i).applyMatrix4(m).toArray(letak, i * 3); arah.set([g.attributes._arah.getX(i), g.attributes._arah.getZ(i)], i * 2); ukur.set([g.attributes._ukuran.getX(i), g.attributes._ukuran.getY(i)], i * 2); }
  return { n, letak, arah, ukur };
}

function buatJendela({ n, letak, arah, ukur }) {
  const g = new THREE.InstancedBufferGeometry(), b = new THREE.PlaneGeometry(1, 1), undi = Float32Array.from({ length: n }, (_, i) => (Math.sin(i * 12.9898) * 43758.5453 % 1 + 1) % 1); g.index = b.index; g.attributes.position = b.attributes.position; g.instanceCount = n;
  g.setAttribute('letak', new THREE.InstancedBufferAttribute(letak, 3)); g.setAttribute('arah', new THREE.InstancedBufferAttribute(arah, 2)); g.setAttribute('ukur', new THREE.InstancedBufferAttribute(ukur, 2)); g.setAttribute('undi', new THREE.InstancedBufferAttribute(undi, 1));
  const o = new THREE.Mesh(g, new THREE.ShaderMaterial({
    side: THREE.DoubleSide, fog: true, uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...TUMBUH, uDasar: { value: 0 }, uJendela: jendela, uPantul: pantul },
    vertexShader: `attribute vec3 letak; attribute vec2 arah, ukur; attribute float undi; uniform float uDasar; varying float vU; ${RUMUS}
      #include <fog_pars_vertex>
      void main() { vec3 a = normalize(vec3(arah.x, 0., arah.y)), q = letak + a * .25 + vec3(a.z, 0., -a.x) * position.x * ukur.x + vec3(0., position.y * ukur.y, 0.); vec4 w = modelMatrix * vec4(q, 1.); w.y = uDasar + (w.y - uDasar) * naik((modelMatrix * vec4(letak, 1.)).xyz); vU = undi; vec4 mvPosition = viewMatrix * w; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
      }`,
    fragmentShader: `uniform float uJendela; uniform vec3 uPantul; varying float vU;
      #include <fog_pars_fragment>
      void main() { float l = smoothstep(vU, vU + .05, uJendela * 1.05); gl_FragColor = vec4(mix(vec3(.018, .034, .05) + uPantul * .35, mix(vec3(1., .6, .24), vec3(1., .82, .5), fract(vU * 7.)), l), 1.);
      #include <colorspace_fragment>
      #include <fog_fragment>
      }`,
  })); o.frustumCulled = false; return o;
}

function buatPohon({ n, letak, ukur }) {
  const o = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ roughness: .9 }), n), m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = V(1, 1, 1), p = V(0, 0, 0), w = new THREE.Color();
  for (let i = 0; i < n; i++) { p.fromArray(letak, i * 3); const r = Math.max(2.2, ukur[i * 2] * .46), t = ukur[i * 2 + 1]; p.y += t * .14; s.set(r, Math.max(r * .8, t * .34), r); q.setFromAxisAngle(V(0, 1, 0), i); o.setMatrixAt(i, m.compose(p, q, s)); o.setColorAt(i, w.setHSL(.27 + (i * .618 % 1) * .07, .42, .24 + (i * .317 % 1) * .1)); }
  o.frustumCulled = false; return o;
}

export class Maket {
  constructor(gltf, alas) {
    const akar = this.akar = new THREE.Group(), isi = this.isi = gltf.scene, n = k => isi.getObjectByName(k); isi.scale.setScalar(SKALA); akar.add(isi); isi.updateMatrixWorld(true); this.dasar = { value: 0 };
    const jendelaT = bacaTitik(n('jendela_'), isi), pohonT = bacaTitik(n('pohon_'), isi); n('jendela').removeFromParent(); n('pohon').removeFromParent();
    this.jendela = buatJendela(jendelaT); this.pohon = buatPohon(pohonT); isi.add(this.jendela, this.pohon); this.jendela.material.uniforms.uDasar = this.dasar; bahanTumbuh(this.pohon.material, this.dasar);
    n('gedung').traverse(o => { if (o.isMesh) { bahanTumbuh(o.material, this.dasar); o.castShadow = o.receiveShadow = true; } }); n('jalan').traverse(o => { if (o.isMesh) { o.receiveShadow = true; o.castShadow = false; } });
    if (alas) akar.add(alas); this.rute(); this.hujan = 0;
  }
  /** Sembilan ruas jalan dari game, digambar sebagai deret titik. Ruas yang tertutup air berubah menjadi pita biru. */
  rute() {
    this.ruas = {}; const g = new THREE.CylinderGeometry(.045, .045, .03, 12), air = new THREE.MeshStandardMaterial({ color: '#2E7FC4', roughness: .15, transparent: true, opacity: 0, depthWrite: false });
    for (const [k, r] of Object.entries(RUTE)) {
      const T = []; for (let i = 0; i < r.garis.length; i += 2) T.push(diMaket(r.garis[i], r.garis[i + 1], 1.4)); const c = new THREE.CatmullRomCurve3(T, false, 'centripetal', .1), jumlah = Math.round(c.getLength() / .15), t = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ color: '#FFC93C' }), jumlah), m = new THREE.Matrix4();
      for (let i = 0; i < jumlah; i++) { const q = c.getPointAt((i + .5) / jumlah); t.setMatrixAt(i, m.makeTranslation(q.x, q.y, q.z)); } const pita = new THREE.Mesh(new THREE.TubeGeometry(c, jumlah, .17, 6), air.clone()); pita.scale.y = .25; pita.visible = false; t.frustumCulled = false; t.renderOrder = 3; pita.renderOrder = 2; t.material.transparent = true; this.akar.add(t, pita); this.ruas[k] = { t, pita, mau: 0, kini: 0 };
    }
  }
  /** tutup: kode ruas yang airnya sudah melewati batas. */
  atur(tutup) { for (const k in this.ruas) this.ruas[k].mau = tutup.includes(k) ? 1 : 0; }
  /** naik 0..1 = seberapa jauh kampusnya sudah tumbuh. */
  update(dt, naik, diam, dekat) {
    TUMBUH.uTumbuh.value = naik; this.dasar.value = this.akar.position.y; TUMBUH.uAsal.value.copy(diMaket(0, -4)).add(this.akar.position); const t = waktu.value;
    for (const k in this.ruas) { const r = this.ruas[k]; r.kini += (r.mau - r.kini) * (diam ? 1 : 1 - Math.exp(-3 * dt)); r.t.visible = r.kini < .9 && naik > .6; r.t.scale.y = 1 - r.kini; r.t.material.color.set('#FFC93C').lerp(BIRU, r.kini); r.pita.visible = r.kini > .02; r.t.material.depthTest = r.pita.material.depthTest = dekat; // dari jauh jalannya tertutup pohon, jadi digambar di atas semuanya
      r.pita.material.opacity = r.kini * (.88 + (diam ? 0 : Math.sin(t * 2) * .05)); }
  }
}
const BIRU = new THREE.Color('#2E7FC4');
