/** Tokoh berkulit dari permainan. Rumus geraknya ringkasan dari Kode/TokohGerak.cs dan TokohRasa.cs. */
import * as THREE from 'three';
import { clone } from 'three/addons/utils/SkeletonUtils.js';

const [, PINGGUL, BADAN, DADA, KEPALA, LKI, HKI, , LKA, HKA, TKA, PKI, BKI, KKI, PKA, BKA, KKA] = Array(17).keys();
const D = Math.PI / 180, eul = new THREE.Euler(), qs = new THREE.Quaternion(), v1 = new THREE.Vector3(), v2 = new THREE.Vector3(), BAWAH = new THREE.Vector3(0, -1, 0);
/** Sudut Unity dalam derajat menjadi kuaternion di ruang web yang sumbu x-nya dibalik. Hasilnya dipakai ulang, jadi langsung salin. */
const Q = (x, y = 0, z = 0) => qs.setFromEuler(eul.set(x * D, -y * D, -z * D, 'YXZ'));
const jepit = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), halus = u => { u = jepit(u); return u * u * (3 - 2 * u); };
const LAMA = { lambai: 2, sorak: 1.8, kaget: 1.5, angguk: 1.2 };

export class Orang {
  constructor(gltf) {
    this.akar = clone(gltf.scene); this.data = gltf.scene.userData;
    let kulit; this.akar.traverse(o => { if (o.isSkinnedMesh) { kulit = o; o.frustumCulled = false; } if (o.morphTargetInfluences) this.wajah = o; });
    this.tulang = kulit.skeleton.bones; this.dasar = this.tulang.map(t => t.quaternion.clone()); this.mau = this.dasar.map(q => q.clone());
    this.tongkat = this.akar.getObjectByName('tongkat'); this.alat = this.akar.getObjectByName('alatJalan'); this.roda = ['roda0', 'roda1'].map(n => this.akar.getObjectByName(n)).filter(Boolean);
    this.muka = []; this.akar.traverse(o => { if (o.morphTargetDictionary) this.muka.push(o); });
    this.fase = Math.random(); this.acak = Math.random() * 9; this.laju = 0; this.w = 0; this.duduk = 0; this.duduki = false; this.senang = 0; this.toleh = 0; this.kedip = 2 + this.acak;
    this.tulang[PINGGUL].position.y = this.data.y;
  }
  gerak(nama) { this.g = nama; this.gu = 0; }
  update(dt, t) {
    const { mau, dasar, tulang: T, data } = this, a = this.acak, kali = (i, q) => mau[i].multiply(q), ke = (i, q, w) => mau[i].slerp(q, w);
    this.w += (halus(this.laju / .5) - this.w) * (1 - Math.exp(-9 * dt));
    const w = data.kursi ? 0 : this.w, lari = halus((this.laju - 1.4) / 2.4), tenang = 1 - w;
    for (let i = 0; i < 17; i++) mau[i].copy(dasar[i]);
    let y = data.y, geser = 0; const n = Math.sin(t * 1.7 + a), pindah = Math.sin(t * .37 + a * 3);
    kali(BADAN, Q(n * .7, 0, pindah * 1.4 * tenang)); kali(DADA, Q(-n * 1.3, pindah * 2, 0)); mau[KEPALA].premultiply(Q(Math.sin(t * .61 + a) * 2, this.toleh + Math.sin(t * .43 + a * 2) * 5 * tenang, 0));
    if (!data.kursi && !data.jalan) geser = pindah * .012 * tenang;
    this.fase = (this.fase + Math.min(this.laju / (data.jalan ? .5 : 1 + lari * .9), 2.7) * dt) % 1;
    if (w > .01) {
      const p = this.fase * Math.PI * 2, A = data.jalan ? 15 : 26 + lari * 20, s = Math.sin(p);
      for (const [P, B, K, f] of [[PKI, BKI, KKI, p], [PKA, BKA, KKA, p + Math.PI]]) { const m = Math.max(0, Math.cos(f)); ke(P, Q(-A * Math.sin(f) - 3 - lari * 12), w); ke(B, Q(8 + m * (data.jalan ? 24 : 42 + lari * 44)), w); ke(K, Q(-6 + 10 * Math.sin(f)), w); }
      y += (Math.abs(Math.cos(p)) - .8) * (.025 + lari * .05) * w; kali(BADAN, Q((2 + lari * 9) * w, s * 4 * w, 0)); kali(DADA, Q(0, -s * 8 * w, 0));
      if (!data.jalan) for (const [l, h, f, isi, z] of [[LKI, HKI, -s, false, -1], [LKA, HKA, s, !!this.tongkat, 1]]) { const k = (isi ? .3 : .92) * w; ke(l, Q(-A * .9 * f + 6, 0, z * (6 + lari * 5)), k); ke(h, Q(-18 - lari * 62 - Math.max(0, f) * 14), k); }
    }
    if (data.jalan) { const q = 1 - this.duduk; for (const [l, h, z] of [[LKI, HKI, -1], [LKA, HKA, 1]]) { ke(l, Q(-12, 0, z * 13), q); ke(h, Q(-46, z * 10, 0), q); } this.alat.position.z = .3 + Math.cos(this.fase * Math.PI * 2) * .05 * w; }
    this.duduk += ((this.duduki ? 1 : 0) - this.duduk) * (1 - Math.exp(-4 * dt));
    if (this.duduk > .01) { const k = this.duduk; ke(PKI, Q(-86, -5), k); ke(PKA, Q(-86, 5), k); ke(BKI, Q(84), k); ke(BKA, Q(84), k); ke(KKI, Q(0), k); ke(KKA, Q(0), k); ke(LKI, Q(-28, 0, -6), k); ke(LKA, Q(-28, 0, 6), k); ke(HKI, Q(-50, 20), k); ke(HKA, Q(-50, -20), k); y += (.5 - y) * k; }
    if (this.g) {
      this.gu += dt / LAMA[this.g]; const u = this.gu, k = halus(u / .2) * halus((1 - u) / .28);
      if (u >= 1) this.g = null;
      else if (this.g === 'lambai') { const kiri = !!(this.tongkat || this.alat || ['mika', 'vicent'].includes(data.id)), z = kiri ? -1 : 1; ke(kiri ? LKI : LKA, Q(-136, 0, z * 26), k); ke(kiri ? HKI : HKA, Q(-34, 0, z * Math.sin(t * 11) * 21), k); }
      else if (this.g === 'sorak') { const z = Math.sin(t * 12) * 8; if (!data.jalan) { ke(LKI, Q(-158, 0, -18 - z), k); if (!this.tongkat) ke(LKA, Q(-158, 0, 18 + z), k); ke(HKI, Q(-20), k); if (!this.tongkat) ke(HKA, Q(-20), k); } if (!data.kursi && !data.jalan) y += Math.abs(Math.sin(u * Math.PI * 3)) * .09 * k; }
      else if (this.g === 'kaget') { kali(BADAN, Q(-7 * k)); mau[KEPALA].premultiply(Q(-8 * k)); if (!data.kursi) y += Math.sin(jepit(u * 3) * Math.PI) * .05; }
      else mau[KEPALA].premultiply(Q(Math.sin(u * Math.PI * 4) * 11 * k));
    }
    const r = 1 - Math.exp(-(11 + lari * 14) * dt); for (let i = 1; i < 17; i++) T[i].quaternion.slerp(mau[i], r);
    T[PINGGUL].position.y += (y - T[PINGGUL].position.y) * r; T[PINGGUL].position.x = geser;
    if (this.roda.length && this.laju) for (const o of this.roda) o.rotation.x += this.laju * dt / .3;
    if (this.tongkat) { this.akar.updateWorldMatrix(true, true); this.akar.worldToLocal(T[TKA].localToWorld(v1.set(0, -.055, .024))); v2.set(-.12 - (Math.sin(this.fase * Math.PI * 2) * .34 - .06) * w, .01, .82).sub(v1); this.tongkat.position.copy(v1); this.tongkat.scale.setY(v2.length() / .93); this.tongkat.quaternion.setFromUnitVectors(BAWAH, v2.normalize()); }
    if (this.muka.length) { this.kedip -= dt; const k = this.kedip < .16 && data.id !== 'luna' ? Math.sin(jepit(this.kedip / .16) * Math.PI) : 0; if (this.kedip < 0) this.kedip = 2 + Math.random() * 3.5; for (const m of this.muka) { const d = m.morphTargetDictionary, b = m.morphTargetInfluences; if ('Kedip' in d) b[d.Kedip] = k; if ('Senang' in d) b[d.Senang] += ((this.g ? 1 : this.senang) - b[d.Senang]) * (1 - Math.exp(-5 * dt)); } }
  }
}
