/** Semua yang terikat gulir, dibuat berurutan dari atas ke bawah supaya jarak pin terhitung benar. */
import { gsap, ScrollTrigger, lenis } from './panggung.js';
import { JALUR } from './isi.js';

const LEBAR = '(min-width: 900px)';

export function pasangGulir({ dunia, diam, tumpuk, air, saatBagian }) {
  const ruas = [], mm = gsap.matchMedia(), bersih = [];
  const ruasBaru = (trigger, start, end) => { const st = ScrollTrigger.create({ trigger, start, end }); ruas.push(() => st.progress); };
  const tutup = {}, menutup = (trigger, st) => { const atur = a => { tutup[trigger] = a.isActive; if (dunia) { dunia.tampil = !Object.values(tutup).some(Boolean); dunia.kotor = 4; } }; ScrollTrigger.create({ trigger, start: 'top top', end: 'bottom bottom', ...st, onToggle: atur, onRefresh: atur }); };
  mm.add({ lebar: LEBAR, semua: '(min-width: 0px)' }, ({ conditions: { lebar } }) => {
    ruas.length = 0; const banyak = gsap.utils.toArray;
    // 1. awal, lalu kalimat inti kata demi kata
    ruasBaru('#awal', 'top top', 'bottom top'); if (!diam) gsap.to('#awal .lembar', { yPercent: -14, opacity: 0, ease: 'none', scrollTrigger: { trigger: '#awal', start: '25% top', end: '85% top', scrub: true } });
    if (!tumpuk) gsap.fromTo('#inti .kata', { opacity: .16 }, { opacity: 1, stagger: .1, duration: .3, ease: 'none', scrollTrigger: { trigger: '#inti', start: 'top top', end: '+=140%', pin: true, scrub: true } });
    ruasBaru('#cerita', 'top bottom', 'top top');
    // 2. lima babak: lembarnya berganti sambil kamera terbang ke pulau berikutnya
    const babak = banyak('#cerita .babak');
    if (tumpuk) babak.slice(1).forEach(b => ruasBaru(b, 'top 55%', 'top 45%'));
    else {
      const letak = { v: 0 }, t = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: '#cerita', start: 'top top', end: '+=620%', pin: true, scrub: true } });
      gsap.set(babak.slice(1), { autoAlpha: 0 });
      babak.forEach((b, i) => { const isi = b.querySelectorAll('.lembar > *'); if (i) t.to(letak, { v: i, duration: 1 }, '>').set(b, { autoAlpha: 1 }, '<.62').fromTo(isi, { opacity: 0, x: i % 2 ? 60 : -60 }, { opacity: 1, x: 0, duration: .3, stagger: .05, ease: 'power2.out' }, '<'); t.to({}, { duration: 1 }); if (i < babak.length - 1) t.to(isi, { opacity: 0, y: -30, duration: .22, stagger: .03 }).set(b, { autoAlpha: 0 }); });
      ruas.push(() => letak.v);
    }
    // 3. dua tugas yang bisa dicoba
    ruasBaru('#peringatan', 'top bottom', 'top top'); ruasBaru('#trotoar', 'top bottom', 'top top'); ruasBaru('#kampus', 'top bottom', 'top top');
    // 4. potret dan ACCESS LAB menutup kanvas; pindah pulaunya terjadi di baliknya
    ruasBaru('#potret', 'top top', 'top -10%'); menutup('#potret', { end: 'bottom top' });
    if (!diam) banyak('.potret figure').forEach((f, i) => gsap.fromTo(f, { y: 90 + i % 3 * 50, rotation: i % 2 ? 3 : -3 }, { y: 0, rotation: 0, ease: 'none', scrollTrigger: { trigger: f, start: 'top bottom', end: 'top 45%', scrub: true } }));
    if (lebar && !tumpuk) {
      const j = document.querySelector('.jalur-lab'), jauh = () => j.scrollWidth - innerWidth, geser = gsap.to(j, { x: () => -jauh(), ease: 'none', scrollTrigger: { trigger: '#lab', start: 'top top', end: () => '+=' + jauh(), pin: true, scrub: true, invalidateOnRefresh: true } });
      menutup('#lab', { end: () => '+=' + jauh() }); gsap.fromTo('.ubin-lab i', { scaleX: 0 }, { scaleX: 1, ease: 'none', scrollTrigger: { trigger: '#lab', start: 'top top', end: () => '+=' + jauh(), scrub: true, invalidateOnRefresh: true } });
      banyak('#lab .main').forEach(m => gsap.from(m.querySelector('.gambar-main'), { yPercent: 26, rotation: -5, scale: .82, ease: 'power1.out', scrollTrigger: { trigger: m, containerAnimation: geser, start: 'left 96%', end: 'left 58%', scrub: true } }));
      gsap.to('.putar-roda', { rotation: 360, svgOrigin: '170 100', ease: 'none', scrollTrigger: { trigger: '.putar-roda', containerAnimation: geser, start: 'left right', end: 'right left', scrub: true } });
      const fokus = e => { const st = geser.scrollTrigger, m = e.target.closest('.main'); if (!m) return; const mau = st.start + Math.min(jauh(), Math.max(0, m.offsetLeft + (m.offsetParent === j ? 0 : m.offsetParent.offsetLeft) - innerWidth * .4)); document.getElementById('lab').scrollLeft = 0; lenis ? lenis.scrollTo(mau, { immediate: true }) : scrollTo(0, mau); };
      const kunci = e => { if (e.key === 'Tab') setTimeout(() => j.contains(document.activeElement) && fokus({ target: document.activeElement })); }; addEventListener('keydown', kunci); bersih.push(() => removeEventListener('keydown', kunci));
    } else menutup('#lab');
    // 5. tokoh, akses, titik kumpul
    ruasBaru('#akses', 'top top', 'top -10%'); menutup('#akses');
    if (!diam) gsap.from('.titik-survei .ya', { backgroundColor: '#CDBBEC', scale: .55, stagger: .02, duration: .1, ease: 'none', scrollTrigger: { trigger: '.titik-survei', start: 'top 78%', end: 'bottom 55%', scrub: true } });
    menutup('#tanya');
    // penanda kemajuan: tiap bagian selebar satu titik, berapa pun panjang aslinya
    const awal = JALUR.map(([id]) => ScrollTrigger.create({ trigger: id === 'lab' ? '#lab' : '#' + id, start: 'top 60%' })); let lama = -1; const kepala = document.querySelector('.kepala-rel'), rel = document.querySelector('.rel');
    const baca = () => { const y = scrollY, A = awal.map(s => s.start); let i = A.length - 1; while (i > 0 && y < A[i]) i--; const f = i < A.length - 1 ? (y - A[i]) / (A[i + 1] - A[i]) : 0; rel.style.setProperty('--maju', Math.max(0, Math.min(A.length - 1, i + Math.max(0, f)))); if (i !== lama) saatBagian(lama = i); if (dunia) dunia.p = ruas.reduce((a, r) => a + r(), 0); };
    gsap.ticker.add(baca); if (!kepala) return; return () => gsap.ticker.remove(baca);
  });
  // banjir di depan layar pada babak kelima
  let ombak, muat = false; const naik = p => { const k = Math.max(0, 1 - Math.abs(p - 6) * 1.7); air.style.transform = `translateY(${(1 - k) * 105}%)`; air.style.visibility = k > 0 ? 'visible' : 'hidden'; if (diam) return; const perlu = Math.abs(p - 6) < .95; if (perlu && !ombak && !muat) { muat = true; import('./banjir.js').then(m => { ombak = m.banjir(air); }).catch(() => { /* lapisan airnya tetap berwarna */ }); } else if (Math.abs(p - 6) > 1.4 && ombak) { ombak.destroy(); ombak = null; muat = false; } };
  if (dunia) dunia.pendengar.add(naik);
  return () => { mm.revert(); bersih.forEach(f => f()); if (dunia) dunia.pendengar.delete(naik); ombak?.destroy(); };
}
