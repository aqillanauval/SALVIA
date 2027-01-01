import { useEffect, useRef, useState } from 'react';
import { AnimatePresence, motion } from 'motion/react';
import { JALUR, RILIS } from '../isi.js';
import { keBagian } from '../panggung.js';
import { Setel } from './Baca.jsx';

export function Atas({ lewatAwal }) {
  const [buka, atur] = useState(false), wadah = useRef();
  useEffect(() => { if (!buka) return; const t = e => { if (e.type === 'keydown' ? e.key === 'Escape' : !wadah.current.contains(e.target)) atur(false); }; addEventListener('keydown', t); addEventListener('pointerdown', t); return () => { removeEventListener('keydown', t); removeEventListener('pointerdown', t); }; }, [buka]);
  return <header className={'atas' + (lewatAwal ? ' lewat' : '')}><a href="#awal" className="kecil-logo" tabIndex={lewatAwal ? 0 : -1} aria-hidden={!lewatAwal}><img src="./gambar/logo.webp" alt="SALVIA, kembali ke atas" width="900" height="390" /></a>
    <div ref={wadah} className="tarik"><button type="button" className="tombol" aria-expanded={buka} onClick={() => atur(b => !b)}>Tampilan</button><AnimatePresence>{buka && <motion.div className="laci" initial={{ opacity: 0, y: -10, scale: .97 }} animate={{ opacity: 1, y: 0, scale: 1 }} exit={{ opacity: 0, y: -8 }} transition={{ duration: .16 }}><Setel rapat /></motion.div>}</AnimatePresence></div>
    <a className="tombol utama" href="#unduh" onClick={e => { e.preventDefault(); keBagian('unduh'); }}>Unduh</a></header>;
}

/** Penanda kemajuan: kepala Vicent berjalan di deret titik, sekaligus daftar isi. */
export const Rel = ({ kini }) => <nav className="rel" aria-label="Bagian halaman"><img className="kepala-rel" src="./gambar/t_vicent.webp" alt="" width="360" height="480" />
  <ol>{JALUR.map(([id, nama], i) => <li key={id}><a href={'#' + id} aria-current={i === kini ? 'true' : undefined} className={i <= kini ? 'lewat' : ''} onClick={e => { e.preventDefault(); keBagian(id); }}><span>{nama}</span></a></li>)}</ol></nav>;
