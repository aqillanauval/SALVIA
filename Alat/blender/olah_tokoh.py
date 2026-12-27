"""Meringankan tokoh: Decimate per bahan, lalu tiap sudut segitiga dipasang ke simpul ASLI terdekat, jadi warna, tulang, dan bentuk ekspresi tetap persis.
bl.sh olah_tokoh.py <folder mentah> <folder hasil> <id…>"""
from rwb import *
from mathutils.kdtree import KDTree
import sys
JENIS = {'kulit': .52, 'rambut': .60, 'kain': .40}


def pisah(n, T):
    """Geseran per potongan yang tidak tersambung, supaya simpul badan tidak pernah dipasangkan ke lengan yang kebetulan menempel di sampingnya."""
    L = np.arange(n); e = np.concatenate([T[:, [0, 1]], T[:, [1, 2]]])
    while True:
        m = np.minimum(L[e[:, 0]], L[e[:, 1]]); B = L.copy(); np.minimum.at(B, L[e[:, 0]], m); np.minimum.at(B, L[e[:, 1]], m); B = B[B]
        if (B == L).all(): break
        L = B
    k = np.unique(L, return_inverse=True)[1].ravel(); return np.stack([k % 32, k // 32 % 32, k // 1024], 1) * 3.


def ringan(P, N, U, W, I, rasio, minimal=60):
    """Segitiga baru (indeks ke simpul asli) dengan jumlah kira-kira rasio x semula."""
    if len(I) <= minimal: return I
    pk = np.unique(I); kunci = np.concatenate([np.round(P[pk] * 20000), W[pk]], 1).astype('i8'); _, satu, balik = np.unique(kunci, axis=0, return_index=True, return_inverse=True); balik = balik.ravel(); peta = np.zeros(len(P), 'i8'); peta[pk] = balik; T = peta[I]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    G = P[pk[satu]] + pisah(len(satu), T)
    m = bpy.data.meshes.new('t'); m.from_pydata(G.tolist(), [], T.tolist()); o = bpy.data.objects.new('t', m); bpy.context.scene.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = max(rasio, minimal / len(I)); d.use_collapse_triangulate = True
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); e.calc_loop_triangles(); V = [(tuple(v.co), v.normal.copy()) for v in e.vertices]; H = np.array([t.vertices for t in e.loop_triangles], 'i8').reshape(-1, 3); m.update(); n0 = [v.normal.copy() for v in m.vertices]; bpy.data.objects.remove(o)
    k = KDTree(len(satu)); [k.insert(p, i) for i, p in enumerate(G.tolist())]; k.balance(); dekat = np.array([min(k.find_n(v, 6), key=lambda x: x[2] - .02 * n.dot(n0[x[1]]))[1] for v, n in V], 'i8');  # arah ikut dinilai: dua kaki celana yang bersentuhan tidak tertukar
    H = dekat[H]; H = H[(H[:, 0] != H[:, 1]) & (H[:, 1] != H[:, 2]) & (H[:, 0] != H[:, 2])]
    # tiap tempat bisa punya beberapa simpul kembar (lipatan warna/uv): pilih yang arah dan uv-nya paling cocok
    urut = np.argsort(balik, kind='stable'); awal = np.searchsorted(balik[urut], np.arange(len(satu))); jml = np.bincount(balik, minlength=len(satu)); Q = P[pk[satu]]; fn = np.cross(Q[H[:, 1]] - Q[H[:, 0]], Q[H[:, 2]] - Q[H[:, 0]]); fn /= np.maximum(np.linalg.norm(fn, axis=1, keepdims=True), 1e-12); s = np.sign((N[pk[satu]][H[:, 0]] * fn).sum(1).sum()) or 1; hasil = np.empty_like(H); u0 = None
    for c in range(3):
        nilai = np.full(len(H), 1e9); pilih = np.zeros(len(H), 'i8')
        for a in range(6):
            ada = a < jml[H[:, c]]; q = pk[urut[np.minimum(awal[H[:, c]] + a, len(urut) - 1)]]; f = -(N[q] * fn * s).sum(1) + (0 if u0 is None else np.minimum(np.abs(U[q] - u0).sum(1) * 6, 4)); f = np.where(ada, f, 1e9); b = f < nilai; nilai[b] = f[b]; pilih[b] = q[b]
        hasil[:, c] = pilih; u0 = U[pilih] if u0 is None else u0
    return hasil


def olah(mentah, hasil, id):
    S = Berkas.baca(os.path.join(mentah, f'tokoh_{id}.rwb')); B = Berkas(''); B.d = {**S.d, 'jala': []}
    def salin(j, nama, faktor, bentuk=True):
        P, N, U = S.ambil(j['p'], j['nv'] * 3, 'f4').reshape(-1, 3), S.ambil(j['n'], j['nv'] * 4, 'i1').reshape(-1, 4)[:, :3] / 127., S.ambil(j['u'], j['nv'] * 2, 'f4').reshape(-1, 2); W = np.concatenate([S.ambil(j[x], j['nv'] * 4, 'u1').reshape(-1, 4) if j.get(x) else np.zeros((j['nv'], 4), 'u1') for x in 'bw'], 1); I = S.ambil(j['i'], j['ni'], 'u4').reshape(-1, 3).astype('i8'); T, sub, a = [], [], 0
        for k in range(0, len(j['sub']), 3):
            b, m, n = j['sub'][k:k + 3]; t = ringan(P, N, U, W, I[m // 3:(m + n) // 3], min(1, JENIS.get(S.d['bahan'][b]['jenis'], .45) * faktor))
            if len(t): sub += [b, a, t.size]; a += t.size; T.append(t)
        T = np.concatenate(T); pk, T2 = np.unique(T, return_inverse=True); r = {x: v for x, v in j.items() if x not in ('p', 'n', 'c', 'u', 'i', 'u1', 't', 'b', 'w', 'bentuk', 'l')}; r.update(nama=nama, nv=len(pk), ni=int(T.size), sub=sub, i=B.tulis(T2.ravel().astype('u4')))
        for x, w, t in (('p', 3, 'f4'), ('n', 4, 'i1'), ('c', 4, 'u1'), ('u', 2, 'f4'), ('u1', 2, 'f4'), ('t', 4, 'i1'), ('b', 4, 'u1'), ('w', 4, 'u1')):
            if x in j and (x == 'p' or j[x]): r[x] = B.tulis(S.ambil(j[x], j['nv'] * w, t).reshape(-1, w)[pk])
        if bentuk and j.get('bentuk'): r['bentuk'] = [{'nama': f['nama'], **{x: B.tulis(S.ambil(f[x], j['nv'] * 3, 'f4').reshape(-1, 3)[pk]) for x in ('p', 'n')}} for f in j['bentuk']]
        B.d['jala'].append(r); return j['ni'] // 3, r['ni'] // 3
    c = {}
    utama = len(S.d['tokoh']['pose']) > 1; f = 1 if utama else .7
    for j in S.d['jala']:
        if j['nama'] == 'jauh': c['sedang'] = salin(j, 'sedang', .62); c['jauh'] = salin(j, 'jauh', .17)
        else: c[j['nama']] = salin(j, j['nama'], f)
    B.simpan(os.path.join(hasil, f'tokoh_{id}.rwb')); print(id, {k: v for k, v in c.items() if 'tangan' not in k}, 'tangan', c.get('tanganKi_rileks'), flush=True)


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]; bersih(); [olah(a[0], a[1], i) for i in a[2:]]
