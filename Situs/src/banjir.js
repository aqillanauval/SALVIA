/** Permukaan air dari Vanta.js. Dimuat hanya saat babak banjir dekat dan dibuang sesudahnya. */
import { AmbientLight, BufferGeometry, DoubleSide, DynamicDrawUsage, Mesh, MeshPhongMaterial, PerspectiveCamera, PointLight, Scene, Vector3, WebGLRenderer } from 'three';
import WAVES from 'vanta/dist/vanta.waves.min';

// hanya yang dipakai Vanta, supaya sisa three.js tidak ikut terbawa
const THREE = { AmbientLight, BufferGeometry, DoubleSide, DynamicDrawUsage, Mesh, MeshPhongMaterial, PerspectiveCamera, PointLight, Scene, Vector3, WebGLRenderer };

export function banjir(el) {
  const v = (WAVES.default ?? WAVES)({ el, THREE, mouseControls: true, touchControls: false, gyroControls: false, minHeight: 120, minWidth: 200, color: 0x2f73a6, shininess: 70, waveHeight: 26, waveSpeed: .8, backgroundAlpha: 0 });
  // Vanta dibuat untuk three lama: cahayanya kini meredup menurut jarak, dan kameranya menunduk sampai cakrawala hilang
  for (const c of v.scene.children) if (c.isPointLight) { c.decay = 0; c.intensity = 3; c.position.set(260, 160, 60); } else if (c.isAmbientLight) c.intensity = 1.5;
  const [x, y, z] = [240, 44, 390]; v.cameraPosition.set(x, y, z); v.camera.position.set(x, y, z); v.cameraTarget.set(140, 30, 190); Object.assign(v.camera, { ox: x, oy: y, oz: z, tx: x, ty: y, tz: z });
  return v;
}
