/** Mengubah model game (.rwb) menjadi dokumen glTF. Format .rwb dijelaskan di Alat/blender/rwb.py.
 *  Ruang rwb = Unity (tangan kiri). Benda dibalik di z (depannya tetap menghadap penonton), tokoh dibalik di x (tetap menghadap +z). */
import { readFileSync } from 'node:fs';
import { Document } from '@gltf-transform/core';

export function baca(jalur) {
  const b = readFileSync(jalur), n = b.readUInt32LE(0);
  const d = JSON.parse(b.subarray(4, 4 + n).toString('utf8')), awal = 4 + n + ((4 - (n % 4)) % 4);
  const isi = b.buffer.slice(b.byteOffset + awal, b.byteOffset + b.length);
  return { d, ambil: (T, o, n) => new T(isi, o, n) };
}

/** Kuaternion Unity -> glTF saat x dibalik. */
export const balikQ = q => [q[0], -q[1], -q[2], q[3]];
const balikV = p => [-p[0], p[1], p[2]];

const KASAR = { kulit: 0.62, rambut: 0.5, kain: 0.88, tekstur: 0.45, kaca: 0.12, bening: 0.1, polos: 0.7 };

export class Penyalin {
  constructor(gambar) {
    this.doc = new Document(); this.buf = this.doc.createBuffer(); this.adegan = this.doc.createScene('adegan');
    this.gambar = gambar; this.bahan = new Map(); this.tekstur = new Map();
  }
  ambilTekstur(nama) {
    if (!this.tekstur.has(nama)) this.tekstur.set(nama, this.doc.createTexture(nama).setMimeType('image/png').setImage(this.gambar(nama)));
    return this.tekstur.get(nama);
  }
  ambilBahan(b) {
    const k = JSON.stringify(b);
    if (this.bahan.has(k)) return this.bahan.get(k);
    const m = this.doc.createMaterial(b.jenis + (b.tenun ? ':' + b.tenun : '')).setMetallicFactor(0).setRoughnessFactor(KASAR[b.jenis] ?? 0.7);
    m.setDoubleSided(!!b.dua || b.jenis === 'kain' || b.jenis === 'rambut');
    // tekstur berulang seperti cat dan kayu tidak ikut: warna simpulnya sudah cukup untuk ukuran layar web
    if (b.gambar && !/^(d_|cetak|te8035272|te2058cef)/.test(b.gambar)) m.setBaseColorTexture(this.ambilTekstur(b.gambar));
    if (b.potong) m.setAlphaMode('MASK').setAlphaCutoff(b.potong);
    if (b.jenis === 'bening') m.setAlphaMode('BLEND').setBaseColorFactor([1, 1, 1, b.warna?.[3] >= 1 ? 0.06 : b.warna?.[3] ?? 0.35]);
    this.bahan.set(k, m); return m;
  }
  /** cermin: 0 = x dibalik, 2 = z dibalik. nyala: uv.y pada bahan polos berisi kuat cahayanya, dititipkan di alfa warna simpul. */
  jala(s, j, { cermin = 2, bentuk = [], nyala = true } = {}) {
    const { doc, buf } = this, nv = j.nv, acc = (t, a) => doc.createAccessor().setType(t).setArray(a).setBuffer(buf);
    const balik = (o, w = 3) => { const a = new Float32Array(s.ambil(Float32Array, o, nv * w)); for (let i = cermin; i < a.length; i += w) a[i] = -a[i]; return a; };
    const n8 = s.ambil(Int8Array, j.n, nv * 4), n = new Float32Array(nv * 3);
    for (let i = 0; i < nv; i++) { const v = [n8[i * 4], n8[i * 4 + 1], n8[i * 4 + 2]]; v[cermin] *= -1; const l = Math.hypot(...v) || 1; for (let a = 0; a < 3; a++) n[i * 3 + a] = v[a] / l; }
    const c = new Uint8Array(s.ambil(Uint8Array, j.c, nv * 4)), uv = s.ambil(Float32Array, j.u, nv * 2), idx = s.ambil(Uint32Array, j.i, j.ni);
    const P = acc('VEC3', balik(j.p)), N = acc('VEC3', n), U = acc('VEC2', uv.map((v, i) => i % 2 ? 1 - v : v)); // glTF menghitung tinggi gambar dari atas, Unity dari bawah
    const J = j.kulit && acc('VEC4', new Uint8Array(s.ambil(Uint8Array, j.b, nv * 4)));
    const W = j.kulit && acc('VEC4', Float32Array.from(s.ambil(Uint8Array, j.w, nv * 4), v => v / 255));
    if (W) { const w = W.getArray(); for (let i = 0; i < w.length; i += 4) { const t = w[i] + w[i + 1] + w[i + 2] + w[i + 3] || 1; for (let a = 0; a < 4; a++) w[i + a] /= t; } }
    const polos = new Uint8Array(nv);
    for (let k = 0; k < j.sub.length; k += 3) if (!s.d.bahan[j.sub[k]].gambar) for (let i = j.sub[k + 1]; i < j.sub[k + 1] + j.sub[k + 2]; i++) polos[idx[i]] = 1;
    for (let i = 0; i < nv; i++) c[i * 4 + 3] = nyala && polos[i] ? Math.max(0, Math.min(255, uv[i * 2 + 1] * 64)) : 0;
    const C = acc('VEC4', c).setNormalized(true), M = doc.createMesh(j.nama);
    const T = bentuk.map(b => { const f = j.bentuk.find(x => x.nama === b); return acc('VEC3', balik(f.p)); });
    for (let k = 0; k < j.sub.length; k += 3) {
      const [b, a, m] = j.sub.slice(k, k + 3), I = new Uint32Array(m);
      for (let t = 0; t < m; t += 3) { I[t] = idx[a + t]; I[t + 1] = idx[a + t + 2]; I[t + 2] = idx[a + t + 1]; }
      const p = doc.createPrimitive().setIndices(acc('SCALAR', I)).setAttribute('POSITION', P).setAttribute('NORMAL', N).setAttribute('COLOR_0', C).setMaterial(this.ambilBahan(s.d.bahan[b]));
      if (p.getMaterial().getBaseColorTexture()) p.setAttribute('TEXCOORD_0', U);
      if (j.kulit) p.setAttribute('JOINTS_0', J).setAttribute('WEIGHTS_0', W);
      T.forEach((t, i) => p.addTarget(doc.createPrimitiveTarget(bentuk[i]).setAttribute('POSITION', t)));
      M.addPrimitive(p);
    }
    if (bentuk.length) M.setWeights(bentuk.map(() => 0)).setExtras({ targetNames: bentuk });
    return M;
  }
  /** Rangka tokoh. Mengembalikan simpul tulang dan kulitnya. */
  rangka(s) {
    const { doc } = this, tl = s.d.tulang.map(t => doc.createNode(t.nama).setTranslation(balikV(t.p)));
    s.d.tulang.forEach((t, i) => (t.induk < 0 ? this.adegan : tl[t.induk]).addChild(tl[i]));
    // pose ikat: tanpa putaran, jadi matriks kebalikannya cukup menggeser
    const g = s.d.tulang.map(t => balikV(t.p)); s.d.tulang.forEach((t, i) => { if (t.induk >= 0) for (let a = 0; a < 3; a++) g[i][a] += g[t.induk][a]; });
    const m = new Float32Array(tl.length * 16); g.forEach((p, i) => m.set([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -p[0], -p[1], -p[2], 1], i * 16));
    const k = doc.createSkin('kulit').setInverseBindMatrices(doc.createAccessor().setType('MAT4').setArray(m).setBuffer(this.buf)); tl.forEach(t => k.addJoint(t));
    return { tl, kulit: k };
  }
}
