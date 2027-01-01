import { useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { BATAS, PASANG, RILIS, TANYA, TOMBOL } from '../isi.js';
import { ubah, useSetelan } from '../setelan.js';

const POTRET = ['Pak Rendra menguji sirene baru di depan Gedung F.', 'Raka di film pembuka.', 'Gempa datang saat semua orang sedang di luar.', 'Banjir di antara gedung.', 'Rumah Layanan, tempat setiap hari dimulai.', 'Lima sahabat di taman kampus.'];
export const Potret = () => (
  <section id="potret" aria-labelledby="judul-potret"><h2 id="judul-potret">Begini rupanya di dalam game</h2>
    <div className="potret">{POTRET.map((k, i) => <figure key={k} className={'f' + i}><img src={`./gambar/potret${i}.webp`} alt="" width="900" height="444" loading="lazy" /><figcaption>{k}</figcaption></figure>)}</div></section>
);

export function Setel({ rapat }) {
  const s = useSetelan();
  return <div className={'setel' + (rapat ? ' rapat' : '')}>
    <label>Ukuran teks <output>{s.teks}%</output><input type="range" min="100" max="200" step="10" value={s.teks} onChange={e => ubah({ teks: +e.target.value })} /></label>
    <label className="centang"><input type="checkbox" role="switch" checked={s.kontras} onChange={e => ubah({ kontras: e.target.checked })} />Kontras tinggi</label>
    <label className="centang"><input type="checkbox" role="switch" checked={s.diam} onChange={e => ubah({ diam: e.target.checked })} />Kurangi gerak</label>
  </div>;
}

export const Akses = () => (
  <section id="akses" aria-labelledby="judul-akses">
    <div className="survei"><div className="titik-survei" role="img" aria-label="Seratus titik, delapan puluh empat di antaranya menyala">{Array.from({ length: 100 }, (_, i) => <i key={i} className={i < 84 ? 'ya' : ''} />)}</div>
      <div><h2>84 dari 100 belum punya rencana</h2><p>Itu jawaban penyandang disabilitas di 132 negara saat ditanya apakah mereka punya rencana kesiapsiagaan pribadi. Kalau peringatannya datang cukup awal, 39% bisa mengungsi tanpa kesulitan. Tanpa peringatan dini, angkanya turun menjadi 26%.</p><p className="kecil"><a href="https://www.undrr.org/report/2023-gobal-survey-report-on-persons-with-disabilities-and-disasters">Survei global UNDRR 2023</a> dengan 6.342 responden.</p></div></div>
    <div className="dua">
      <div><h2 id="judul-akses">Atur dulu sebelum mulai</h2><p>Game ini bisa ditamatkan tanpa suara dan dengan papan ketik saja. Teksnya bisa dibesarkan sampai 200%, dan guncangan layar bisa dimatikan. Setelan di bawah ini berlaku untuk halaman ini, jadi kamu bisa mencobanya sekarang.</p><Setel /></div>
      <div><h2>Yang belum bisa kami janjikan</h2><ul className="batas">{BATAS.map(b => <li key={b}>{b}</li>)}</ul></div>
    </div>
  </section>
);

export const Unduh = () => (
  <section id="unduh" aria-labelledby="judul-unduh"><div className="lembar">
    <h2 id="judul-unduh">Semua sudah sampai. Tinggal kamu.</h2>
    <a className="tombol utama besar" href={RILIS.unduh}>Unduh SALVIA untuk Windows</a><p className="kecil">Versi beta {RILIS.versi}, berkas ZIP {RILIS.ukuran}</p>
    <ol className="pasang">{PASANG.map(([a, b]) => <li key={a}><strong>{a}</strong> {b}</li>)}</ol>
  </div></section>
);

function Butir({ tanya, jawab, no }) {
  const [buka, atur] = useState(false);
  return <div className="butir"><h3><button type="button" aria-expanded={buka} aria-controls={'jawab' + no} onClick={() => atur(b => !b)}>{tanya}<motion.span aria-hidden="true" animate={{ rotate: buka ? 45 : 0 }}>+</motion.span></button></h3>
    <AnimatePresence initial={false}>{buka && <motion.div id={'jawab' + no} initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }} transition={{ duration: .28, ease: [.2, .8, .2, 1] }} style={{ overflow: 'hidden' }}><p>{jawab}</p></motion.div>}</AnimatePresence></div>;
}
export const Tanya = () => (
  <section id="tanya" aria-labelledby="judul-tanya"><div className="dua">
    <div><h2 id="judul-tanya">Yang sering ditanyakan</h2>{TANYA.map(([t, j], i) => <Butir key={t} no={i} tanya={t} jawab={j} />)}</div>
    <div><h2>Tombol permainan</h2><dl className="tuts">{TOMBOL.map(([a, b]) => <div key={a}><dt><kbd>{a}</kbd></dt><dd>{b}</dd></div>)}</dl><p className="kecil">Semua tombol bisa diganti di menu Pengaturan. Gamepad juga bisa dipakai.</p></div>
  </div></section>
);

export const Kaki = () => (
  <footer><img src="./gambar/logo.webp" alt="SALVIA" width="900" height="390" loading="lazy" />
    <p>Salvia berasal dari kata Latin salvus yang berarti selamat dan utuh. Dibuat oleh Tim SALVIA, mahasiswa Pendidikan Teknologi Informasi Universitas Brawijaya. Universitas Brawijaya, FILKOM, dan layanan disabilitasnya bukan pengembang dan bukan mitra resmi.</p>
    <p>Letak gedung © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> dengan lisensi ODbL. Data pohon dari Meta dan World Resources Institute. Huruf <a href="./huruf/EricaOne-OFL.txt">Erica One</a> dan <a href="./huruf/Inter-OFL.txt">Inter</a> berlisensi SIL OFL. Dibuat dengan Unity dan Blender.</p>
    <p><a href={RILIS.repo}>Kode sumber di GitHub</a> <a href={RILIS.repo + '/issues'}>Laporkan masalah</a></p></footer>
);
