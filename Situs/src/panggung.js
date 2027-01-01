/** Penghubung halaman dan dunia 3D: satu kanvas, satu penggerak gulir. */
import { createContext } from 'react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import Lenis from 'lenis';

gsap.registerPlugin(ScrollTrigger);
ScrollTrigger.config({ ignoreMobileResize: true });
export { gsap, ScrollTrigger };
export const Dunia3D = createContext(null);

/** Lenis digerakkan gsap.ticker supaya gulir, ScrollTrigger, dan 3D berada di bingkai yang sama. */
export let lenis = null;
export function nyalakanGulir() {
  lenis = new Lenis({ lerp: .11, anchors: true, prevent: n => n.closest?.('[data-gulir-sendiri]') }); const naik = t => lenis.raf(t * 1000);
  lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(naik); gsap.ticker.lagSmoothing(0);
  return () => { gsap.ticker.remove(naik); lenis.destroy(); lenis = null; };
}
export function keBagian(id) { const e = document.getElementById(id); if (lenis) lenis.scrollTo(e, { duration: 1.6 }); else e?.scrollIntoView(); }
