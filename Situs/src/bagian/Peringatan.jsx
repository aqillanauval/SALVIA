import { useContext, useEffect, useMemo, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { Dunia3D } from '../panggung.js';
import { KANAL, NAMA, PENERIMA, kabar } from '../isi.js';

/** Pengunjung menyalakan kanal peringatan lalu melihat sendiri siapa yang belum menerima kabar. */
export default function Peringatan() {
  const dunia = useContext(Dunia3D), [nyala, atur] = useState(['sirene']), [padam, aturPadam] = useState(false), papan = useRef({});
  const sampai = useMemo(() => Object.fromEntries(PENERIMA.map(o => [o.id, kabar(o, nyala, padam)])), [nyala, padam]), belum = PENERIMA.filter(o => !sampai[o.id].length);
  useEffect(() => { dunia?.aturSirene(nyala, padam, sampai); }, [dunia, nyala, padam, sampai]);
  useEffect(() => {
    if (!dunia) return; dunia.saatSiap(() => dunia.aturSirene(nyala, padam, sampai));
    const ikut = p => { const lihat = p > 6.55 && p < 7.45; for (const o of PENERIMA) { const e = papan.current[o.id]; if (!e) continue; const q = lihat && dunia.proyeksi(o.id); e.style.visibility = q ? 'visible' : 'hidden'; if (q) e.style.transform = `translate(${q[0]}px,${q[1]}px) translate(-50%,-100%)`; } };
    dunia.pendengar.add(ikut); return () => dunia.pendengar.delete(ikut);
  }, [dunia]);
  const tekan = id => atur(n => n.includes(id) ? n.filter(x => x !== id) : [...n, id]);
  return (
    <section id="peringatan" aria-labelledby="judul-peringatan">
      <div className="kepala-bagian"><h2 id="judul-peringatan">Sirene sudah berbunyi. Siapa yang belum tahu?</h2><p>Nyalakan peringatan lain sampai keenam orang ini menerima kabar.</p></div>
      <div className="papan-nama" aria-hidden="true">{PENERIMA.map(o => <span key={o.id} ref={e => { papan.current[o.id] = e; }} className={sampai[o.id].length ? 'tahu' : ''}>{NAMA[o.id]}</span>)}</div>
      <div className="kendali">
        <div className="saklar" role="group" aria-label="Peringatan yang dinyalakan">
          {KANAL.map(k => <button key={k.id} type="button" className={'tombol' + (padam && k.listrik ? ' mati' : '')} aria-pressed={nyala.includes(k.id)} onClick={() => tekan(k.id)}>{k.nama}{padam && k.listrik && <small>tanpa listrik</small>}</button>)}
          <button type="button" className="tombol gelap" aria-pressed={padam} onClick={() => aturPadam(p => !p)}>Padamkan listrik</button>
        </div>
        <div className="hasil" role="status">
          <p className="tebal">{belum.length ? `${belum.length} orang belum tahu` : padam ? 'Listrik padam dan semua orang tetap tahu.' : nyala.length === 1 ? 'Semua orang sudah tahu karena didatangi langsung.' : 'Semua orang sudah tahu.'}</p>
          <AnimatePresence initial={false} mode="popLayout">
            {belum.length ? belum.map(o => <motion.p layout key={o.id} initial={{ opacity: 0, x: -14 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: 14 }} transition={{ duration: .22 }}>{nyala.length && !(padam && !nyala.some(n => n === 'pesan' || n === 'relawan')) ? o.sebab : `${NAMA[o.id]} belum menerima kabar apa pun.`}</motion.p>)
              : <motion.p key={padam ? 'aman' : 'coba'} initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}>{padam ? 'Itulah gunanya peringatan berlapis. Di dalam game, kamu menata alatnya di seluruh kampus dengan poin yang terbatas.' : 'Sekarang padamkan listriknya. Apakah kabarnya masih sampai?'}</motion.p>}
          </AnimatePresence>
        </div>
      </div>
    </section>
  );
}
