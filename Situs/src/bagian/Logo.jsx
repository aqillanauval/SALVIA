import { useEffect, useRef } from 'react';
import { gsap } from '../panggung.js';

// letak potongan di kanvas gambar 1882 × 815, dari Kode/Logo.cs
const TEPI = [[5, 266, 397, 447], [331, 292, 400, 428], [665, 290, 297, 423], [899, 226, 459, 501], [1258, 289, 254, 423], [1443, 266, 416, 458]], ISI = [[44, 305, 317, 339], [370, 329, 324, 324], [701, 327, 222, 319], [936, 263, 385, 397], [1297, 326, 178, 319], [1484, 304, 336, 350]];
const kotak = ([x, y, w, h], [kx, ky]) => ({ left: (x - 5) / 18.82 + '%', top: (y - 32) / 8.15 + '%', width: w / 18.82 + '%', height: h / 8.15 + '%', transformOrigin: `${(kx - x) / w * 100}% ${(ky - y) / h * 100}%` });
const kaki = d => [d[0] + d[2] / 2, d[1] + d[3]];

/** Logo dari potongan aslinya. Hurufnya jatuh satu per satu dan memantul saat disentuh, seperti di menu permainan. */
export default function Logo({ diam }) {
  const wadah = useRef();
  useEffect(() => {
    if (diam) return; const c = gsap.context(() => {
      const t = gsap.timeline({ delay: .15 }); for (let i = 0; i < 6; i++) t.from(`.h${i}`, { yPercent: -260, rotation: i % 2 ? 14 : -14, opacity: 0, duration: .75, ease: 'bounce.out' }, i * .09);
      t.from('.h7', { scaleX: 0, opacity: 0, duration: .5, ease: 'back.out(1.6)' }, .85).from('.h6', { scale: 0, rotation: -40, duration: .8, ease: 'elastic.out(1,.55)' }, 1);
    }, wadah); return () => c.revert();
  }, [diam]);
  const pantul = i => { if (!diam && !gsap.isTweening(wadah.current.querySelector(`.h${i}`))) gsap.timeline().to(wadah.current.querySelectorAll(`.h${i}`), { y: -26, scaleY: 1.08, rotation: i % 2 ? 4 : -4, duration: .16, ease: 'power2.out' }).to(wadah.current.querySelectorAll(`.h${i}`), { y: 0, scaleY: 1, rotation: 0, duration: .75, ease: 'elastic.out(1,.4)' }); };
  return (
    <h1 className="logo" ref={wadah}><span className="tersembunyi">SALVIA, Every Life Deserves Safety</span>
      {TEPI.map((r, i) => <img key={'t' + i} className={'h' + i} src={`./gambar/logo_t${i}.webp`} alt="" style={kotak(r, kaki(ISI[i]))} />)}
      {ISI.map((r, i) => <img key={'d' + i} className={'h' + i} src={`./gambar/logo_d${i}.webp`} alt="" style={kotak(r, kaki(r))} onPointerEnter={() => pantul(i)} />)}
      <img className="h6" src="./gambar/logo_bunga.webp" alt="" style={kotak([1617, 32, 270, 326], [1735, 350])} /><img className="h7" src="./gambar/logo_pita.webp" alt="" style={kotak([335, 717, 1230, 130], [950, 782])} />
    </h1>
  );
}
