import { useContext, useEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { Dunia3D } from '../panggung.js';
import { NAMA, TOKOH } from '../isi.js';

export default function Tokoh() {
  const dunia = useContext(Dunia3D), [id, pilih] = useState('vicent'), t = TOKOH.find(x => x.id === id), seret = useRef(null);
  useEffect(() => { dunia?.gantiTokoh(id); }, [dunia, id]);
  const putar = d => { if (dunia) { dunia.putarMau += d; dunia.kotor = 4; } };
  const mulai = e => { if (e.target.closest('button,a,input')) return; seret.current = e.clientX; e.currentTarget.setPointerCapture(e.pointerId); }, geser = e => { if (seret.current === null) return; putar((e.clientX - seret.current) * .012); seret.current = e.clientX; };
  return (
    <section id="tokoh" aria-labelledby="judul-tokoh" onPointerDown={mulai} onPointerMove={geser} onPointerUp={() => { seret.current = null; }} onPointerCancel={() => { seret.current = null; }}>
      <div className="lembar">
        <h2 id="judul-tokoh">Kenalan dengan mereka</h2>
        <div className="daftar-tokoh" role="group" aria-label="Pilih tokoh">{TOKOH.map(x => <button key={x.id} type="button" aria-pressed={x.id === id} aria-label={NAMA[x.id]} title={NAMA[x.id]} onClick={() => pilih(x.id)}><img src={`./gambar/t_${x.id}.webp`} alt="" width="360" height="480" loading="lazy" /></button>)}</div>
        <AnimatePresence mode="wait" initial={false}><motion.div key={id} className="kisah" aria-live="polite" initial={{ opacity: 0, x: -18 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: 18 }} transition={{ duration: .2 }}><h3>{NAMA[id]}</h3><p className="tebal">{t.peran}</p><p>{t.isi}</p><blockquote><p>{t.kata}</p></blockquote></motion.div></AnimatePresence>
        <div className="putar"><button type="button" className="tombol" onClick={() => putar(-.8)}>Putar ke kiri</button><button type="button" className="tombol" onClick={() => putar(.8)}>Putar ke kanan</button><p className="kecil">Kamu juga bisa menyeret tokohnya.</p></div>
      </div>
    </section>
  );
}
