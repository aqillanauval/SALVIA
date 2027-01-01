import { useRef } from 'react';

/** Seret mendatar untuk memutar kamera mengelilingi pulau. Menyeret ke atas dan ke bawah tetap menggulir halaman. */
export function usePutar(dunia) {
  const x = useRef(null), lepas = e => { x.current = null; e.currentTarget.classList.remove('diseret'); };
  return dunia ? {
    onPointerDown: e => { if (e.button || e.target.closest('button,a,input,label,.lembar p,.lembar h2')) return; x.current = e.clientX; e.currentTarget.setPointerCapture(e.pointerId); e.currentTarget.classList.add('diseret'); },
    onPointerMove: e => { if (x.current === null) return; dunia.seret((e.clientX - x.current) / innerWidth); x.current = e.clientX; }, onPointerUp: lepas, onPointerCancel: lepas,
  } : {};
}
