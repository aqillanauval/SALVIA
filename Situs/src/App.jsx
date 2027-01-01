import { useEffect, useRef, useState } from 'react';
import { MotionConfig } from 'motion/react';
import { Dunia3D, ScrollTrigger, gsap, keBagian, nyalakanGulir } from './panggung.js';
import { pasangGulir } from './gulir.js';
import { setelan, useSetelan } from './setelan.js';
import { RILIS } from './isi.js';
import Logo from './bagian/Logo.jsx';
import { Cerita, Inti } from './bagian/Cerita.jsx';
import Peringatan from './bagian/Peringatan.jsx';
import Trotoar from './bagian/Trotoar.jsx';
import Kampus from './bagian/Kampus.jsx';
import Lab from './bagian/Lab.jsx';
import Tokoh from './bagian/Tokoh.jsx';
import { Akses, Kaki, Potret, Tanya, Unduh } from './bagian/Baca.jsx';
import { Atas, Rel } from './bagian/Kemudi.jsx';

export default function App() {
  const s = useSetelan(), kanvas = useRef(), air = useRef(), [dunia, aturDunia] = useState(null), [tanpa3D, atur3D] = useState(false), [kini, aturKini] = useState(0);
  useEffect(() => {
    // three.js dimuat terpisah supaya teks dan tombol unduh muncul lebih dulu
    const gagal = e => { console.warn('Dunia 3D tidak bisa dibuka, memakai gambar.', e); atur3D(true); };
    import('./dunia.js').then(({ Dunia }) => {
      const d = new Dunia(kanvas.current); d.diam = setelan().diam; aturDunia(d); if (import.meta.env.DEV) window.dunia = d;
      gsap.ticker.add((t, ms) => d.gambar(ms / 1000)); addEventListener('resize', () => d.ukur()); addEventListener('pointermove', e => { d.tikus.x = e.clientX / innerWidth * 2 - 1; d.tikus.y = e.clientY / innerHeight * 2 - 1; }, { passive: true });
      d.muat().catch(e => d.siap.awal ? console.warn('Sebagian model gagal dimuat.', e) : gagal(e));
    }).catch(gagal);
  }, []);
  useEffect(() => { if (dunia) { dunia.diam = s.diam; dunia.kotor = 4; } return s.diam ? undefined : nyalakanGulir(); }, [s.diam, dunia]);
  useEffect(() => pasangGulir({ dunia, diam: s.diam, tumpuk: s.tumpuk, air: air.current, saatBagian: aturKini }), [dunia, s.diam, s.tumpuk, tanpa3D]);
  useEffect(() => { const t = setTimeout(() => ScrollTrigger.refresh(), 80); return () => clearTimeout(t); }, [s.teks]);
  return (
    <MotionConfig reducedMotion={s.diam ? 'always' : 'never'}><Dunia3D.Provider value={dunia}>
      <a className="lompat" href="#isi">Langsung ke isi</a><canvas ref={kanvas} className="dunia" aria-hidden="true" hidden={tanpa3D} /><div ref={air} className="air" aria-hidden="true" />
      <Atas lewatAwal={kini > 0} /><Rel kini={kini} />
      <main id="isi" tabIndex={-1} className={tanpa3D ? 'tanpa3d' : ''}>
        <section id="awal"><div className="lembar"><Logo diam={s.diam} />
          <p className="pembuka">Game petualangan 3D tentang menyiapkan kampus yang aman untuk semua orang. Kamu menjadi Vicent dan memetakan jalan mana saja yang benar-benar bisa dilalui.</p>
          <div className="aksi"><a className="tombol utama besar" href={RILIS.unduh}>Unduh untuk Windows</a><button type="button" className="tombol besar" onClick={() => keBagian('trotoar')}>Coba satu tugasnya</button></div>
          <p className="kecil">Versi beta {RILIS.versi} berbahasa Indonesia, berkas ZIP {RILIS.ukuran}</p></div>{tanpa3D && <img className="pengganti" src="./gambar/pulau0.webp" alt="" width="640" height="640" />}</section>
        <Inti /><Cerita tanpa3D={tanpa3D} /><Peringatan /><Trotoar /><Kampus /><Potret /><Lab /><Tokoh /><Akses /><Unduh /><Tanya />
      </main><Kaki />
    </Dunia3D.Provider></MotionConfig>
  );
}
