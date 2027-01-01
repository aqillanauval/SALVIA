/** Memotong gedung asli dari peta kampus game (kampus.rwb) menjadi satu jala: dinding, atap, jendela, AC, dan tandonnya. */

const acak = (x, y, z) => { const s = Math.sin(Math.round(x / 2.6) * 127.1 + Math.round(y / 3.1) * 311.7 + Math.round(z / 2.6) * 74.7) * 43758.5453; return s - Math.floor(s); };
const KACA = [34, 51, 61];

/** Gabungan segitiga di dalam kotak [x0, z0, x1, z1], diputar lalu dipusatkan. Hasilnya berbentuk seperti berkas .rwb hasil baca(). */
export function potong(s, nama, { jala, kotak: [x0, z0, x1, z1], pusat = [(x0 + x1) / 2, (z0 + z1) / 2], salin = [], buang = () => false, rata, utuh }) {
  const P = [], N = [], C = [], U = [], I = new Map(), di = (x, z) => x >= x0 && x <= x1 && z >= z0 && z <= z1;
  const letak = (x, y, z) => P.push(x - pusat[0], y, z - pusat[1]), arah = (x, y, z) => N.push(Math.round(x), y, Math.round(z), 0);
  const bKaca = s.d.bahan.findIndex(b => b.jenis === 'kaca');
  const ambil = (j, pakai, taruh, undi) => {
    const p = s.ambil(Float32Array, j.p, j.nv * 3), n = s.ambil(Int8Array, j.n, j.nv * 4), w = s.ambil(Uint8Array, j.c, j.nv * 4), u = s.ambil(Float32Array, j.u, j.nv * 2), id = s.ambil(Uint32Array, j.i, j.ni), baru = new Map();
    for (let k = 0; k < j.sub.length; k += 3) {
      const [b, a, m] = j.sub.slice(k, k + 3), polos = s.d.bahan[b].jenis === 'polos';
      for (let t = a; t < a + m; t += 3) {
        const q = [id[t], id[t + 1], id[t + 2]], r = a => (p[q[0] * 3 + a] + p[q[1] * 3 + a] + p[q[2] * 3 + a]) / 3; if (!pakai(r(0), r(1), r(2)) || utuh && q.some(v => Math.hypot(p[v * 3] - pusat[0], p[v * 3 + 2] - pusat[1]) > utuh)) continue;
        // kaca: warna gelap dan licin. uv.y dititipi angka acak tiap jendela, dipakai situs untuk menyalakan lampunya
        const kaca = b === bKaca || polos && w[q[0] * 4 + 3] > 230 && w[q[0] * 4] < 60, bt = kaca ? bKaca : b, ke = rata && !kaca ? 0 : bt, T = I.get(ke) ?? I.set(ke, []).get(ke), m3 = rata?.[b] ?? [1, 1, 1], un = kaca && (undi ?? acak(r(0), r(1), r(2))) * 255 / 64;
        for (const v of q) { if (!baru.has(v)) { baru.set(v, P.length / 3); taruh(p, n, v); C.push(...(kaca ? KACA : [0, 1, 2].map(a => w[v * 4 + a] * m3[a])), w[v * 4 + 3]); U.push(rata ? 0 : u[v * 2], kaca ? un : rata ? 0 : u[v * 2 + 1]); } T.push(baru.get(v)); }
      }
    }
    return baru;
  };
  for (const j of s.d.jala) if (jala.test(j.nama)) ambil(j, (x, y, z) => di(x, z) && !buang(x, y, z), (p, n, v) => { letak(p[v * 3], p[v * 3 + 1], p[v * 3 + 2]); arah(n[v * 4], n[v * 4 + 1], n[v * 4 + 2]); });
  // jendela dan perlengkapan atap disimpan game sebagai salinan: letak, putaran, skala, warna
  for (const g of s.d.salin) {
    const tingkat = salin.find(([n]) => n === g.j); if (!tingkat) continue; const j = s.d.jala.find(x => x.nama === `s_${g.j}_${tingkat[1]}`), F = s.ambil(Float32Array, g.o, g.n * 10);
    for (let i = 0; i < g.n; i++) {
      const [x, y, z, a, sx, sy, sz, wr, wg, wb] = F.subarray(i * 10, i * 10 + 10); if (!di(x, z) || buang(x, y, z)) continue; const ca = Math.cos(a), sa = Math.sin(a), mulai = C.length;
      ambil(j, () => true, (p, n, v) => { const px = p[v * 3] * sx, pz = p[v * 3 + 2] * sz, nx = n[v * 4], nz = n[v * 4 + 2]; letak(x + px * ca + pz * sa, y + p[v * 3 + 1] * sy, z - px * sa + pz * ca); arah(nx * ca + nz * sa, n[v * 4 + 1], -nx * sa + nz * ca); }, acak(x, y, z));
      if (g.j !== 'jd' && g.j !== 'jk') for (let k = mulai; k < C.length; k += 4) [wr, wg, wb].forEach((w, a) => { C[k + a] = Math.min(255, C[k + a] * w ** (1 / 2.2)); });
    }
  }
  const sub = [], semua = []; for (const [b, T] of I) if (T.length) { sub.push(b, semua.length, T.length); for (const t of T) semua.push(t); }
  const larik = [Float32Array.from(P), Int8Array.from(N), Uint8Array.from(C), Float32Array.from(U), Uint32Array.from(semua)], O = []; let o = 0; for (const a of larik) { O.push(o); o += a.byteLength; }
  const isi = new ArrayBuffer(o); larik.forEach((a, i) => new Uint8Array(isi, O[i], a.byteLength).set(new Uint8Array(a.buffer)));
  const j = { nama, nv: P.length / 3, ni: semua.length, sub, p: O[0], n: O[1], c: O[2], u: O[3], i: O[4] };
  return { d: { bahan: rata ? s.d.bahan.map((b, i) => i ? b : { jenis: 'polos', dua: false }) : s.d.bahan, jala: [j] }, ambil: (T, o, n) => new T(isi, o, n) };
}

/** Buang potongan kecil (lis, kusen, pipa) yang tidak terlihat di maket, dan gedung yang melewati tepinya. Potongan = segitiga yang bersambung titiknya. */
export function tanpaKecil(k, besar, tepi) {
  const j = k.d.jala[0], p = k.ambil(Float32Array, j.p, j.nv * 3), id = k.ambil(Uint32Array, j.i, j.ni), induk = new Int32Array(j.nv), titik = new Map(), cari = a => { while (induk[a] !== a) a = induk[a] = induk[induk[a]]; return a; };
  for (let v = 0; v < j.nv; v++) { const q = [0, 1, 2].map(a => Math.round(p[v * 3 + a] * 50)).join(); if (!titik.has(q)) titik.set(q, v); induk[v] = titik.get(q); }
  for (let t = 0; t < j.ni; t += 3) { const a = cari(id[t]); induk[cari(id[t + 1])] = a; induk[cari(id[t + 2])] = a; }
  const kotak = new Map(); for (let v = 0; v < j.nv; v++) { const r = cari(v), b = kotak.get(r) ?? kotak.set(r, [1e9, 1e9, 1e9, -1e9, -1e9, -1e9]).get(r); for (let a = 0; a < 3; a++) { b[a] = Math.min(b[a], p[v * 3 + a]); b[a + 3] = Math.max(b[a + 3], p[v * 3 + a]); } }
  // terlihat kalau ukuran terbesar keduanya cukup besar: dinding dan atap lolos, lis panjang yang tipis tidak
  const cukup = [...kotak].filter(([, b]) => [0, 1, 2].map(a => b[a + 3] - b[a]).sort((a, b) => a - b)[1] > besar), dalam = ([, b]) => [0, 3].every(x => [2, 5].every(z => Math.hypot(b[x], b[z]) < tepi)), ada = (L, x, y, z) => L.some(([, b]) => x > b[0] - 1 && x < b[3] + 1 && z > b[2] - 1 && z < b[5] + 1 && y > b[1] - 1 && y < b[4] + 1);
  // atap, kusen, dan jendela milik gedung yang dibuang ikut dibuang
  const luar = cukup.filter(x => !dalam(x)), luas = b => (b[3] - b[0]) * (b[5] - b[2]), isi = cukup.filter(x => dalam(x) && !luar.some(([, b]) => luas(b) > luas(x[1]) * .8 && ada([[0, [...b.slice(0, 4), b[4] + 12, b[5]]]], (x[1][0] + x[1][3]) / 2, (x[1][1] + x[1][4]) / 2, (x[1][2] + x[1][5]) / 2))); const pemilik = (x, y, z) => cukup.filter(c => ada([c], x, y, z)).sort((a, b) => luas(a[1]) - luas(b[1]))[0]; k.berdinding = (x, y, z) => { const p = pemilik(x, y, z); return !!p && isi.includes(p); };
  const lolos = new Set(isi.map(([r]) => r)), sub = []; let n = 0;
  for (let i = 0; i < j.sub.length; i += 3) { const [b, a, m] = j.sub.slice(i, i + 3), mulai = n; for (let t = a; t < a + m; t += 3) if (lolos.has(cari(id[t]))) { id.copyWithin(n, t, t + 3); n += 3; } if (n > mulai) sub.push(b, mulai, n - mulai); }
  j.sub = sub; j.ni = n; return k;
}

/** Pohon dan jendela di dalam lingkaran, sebagai titik: [x, y, z, …] relatif ke pusat. Situs menggambarnya sebagai salinan bentuk ringan. */
export function titik(s, [cx, cz], R, pola, boleh = () => true) {
  const P = [], N = [], K = [];
  for (const g of s.d.salin) {
    if (!pola.test(g.j)) continue; const j = s.d.jala.find(x => x.nama === `s_${g.j}_0`), p = s.ambil(Float32Array, j.p, j.nv * 3), a = [1e9, 1e9, 1e9], b = [-1e9, -1e9, -1e9]; for (let i = 0; i < p.length; i++) { a[i % 3] = Math.min(a[i % 3], p[i]); b[i % 3] = Math.max(b[i % 3], p[i]); }
    const F = s.ambil(Float32Array, g.o, g.n * 10);
    for (let i = 0; i < g.n; i++) { const [x, y, z, r, sx, sy] = F.subarray(i * 10, i * 10 + 10); if (Math.hypot(x - cx, z - cz) > R || !boleh(x - cx, y, z - cz)) continue; P.push(x - cx, y + (a[1] + b[1]) / 2 * sy, z - cz); N.push(Math.sin(r), 0, Math.cos(r)); K.push((b[0] - a[0]) * sx, (b[1] - a[1]) * sy); }
  }
  return { P, N, K };
}
