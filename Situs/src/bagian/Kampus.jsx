import { useContext, useEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { Dunia3D } from '../panggung.js';
import { RUTE, SEMUA_JALAN, TAHAP, TEMPAT, tertutup } from '../isi.js';
import { usePutar } from './putar.js';

const angka = ['Belum ada', 'Satu', 'Dua', 'Tiga', 'Empat', 'Lima', 'Enam', 'Tujuh', 'Delapan', 'Semua'];
function kabarJalan(tahap, bersih) {
  const t = tertutup(tahap, bersih); if (!t.length) return tahap === 1 ? 'Sembilan jalan masih kering. Geser hujannya dan lihat mana yang tertutup lebih dulu.' : 'Selokannya lancar, jadi semua jalan masih bisa dilalui pada tahap ini.';
  if (t.length === 9) return 'Semua jalan sudah tertutup. Siapa pun yang belum berangkat tidak bisa lewat lagi.';
  if (t.length === 1) return `${RUTE[t[0]].nama} sudah tertutup karena selokannya mampet. Coba bersihkan selokannya.`;
  return `${angka[t.length]} jalan sudah tertutup. Jalur belakang masih kering, tetapi gelap saat listrik padam.`;
}

/** Terbang di atas maket kampus, lalu lihat jalan mana yang tertutup saat hujan naik. Datanya sama dengan di dalam game. */
export default function Kampus() {
  const dunia = useContext(Dunia3D), [id, pilih] = useState(null), [tahap, aturTahap] = useState(1), [bersih, aturBersih] = useState(false), papan = useRef({}), lembar = useRef(null), putar = usePutar(dunia), t = TEMPAT.find(x => x.id === id);
  useEffect(() => { dunia?.keTempat(t ?? (tahap > 1 ? SEMUA_JALAN : null)); }, [dunia, id, tahap > 1]);
  useEffect(() => { dunia?.hujanKampus(tahap, tertutup(tahap, bersih)); }, [dunia, tahap, bersih]);
  useEffect(() => {
    if (!dunia) return; const ikut = p => { const lihat = Math.abs(p - 9) < .3, k = lihat && lembar.current.getBoundingClientRect(), sempit = innerWidth < 900; for (const x of TEMPAT) { const e = papan.current[x.id]; if (!e) continue; let q = lihat && dunia.letakTempat(x); if (q && (sempit ? q[1] > k.top : q[0] < k.right + 50)) q = null; // papan nama tidak boleh menutupi tulisan
      e.style.visibility = q ? 'visible' : 'hidden'; if (q) e.style.transform = `translate(${q[0]}px,${q[1]}px) translate(-50%,-100%)`; } };
    dunia.pendengar.add(ikut); return () => dunia.pendengar.delete(ikut);
  }, [dunia]);
  return (
    <section id="kampus" aria-labelledby="judul-kampus" {...putar}>
      <div className="papan-nama pin" aria-hidden="true">{TEMPAT.map(x => <button key={x.id} type="button" tabIndex={-1} ref={e => { papan.current[x.id] = e; }} className={x.id === id ? 'tahu' : ''} onClick={() => pilih(x.id === id ? null : x.id)}>{x.nama}</button>)}</div>
      <div className="lembar" ref={lembar}>
        <h2 id="judul-kampus">Jelajahi kampusnya dari atas</h2>
        <div className="kisah-tempat" aria-live="polite"><AnimatePresence mode="wait" initial={false}><motion.p key={id ?? 'semua'} initial={{ opacity: 0, x: -14 }} animate={{ opacity: 1, x: 0 }} exit={{ opacity: 0, x: 14 }} transition={{ duration: .18 }}>{t ? t.isi : 'Letak gedungnya mengikuti OpenStreetMap. Titik kuning adalah jalan yang bisa kamu pilih untuk teman-temanmu di babak terakhir.'}</motion.p></AnimatePresence></div>
        <div className="saklar tempat" role="group" aria-label="Terbang ke">{TEMPAT.map(x => <button key={x.id} type="button" className="tombol" aria-pressed={x.id === id} onClick={() => pilih(x.id === id ? null : x.id)}>{x.nama}</button>)}</div>
        <div className="hujan-kampus">
          <label><span>Hujan</span><output>{TAHAP[tahap - 1]}</output><input type="range" min="1" max="4" step="1" value={tahap} aria-valuetext={TAHAP[tahap - 1]} onChange={e => { pilih(null); aturTahap(+e.target.value); }} /></label>
          <button type="button" className="tombol" aria-pressed={bersih} onClick={() => aturBersih(b => !b)}>{bersih ? 'Selokan sudah bersih' : 'Bersihkan selokan'}</button>
          <p role="status">{kabarJalan(tahap, bersih)}</p>
        </div>
      </div>
    </section>
  );
}
