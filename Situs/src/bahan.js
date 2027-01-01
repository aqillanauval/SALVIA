/** Bahan model game: warna ada di simpul (sRGB) dan alfanya menyimpan kuat nyala, lihat alat/rwb.mjs. */
import * as THREE from 'three';

export const nyala = { value: 1 }; // dikecilkan saat listrik padam
export const waktu = { value: 0 };
export const jendela = { value: 0 }; // bagian jendela yang lampunya menyala, 0 sampai 1
export const pantul = { value: new THREE.Color() }; // warna langit yang terpantul di kaca

function sisip(s) {
  s.uniforms.uNyala = nyala;
  s.fragmentShader = s.fragmentShader
    .replace('#include <common>', '#include <common>\nuniform float uNyala;')
    .replace('#include <color_fragment>', 'vec3 wS = vColor.rgb; diffuseColor.rgb *= mix(wS / 12.92, pow((wS + .055) / 1.055, vec3(2.4)), step(.04045, wS));')
    .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance += diffuseColor.rgb * vColor.a * 3.98 * uNyala;');
}

/** Kaca gedung asli. Alfa warna simpul = undian tiap jendela: makin besar `jendela`, makin banyak yang menyala. */
function kaca(s) {
  sisip(s); s.uniforms.uJendela = jendela; s.uniforms.uPantul = pantul;
  s.fragmentShader = s.fragmentShader.replace('uniform float uNyala;', 'uniform float uNyala, uJendela; uniform vec3 uPantul;')
    .replace('totalEmissiveRadiance += diffuseColor.rgb * vColor.a * 3.98 * uNyala;', `float lampu = smoothstep(vColor.a, vColor.a + .05, uJendela * 1.05) * step(.001, uJendela);
      totalEmissiveRadiance += mix(vec3(1., .56, .2), vec3(1., .78, .45), fract(vColor.a * 7.)) * lampu * 1.15 + uPantul * (.16 + .7 * pow(1. - abs(dot(normal, normalize(vViewPosition))), 2.)) * (1. - lampu);`);
}

/** Permukaan banjir bergelombang di ruang dunia, jadi tidak bergantung pada skala jalanya. */
function ombak(s) {
  sisip(s); s.uniforms.uWaktu = waktu;
  s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uWaktu;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvec3 wA = (modelMatrix * vec4(transformed, 1.)).xyz; transformed.y += (sin(wA.x * 3.1 + uWaktu * 2.) + sin(wA.z * 4.3 - uWaktu * 1.6)) * .018 / length(modelMatrix[1].xyz);');
}

const jadi = new Map();
/** Pasang shader ke semua jala dan kembalikan bagian khusus menurut nama bahannya (gelombang, air, lampu). */
export function rias(akar, bayang = true) {
  const khusus = {};
  akar.traverse(o => {
    if (!o.isMesh) return;
    const m = o.material;
    if (!jadi.has(m)) { m.onBeforeCompile = { air: ombak, kaca }[m.name] ?? sisip; jadi.set(m, m); }
    const bening = m.name === 'bening';
    o.castShadow = bayang && !bening; o.receiveShadow = bayang && !bening;
    if (bening) { m.roughness = .08; m.depthWrite = false; }
    if (m.name === 'air') m.roughness = .18;
    if (/^(gelombang|air|lampu)$/.test(m.name)) khusus[m.name] = o;
  });
  return khusus;
}
