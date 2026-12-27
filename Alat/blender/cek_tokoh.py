"""Menggerakkan tokoh ke pose ekstrem lalu menghitung segitiga yang tertarik (baju ikut tangan, kulit robek).
bl.sh cek_tokoh.py <folder .rwb> <id…>   → lulus bila tidak ada segitiga tertarik jauh"""
from rwb import *
import sys


def E(x, y=0, z=0):
    x, y, z = np.radians((x, y, z)); c, s = np.cos, np.sin
    X = np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]]); Y = np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]]); Z = np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]]); return Y @ X @ Z


# nomor tulang: 1 pinggul 2 badan 3 dada 4 kepala 5/8 lengan 6/9 hasta 7/10 tangan 11/14 paha 12/15 betis 13/16 kaki
POSE = {'angkat': {5: E(-146, 0, -17), 6: E(-48), 8: E(-146, 0, 17), 9: E(-48)}, 'samping': {5: E(0, 0, -85), 8: E(0, 0, 85)}, 'depan': {5: E(-90), 8: E(-90)}, 'siku': {5: E(-30), 6: E(-115), 8: E(-30), 9: E(-115)}, 'belakang': {5: E(40), 8: E(40)},
        'duduk': {11: E(-88), 12: E(88), 14: E(-88), 15: E(88)}, 'langkah': {11: E(-35), 14: E(30), 15: E(40)}, 'tunduk': {2: E(22), 3: E(14), 4: E(30, 40)}}


def pose(P, b, w, tulang, q):
    G, L = [], []
    for i, t in enumerate(tulang):
        r, p = q.get(i, np.eye(3)), np.array(t['p'], float); a = t['induk']
        if a >= 0: R0, t0, d0 = G[a]; G.append((R0 @ r, t0 + R0 @ p, d0 + p))
        else: G.append((r, p, p))
    w = w / np.maximum(w.sum(1, keepdims=True), 1); H = np.zeros_like(P)
    for i, (R, t, d) in enumerate(G):
        k = ((b == i) * w).sum(1)
        if k.any(): H += k[:, None] * ((P - d) @ R.T + t)
    return H


def periksa(S, j):
    P = S.ambil(j['p'], j['nv'] * 3, 'f4').reshape(-1, 3).astype(float); b = S.ambil(j['b'], j['nv'] * 4, 'u1').reshape(-1, 4); w = S.ambil(j['w'], j['nv'] * 4, 'u1').reshape(-1, 4).astype(float); T = S.ambil(j['i'], j['ni'], 'u4').reshape(-1, 3)
    ed = lambda X: np.stack([np.linalg.norm(X[T[:, a]] - X[T[:, c]], axis=1) for a, c in ((0, 1), (1, 2), (2, 0))], 1).max(1); e0 = ed(P); r = {}
    for n, q in POSE.items():
        e = ed(pose(P, b, w, S.d['tulang'], q)); buruk = (e > e0 + .045) & (e > e0 * 2.2); r[n] = int(buruk.sum())
    return len(T), r


if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]; jumlah = 0
    for id in a[1:]:
        S = Berkas.baca(os.path.join(a[0], f'tokoh_{id}.rwb'))
        for j in S.d['jala']:
            if j.get('b') and j['nama'] != 'kepala': n, r = periksa(S, j); jumlah += sum(r.values()); print(f"{id:7}{j['nama']:7}{n:7}", {k: v for k, v in r.items() if v}, flush=True)
    print('SEGITIGA TERTARIK', jumlah)
