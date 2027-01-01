import test from 'node:test';
import assert from 'node:assert/strict';
import { KANAL, PENERIMA, RUTE, TAHAP, TEMPAT, braille, kabar, menitAman, panjangRamp, tertutup } from '../src/isi.js';

test('peringatan: listrik padam mematikan kanal yang butuh listrik', () => {
  const semua = KANAL.map(k => k.id), listrik = KANAL.filter(k => k.listrik).map(k => k.id);
  for (const o of PENERIMA) {
    assert.ok(kabar(o, semua, false).length, `${o.id} harus bisa dikabari`);
    assert.ok(kabar(o, semua, true).length, `${o.id} harus tetap bisa dikabari saat listrik padam`);
    assert.ok(kabar(o, semua, true).every(k => !listrik.includes(k)));
    assert.deepEqual(kabar(o, [], false), []);
  }
});

test('banjir: kering di awal, tertutup semua di puncak, dan tidak pernah surut di tengah', () => {
  assert.deepEqual(tertutup(1, false), []);
  assert.equal(tertutup(4, false).length, Object.keys(RUTE).length);
  assert.ok(tertutup(2, true).length < tertutup(2, false).length, 'membersihkan selokan harus membuka jalan');
  for (const bersih of [true, false]) for (let t = 2; t <= TAHAP.length; t++) assert.ok(tertutup(t - 1, bersih).every(k => tertutup(t, bersih).includes(k)));
});

test('braille, ramp, dan batas bising memakai angka yang benar', () => {
  assert.deepEqual(braille('SaL').map(h => h.titik), [[2, 3, 4], [1], [1, 2, 3]]);
  assert.equal(panjangRamp(15), 180); // 1 banding 12
  assert.equal(menitAman(85), 480); assert.equal(menitAman(94), 60); // NIOSH: naik 3 dB, waktunya separuh
});

test('setiap tempat di maket punya sudut kamera dan kisahnya', () => {
  for (const t of TEMPAT) assert.ok(t.nama && t.isi && t.di.length === 2 && t.jarak > 0, t.id);
});
