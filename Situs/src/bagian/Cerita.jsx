import { useContext } from 'react';
import { Dunia3D } from '../panggung.js';
import { BABAK, INTI, NAMA } from '../isi.js';
import { usePutar } from './putar.js';

export const Inti = () => <section id="inti"><p>{INTI.split(' ').map((k, i) => <span className="kata" key={i}>{k} </span>)}</p></section>;

export function Cerita({ tanpa3D }) {
  const putar = usePutar(useContext(Dunia3D));
  return <section id="cerita" aria-label="Lima babak cerita" {...putar}>
    {BABAK.map((b, i) => <article className={'babak ' + (i % 2 ? 'kanan' : 'kiri')} key={b.judul}><div className="lembar">
      <p className="nomor">Babak {i + 1} dari 5</p><h2>{b.judul}</h2><p>{b.isi}</p><p className="tugas">{b.tugas}</p>
      <blockquote><img src={`./gambar/t_${b.kata[0]}.webp`} alt="" width="360" height="480" loading="lazy" /><p>{b.kata[1]}<cite>{NAMA[b.kata[0]]}</cite></p></blockquote>
    </div>{tanpa3D && <img className="pengganti" src={`./gambar/pulau${i}.webp`} alt="" width="640" height="640" loading="lazy" />}{!i && !tanpa3D && <p className="petunjuk-seret">Seret pulaunya untuk melihat dari sisi lain</p>}</article>)}
  </section>;
}
