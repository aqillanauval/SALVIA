import { useContext, useEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { Dunia3D } from '../panggung.js';
import { HALANGAN, SAMPAI } from '../isi.js';

/** Versi kecil Safe Walkway: rapikan trotoar, lalu minta Bu Sari mencobanya. */
export default function Trotoar() {
  const dunia = useContext(Dunia3D), [beres, atur] = useState([]), [ucap, aturUcap] = useState(null), [jalan, aturJalan] = useState(false), bagian = useRef(), kini = useRef(); kini.current = { beres, jalan };
  const tekan = id => { if (kini.current.jalan) return; const ada = kini.current.beres.includes(id); atur(b => ada ? b.filter(x => x !== id) : [...b, id]); dunia?.pindah(id, ada); aturUcap(null); };
  const ajak = () => { const kurang = HALANGAN.find(h => !beres.includes(h.id)), kabar = id => { aturJalan(false); aturUcap(id ? HALANGAN.find(h => h.id === id).kata : SAMPAI); }; if (!dunia?.sari) return kabar(kurang?.id); aturUcap(null); aturJalan(true); dunia.jalankanSari(kabar); };
  useEffect(() => {
    const e = bagian.current; if (!dunia) return; const di = ev => ev.target.closest('button') ? null : dunia.kena(ev.clientX / innerWidth, ev.clientY / innerHeight);
    const klik = ev => { const k = di(ev); if (k) tekan(k); }, gerak = ev => { if (ev.pointerType === 'mouse') e.style.cursor = !kini.current.jalan && di(ev) ? 'pointer' : ''; };
    e.addEventListener('click', klik); e.addEventListener('pointermove', gerak); return () => { e.removeEventListener('click', klik); e.removeEventListener('pointermove', gerak); };
  }, [dunia]);
  const tamat = ucap === SAMPAI;
  return (
    <section id="trotoar" ref={bagian} aria-labelledby="judul-trotoar">
      <div className="kepala-bagian"><h2 id="judul-trotoar">Antar Bu Sari ke titik kumpul</h2><p>Trotoarnya penuh barang dan belum ada tempat duduk. Klik bendanya atau pakai tombol di bawah, lalu ajak Bu Sari berjalan.</p></div>
      <AnimatePresence>{ucap && <motion.figure className="ucapan" role="status" key={ucap} initial={{ opacity: 0, y: 18, scale: .96 }} animate={{ opacity: 1, y: 0, scale: 1 }} exit={{ opacity: 0, scale: .97 }} transition={{ type: 'spring', stiffness: 320, damping: 24 }}><img src="./gambar/t_sari.webp" alt="" width="360" height="480" /><p>{ucap}<cite>Bu Sari</cite></p></motion.figure>}</AnimatePresence>
      <div className="kendali">
        <div className="saklar" role="group" aria-label="Benda di trotoar">{HALANGAN.map(h => { const b = beres.includes(h.id); return <button key={h.id} type="button" className="tombol" aria-pressed={b} disabled={jalan} onClick={() => tekan(h.id)}>{b ? h.beres : h.tombol}</button>; })}</div>
        <button type="button" className="tombol utama" disabled={jalan} onClick={ajak}>{jalan ? 'Bu Sari sedang berjalan' : tamat ? 'Ajak berjalan lagi' : 'Ajak Bu Sari berjalan'}</button>
        <p className="kecil">{tamat ? 'Di dalam game kamu mengukurnya dulu, lalu memilih perbaikan untuk pegangan, ambang, dan lantai yang licin.' : 'Ini versi kecil dari Safe Walkway, salah satu mini-game di ACCESS LAB.'}</p>
      </div>
    </section>
  );
}
