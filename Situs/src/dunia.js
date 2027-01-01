/** Dunia 3D: pulau-pulau di sepanjang satu jalur titik. p = letak pengunjung di jalur (0 awal … 11 titik kumpul). */
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import gsap from 'gsap';
import { rias, nyala, waktu, jendela, pantul } from './bahan.js';
import { Orang } from './tokoh.js';
import { Maket, diMaket } from './maket.js';
import { langit, hujan, kelopak, awan, burung } from './cuaca.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z), W = h => new THREE.Color(h), jepit = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), halus = u => { u = jepit(u); return u * u * (3 - 2 * u); }, campur = (a, b, f) => a + (b - a) * f;
const SKALA = .52; // tokoh setinggi pintu pulau mini

/** Perhentian. dari = letak kamera dari pulau, ke = titik yang dilihat, geser = bagian layar yang diberikan ke teks (x, y).
 *  hp = [geser ke atas, pengali jarak] di layar tegak. */
const HENTI = [
  { di: [0, 0, 0], dari: [-1.9, 2.3, 11.6], ke: [0, 1.3, -1], geser: [.21, 0], cuaca: 'senja', hp: [0.12, 1.62] },
  { di: [0, 0, 0], dari: [-3.5, 5.5, 15], ke: [2, 9.5, -8], geser: [0, 0], cuaca: 'langit', hp: [0, 1.62] },
  { di: [0, 0, 0], dari: [5.2, 4.6, 10.2], ke: [0, 1.05, -1], geser: [.2, 0], cuaca: 'pagi', hp: [0.19, 1.62] },
  { di: [11, -1.2, -13], dari: [-5.2, 4, 11.6], ke: [0, 1.35, -1], geser: [-.2, 0], cuaca: 'alarm', hp: [0.19, 1.62] },
  { di: [-3, .6, -27], dari: [5.4, 2.6, 11.4], ke: [0, 2.5, -1.6], geser: [.2, 0], cuaca: 'gempa', hp: [0.215, 2.45] },
  { di: [10, 1.8, -41], dari: [-3.8, 3.6, 9.4], ke: [0, .95, .1], geser: [-.2, 0], cuaca: 'cerah', hp: [0.19, 1.62] },
  { di: [-4, .4, -55], dari: [4.6, 3.8, 11.2], ke: [0, 1.5, -1], geser: [.2, 0], cuaca: 'banjir', hp: [0.19, 1.62] },
  { di: [11, 2, -71], dari: [0, 1.75, 9.2], ke: [0, .62, 0], geser: [0, -.05], cuaca: 'malam', hp: [0.07, 2.05] },
  { di: [-6, 4, -87], dari: [1.4, 4.4, 10.6], ke: [0, .1, 0], geser: [0, -.12], cuaca: 'subuh', hp: [-.03, 2] },
  { di: [10, 3.4, -106], dari: [-2.5, 9.8, 16.2], ke: [0, -.7, 0], geser: [.22, 0], cuaca: 'maket', hp: [0.23, 1.75] },
  { di: [-6, 6.4, -125], dari: [0, 1.15, 5.4], ke: [0, .98, 0], geser: [.17, 0], cuaca: 'panggung', hp: [0.2, 1.62] },
  { di: [6, 7.2, -141], dari: [0, 3.7, 11.8], ke: [0, 1.35, 0], geser: [.19, 0], cuaca: 'terbit', hp: [0.2, 1.62] },
].map(h => ({ ...h, di: V(...h.di), dari: V(...h.dari), ke: V(...h.ke) }));

const KAMPUS = 9, PODIUM = 10, KUMPUL = 11;

/** atas, tengah, bawah langit; warna dan kuat matahari; warna dan kuat cahaya langit; bintang, hujan, listrik, jendela yang menyala. */
const CUACA = {
  senja: ['#4B2594', '#C04C93', '#FF9A55', '#FFD2A0', 3.0, '#D9B8FF', 2.0, .25, 0, 1.25, .72], langit: ['#2F1670', '#7E3AA0', '#FF8F5F', '#FFC9A0', 2.8, '#CDB0FF', 1.9, .5, 0, 1.2, .85],
  pagi: ['#2458B8', '#5C9BE6', '#FFDDBA', '#FFF0D2', 3.4, '#DCE8FF', 2.1, 0, 0, 1, .1], alarm: ['#35104F', '#A62E50', '#FF9152', '#FFB48A', 2.7, '#F0B0D0', 1.8, .15, 0, 1.4, .62],
  gempa: ['#1A2148', '#4B4775', '#B78478', '#E9C6B0', 1.9, '#A9AEE0', 1.5, 0, 0, .06, 0], cerah: ['#12708F', '#4DB2BE', '#FFEBB5', '#FFF4D8', 3.5, '#DDF6F2', 2.2, 0, 0, 1, .1],
  banjir: ['#0B1530', '#243B60', '#496A88', '#B9CDE6', 1.25, '#7F9CC8', 1.45, 0, 1, .5, 0], malam: ['#0C0828', '#2A1864', '#7A3E9E', '#C9BCFF', 1.5, '#8F86DC', 1.55, 1, 0, 1.4, .9],
  subuh: ['#2B4FA8', '#7C8FD8', '#FFC79A', '#FFE3BE', 3.0, '#D5DBFF', 2.1, 0, 0, 1, .2], maket: ['#34206F', '#9A4F8E', '#FFA468', '#FFD0A0', 2.9, '#C9B4FF', 1.9, .2, 0, 1.2, .6], panggung: ['#2C1454', '#6A3DB8', '#E08ABF', '#FFE8D6', 3.0, '#E3D2FF', 2.1, .3, 0, 1, .4],
  terbit: ['#3D3AA8', '#C9628F', '#FFC476', '#FFE2B0', 3.3, '#EBD0FF', 2.1, .1, 0, 1.1, .3],
};
for (const k in CUACA) { const c = CUACA[k]; CUACA[k] = { atas: W(c[0]), tengah: W(c[1]), bawah: W(c[2]), surya: W(c[3]), kuat: c[4], alam: W(c[5]), kuatAlam: c[6], bintang: c[7], hujan: c[8], listrik: c[9], jendela: c[10] }; }

/** Gedung asli dari kampus game di tiap pulau: berkas, letak, putaran (derajat), skala. */
const GEDUNG = {
  0: ['gedung_rumah', [0, .2, -5.1], 62, .235], 1: ['gedung_g', [.7, .2, -5.3], -26, .1], 2: ['gedung_f', [0, .2, -5.5], 48, .122], 4: ['gedung_samantha', [0, .62, -5.5], -22, .135],
};
/** Benda game berukuran sama dengan tokohnya: nama, letak, putaran. */
const PERABOT = { 0: [['papanrumah', [-1.75, .02, -.55], 18]], 1: [['sirene', [.35, .05, -.2], 0]], 3: [['kantin', [0, .03, -.95], 0]] };

/** Letak tokoh di pulau: [tokoh, x, z, hadap (derajat), y]. */
const PERAN = {
  pulau0: [['luna', -1.55, 1.75, 14], ['alex', .72, 1.72, -12], ['mika', 1.5, 1.35, -24], ['raka', -2.15, 1.25, 30], ['sari', 1.72, 2.0, -20], ['naya', -.95, 1.55, 10]],
  pulau1: [['rendra', -.1, 1.15, 10], ['bima', .8, .95, -14], ['mika', -1.75, 1.7, 150], ['raka', 2.05, .75, -150], ['alex', -.95, 1.05, 24]],
  pulau2: [['alex', .75, 1.35, -30], ['luna', -2.05, 1.15, 34], ['raka', 2.0, 1.6, -40], ['bima', -.25, 1.05, 10]],
  pulau3: [['darto', .85, 1.25, -25], ['sekar', -.35, .95, -30], ['reno', -1.45, 1.75, 60], ['alex', -2.1, 1.1, 40], ['sari', .2, .55, 0]],
  pulau4: [['naya', -1.45, .2, 20, .6], ['rendra', 1.5, .2, -20, .6], ['raka', -.62, .28, 10, .6]],
};
const LINGKAR = ['alex', 'luna', 'mika', 'raka', 'sari', 'naya', 'rendra', 'bima', 'sekar', 'reno', 'darto'];

export class Dunia {
  constructor(kanvas) {
    const r = this.r = new THREE.WebGLRenderer({ canvas: kanvas, antialias: true, powerPreference: 'high-performance' });
    r.toneMapping = THREE.NeutralToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
    this.adegan = new THREE.Scene(); this.adegan.fog = new THREE.Fog('#fff', 22, 78); this.kamera = new THREE.PerspectiveCamera(32, 1, .3, 260);
    this.pendengar = new Set(); this.antre = []; this.p = this.ph = 0; this.t = 0; this.diam = false; this.tampil = true; this.kotor = 3; this.tikus = { x: 0, y: 0, mx: 0, my: 0 }; this.pulau = {}; this.orang = []; this.gltf = new Map(); this.kenaKilat = 0; this.kilatLagi = 5;
    this.muatan = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder); this.guncang = 0; this.siap = {}; this.sirene = { nyala: [], padam: false, sampai: {} }; this.putar = 0; this.putarMau = 0; this.orbit = this.orbitMau = 0; this.mulai = 0; this.fokus = { w: 0, dari: V(0, 0, 0), ke: V(0, 0, 0) }; this.basahKampus = this.basahMau = 0;
    this.surya = new THREE.DirectionalLight('#fff', 3); this.surya.castShadow = true; this.surya.shadow.mapSize.set(1024, 1024); this.surya.shadow.bias = -.0006; this.surya.shadow.normalBias = .03; this.surya.shadow.radius = 4;
    Object.assign(this.surya.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 1, far: 40 }); this.alam = new THREE.HemisphereLight('#fff', '#7a5c86', 2); this.adegan.add(this.surya, this.surya.target, this.alam);
    this.langit = langit(); this.hujan = hujan(); this.kelopak = kelopak(); this.awan = awan(); this.burung = burung(); this.adegan.add(this.langit, this.hujan, this.kelopak, this.awan, this.burung);
    this.jejak(); this.ukur();
  }

  /** Jalur Vicent: melewati depan tiap pulau, lalu menyeberang di atas awan. */
  jejak() {
    const H = HENTI.slice(2), T = [], berhenti = [];
    // tempat Vicent berdiri di tiap pulau: x, z, tinggi tanah, jarak ke tepi pulau
    const BERDIRI = [[-.35, 2.35, .02, 3.4], [-.75, 2.1, .02, 3.4], [-.95, 2.3, .02, 3.4], [.1, 2.3, .02, 3.6], [-.1, 1.7, .22, 3.3], [-2.35, .75, .02, 3], [-2.9, 1.1, .02, 3.7], [-3.6, 5.6, .02, 7], [1.12, -.5, .03, 2], [-.1, 2.0, .09, 3.8]];
    H.forEach((h, i) => {
      const [x, z, y, tepi] = BERDIRI[i], di = (a, b) => T.push(h.di.clone().add(V(a, y, b))), arah = k => Math.sign(H[k + 1].di.x - H[k].di.x);
      if (i) di(x * .5 - arah(i - 1) * 1.1, tepi + .35); berhenti.push(T.length); di(x, z);
      if (i < H.length - 1) { di((x + arah(i) * tepi) / 2, z * .8 + .2); di(arah(i) * tepi, .3); }
    });
    const kurva = this.kurva = new THREE.CatmullRomCurve3(T, false, 'centripetal'), n = T.length - 1; this.berhenti = [0, 0, ...berhenti].map(i => i / n);
    const M = 1500; this.panjang = new Float32Array(M + 1); let l = kurva.getPoint(0), a; for (let i = 1; i <= M; i++) { a = kurva.getPoint(i / M); this.panjang[i] = this.panjang[i - 1] + a.distanceTo(l); l = a; }
    const jumlah = Math.round(this.panjang[M] / .5), g = new THREE.CylinderGeometry(.085, .085, .045, 14), titik = this.titik = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial(), jumlah), m = new THREE.Matrix4(); titik.frustumCulled = false; titik.u = [];
    let j = 0; for (let i = 0; i < jumlah; i++) { const mau = i * .5; while (j < M && this.panjang[j] < mau) j++; const q = kurva.getPoint(j / M); titik.setMatrixAt(i, m.makeTranslation(q.x, q.y + .012, q.z)); titik.setColorAt(i, W('#fff')); titik.u.push(mau); }
    this.adegan.add(titik); this.warnaTitik = [W('#FFC93C'), W('#FFF6E4')]; this.titikKe = -1;
  }
  sejauh(t) { const M = this.panjang.length - 1, x = jepit(t) * M, i = Math.min(M - 1, Math.floor(x)); return campur(this.panjang[i], this.panjang[i + 1], x - i); }

  async ambil(n) { if (!this.gltf.has(n)) this.gltf.set(n, this.muatan.loadAsync(`./model/${n}.glb`).then(g => { g.khusus = rias(g.scene); return g; })); return this.gltf.get(n); }
  async tambahOrang(id, induk, x, z, hadap = 0, y = .03, skala = SKALA, rinci = false) {
    const o = new Orang(await this.ambil((rinci ? 'tokoh/' : 'kecil/') + id)); o.akar.position.set(x, y, z); o.akar.rotation.y = hadap * Math.PI / 180; o.akar.scale.setScalar(skala); o.akar.traverse(m => { if (m.isMesh) m.castShadow = true; });
    induk.add(o.akar); o.id = id; o.induk = induk; o.rumah = V(x, y, z); o.hadap = o.akar.rotation.y; this.orang.push(o); return o;
  }
  /** Tiga cincin bunyi yang melebar dari pengeras suara. */
  cincin(induk, di, tebal) { return [0, 1, 2].map(() => { const m = new THREE.Mesh(new THREE.TorusGeometry(1, tebal, 8, 72), new THREE.MeshBasicMaterial({ color: '#FFC93C', transparent: true, depthWrite: false })); m.position.copy(di); m.rotation.x = Math.PI / 2; induk.add(m); return m; }); }
  bunyi(cincin, t, aktif, lebar) { cincin.forEach((c, i) => { const u = this.diam ? (i + 1) / 3.4 : (t * .45 + i / 3) % 1; c.visible = aktif; c.scale.setScalar(.15 * lebar + u * lebar); c.material.opacity = (1 - u) * .75; }); }

  async muatPulau(n, henti) {
    const g = await this.ambil('pulau' + n), akar = new THREE.Group(), isi = g.scene; akar.add(isi); akar.position.copy(HENTI[henti].di); this.adegan.add(akar); const k = g.khusus; akar.userData.henti = henti; this.pulau[n] = { akar, henti };
    if (k.gelombang) { k.gelombang.removeFromParent(); this.gema = this.cincin(akar, V(.35, 2.3, -.2), .03); }
    await this.muatGedung(n, akar);
    await Promise.all((PERAN['pulau' + n] ?? []).map(([id, x, z, h, y]) => this.tambahOrang(id, akar, x, z, h, y))); this.kotor = 4;
  }
  /** Gedungnya berdiri di dalam wadah supaya bisa tumbuh dari tanah saat pulaunya didatangi. */
  async muatGedung(n, akar) {
    for (const [nama, di, a] of PERABOT[n] ?? []) { const o = (await this.ambil('perabot')).scene.getObjectByName(nama).clone(); o.position.set(...di); o.rotation.y = a * Math.PI / 180; o.scale.setScalar(SKALA); akar.add(o); }
    const G = GEDUNG[n]; if (!G) return; const w = new THREE.Group(), o = (await this.ambil(G[0])).scene; o.rotation.y = G[2] * Math.PI / 180; w.add(o); w.position.set(...G[1]); akar.add(w); this.pulau[n].gedung = w; w.userData.skala = G[3]; w.scale.setScalar(G[3]);
  }
  /** Muat dari yang paling dekat dengan awal halaman. */
  async muat(kabar) {
    this.vicent = await this.tambahOrang('vicent', this.adegan, 0, 0); await this.muatPulau(0, 2); kabar?.();
    await this.r.compileAsync(this.adegan, this.kamera); this.siap.awal = true;
    for (const [n, h] of [[1, 3], [2, 4], [3, 5], [4, 6]]) await this.muatPulau(n, h);
    await this.muatSirene(); await this.muatTrotoar(); await this.muatKampus(); await this.muatPodium(); await this.muatPulau(5, KUMPUL); await this.muatKumpul(); this.siap.semua = true; this.kotor = 4; this.antre.splice(0).forEach(f => f());
  }

  saatSiap(f) { this.siap.semua ? f() : this.antre.push(f); }

  // ---------- uji sirene ----------
  async muatSirene() {
    const g = await this.ambil('panggung'), akar = new THREE.Group(); akar.position.copy(HENTI[7].di); akar.scale.setScalar(SKALA); this.adegan.add(akar); const ambil = n => g.scene.getObjectByName(n); this.podiumAsal = ambil('podium');
    akar.add(ambil('panggung')); this.corong = ambil('corong'); this.corong.position.set(0, 3.35, -1.35); akar.add(this.corong); const L = ambil('lampu'); this.lampu = [-3, 3].map(x => { const l = L.clone(); l.position.set(x, 2.5, -1.45); akar.add(l); return l; });
    this.lampuCahaya = this.lampu.map(l => { const c = new THREE.PointLight('#FFC24A', 0, 7, 1.4); c.position.copy(l.position).y += .2; akar.add(c); return c; }); g.khusus.lampu.material.emissive = W('#FFC24A'); this.lampuBahan = g.khusus.lampu.material;
    this.lingkarBunyi = this.cincin(akar, V(0, 3.35, -1.35), .014); for (const c of this.lingkarBunyi) c.rotation.x -= .42;
    const jarak = 1.42, urut = ['mika', 'raka', 'luna', 'alex', 'sari', 'darto']; this.peserta = {};
    await Promise.all(urut.map(async (id, i) => { const o = await this.tambahOrang(id, akar, (i - 2.5) * jarak, .55, (2.5 - i) * 6, .03, 1); const c = new THREE.Mesh(new THREE.RingGeometry(.46, .6, 44), new THREE.MeshBasicMaterial({ color: '#8C7FC0', transparent: true, opacity: .8 })); c.rotation.x = -Math.PI / 2; c.position.set(o.rumah.x, .055, .55); akar.add(c); o.cincin = c; this.peserta[id] = o; }));
    this.relawan = await this.tambahOrang('bima', akar, -6.5, 1.25, 90, .03, 1); this.panggung = akar; akar.updateWorldMatrix(true, true);
  }
  /** nyala: kanal yang aktif; sampai: {id: [kanal…]} hasil hitungan aturan. */
  aturSirene(nyala, padam, sampai) {
    const lama = this.sirene; this.sirene = { nyala, padam, sampai }; this.kotor = 4; if (!this.peserta) return;
    if (nyala.includes('relawan') && !lama.nyala.includes('relawan')) this.relawanU = 0;
    for (const [i, id] of Object.keys(this.peserta).entries()) { const tahu = sampai[id]?.length > 0, dulu = lama.sampai[id]?.length > 0; if (tahu && !dulu) gsap.delayedCall(this.diam ? 0 : .12 * i, () => this.peserta[id].gerak(i % 2 ? 'sorak' : 'kaget')); }
  }

  // ---------- trotoar ----------
  async muatTrotoar() {
    const g = await this.ambil('jalur'), akar = this.trotoar = new THREE.Group(); akar.position.copy(HENTI[8].di); akar.scale.setScalar(SKALA); this.adegan.add(akar); const n = k => g.scene.getObjectByName(k); akar.add(n('jalan'));
    const L = this.LETAK = { motor: { a: [-2.6, .05, 0, 1.2], b: [-1.6, .03, -2.4, 0] }, dus: { a: [-.45, .05, .05, .2], b: [.75, .02, -1.95, -.3] }, bangku: { a: [1.4, 5, -1.0, 0], b: [1.4, .05, -.92, 0] }, papan: { a: [3.35, .05, .05, -.35], b: [2.7, .02, -1.85, -.2] } };
    this.benda = {}; for (const k in L) { const o = n(k); o.position.set(...L[k].a.slice(0, 3)); o.rotation.y = L[k].a[3]; o.userData.benda = k; akar.add(o); this.benda[k] = o; } this.benda.bangku.visible = false;
    this.sari = await this.tambahOrang('sari', akar, -5.5, 0, 90, .05, 1); this.beres = new Set(); this.jalanSari = null; akar.updateWorldMatrix(true, true);
  }
  pindah(k, balik = false) {
    const o = this.benda?.[k]; if (!o) return; const [x, y, z, r] = this.LETAK[k][balik ? 'a' : 'b'], lama = this.diam ? 0 : .9; balik ? this.beres.delete(k) : this.beres.add(k); gsap.killTweensOf([o.position, o.rotation]);
    if (k === 'bangku') o.visible = !balik; const naik = Math.max(o.position.y, y) + (k === 'bangku' ? 0 : 1.1);
    gsap.to(o.position, { x, z, duration: lama, ease: 'power2.inOut', onUpdate: () => { this.kotor = 2; } }); gsap.to(o.rotation, { y: r, duration: lama, ease: 'power2.inOut' });
    if (k === 'bangku' || !lama) gsap.to(o.position, { y, duration: lama, ease: 'bounce.out' }); else gsap.timeline().to(o.position, { y: naik, duration: lama * .45, ease: 'power2.out' }).to(o.position, { y, duration: lama * .55, ease: 'bounce.out' });
  }
  /** Bu Sari berjalan sampai penghalang pertama. selesai(id | null) dipanggil saat berhenti; null = sampai. */
  jalankanSari(selesai) {
    const o = this.sari; if (!o) return; const batas = [['motor', -3.75], ['dus', -1.2], ['bangku', 1.4], ['papan', 2.65]].find(([k]) => !this.beres.has(k)); gsap.killTweensOf(o.akar.position); o.duduki = false; o.akar.position.set(-5.5, .05, 0); o.akar.rotation.y = Math.PI / 2;
    const ke = (x, lanjut) => { if (this.diam) { o.akar.position.x = x; this.kotor = 4; return lanjut(); } const d = Math.abs(x - o.akar.position.x) / 1.35; o.laju = .8; gsap.to(o.akar.position, { x, duration: d, ease: 'none', onComplete: () => { o.laju = 0; lanjut(); } }); };
    if (batas) return ke(batas[1], () => { o.gerak('kaget'); selesai(batas[0]); });
    ke(1.4, () => {
      const pos = o.akar.position, lanjut = () => ke(5.2, () => { o.gerak('sorak'); o.toleh = -50; selesai(null); }); if (this.diam) return lanjut(); o.toleh = 0;
      gsap.timeline().to(o.akar.rotation, { y: 0, duration: .6 }).to(pos, { z: -.72, duration: .7, ease: 'power1.inOut' }, '<.1').call(() => { o.duduki = true; }).to({}, { duration: 2.4 }).call(() => { o.duduki = false; }).to({}, { duration: .7 }).to(pos, { z: 0, duration: .7, ease: 'power1.inOut' }).to(o.akar.rotation, { y: Math.PI / 2, duration: .6 }, '<.1').call(lanjut);
    });
  }
  /** Benda trotoar di bawah penunjuk, atau null. */
  kena(x, y) { if (!this.benda) return null; const s = new THREE.Raycaster(); s.setFromCamera(new THREE.Vector2(x * 2 - 1, 1 - y * 2), this.kamera); let o = s.intersectObjects(Object.values(this.benda).filter(b => b.visible), true)[0]?.object; while (o && !o.userData.benda) o = o.parent; return o?.userData.benda ?? null; }

  // ---------- maket kampus ----------
  async muatKampus() {
    const alas = (await this.ambil('alas')).scene, m = this.maket = new Maket(await this.ambil('maket'), alas); m.akar.position.copy(HENTI[KAMPUS].di); m.isi.position.y = .035; this.adegan.add(m.akar);
    const k = (await this.ambil('perabot')).scene.getObjectByName('kantin').clone(); k.position.copy(diMaket(129.1, -43)).setY(.035); k.rotation.y = Math.PI / 2; k.scale.setScalar(.02); m.akar.add(k); this.hujanKampus(this.tahap ?? 1, this.tutup ?? []); if (this.tempat) this.keTempat(this.tempat);
  }
  /** Terbang ke satu tempat di maket, atau kembali melihat semuanya (null). */
  keTempat(t) {
    this.tempat = t; this.orbitMau = 0; this.kotor = 4; const F = this.fokus, lama = this.diam ? 0 : 1.5, jauh = HENTI[KAMPUS], sudah = F.w > .01; if (!t) return void gsap.to(F, { w: 0, duration: lama, ease: 'power2.inOut', onUpdate: () => { this.kotor = 2; } });
    const ke = diMaket(...t.di, t.tinggi * .36), a = t.arah * Math.PI / 180, dari = V(Math.sin(a), t.naik, Math.cos(a)).multiplyScalar(t.jarak).add(ke); if (!sudah) { F.ke.copy(jauh.ke); F.dari.copy(jauh.dari); }
    gsap.to(F, { w: 1, duration: lama, ease: 'power2.inOut', onUpdate: () => { this.kotor = 2; } }); gsap.to(F.ke, { x: ke.x, y: ke.y, z: ke.z, duration: lama, ease: 'power2.inOut', overwrite: true }); gsap.to(F.dari, { x: dari.x, z: dari.z, duration: lama, ease: 'power2.inOut', overwrite: true });
    gsap.timeline().to(F.dari, { y: dari.y + (sudah && lama ? 1.5 : 0), duration: lama * .5, ease: 'sine.out' }).to(F.dari, { y: dari.y, duration: lama * .5, ease: 'sine.in' });
  }
  hujanKampus(tahap, tutup) { this.tahap = tahap; this.tutup = tutup; this.basahMau = (tahap - 1) / 3; this.kotor = 4; this.maket?.atur(tutup); }
  letakTempat(t) { if (!this.maket) return null; const v = (this._e ??= V()).copy(diMaket(...t.di, t.tinggi)).add(this.maket.akar.position).project(this.kamera); return Math.abs(v.x) > 1.05 || Math.abs(v.y) > 1.05 || v.z > 1 ? null : [(v.x + 1) / 2 * this.lebar, (1 - v.y) / 2 * this.tinggi]; }

  /** d = bagian lebar layar yang digeser. */
  seret(d) { this.orbitMau -= d * 3.6; this.kotor = 4; this.sudahSeret = true; document.documentElement.classList.add('sudah-seret'); }

  // ---------- tokoh yang diputar ----------
  async muatPodium() { const a = this.podium = new THREE.Group(); a.position.copy(HENTI[PODIUM].di); a.scale.setScalar(1.06); a.add(this.podiumAsal); this.adegan.add(a); this.piring = new THREE.Group(); a.add(this.piring); this.tokohKini = null; await this.gantiTokoh(this.tokohMau ?? 'vicent'); }
  async gantiTokoh(id) {
    this.tokohMau = id; if (!this.piring) return; const o = await this.tambahOrang(id, this.piring, 0, 0, 0, .115, 1, true); if (this.tokohMau !== id || this.tokohKini?.id === id) { this.buang(o); return; }
    const lama = this.tokohKini; this.tokohKini = o; this.putarMau = 0; this.kotor = 4;
    if (lama) this.buang(lama); if (!this.diam) { gsap.fromTo(o.akar.position, { y: .9 }, { y: .115, duration: .55, ease: 'bounce.out' }); gsap.delayedCall(.5, () => o.gerak(o.data.jalan ? 'angguk' : 'lambai')); }
  }
  buang(o) { o.induk.remove(o.akar); this.orang.splice(this.orang.indexOf(o), 1); }

  // ---------- titik kumpul ----------
  async muatKumpul() {
    const g = await this.ambil('salvia'), akar = this.pulau[5].akar, bunga = this.bunga = new THREE.Group(); bunga.position.set(0, .2, -.9); bunga.scale.setScalar(.72); akar.add(bunga); const n = k => g.scene.getObjectByName(k); bunga.add(n('batang')); this.lingkar = [];
    for (let k = 0; k < 6; k++) { const l = new THREE.Group(), b = 1.18 - k * .11, kc = n('kuncup').clone(), kt = n('kuntum').clone(); l.position.y = .98 + k * .36; l.rotation.y = k * .5; kc.scale.setScalar(b); l.add(kc, kt); l.kuntum = kt; l.b = b; bunga.add(l); this.lingkar.push(l); }
    await Promise.all(LINGKAR.map((id, i) => { const a = (-14 + i * 20.8) * Math.PI / 180, d = i % 2 ? 1.72 : 2.05; return this.tambahOrang(id, akar, Math.cos(a) * d, Math.sin(a) * d * .72 + .05, Math.atan2(-Math.cos(a) * .35, 1) * 57.3, .09); }));
    this.pulau[5].rombongan = this.orang.filter(o => o.induk === akar);
  }

  ukur() { const w = innerWidth, h = innerHeight; this.lebar = w; this.tinggi = h; this.r.setPixelRatio(Math.min(devicePixelRatio, w < 900 ? 1.5 : 1.6)); this.r.setSize(w, h, false); this.kamera.aspect = w / h; this.kotor = 4; }

  /** Satu bingkai. dt dalam detik. */
  gambar(dt) {
    if (!this.tampil) { this.ph = this.p; this.jauh = undefined; return; } if (this.diam) { if (this.kotor-- <= 0 && Math.abs(this.p - this.ph) < .001) return; dt = Math.max(dt, .2); } dt = Math.min(dt, this.diam ? .5 : .05); if (!this.diam) this.t += dt; const t = this.t; waktu.value = t;
    const lompat = this.diam || Math.abs(this.p - this.ph) > 2.5; if (lompat) this.jauh = undefined; this.ph += (this.p - this.ph) * (lompat ? 1 : 1 - Math.exp(-6.5 * dt)); if (this.diam) this.ph = Math.round(this.ph); const p = jepit(this.ph, 0, KUMPUL), i = Math.min(KUMPUL - 1, Math.floor(p)), f = p - i, A = HENTI[i], B = HENTI[i + 1], e = halus(f), sempit = jepit((1.25 - this.kamera.aspect) / .7);
    // kamera
    const mundur = h => 1 + sempit * (h.hp[1] - 1), c = this.kamera, posisi = this._a ??= V(), ke = this._b ??= V(), q = this._c ??= V(), kepulau = i > 1 ? Math.sin(Math.PI * f) : 0;
    posisi.copy(A.dari).multiplyScalar(mundur(A)).add(A.di); q.copy(B.dari).multiplyScalar(mundur(B)).add(B.di); posisi.lerp(q, e); posisi.y += kepulau * 1.1; ke.copy(A.di).add(A.ke); q.copy(B.di).add(B.ke); ke.lerp(q, e);
    if (this.vicent && kepulau) ke.lerp(q.copy(this.vicent.akar.position).setY(this.vicent.akar.position.y + .5), kepulau * .75);
    const T = this.tikus; T.mx += (T.x - T.mx) * (1 - Math.exp(-3 * dt)); T.my += (T.y - T.my) * (1 - Math.exp(-3 * dt)); if (!this.diam) { posisi.x += T.mx * .55; posisi.y -= T.my * .3; }
    const wF = this.fokus.w * halus(1 - Math.abs(p - KAMPUS) * 2.5); if (wF > .001) { const D = HENTI[KAMPUS].di, k = 1 + sempit * .25; posisi.lerp(q.copy(this.fokus.dari).sub(this.fokus.ke).multiplyScalar(k).add(this.fokus.ke).add(D), wF); ke.lerp(q.copy(this.fokus.ke).add(D), wF); }
    // kamera yang diseret mengelilingi pulau, lalu kembali begitu halaman digulir lagi
    const tenang = halus(1 - (Math.abs(p - Math.round(p)) - .04) * 5); if (!tenang) this.orbitMau = 0; this.orbit += (this.orbitMau * tenang - this.orbit) * (1 - Math.exp(-(this.diam ? 99 : 8) * dt)); if (Math.abs(this.orbit) > 1e-4) posisi.sub(ke).applyAxisAngle(ATAS, this.orbit).add(ke);
    c.position.copy(posisi); c.lookAt(ke); const gx = campur(A.geser[0], B.geser[0], e) * (1 - sempit), gy = campur(campur(A.geser[1], B.geser[1], e), campur(A.hp[0], B.hp[0], e), sempit);
    c.setViewOffset(this.lebar, this.tinggi, -gx * this.lebar, gy * this.tinggi, this.lebar, this.tinggi);
    this.gerakVicent(p, i, f, dt); this.suasana(A, B, e, p, dt, t); this.hidup(p, dt, t); this.r.render(this.adegan, c); for (const f of this.pendengar) f(p);
  }
  gerakVicent(p, i, f, dt) {
    const o = this.vicent; if (!o) return; const u = campur(this.berhenti[i], this.berhenti[i + 1], halus(f)), q = this.kurva.getPoint(u), jauh = this.sejauh(u), d = jauh - (this.jauh ?? jauh); this.jauh = jauh;
    o.laju += (Math.abs(d) / Math.max(dt, .001) / SKALA - o.laju) * (1 - Math.exp(-8 * dt)); if (o.laju < .03) o.laju = 0;
    const g = this.kurva.getTangent(jepit(u, .0005, .9995)), jalan = o.laju > .15 && !this.diam; if (Math.abs(d) > 1e-4) this.arah = d < 0 ? -1 : 1; const hadap = jalan ? Math.atan2(g.x * this.arah, g.z * this.arah) : Math.atan2(this.kamera.position.x - q.x, this.kamera.position.z - q.z) * .7;
    const b = ((hadap - o.akar.rotation.y + Math.PI) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2) - Math.PI; o.akar.rotation.y += b * (1 - Math.exp(-(jalan ? 10 : 4) * dt)); o.akar.position.copy(q); o.akar.position.y += .035;
    if (!jalan && this.sudahJalan) { o.gerak(p > KUMPUL - .2 ? 'sorak' : 'lambai'); this.sudahJalan = false; } if (o.laju > 1) this.sudahJalan = true;
    const k = Math.floor(jauh / .5 + .3); if (k !== this.titikKe) { const a = this.titik, [x, y] = this.warnaTitik; const lo = this.titikKe < 0 ? 0 : Math.min(k, this.titikKe), hi = this.titikKe < 0 ? a.count - 1 : Math.max(k, this.titikKe); for (let n = lo; n <= Math.min(hi, a.count - 1); n++) a.setColorAt(n, n <= k ? x : y); a.instanceColor.needsUpdate = true; this.titikKe = k; }
  }
  suasana(A, B, e, p, dt, t) {
    const a = CUACA[A.cuaca], b = CUACA[B.cuaca], L = this.langit.material.uniforms, padam = this.sirene.padam && p > 6.6 && p < 7.4, BJ = CUACA.banjir, hb = (this.basahKampus += (this.basahMau - this.basahKampus) * (1 - Math.exp(-(this.diam ? 99 : 2.5) * dt))) * halus(1 - Math.abs(p - KAMPUS) * 2), cm = (k, ke) => ke.copy(a[k]).lerp(b[k], e).lerp(BJ[k], hb * .9), n = k => campur(campur(a[k], b[k], e), BJ[k], hb);
    cm('atas', L.atas.value); cm('tengah', L.tengah.value); cm('bawah', L.bawah.value); L.bintang.value = n('bintang'); cm('surya', this.surya.color); this.surya.intensity = n('kuat'); cm('alam', this.alam.color); this.alam.intensity = n('kuatAlam');
    this.adegan.fog.color.copy(L.bawah.value).lerp(L.tengah.value, .45); this.langit.position.copy(this.kamera.position); const h = this.basah = n('hujan'); this.hujan.visible = h > .02 && !this.diam; this.hujan.material.uniforms.kuat.value = h; this.hujan.position.copy(this.kamera.position);
    this.awan.material.color.copy(L.tengah.value).lerp(W('#fff'), .55 - h * .4); this.kelopak.visible = h < .5 && !this.diam;
    this.kilatLagi -= dt; if (h > .85 && this.kilatLagi < 0 && !this.diam) { this.kenaKilat = 1; this.kilatLagi = 6 + Math.random() * 6; } this.kenaKilat = Math.max(0, this.kenaKilat - dt * 1.7); const kilat = halus(this.kenaKilat) * .55; L.kilat.value = kilat; this.alam.intensity += kilat * 2.4;
    nyala.value += ((padam ? .03 : n('listrik')) - nyala.value) * (1 - Math.exp(-7 * dt)); if (padam) { this.alam.intensity *= .72; this.surya.intensity *= .7; }
    jendela.value += ((padam ? 0 : n('jendela')) - jendela.value) * (1 - Math.exp(-3 * dt)); pantul.value.copy(L.tengah.value);
    const ke = this._d ??= V(); ke.copy(A.di).lerp(B.di, e); if (this.vicent && p > 2) ke.lerp(this.vicent.akar.position, Math.sin(Math.PI * e) * .8); this.surya.target.position.copy(ke); this.surya.position.copy(ke).add(q0);
  }
  hidup(p, dt, t) {
    const dekat = h => Math.abs(p - h); // hanya yang dekat yang digambar dan bergerak
    for (const k in this.pulau) { const u = this.pulau[k], h = u.henti; u.akar.visible = k === '0' ? p < 3.4 : p - h < 1.4 && h - p < 2.4; }
    if (this.panggung) this.panggung.visible = dekat(7) < 1.6; if (this.trotoar) this.trotoar.visible = p > 6.4 && p < 8.75; if (this.podium) this.podium.visible = dekat(PODIUM) < .6; if (this.maket) { this.maket.akar.visible = dekat(KAMPUS) < 1.2; if (this.maket.akar.visible) this.maket.update(dt, this.diam ? 1 : halus((1.05 - dekat(KAMPUS)) / .95), this.diam, this.fokus.w > .5 && this.tempat?.id); }
    // gedungnya tumbuh dari tanah saat pulaunya didatangi; yang pertama tumbuh begitu halaman terbuka
    this.mulai = Math.min(1, this.mulai + dt / 1.5); for (const k in this.pulau) { const { gedung: g, henti: h } = this.pulau[k]; if (!g) continue; const u = this.diam ? 1 : k === '0' && p < 2 ? this.mulai : halus((.95 - dekat(h)) / .6), s = g.userData.skala; g.visible = u > .001; g.scale.set(s, s * Math.max(.001, halus(u) + Math.sin(u * Math.PI) * u * .22), s); }
    if (this.vicent) this.vicent.akar.visible = !(this.tokohKini?.id === 'vicent' && dekat(PODIUM) < .4); // jangan ada dua Vicent
    this.guncang = this.diam ? 0 : halus(1 - dekat(4) * 2.4) * (.55 + .45 * Math.sin(t * .8)); const G = this.pulau[2]; if (G) { G.akar.position.copy(HENTI[4].di); G.akar.position.x += Math.sin(t * 31) * .028 * this.guncang; G.akar.position.z += Math.sin(t * 37 + 1) * .02 * this.guncang; G.akar.rotation.z = Math.sin(t * 26) * .006 * this.guncang; }
    if (this.gema) this.bunyi(this.gema, t, true, 2.7);
    if (this.panggung?.visible) this.hidupSirene(dt, t); if (this.podium?.visible) { this.putar += (this.putarMau - this.putar) * (1 - Math.exp(-9 * dt)); this.piring.rotation.y = this.putar; }
    if (this.lingkar) { const m = halus((p - KUMPUL + .65) / .6) * 6.6; this.lingkar.forEach((l, i) => { const s = halus(m - i * .95); l.kuntum.visible = s > .01; l.kuntum.scale.setScalar(Math.max(.01, l.b * s * (1 + Math.sin(s * Math.PI) * .18))); }); this.bunga.rotation.z = this.diam ? 0 : Math.sin(t * .8) * .02; }
    if (this.pulau[5]?.rombongan && p > KUMPUL - .1 && !this.diam && (this.sorakLagi = (this.sorakLagi ?? .6) - dt) < 0) { const r = this.pulau[5].rombongan, o = r[Math.floor(Math.random() * r.length)]; o.gerak(Math.random() < .5 ? 'sorak' : 'lambai'); this.sorakLagi = .5 + Math.random() * 1.6; }
    for (const o of this.orang) { const h = o.induk.userData.henti; if (h !== undefined) o.akar.visible = h === 2 ? p < 3 : dekat(h) < 1.3; let v = true; for (let a = o.akar; a; a = a.parent) if (!a.visible) { v = false; break; } if (v) o.update(dt, t + o.acak); }
  }
  hidupSirene(dt, t) {
    const { nyala: N, padam, sampai } = this.sirene, suara = N.includes('sirene') && !padam, lampu = N.includes('lampu') && !padam, kedip = lampu ? (this.diam ? .8 : halus(Math.sin(t * Math.PI * 2) * 1.6 + .5)) : 0;
    this.corong.rotation.z = suara && !this.diam ? Math.sin(t * 40) * .02 : 0; this.bunyi(this.lingkarBunyi, t, suara, 5.5);
    this.lampuBahan.emissiveIntensity = kedip * 2.2; for (const l of this.lampuCahaya) l.intensity = kedip * 14;
    const R = this.relawan; if (N.includes('relawan')) { this.relawanU = Math.min(1, (this.relawanU ?? 0) + (this.diam ? 1 : dt / 5)); const x = campur(-6.2, 4.9, this.relawanU); R.laju = this.relawanU < 1 && !this.diam ? 1.7 : 0; R.akar.position.x = x; R.akar.visible = true; R.akar.rotation.y = this.relawanU < 1 ? Math.PI / 2 : -.5; } else R.akar.visible = false;
    Object.entries(this.peserta).forEach(([id, o]) => { const tahu = sampai[id]?.length > 0; o.cincin.material.color.lerp(tahu ? KUNING : REDUP, 1 - Math.exp(-6 * dt)); o.cincin.material.opacity = tahu ? 1 : .55; o.akar.rotation.y += ((tahu ? o.hadap : o.hadap + (id === 'luna' ? .4 : -.7)) - o.akar.rotation.y) * (1 - Math.exp(-4 * dt)); });
  }
  /** Letak kepala peserta uji sirene di layar, untuk papan nama. */
  proyeksi(id) { const o = this.peserta?.[id]; if (!o) return null; const v = (this._e ??= V()).set(o.rumah.x, (o.data.kursi ? 1.5 : 1.78 * o.data.tinggi) + .22, o.rumah.z); this.panggung.localToWorld(v).project(this.kamera); return [(v.x + 1) / 2 * this.lebar, (1 - v.y) / 2 * this.tinggi]; }
}
const q0 = V(5, 9, 7), ATAS = V(0, 1, 0), KUNING = W('#FFC93C'), REDUP = W('#8C7FC0');
