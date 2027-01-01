/** Setelan akses pengunjung. Kelas di <html> dipasang lebih dulu oleh index.html supaya tidak berkedip. */
import { useSyncExternalStore } from 'react';

const PENDEK = matchMedia('(max-height: 560px)');
/** Pin dan gulir mendatar butuh tinggi layar yang cukup. Kalau tidak cukup, bagiannya ditumpuk biasa. */
const bertumpuk = s => s.diam || s.teks > 130 || PENDEK.matches;
const KUNCI = 'salvia-situs', akar = document.documentElement, dengar = new Set();
let s = { teks: 100, kontras: akar.classList.contains('kontras'), diam: akar.classList.contains('diam') };
try { s = { ...s, teks: JSON.parse(localStorage.getItem(KUNCI) ?? '{}').teks ?? 100 }; } catch { /* penyimpanan ditutup: pakai bawaan */ }

const pasang = baru => { s = { ...s, ...baru }; s.tumpuk = bertumpuk(s); akar.style.fontSize = s.teks + '%'; akar.classList.toggle('kontras', s.kontras); akar.classList.toggle('diam', s.diam); akar.classList.toggle('tumpuk', s.tumpuk); dengar.forEach(f => f()); };
pasang({}); PENDEK.addEventListener('change', () => pasang({}));

export const setelan = () => s;
export function ubah(baru) {
  pasang(baru);
  try { localStorage.setItem(KUNCI, JSON.stringify({ teks: s.teks, kontras: s.kontras, diam: s.diam })); } catch { /* tidak apa-apa, berlaku sampai halaman ditutup */ }
}
export const useSetelan = () => useSyncExternalStore(f => (dengar.add(f), () => dengar.delete(f)), setelan);
