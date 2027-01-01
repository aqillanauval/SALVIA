/** Gambar dan huruf untuk situs, semuanya dari berkas permainan: node alat/gambar.mjs */
import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';
import subsetFont from 'subset-font';

const SITUS = dirname(dirname(fileURLToPath(import.meta.url))), RWB = join(SITUS, '..', 'Assets', '_RWB'), G = join(RWB, 'Gambar'), H = join(RWB, 'Antarmuka'), KE = join(SITUS, 'public');
for (const d of ['gambar', 'huruf']) mkdirSync(join(KE, d), { recursive: true });
const webp = (dari, ke, lebar, mutu = 82) => sharp(dari).resize({ width: lebar, withoutEnlargement: true }).webp({ quality: mutu, alphaQuality: 90, effort: 5 }).toFile(join(KE, 'gambar', ke + '.webp'));

const kerja = [webp(join(G, 'logo.png'), 'logo', 900)];
for (const t of ['vicent', 'raka', 'luna', 'mika', 'alex', 'sari', 'naya', 'bima', 'rendra', 'sekar', 'reno', 'darto']) kerja.push(webp(join(G, `t_${t}.png`), 't_' + t, 360));
for (let i = 0; i < 5; i++) kerja.push(webp(join(G, `pulau${i}.png`), 'pulau' + i, 640));
for (let i = 0; i < 6; i++) for (const k of 'dt') kerja.push(webp(join(G, `logo_${k}${i}.png`), `logo_${k}${i}`, 420, 86));
for (const k of ['bunga', 'pita']) kerja.push(webp(join(G, `logo_${k}.png`), 'logo_' + k, 700, 86));
// enam potret asli permainan dari gambar README (2 kolom × 3 baris)
for (let i = 0; i < 6; i++) kerja.push(sharp(join(SITUS, '..', 'Docs', 'tampilan.jpg')).extract({ left: i % 2 * 900, top: Math.floor(i / 2) * 444, width: 900, height: 444 }).webp({ quality: 80, effort: 5 }).toFile(join(KE, 'gambar', `potret${i}.webp`)));
const ukuran = await Promise.all(kerja);
console.log('gambar', ukuran.length, (ukuran.reduce((a, u) => a + u.size, 0) / 1024).toFixed(0), 'KB');
// gambar yang muncul saat tautannya dibagikan
const langit = Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b2594"/><stop offset=".55" stop-color="#c04c93"/><stop offset="1" stop-color="#ff9a55"/></linearGradient></defs><rect width="1200" height="630" fill="url(#g)"/></svg>');
await sharp(langit).composite([{ input: await sharp(join(G, 'pulau0.png')).resize({ height: 600 }).toBuffer(), left: 590, top: 20 }, { input: await sharp(join(G, 'logo.png')).resize({ width: 560 }).toBuffer(), left: 50, top: 180 }]).jpeg({ quality: 84 }).toFile(join(KE, 'bagikan.jpg'));
await sharp(join(G, 'logo_bunga.png')).resize(64, 64, { fit: 'contain', background: '#0000' }).png().toFile(join(KE, 'ikon.png'));

const HURUF = Array.from({ length: 95 }, (_, i) => String.fromCharCode(32 + i)).join('') + '–—’‘“”…©±×°éè•→←↑↓✓';
copyFileSync(join(H, 'EricaOne-Regular.ttf'), join(KE, 'huruf', 'erica.ttf')); // utuh: lisensinya melarang versi potongan memakai nama "Erica One"
for (const [dari, ke] of [['Inter-Regular', 'inter-400'], ['Inter-SemiBold', 'inter-600'], ['Inter-ExtraBold', 'inter-800']]) {
  const b = await subsetFont(readFileSync(join(H, dari + '.ttf')), HURUF, { targetFormat: 'woff2' });
  writeFileSync(join(KE, 'huruf', ke + '.woff2'), b); console.log(ke, (b.length / 1024).toFixed(0), 'KB');
}
for (const o of ['EricaOne-OFL.txt', 'Inter-OFL.txt']) writeFileSync(join(KE, 'huruf', o), readFileSync(join(H, o)));
