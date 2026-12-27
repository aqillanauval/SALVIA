"""Mengolah kampus mentah: memasang pohon Blender dan membuat versi ringan untuk benda yang berulang.
blender -b --factory-startup -P olah_kampus.py -- <kampus mentah.rwb> <hasil.rwb>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rwb import *
from motor import kampus as ganti_motor
KERJA = os.path.join(AKAR, 'Alat', 'blender', 'kerja')


def ambil(S, j):
    A = S.ambil; return (A(j['p'], j['nv'] * 3, 'f4').reshape(-1, 3)[:, [0, 2, 1]], A(j['n'], j['nv'] * 4, 'i1').reshape(-1, 4)[:, [0, 2, 1]] / 127., A(j['c'], j['nv'] * 4, 'u1').reshape(-1, 4) / 255., A(j['u'], j['nv'] * 2, 'f4').reshape(-1, 2), A(j['i'], j['ni'], 'u4').reshape(-1, 3)[:, [0, 2, 1]].astype('i4'))


def padat(p, n, c, u, t):
    k, b = np.unique(t, return_inverse=True); return p[k], n[k], c[k], u[k], b.reshape(-1, 3)


def salin_ke(S, j, H, nama, **o):
    sub, B = [], S.d['bahan']
    for k in range(0, len(j['sub']), 3): sub.append((H.bahan(**B[j['sub'][k]]), j['sub'][k + 1], j['sub'][k + 2]))
    return H.jala(nama, *ambil(S, j), sub, **o)


def utama(mentah, hasil):
    S = Berkas.baca(mentah); bersih(); H = Berkas('kampus'); J = {j['nama']: j for j in S.d['jala']}; lod = {}
    for k in ('tempat', 'pintu'): H.d[k] = S.d[k]
    for j in S.d['jala']:
        if not j['nama'].startswith('s_'): salin_ke(S, j, H, j['nama'], **{k: v for k, v in j.items() if k in ('tanpaBayang', 'tabrak', 'induk', 'letak')})
    # jendela: dekat = kaca + kusen utuh, sedang = kusen sisi depan saja, jauh = kaca saja
    for w in ('jd', 'jk'):
        a, b = ambil(S, J[f's_{w}_0']), ambil(S, J['s_jd_1']) if w == 'jd' else None; bk = H.bahan(**S.d['bahan'][J[f's_{w}_0']['sub'][0]]); arah = a[1].mean(0); sb = np.argmax(np.abs(arah))
        def gab(kusen, nm):
            p, n, c, u, t = a; sub = [(bk, 0, t.size)]
            if kusen is not None: q = kusen; t = np.concatenate([t, q[4] + len(p)]); sub.append((H.bahan(**S.d['bahan'][J['s_jd_1']['sub'][0]]), a[4].size, q[4].size)); p, n, c, u = (np.concatenate([x, y]) for x, y in zip((p, n, c, u), q[:4]))
            H.jala(nm, p, n, c, u, t, sub, satuan=True)
        if b is not None:
            nt = b[1][b[4]].mean(1); dp = padat(*b[:4], b[4][nt[:, sb] * np.sign(arah[sb]) > .8]); gab(b, 's_jd_0'); gab(dp, 's_jd_1'); gab(None, 's_jd_2'); lod['jd'] = [55, 190, 800]
        else: gab(None, 's_jk_0'); lod['jk'] = [700]
    # pohon dari pohon.rwb
    P = Berkas.baca(os.path.join(KERJA, 'pohon.rwb'))
    for j in P.d['jala']:
        d, k = j['nama'].rsplit('_', 1); salin_ke(P, j, H, d + '_' + {'1': '0', '0': '1', '2': '2'}[k], satuan=True); lod[d[2:]] = [36, 125, 4000]
    # benda lain: versi ringan dengan Decimate
    jarak = dict(motor=(22, 70, 190), mobil=(40, 130, 420), lampu=(60, 160, 420), pagar=(45, 130, 420), semak=(26, 80, 240), pot=(26, 80, 200), pagarhijau=(26, 80, 260), semakkuning=(26, 80, 240), bunga=(18, 50, 130), lentera=(40, 200), rumah=(150, 4000), rumahabu=(150, 4000), tandon=(120, 600), ac=(60, 160))
    for nama, j in J.items():
        if not nama.startswith('s_') or nama.startswith(('s_p-', 's_jd', 's_jk')): continue
        d = nama[2:-2]; r = jarak.get(d, (200,)); salin_ke(S, j, H, f's_{d}_0', satuan=True); lod[d] = list(r)
        for k in range(1, len(r)):
            o = ke_blender(S, nama); w = o.modifiers.new('las', 'WELD'); w.merge_threshold = .004; m = o.modifiers.new('ringan', 'DECIMATE'); m.ratio = (.36, .11)[k - 1] if len(r) == 3 else .35; m.use_collapse_triangulate = True; x = H.dari_objek(f's_{d}_{k}', [o], satuan=True); print(d, k, j['ni'] // 3, '->', x['ni'] // 3)
            bpy.data.objects.remove(o)
    # letak benda; warna rata-rata pohon dinormalkan supaya tidak melewati batas
    H.d['salin'] = []
    for s in S.d['salin']:
        F = S.ambil(s['o'], s['n'] * 10, 'f4').reshape(-1, 10).copy()
        if s['j'].startswith('p-'): F[:, 7:10] /= 1.36
        H.d['salin'].append({**s, 'o': H.tulis(F)})
    H.d['tabrak'] = [{**t, 'p': H.tulis(S.ambil(t['p'], t['nv'] * 3, 'f4')), 'i': H.tulis(S.ambil(t['i'], t['ni'], 'u4'))} for t in S.d['tabrak']]
    H.d['lod'] = [{'j': k, 'r': v} for k, v in lod.items()]; ganti_motor(H); H.simpan(hasil)


utama(*sys.argv[sys.argv.index('--') + 1:][:2])
