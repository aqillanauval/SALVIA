/** Menyiapkan semua model untuk web: node alat/model.mjs [tokoh|pulau|benda] …
 *  Pulau dan benda dibuat dulu oleh Blender: bash ../Alat/blender/bl.sh "$PWD/alat/pulau_web.py" */
import { existsSync, readFileSync, writeFileSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, prune, weld, simplifyPrimitive, meshopt, textureCompress, sparse } from '@gltf-transform/functions';
import { MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
import sharp from 'sharp';
import { baca, Penyalin, balikQ } from './rwb.mjs';
import { potong, tanpaKecil, titik } from './kampus.mjs';

const SITUS = dirname(dirname(fileURLToPath(import.meta.url))), GAME = join(SITUS, '..', 'Assets', '_RWB', 'Model'), KERJA = join(SITUS, 'alat', 'kerja'), HASIL = join(SITUS, 'public', 'model');
const gambar = n => readFileSync(join(GAME, 'tekstur', n + '.png'));
await MeshoptEncoder.ready; await MeshoptSimplifier.ready; mkdirSync(HASIL, { recursive: true });
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder });

async function simpan(nama, p, { rasio = 1, galat = 0.0006, sisi = 512 } = {}) {
  const T = [weld(), dedup({ keepUniqueNames: true })]; // nama bahan dibaca situs, lihat src/bahan.js
  const segitiga = d => d.getRoot().listMeshes().flatMap(m => m.listPrimitives()).filter(q => q.getMode() === 4);
  if (rasio < 1) T.push(d => segitiga(d).forEach(q => simplifyPrimitive(q, { simplifier: MeshoptSimplifier, ratio: rasio, error: galat })));
  T.push(prune({ keepExtras: true, keepLeaves: true }), textureCompress({ encoder: sharp, targetFormat: 'webp', resize: [sisi, sisi], quality: 84 }), meshopt({ encoder: MeshoptEncoder, level: 'medium' }));
  await p.doc.transform(...T);
  const jalur = join(HASIL, nama + '.glb'); mkdirSync(dirname(jalur), { recursive: true }); writeFileSync(jalur, await io.writeBinary(p.doc));
  let s = 0; for (const q of segitiga(p.doc)) s += q.getIndices().getCount() / 3;
  console.log(nama.padEnd(16), String(Math.round(s)).padStart(7), 'segitiga', (statSync(jalur).size / 1024).toFixed(0).padStart(5), 'KB');
}

const TOKOH = ['vicent', 'raka', 'luna', 'mika', 'alex', 'sari', 'naya', 'bima', 'rendra', 'sekar', 'reno', 'darto'];
const alat = baca(join(GAME, 'alat.rwb')), jalaAlat = n => alat.d.jala.find(j => j.nama === n);

/** rinci: badan, kepala, dan dua tangan menurut posenya. Yang ringan memakai jala "sedang" yang sudah termasuk tangan. */
async function tokoh(id, rinci) {
  const s = baca(join(GAME, `tokoh_${id}.rwb`)), p = new Penyalin(gambar), { tl, kulit } = p.rangka(s), t = s.d.tokoh, pose = t.pose[0], J = n => s.d.jala.find(j => j.nama === n);
  const pasang = (mesh, induk) => { const n = p.doc.createNode(mesh.getName()).setMesh(mesh); (induk ?? p.adegan).addChild(n); return n; };
  if (rinci) {
    const raut = ['Senang', 'Kedip', 'Bicara'].filter(b => J('kepala').bentuk?.some(f => f.nama === b));
    pasang(p.jala(s, J('badan'), { cermin: 0, nyala: false })).setSkin(kulit); pasang(p.jala(s, J('kepala'), { cermin: 0, nyala: false, bentuk: raut })).setSkin(kulit);
    for (const [sisi, w] of [['tanganKi', pose.ki], ['tanganKa', pose.ka]]) { const j = J(`${sisi}_${w}`) ?? J(`${sisi}_rileks`); pasang(p.jala(s, j, { cermin: 0, nyala: false }), tl[j.tulangInduk - 1]); }
  } else pasang(p.jala(s, J('sedang'), { cermin: 0, nyala: false })).setSkin(kulit);
  const barang = (n, induk) => { const j = jalaAlat(n), [x, y, z] = j.letak ?? [0, 0, 0]; const m = p.jala(alat, j, { cermin: 0 }), luar = p.doc.createNode(n).setTranslation([-x, y, z]).addChild(p.doc.createNode(n + '_').setMesh(m)); (induk ?? p.adegan).addChild(luar); return luar; };
  if (t.kursi) for (const n of ['kursiRoda', 'roda0', 'roda1']) barang(n);
  if (t.jalan) barang('alatJalan').setTranslation([0, 0, 0.3]);
  if (pose.alatKa === 'tongkat') barang('tongkat'); else if (['ponsel', 'hp2'].includes(pose.alatKa)) barang(pose.alatKa, tl[10]).setTranslation([0, -0.055, 0.024]);
  const q = pose.q; tl.forEach((n, i) => n.setRotation(balikQ(q.slice(i * 4, i * 4 + 4))));
  p.adegan.setExtras({ id, tinggi: t.tinggi, kursi: !!t.kursi, jalan: !!t.jalan, y: pose.y });
  await simpan((rinci ? 'tokoh/' : 'kecil/') + id, p, rinci ? { rasio: 0.55, galat: 0.0009, sisi: 512 } : { rasio: 0.8, galat: 0.002, sisi: 256 });
}

/** Tiap benda dibungkus simpul kosong bernama sama, karena pemampatan mengubah letak dan skala simpul jalanya. */
async function benda(nama, sumber, daftar, o) {
  const s = baca(sumber), p = new Penyalin(gambar);
  for (const n of daftar ?? s.d.jala.map(j => j.nama)) { const j = s.d.jala.find(x => x.nama === n); if (!j) throw new Error(`${nama}: tidak ada jala ${n}`); p.adegan.addChild(p.doc.createNode(n).addChild(p.doc.createNode(n + '_').setMesh(p.jala(s, j)))); }
  await simpan(nama, p, o);
}

/** Gedung asli dari peta kampus game. kotak = [x0, z0, x1, z1] dalam meter di ruang Unity. */
const JENDELA = [['jd', 0], ['jk', 0], ['ac', 1], ['tandon', 1]];
const GEDUNG = {
  f: [{ jala: /^khusus_(11|12)$/, kotak: [-60, -60, 60, 60] }, { rasio: 0.4, galat: 0.003 }],
  samantha: [{ jala: /^khusus_14$/, kotak: [100, 50, 250, 180] }, { rasio: 0.6, galat: 0.0008 }],
  rumah: [{ jala: /^bangun/, kotak: [130, 40, 160, 69], salin: JENDELA }, {}],
  g: [{ jala: /^bangun/, kotak: [33, -37, 104, 12], salin: JENDELA }, {}],
};
async function gedung(n) {
  kampus ??= baca(join(GAME, 'kampus.rwb')); const [o, s] = GEDUNG[n], k = potong(kampus, n, o), p = new Penyalin(gambar);
  p.adegan.addChild(p.doc.createNode(n).addChild(p.doc.createNode(n + '_').setMesh(p.jala(k, k.d.jala[0])))); await simpan('gedung_' + n, p, { sisi: 256, ...s });
}
let kampus;

/** Maket kampus: semua gedung, jalan, pohon, dan jendela dalam lingkaran 290 m di sekitar tempat-tempat cerita. 1 satuan = 1 meter. */
async function maket() {
  kampus ??= baca(join(GAME, 'kampus.rwb')); const C = [0, 55], R = 290, p = new Penyalin(gambar), { doc, buf } = p;
  const rata = await Promise.all(kampus.d.bahan.map(async b => { if (!b.gambar) return [1, 1, 1]; const { channels: c } = await sharp(gambar(b.gambar)).stats(); return [0, 1, 2].map(i => (c[i] ?? c[0]).mean / 255); }));
  const taruh = (n, jala, tepi, kecil) => { const p0 = potong(kampus, n, { jala, kotak: [C[0] - R, C[1] - R, C[0] + R, C[1] + R], pusat: C, rata, utuh: kecil ? 0 : tepi, buang: (x, y, z) => Math.hypot(x - C[0], z - C[1]) > tepi + 40 }), k = kecil ? tanpaKecil(p0, kecil, tepi) : p0, m = p.jala(k, k.d.jala[0]);
    for (const q of m.listPrimitives()) q.setAttribute('NORMAL', null); // sisinya rata, jadi arahnya dihitung di kartu grafis dan berkasnya jauh lebih kecil
    p.adegan.addChild(doc.createNode(n).addChild(doc.createNode(n + '_').setMesh(m))); return k; };
  const gedung = taruh('gedung', /^(bangun|khusus_1[1-4]$)/, R - 12, 1.1); taruh('jalan', /^tanah/, R - 4);
  for (const [n, pola] of [['pohon', /^p-/], ['jendela', /^j[dk]$/]]) {
    const t = titik(kampus, C, R - 12, pola, n === 'jendela' ? gedung.berdinding : undefined), acc = (tipe, a) => doc.createAccessor().setType(tipe).setArray(Float32Array.from(a)).setBuffer(buf), z = a => a.map((v, i) => i % 3 === 2 ? -v : v);
    const g = doc.createPrimitive().setMode(0).setAttribute('POSITION', acc('VEC3', z(t.P))).setAttribute('_ARAH', acc('VEC3', z(t.N))).setAttribute('_UKURAN', acc('VEC2', t.K)).setMaterial(p.ambilBahan({ jenis: 'titik' })); p.adegan.addChild(doc.createNode(n).addChild(doc.createNode(n + '_').setMesh(doc.createMesh(n).addPrimitive(g)))); console.log(n, t.K.length / 2);
  }
  await simpan('maket', p, { rasio: 0.3, galat: 0.0012 });
}

const mau = process.argv.slice(2), perlu = x => !mau.length || mau.includes(x);
if (perlu('tokoh')) for (const id of TOKOH) await tokoh(id, true);
if (perlu('kecil')) for (const id of TOKOH) await tokoh(id, false);
if (perlu('pulau')) for (const n of ['pulau0', 'pulau1', 'pulau2', 'pulau3', 'pulau4', 'pulau5', 'alas', 'salvia', 'jalur', 'panggung']) { const f = join(KERJA, n + '.rwb'); if (existsSync(f)) await benda(n, f, null, { rasio: { jalur: 0.3, pulau5: 0.35, salvia: 0.6, panggung: 0.35, pulau0: 0.4 }[n] ?? 0.5, galat: 0.0012 }); }
if (perlu('gedung')) for (const n in GEDUNG) await gedung(n);
if (perlu('perabot')) await benda('perabot', join(GAME, 'benda.rwb'), ['kantin', 'sirene', 'papanrumah'], { rasio: 0.5, galat: 0.0012 });
if (perlu('maket')) await maket();
