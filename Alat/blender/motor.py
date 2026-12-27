"""Sepeda motor SALVIA: lima bentuk dasar dan belasan paket modifikasi, dijiplak dari foto samping berkisi 10 cm.

Satuan di berkas ini sentimeter: X dari poros roda belakang ke depan, Y ke kiri pengendara, Z dari tanah.
Di denah Blender motor menghadap -y (sama dengan motor lama), titik nol di tengah kedua poros.
D = tingkat rincian: 0 dekat, 1 sedang, 2 jauh. Tidak ada lambang atau nama merek; kata di bodi rekaan.
    motor.py intip            potret semua paket
    motor.py samping <paket>  potret samping untuk dibandingkan dengan foto berkisi
"""
import sys
from bangun import *
from mathutils.geometry import delaunay_2d_cdt


# ---------------------------------------------------------------- lengkung halus
def bobot(t, N, putar=False):
    """Bobot Catmull-Rom: nilai di posisi t (indeks pecahan) = bobot @ titik kendali."""
    t = np.atleast_1d(np.asarray(t, 'f8')); i = np.floor(t).astype(int); i = i if putar else np.clip(i, 0, max(N - 2, 0)); f = t - i; W = np.zeros((len(t), N)); k = np.arange(len(t))
    for j, w in ((-1, -.5 * f + f * f - .5 * f ** 3), (0, 1 - 2.5 * f * f + 1.5 * f ** 3), (1, .5 * f + 2 * f * f - 1.5 * f ** 3), (2, -.5 * f * f + .5 * f ** 3)):
        a = i + j
        if putar: np.add.at(W, (k, a % N), w); continue
        lo, hi = a < 0, a > N - 1; d = ~(lo | hi); np.add.at(W, (k[d], a[d]), w[d])
        for q, p0, p1 in ((lo, 0, min(1, N - 1)), (hi, N - 1, max(N - 2, 0))): np.add.at(W, (k[q], np.full(q.sum(), p0)), 2 * w[q]); np.add.at(W, (k[q], np.full(q.sum(), p1)), -w[q])
    return W


def kontur(C, n):
    """Poligon (X, Z) dihaluskan; titik berisi angka ketiga adalah sudut tajam. Hasil berlawanan jarum jam."""
    P = np.array([c[:2] for c in C], 'f8'); tj = [i for i, c in enumerate(C) if len(c) > 2]; N = len(P)
    if n < 2: K = P
    elif not tj: K = bobot(np.arange(N * n) / n, N, True) @ P
    else:
        K = []
        for a, b in zip(tj, tj[1:] + [tj[0] + N]):
            Q = P[[i % N for i in range(a, b + 1)]]; m = n if len(Q) > 2 else 1; K.append(bobot(np.arange((len(Q) - 1) * m) / m, len(Q)) @ Q)
        K = np.concatenate(K)
    x, z = K.T; return K if (x * np.roll(z, -1) - np.roll(x, -1) * z).sum() > 0 else K[::-1]


def susut(K, r):
    """Kontur digeser ke dalam sejauh r."""
    a, b = K - np.roll(K, 1, 0), np.roll(K, -1, 0) - K; na, nb = (np.stack([-v[:, 1], v[:, 0]], 1) / np.maximum(np.hypot(*v.T), 1e-6)[:, None] for v in (a, b)); n = na + nb; n /= np.maximum((n * n).sum(1, keepdims=True), .6); return K + 2 * n * r


def isi(K, g):
    """Segitiga di dalam kontur K; g = jarak titik bantu di tengah. Titik kontur tetap di urutan awal."""
    N = len(K); V = [Vector(p) for p in K]
    if g:
        lo, hi = K.min(0), K.max(0); a, b = K, np.roll(K, -1, 0); d = b - a
        for j, z in enumerate(np.arange(lo[1] + g * .5, hi[1], g * .87)):
            for x in np.arange(lo[0] + g * (.25 + .5 * (j % 2)), hi[0], g):
                p = np.array((x, z)); s = np.clip(((p - a) * d).sum(1) / np.maximum((d * d).sum(1), 1e-9), 0, 1); L = np.hypot(*(a + d * s[:, None] - p).T).min(); w = ((a[:, 1] > z) != (b[:, 1] > z)) & (x < d[:, 0] * (z - a[:, 1]) / np.where(d[:, 1] == 0, 1e-9, d[:, 1]) + a[:, 0])
                if w.sum() % 2 and L > g * .45: V.append(Vector(p))
    v, _, f, asal, *_ = delaunay_2d_cdt(V, [], [list(range(N))], 1, 1e-5); peta = {}; ex = []
    for i, o in enumerate(asal):
        if o and o[0] < N: peta[i] = o[0]
        else: peta[i] = N + len(ex); ex.append(tuple(v[i]))
    return np.concatenate([K, np.array(ex, 'f8').reshape(-1, 2)]), [tuple(peta[i] for i in q) for q in f]


def lebar(T):
    """Setengah lebar badan di tiap (X, Z): lempeng lentur (thin plate) melalui contoh [(X, Z, lebar)…]."""
    T = np.array(T, 'f8'); A, w = T[:, :2] / 50, T[:, 2]; phi = lambda a, b: (lambda q: q * np.log(q + 1e-12))(((a[:, None] - b[None]) ** 2).sum(-1)); N = len(A); M = np.zeros((N + 3, N + 3)); M[:N, :N] = phi(A, A) + np.eye(N) * 1e-6; M[:N, N:] = np.c_[np.ones(N), A]; M[N:, :N] = M[:N, N:].T
    k = np.linalg.lstsq(M, np.r_[w, 0, 0, 0], rcond=None)[0]; return lambda P: phi(np.asarray(P, 'f8') / 50, A) @ k[:N] + k[N] + np.asarray(P, 'f8') / 50 @ k[N + 1:]


# ---------------------------------------------------------------- alat bentuk
class Motor:
    def __init__(s, R, WB, D=0): s.R, s.WB, s.D, s.dx, s.dz, s.skala = R, WB, D, 0, 0, 1

    def taruh(s, P, F, m, cermin=False, halus=True):
        P = np.asarray(P, 'f8') + (s.dx, 0, s.dz)
        for k in ((1, -1) if cermin else (1,)): s.R.tambah(np.stack([P[:, 1] * k, s.WB / 2 - P[:, 0], P[:, 2]], 1) / 100 * s.skala, F if k > 0 else [f[::-1] for f in F], m, halus=halus)

    def panel(s, C, w, m, r=.8, t=2.2, g=6, n=4, sisi=0):
        """Lembar bodi samping bertepi membulat, dicerminkan. sisi = -1 kanan saja, 1 kiri saja."""
        K = kontur(C, (n, 2, 1)[s.D]); A = susut(K, r) if s.D < 2 else K; V, F = isi(A, (g, 0, 0)[s.D]); N = len(K); W = w(V); P = [np.c_[V[:, 0], -W, V[:, 1]]]; F = list(F); wk = w(K)
        for q, (B, d) in enumerate([(susut(K, r * .25), r * .3), (K, r), (K, t)][s.D:3] if s.D < 2 else []):
            a = 0 if q == 0 else len(V) + (q - 1) * N; b = len(V) + q * N; P.append(np.c_[B[:, 0], -(wk - d), B[:, 1]]); F += [(a + (i + 1) % N, a + i, b + i, b + (i + 1) % N) for i in range(N)]
        P = np.concatenate(P)
        if sisi <= 0: s.taruh(P, F, m)
        if sisi >= 0: s.taruh(P * (1, -1, 1), [f[::-1] for f in F], m)

    def stiker(s, C, w, m, naik=.32, n=4, sisi=0, g=4):
        """Garis hias yang mengikuti lengkung panel."""
        if s.D > 1: return
        V, F = isi(kontur(C, (n, 2)[s.D]), (g, 9)[s.D]); P = np.c_[V[:, 0], -w(V) - naik * (1, 2)[s.D], V[:, 1]]
        if sisi <= 0: s.taruh(P, F, m)
        if sisi >= 0: s.taruh(P * (1, -1, 1), [f[::-1] for f in F], m)

    def tulis(s, isi_, X, Z, t, w, m, a=0, miring=.2, huruf='ariblk.ttf', naik=.3, tebal=0, lap=0):
        """Kata di panel: di kedua sisi terbaca dari kiri ke kanan. tebal = garis luar; a = kemiringan (derajat, dilihat dari kanan)."""
        if s.D: return
        k = bpy.data.curves.new('t', 'FONT'); k.body = isi_; k.size = 1; k.resolution_u = 2; k.align_x = 'CENTER'; k.align_y = 'CENTER'; k.offset = tebal; k.font = bpy.data.fonts.load('C:/Windows/Fonts/' + huruf, check_existing=True); o = bpy.data.objects.new('t', k); bpy.context.scene.collection.objects.link(o)
        me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles(); G = np.array([v.co[:2] for v in me.vertices], 'f8') * t * 1.39; F = [tuple(q.vertices) for q in me.loop_triangles]; bpy.data.objects.remove(o); G[:, 0] += G[:, 1] * miring; c, q = math.cos(math.radians(a)), math.sin(math.radians(a))
        for k in (-1, 1): V = np.c_[X - k * G[:, 0] * c - G[:, 1] * q * (-k), Z + G[:, 0] * q * (-k) + G[:, 1] * c]; P = np.c_[V[:, 0], k * (w(V) + naik + lap), V[:, 1]]; n = np.cross(P[F[0][1]] - P[F[0][0]], P[F[0][2]] - P[F[0][0]]); s.taruh(P, F if n[1] * k > 0 else [f[::-1] for f in F], m, halus=False)

    def kulit(s, G, m, nu=3, nv=3, arah=(1, 0, .7), dalam=None, tebal=.5, sisi=False, m2=None, tutup=False):
        """Permukaan halus dari baris titik kendali (X, Y, Z); tiap baris mulai di garis tengah ke luar, lalu dicerminkan (sisi=True: potongan samping, dibuat dua buah). m2 = (kolom, bahan) untuk bagian di luar kolom itu; tutup = baris pertama ditutup."""
        G = np.array(G, 'f8')
        if s.D > 1 and G.shape[1] > 3: G = G[:, [0, 2, 4, 5] if G.shape[1] == 6 else [0, G.shape[1] // 2, -1]]
        if not sisi: G = np.concatenate([G[:, :0:-1] * (1, -1, 1), G], 1)
        r, c = G.shape[:2]; nu, nv = ((nu, nv), (max(1, nu // 2), max(1, nv // 2)), (1, 1))[s.D]; Wu, Wv = bobot(np.arange((r - 1) * nu + 1) / nu, r), bobot(np.arange((c - 1) * nv + 1) / nv, c); P = np.einsum('ar,rcd,bc->abd', Wu, G, Wv); a, b = P.shape[:2]
        L = Kulit(G, c // 2 if not sisi else 0, arah); F = [(i * b + j, (i + 1) * b + j, (i + 1) * b + j + 1, i * b + j + 1) for i in range(a - 1) for j in range(b - 1)]; F += [tuple(range(b))] if tutup else []; F = F if L.arah > 0 else [f[::-1] for f in F]; P_ = P.reshape(-1, 3)
        if m2: h = lambda f: abs((min(f) % b + .5) / nv - L.c0) > (m2[0] if s.D < 2 else 1); s.taruh(P_, [f for f in F if not h(f)], m); s.taruh(P_, [f for f in F if h(f)], m2[1])
        else: s.taruh(P_, F, m, sisi)
        if dalam and s.D < 2:
            U, V = np.meshgrid(np.arange(a) / nu, np.arange(b) / nv, indexing='ij'); Q = L.di(U.ravel(), V.ravel() - L.c0, -tebal); s.taruh(Q, [f[::-1] for f in F], dalam, sisi)
            if s.D == 0:
                tp = [i * b for i in range(a)][::-1] + list(range(b)) + [i * b + b - 1 for i in range(a)] + [(a - 1) * b + j for j in range(b)][::-1]; N = len(tp); E = [(i, (i + 1) % N, (i + 1) % N + N, i + N) for i in range(N)]; s.taruh(np.concatenate([P.reshape(-1, 3)[tp], Q[tp]]), E if L.arah > 0 else [f[::-1] for f in E], m, sisi)
        return L

    def tempel(s, L, C, m, naik=.25, n=4, g=.24, cermin=True):
        """Poligon (baris, kolom) ditempel di atas permukaan `kulit`: lampu, kisi angin, garis."""
        if s.D > 1: return
        V, F = isi(kontur(C, (n, 2)[s.D]), (g, .5)[s.D]); P = L.di(V[:, 0], V[:, 1], naik * (1, 2.4)[s.D]); f = F[0]; q = np.cross(P[f[1]] - P[f[0]], P[f[2]] - P[f[0]]); s.taruh(P, F if q @ L.normal(V[f[0]][0], V[f[0]][1]) > 0 else [f[::-1] for f in F], m, cermin)

    def sapu(s, T, S, m, n=10, e=2., k=3, cermin=False, tumpul=.35, tirus=0, puntir=0):
        """Benda sepanjang jalur T; S = (setengah lebar, setengah tinggi) di tiap titik. e = kelancipan (2 lonjong, 4 mengotak). tirus>0: lebih lebar di atas."""
        T = np.array(T, 'f8'); N = len(T); S = np.array([(q, q) if np.isscalar(q) else q for q in (S if isinstance(S, list) else [S] * N)], 'f8'); k = (k, 1, 1)[s.D]; n = (n, max(4, n // 2), 4)[s.D]
        if k > 1 and N > 2: W = bobot(np.arange((N - 1) * k + 1) / k, N); T, S = W @ T, np.maximum(W @ S, .05)
        N = len(T); d = np.gradient(T, axis=0) if N > 2 else np.repeat(T[1:] - T[:1], 2, 0); d /= np.linalg.norm(d, axis=1, keepdims=True); P = []; r0 = np.array((0, 1., 0)) if abs(d[:, 1]).max() < .8 else np.array((1., 0, 0)); a = np.arange(n) / n * 2 * PI + (PI / n if e > 2.5 or n == 4 else 0) + puntir; f = lambda v: np.sign(v) * np.abs(v) ** (2 / e); K = 1.35 if n == 4 else 1
        cy, cz = f(np.cos(a)) * K, f(np.sin(a)) * K
        def cincin(p, q, u): x = r0 - q * (r0 @ q); x /= np.linalg.norm(x); y = np.cross(q, x); y = y if y[2] > -1e-6 or abs(q[2]) > .95 else -y; return p + np.outer(cy * u[0] * (1 + tirus * cz), x) + np.outer(cz * u[1], y)
        B = [(T[i], d[i], S[i]) for i in range(N)]
        if tumpul and s.D == 0: B = [(T[0] - d[0] * S[0].min() * tumpul, d[0], S[0] * .62), *B, (T[-1] + d[-1] * S[-1].min() * tumpul, d[-1], S[-1] * .62)]
        P = np.concatenate([cincin(*b) for b in B]); M = len(B); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(M - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((M - 1) * n + j for j in range(n))]
        q = P[list(F[0])]; w = np.cross(q[1] - q[0], q[2] - q[0]); s.taruh(P, F if w @ (q.mean(0) - P[:n].mean(0)) > 0 else [f[::-1] for f in F], m, cermin)

    def bubut(s, prof, X, Z, m, n=24, y=0, cermin=False, a0=0):
        """Benda putar beroros melintang: prof [(jari-jari, Y)…]."""
        n = (n, max(8, n * 5 // 8), 12)[s.D]; a = np.arange(n) / n * 2 * PI + a0; P = np.array([(X + r * math.cos(q), y + v, Z + r * math.sin(q)) for r, v in prof for q in a]); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(prof) - 1) for j in range(n)]
        if .3 < prof[0][0] < 2.6: F.append(tuple(range(n))[::-1])
        if .3 < prof[-1][0] < 2.6: F.append(tuple((len(prof) - 1) * n + j for j in range(n)))
        s.taruh(P, F, m, cermin)

    def lempeng(s, C, y0, y1, m, n=3, halus=False):
        """Poligon (X, Z) setebal y0..y1."""
        K = kontur(C, (n, 2, 1)[s.D]); V, F = isi(K, 0); N = len(K); s.taruh(np.concatenate([np.c_[V[:, 0], np.full(len(V), min(y0, y1)), V[:, 1]], np.c_[V[:, 0], np.full(len(V), max(y0, y1)), V[:, 1]]]), F + [tuple(i + len(V) for i in f[::-1]) for f in F] + [((i + 1) % N, i, i + len(V), (i + 1) % N + len(V)) for i in range(N)], m, halus=halus)


def proyektor(s, L, u, v, r, W, cermin=True):
    """Lampu bulat bercincin yang menghadap arah permukaan L."""
    if s.D > 1: return
    p, d = L.di(u, v)[0], L.normal(u, v); d = d + (.8, 0, 0); d /= np.linalg.norm(d); s.sapu([p - d * r, p + d * r * .30], r, W['perak'], 14, k=1, cermin=cermin, tumpul=.1); s.sapu([p, p + d * r * .42], [r * .78, r * .7], W['mata'], 14, k=1, cermin=cermin, tumpul=.2)


class Kulit:
    def __init__(s, G, c0, arah): s.G, s.c0, s.arah = G, c0, 1; r, c = G.shape[:2]; s.arah = 1 if s.normal((r - 1) / 2, c - 1 - c0 - .5 if c0 == 0 else 0) @ np.array(arah) > 0 else -1

    def di(s, u, v, naik=0): u, v = np.atleast_1d(u), np.atleast_1d(v) + s.c0; f = lambda a, b: np.einsum('ar,rcd,ac->ad', bobot(a, s.G.shape[0]), s.G, bobot(b, s.G.shape[1])); P = f(u, v); e = .02; n = np.cross(f(u + e, v) - f(u - e, v), f(u, v + e) - f(u, v - e)); return P + naik * s.arah * n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)

    def normal(s, u, v): return (s.di(u, v, 1) - s.di(u, v))[0]


# ---------------------------------------------------------------- bagian yang dipakai bersama
def warna_motor(**w):  # semua bahan dua sisi: lembar bodi tipis dan sisi dalamnya terlihat dari depan
    b = lambda n, *a: bahan('mt_' + n, *a, dua=True); c = lambda h, k=.16, l=0: b(f'cat{h}_{k}_{l}', h, k, l)
    M = dict(ban=b('ban', '#17181a', .82), doff=b('doff', '#1c1e21', .56), hitam=b('hitam', '#0b0c0f', .1), jok=b('jok', '#141517', .66), karet=b('karet', '#101113', .8), besi=b('besi', '#3c4046', .42, .55), perak=b('perak', '#b4b9bf', .3, .8), krom=b('krom', '#dfe3e6', .1, .95), cakram=b('cakram', '#9da2a8', .28, .9),
             lensa=b('lensa', '#b9c6ce', .06, .55), mata=b('mata', '#f4f8ff', .05), merah=b('merah', '#a50e16', .12), jingga=b('jingga', '#ef8a1c', .15), cermin=b('cermin', '#aebbc4', .04, .9), titan=b('titan', '#a99c8c', .28, .85), putih=b('putih', '#f2f2ef', .3), emas=b('emas', '#c79a3a', .3, .75), kabel=b('kabel', '#0d0e10', .6), kaca=b('asap', '#20262b', .05, .2), mesin=b('mesin', '#7d8288', .45, .6), sadel=b('sadel', '#6b3f28', .6), layar=b('layar', '#0f2a33', .08), plat=b('plat', '#f3f4f2', .45), tinta=b('tinta', '#101215', .5))
    M |= dict(cat=c(w['cat']), cat2=c(w.get('cat2', '#101215')), stiker=c(w.get('stiker', '#d8dbde'), .3), stiker2=c(w.get('stiker2', '#b5121c'), .3), velg=c(w.get('velg', '#17181b'), .32, .35), aksen=c(w.get('aksen', '#2f7fd0'), .25, .5)); q = hexa(w.get('velg', '#17181b')); M['velgjauh'] = b('velgjauh' + w.get('velg', ''), tuple(.42 * v + .006 for v in q), .5); return M


def roda(s, W, X, r, l, rim, gaya, cakram=0, tromol=0, putih=0, per=0):
    """Roda lengkap. l = lebar ban; rim = jari-jari pelek; gaya: p5, y5, p6, d5, kipas, jari. cakram = sisi (1 kiri, -1 kanan)."""
    h, v = r - rim, l / 2; Z = r
    if s.D > 1: s.bubut([(rim, .8 * v), (r - .3, .55 * v), (r - .3, -.55 * v), (rim, -.8 * v)], X, Z, W['ban']); s.bubut([(.2, .5 * v), (rim * .5, .35 * v), (rim, .7 * v)], X, Z, W['velgjauh'], cermin=True); return
    s.bubut([(rim - .3, .80 * v), (rim + .22 * h, .97 * v), (rim + .5 * h, v), (r - .3 * h, .86 * v), (r - .07 * h, .48 * v), (r, 0), (r - .07 * h, -.48 * v), (r - .3 * h, -.86 * v), (rim + .5 * h, -v), (rim + .22 * h, -.97 * v), (rim - .3, -.80 * v)] if s.D == 0 else [(rim - .3, .8 * v), (r - .35 * h, .95 * v), (r, .2 * v), (r, -.2 * v), (r - .35 * h, -.95 * v), (rim - .3, -.8 * v)], X, Z, W['ban'], 28)
    if putih and s.D == 0: s.bubut([(rim + .12 * h, .97 * v), (rim + .55 * h, 1.04 * v)], X, Z, W['putih'], 28, cermin=True)
    m = W['velg']; p = [(rim - .1, .82 * v), (rim + .35, .90 * v), (rim - .9, .84 * v), (rim - 1.7, .5 * v), (rim - 2.1, 0)]; s.bubut((p + [(a, -b) for a, b in p[-2::-1]])[::-1] if s.D == 0 else [(rim, -.85 * v), (rim - 1.8, -.4 * v), (rim - 1.8, .4 * v), (rim, .85 * v)], X, Z, m, 28)
    def jeruji(a, r0, w0, t0, b, r1, w1, t1, y0=0, y1=0):
        P = []
        for q, rr, w, t, y in ((a, r0, w0, t0, y0), (b, r1, w1, t1, y1)):
            c, d = math.cos(q), math.sin(q); P += [(X + c * rr - d * e * w, y + f * t, Z + d * rr + c * e * w) for e, f in ((-.5, .3), (0, .5), (.5, .3), (.5, -.3), (0, -.5), (-.5, -.3))]
        s.taruh(P, [(i, i + 6, (i + 1) % 6 + 6, (i + 1) % 6) for i in range(6)], m)
    ro = rim - 1.6; T = 2 * PI
    if gaya == 'jari':
        s.bubut([(1.2, 4.2), (3.2, 3.6), (3.2, 2.6), (1.9, 2.2), (1.9, -2.2), (3.2, -2.6), (3.2, -3.6), (1.2, -4.2)], X, Z, W['krom'], 14); n = (28, 12)[s.D]
        for i in range(n):
            a = i / n * T; b = a + (.42 if i % 4 < 2 else -.42); y = 3.1 if i % 2 else -3.1; p, q = np.array((X + 3 * math.cos(b), y, Z + 3 * math.sin(b))), np.array((X + (rim - 1.4) * math.cos(a), y * .12, Z + (rim - 1.4) * math.sin(a))); d = (q - p) / np.linalg.norm(q - p); x = np.cross(d, (0, 1, 0)); x /= np.linalg.norm(x); z = np.cross(d, x); u = .13 if s.D == 0 else .2
            s.taruh([c + (x * math.cos(k) + z * math.sin(k)) * u for c in (p, q) for k in (0, 2.1, 4.2)], [(k, (k + 1) % 3, (k + 1) % 3 + 3, k + 3) for k in range(3)], W['krom'])
    else:
        s.bubut([(1.0, 4.6), (3.6, 3.8), (4.4, 2.2), (4.4, -2.2), (3.6, -3.8), (1.0, -4.6)], X, Z, m, 14)
        for i in range({'p5': 5, 'y5': 5, 'p6': 6, 'd5': 5, 'kipas': 12, 'p3': 3}[gaya]):
            n = {'p5': 5, 'y5': 5, 'p6': 6, 'd5': 5, 'kipas': 12, 'p3': 3}[gaya]; a = i / n * T + PI / 2
            if gaya == 'p5': jeruji(a, 3.6, 4.2, 3.4, a + .10, ro, 2.6, 2.6)
            if gaya == 'p6': jeruji(a, 3.6, 3.2, 3.2, a, ro, 2.4, 2.4)
            if gaya == 'p3': [jeruji(a + k * .28, 3.4, 2.4, 3, a + k * .20, ro, 1.7, 2.2) for k in (-1, 1)]
            if gaya == 'kipas': jeruji(a, 3.8, 1.9, 2.6, a + .12, ro, 1.5, 2.4)
            if gaya == 'd5': [jeruji(a + k * .22, 3.8, 1.7, 2.8, a + k * .17, ro, 1.5, 2.2) for k in (-1, 1)]
            if gaya == 'y5': jeruji(a, 3.4, 3.4, 3.2, a, ro * .56, 2.6, 2.6); [jeruji(a, ro * .53, 2., 2.5, a + k * .30, ro, 1.7, 2.2) for k in (-1, 1)]
    if cakram:
        y = cakram * (v * .82 + 1.6); c = W['cakram']; s.bubut([(6.8, .18), (11.5, .18)], X, Z, c, 28, y); s.bubut([(11.5, -.18), (6.8, -.18)], X, Z, c, 28, y); s.bubut([(3.2, .3 * cakram), (6.9, 0)][::cakram], X, Z, W['besi'], 12, y)
        if s.D == 0:
            for i in range(20):
                a = i / 20 * T; q = 8.2 + 1.9 * (i % 2); x, z = X + q * math.cos(a), Z + q * math.sin(a); P = [(x + .42 * math.cos(b), y + cakram * .24, z + .42 * math.sin(b)) for b in (0, PI / 2, PI, 1.5 * PI)]; s.taruh(P, [(3, 2, 1, 0) if cakram > 0 else (0, 1, 2, 3)], W['tinta'])
            a = 2.5 if per == 0 else per; x, z = X + 9.6 * math.cos(a), Z + 9.6 * math.sin(a); t = np.array((-math.sin(a), 0, math.cos(a))); p = np.array((x, y, z)); s.sapu([p - t * 3.6, p + t * 3.6], (2.1, 2.3), W['aksen'] if W.get('kaliper') else W['besi'], 8, 3.5); s.sapu([p - t * 1.6 + (0, cakram * 1.6, 0), p + t * 1.6 + (0, cakram * 1.6, 0)], (1.2, 1.5), W['perak'], 8)
    if tromol: s.bubut([(1.5, 6.2 * tromol), (6.2, 5.4 * tromol), (7.2, 4. * tromol), (7.2, 0)][::tromol], X, Z, W['mesin'], 18)
    s.bubut([(.9, v + 3.2), (.9, -v - 3.2)], X, Z, W['besi'], 8)


def pegas(s, W, a, b, r=2.6, m='aksen', y=0):
    """Sokbreker: tabung, per, dan dudukan."""
    if s.D > 1: return
    a, b = np.array((a[0], y, a[1]), 'f8'), np.array((b[0], y, b[1]), 'f8'); s.sapu([a, b], .9, W['besi'], 8); s.sapu([a + (b - a) * .55, b], 1.5, W['perak'], 8)
    if s.D: s.sapu([a + (b - a) * .1, a + (b - a) * .8], r * .85, W[m], 8); return
    n, k = 6, 7; d = b - a; q = d / np.linalg.norm(d); x = np.cross(q, (0, 1, 0)); x /= np.linalg.norm(x); z = np.cross(q, x); T = [a + d * (.10 + .68 * i / (n * k)) + (x * math.cos(i / k * 2 * PI) + z * math.sin(i / k * 2 * PI)) * r for i in range(n * k + 1)]; s.sapu(T, .44, W[m], 3, k=1, tumpul=0)
    s.sapu([a + d * .05, a + d * .1], r + .4, W['besi'], 10); s.sapu([a + d * .78, a + d * .84], r + .4, W['besi'], 10)


def garpu(s, W, atas, X, Z, y=6.4, r=1.5, m='doff', selongsong='perak'):
    """Garpu depan teleskopik."""
    if s.D > 1: return
    a, b = np.array((atas[0], y, atas[1]), 'f8'), np.array((X, y, Z), 'f8'); s.sapu([a, a + (b - a) * .62], r, W[selongsong], 8, k=1, cermin=True); s.sapu([a + (b - a) * .45, a + (b - a) * .9, b], [(r + .7, r + .7), (r + .5, r + .6), (r + .3, r + 1)], W[m], 8, k=1, cermin=True)


def setang(s, W, X, Z, y0=12, y1=33, spion='std', m='doff', naik=2, tuas='perak', ujung=0):
    """Setang: gagang, tuas rem, saklar, dan spion. X, Z = tengah gagang."""
    if s.D > 1:
        s.sapu([(X, -y1, Z), (X + 4, 0, Z - naik), (X, y1, Z)], 1.6, W['karet'], 4); return
    P = lambda t: (X + 5 - 5 * t, y0 + (y1 - y0) * t, Z - naik + naik * t); s.sapu([(X + 7, 0, Z - naik * 1.6), P(0), P(.38)], 1.25, W['besi'], 8, k=1, cermin=True); s.sapu([P(.42), P(.7), P(1)], [1.65, 1.75, 1.7], W['karet'], 10, k=1, cermin=True); s.sapu([P(1), P(1.05)], 1.9 if not ujung else 1.5, W['aksen' if ujung else 'besi'], 10, cermin=True); s.sapu([P(.25), P(.42)], [(2.4, 2.6), (2.1, 2.3)], W['doff'], 8, 3.5, cermin=True)
    if s.D == 0:
        a = np.array(P(.3)); s.sapu([a + (3.2, 0, 0), a + (5.6, 4, -.6), a + (5.2, 10, -1.2), a + (4.2, (y1 - y0) * .72, -1.4)], [(.9, .7), (.7, .5), (.65, .45), (.8, .6)], W[tuas], 6, k=2, cermin=True); s.sapu([a + (1.5, 0, .5), a + (3.8, .4, 0)], (1.6, 1.4), W['doff'], 6, 3, cermin=True)
        s.sapu([(X + 6, 8, Z - 3), (X + 11, 7, Z - 6), (X + 9, 5, Z - 16)], .35, W['kabel'], 5, cermin=True)
    if not spion: return
    kiri = spion.endswith('1'); j = spion.rstrip('1'); a = np.array(P(.2)) + (1, 0, 1.6); b = a + ((-1, 4.5, 13) if j != 'krom' else (-3, 5, 15)); q = W['krom'] if j == 'krom' else W['doff']; s.sapu([a, (a + b) / 2 + (1.5, .3, 0), b], .5, q, 6, k=2, cermin=not kiri)
    rx, rz = {'std': (6.2, 4.4), 'krom': (5.2, 4.6), 'kotak': (5.6, 3.2)}[j]; c = b + (0, 2.4, 2.6); e = 2.6 if j != 'krom' else 2; n = (14, 8)[s.D]; t = np.arange(n) / n * 2 * PI; f = lambda v: np.sign(v) * np.abs(v) ** (2 / e)
    def lingkar(d, k): return [c + (d, rx * k * f(np.cos(u)), rz * k * f(np.sin(u)) + .12 * rx * k * f(np.cos(u))) for u in t]
    V = np.array(lingkar(-1.0, .96) + lingkar(-.8, 1.02) + lingkar(1.2, .86) + lingkar(2.4, .4)); F = [(i * n + (k + 1) % n, i * n + k, (i + 1) * n + k, (i + 1) * n + (k + 1) % n) for i in range(3) for k in range(n)]; F = [f[::-1] for f in F] + [tuple(3 * n + k for k in range(n))]; s.taruh(V, F, q, not kiri); s.taruh(np.array(lingkar(-1.05, .88)), [tuple(range(n))[::-1]], W['cermin'], not kiri)


def pelat(s, W, X, Z, a=12, depan=False, isi_='SALVIA', l=12.5, t=5.2):
    """Pelat nomor (tulisan rekaan) menghadap belakang atau depan."""
    if s.D > 1: return
    k = 1 if depan else -1; c, d = math.cos(math.radians(a)), math.sin(math.radians(a)); X -= 0 if depan else 1.6; q = lambda y, z, n: (X + k * n * c - z * d * (1 if not depan else 1), y, Z + z * c + n * d); s.taruh([q(-l, -t, 0), q(l, -t, 0), q(l, t, 0), q(-l, t, 0)], [(0, 1, 2, 3) if depan else (3, 2, 1, 0)], W['plat']); s.taruh([q(-l, -t, -.4), q(l, -t, -.4), q(l, t, -.4), q(-l, t, -.4)], [(3, 2, 1, 0) if depan else (0, 1, 2, 3)], W['doff'])
    if s.D: s.taruh([q(-l * .7, -t * .1, .1), q(l * .7, -t * .1, .1), q(l * .7, t * .4, .1), q(-l * .7, t * .4, .1)], [(0, 1, 2, 3) if depan else (3, 2, 1, 0)], W['tinta']); return
    o = bpy.data.curves.new('t', 'FONT'); o.body = isi_; o.resolution_u = 1; o.align_x = 'CENTER'; o.align_y = 'CENTER'; o.font = bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf', check_existing=True); o = bpy.data.objects.new('t', o); bpy.context.scene.collection.objects.link(o); me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles()
    G = np.array([v.co[:2] for v in me.vertices], 'f8') * 6.6; F = [tuple(f.vertices) for f in me.loop_triangles]; bpy.data.objects.remove(o); s.taruh([q(g[0] * k * (1 if depan else 1), g[1] + .5, .15) for g in G], F if not depan else F, W['tinta'], halus=False)


def standar(s, W, X, Z, tengah=True):
    if s.D: return
    if tengah: s.sapu([(X, 5, Z), (X - 4, 10, 1), (X - 8, 12, .8)], [1.1, 1., 1.3], W['doff'], 6, k=1, cermin=True); s.sapu([(X - 3, -9, 5), (X - 3, 9, 5)], .8, W['doff'], 6, k=1); s.sapu([(X - 8, 12, 1), (X - 13, 17, 4)], .7, W['doff'], 6, k=1)
    s.sapu([(X + 15, 11, Z + 8), (X + 2, 15.5, Z - 3), (X - 6, 16, Z - 4)], [.8, .7, .9], W['besi'], 6, k=1)


def mesin_cvt(s, W, X=0, Z=25, r=0, krom=0, y=0):
    """Mesin matik: tutup CVT di kiri, kipas di kanan, blok silinder ke depan. X, Z = poros roda belakang."""
    if s.D > 1: s.lempeng([(X - 7, Z - 5), (X + 34, Z - 6), (X + 42, Z + 6), (X + 30, Z + 10), (X - 4, Z + 7)], -11, 14, W['besi']); return
    m = W['krom' if krom else 'mesin' if s.D == 0 else 'besi']; C = [(X - 6.5, Z), (X - 3, Z + 6.4), (X + 8, Z + 6.8), (X + 24, Z + 8.6), (X + 34, Z + 8), (X + 38.5, Z + 1), (X + 34, Z - 7), (X + 22, Z - 7), (X + 6, Z - 6), (X - 4, Z - 5.4)]; w = lebar([(X - 7, Z, 14.5), (X + 10, Z, 16.5), (X + 28, Z, 17.5), (X + 39, Z, 15.5), (X + 15, Z + 8, 15.2), (X + 15, Z - 8, 15.2)]); s.panel(C, w, m, r=1.4, t=7, g=9, n=3, sisi=1)
    s.lempeng([(X - 3, Z - 5), (X + 34, Z - 6.5), (X + 44, Z - 3), (X + 44, Z + 7), (X + 34, Z + 9), (X + 4, Z + 6)], -9.5, 9.5, W['besi'], 2)
    if s.D == 0:
        for q, rr in ((X + 27.5, 5.6), (X + 7, 4.4)): s.bubut([(rr, 0), (rr - .3, .9), (rr - 1.3, 1.1), (rr - 1.8, .5), (1.6, .5), (1.1, 1.0)][::-1], q, Z + .6, W['aksen' if krom else 'mesin'], 18, 17.2)
        for i in range(6): s.sapu([(X + 13 + i * 1.8, 17.4, Z - 3.6), (X + 14.4 + i * 1.8, 17.4, Z + 4.6)], (.35, .35), m, 4, k=1, tumpul=0)
        s.sapu([(X + 26, 18.6, Z - 3.5), (X + 18, 19.6, Z - 7), (X + 9, 20, Z - 7.5)], [.8, .7, 1.], W['besi'], 6)  # engkol
    s.bubut([(7.6, 0), (7.4, -2.6), (6.2, -3.4), (1.5, -3.4)], X + 30, Z + 1.5, W['doff'], 18, -9.5)
    if s.D == 0:
        for i in range(9): a = i / 9 * 2 * PI; s.taruh([(X + 30 + q * math.cos(a + b), -13.05, Z + 1.5 + q * math.sin(a + b)) for q, b in ((2.2, 0), (5.6, -.2), (5.6, .16), (2.2, .3))], [(0, 1, 2, 3)], W['tinta'])
        for i in range(5): s.sapu([(X + 37.4 + i * 1.6, -10.3, Z + 1.6), (X + 37.4 + i * 1.6, 10.3, Z + 1.6)], (.45, 6), W['mesin'], 6, 4, k=1, tumpul=0)
        s.sapu([(X + 10, 6, Z + 12), (X + 26, 6, Z + 13.5), (X + 34, 3, Z + 12)], [(4.5, 4), (5.4, 4.6), (2.6, 2.6)], W['doff'], 8, 3)  # saringan udara


def knalpot(s, W, gaya, X=0, Z=25):
    """Knalpot di sisi kanan pengendara (Y negatif)."""
    y = -14.5; d = s.D
    if gaya == 'matik': s.sapu([(X + 24, y, Z - 9), (X + 16, y - .5, Z - 7), (X + 2, y - 1, Z - 2.5), (X - 14, y - 1.2, Z + 2.5), (X - 22, y - 1.2, Z + 5)], [(2.6, 3), (4.6, 5), (5.2, 6.2), (5, 6), (4.2, 5)], W['doff'], 12, 2.6); s.sapu([(X + 13, y - 5.4, Z - 4.5), (X, y - 6.4, Z - .5), (X - 13, y - 6.4, Z + 3.6)], [(.7, 3.4), (.8, 4.2), (.7, 3.6)], W['perak' if W.get('tameng_krom') else 'besi'], 8, 3); s.sapu([(X - 21, y - 1.2, Z + 6), (X - 25, y - 1.2, Z + 7.4)], 1.6, W['besi'], 8)
    if gaya == 'maxi': s.sapu([(X + 20, y - .5, Z - 7), (X + 10, y - 1, Z - 3.5), (X - 5, y - 1.6, Z + 4), (X - 22, y - 2, Z + 13), (X - 33, y - 2, Z + 19)], [(3, 3), (4.8, 5.6), (5.8, 7.4), (5.6, 7.2), (4.2, 5.2)], W['doff'], 12, 3); s.sapu([(X + 3, y - 7, Z + 1), (X - 12, y - 7.6, Z + 8.5), (X - 24, y - 7.4, Z + 15)], [(.6, 3), (.8, 4.4), (.6, 4)], W['hitam'], 8, 3); s.sapu([(X - 32, y - 2, Z + 19), (X - 35.5, y - 2, Z + 21)], [(3, 3.8), (2.6, 3.4)], W['besi'], 10, 3)
    if gaya == 'bebek': s.sapu([(X + 58, -7, Z - 3), (X + 50, -10, Z - 7), (X + 38, -12, Z - 7), (X + 27, y + 1, Z - 5)], 1.5, W['krom'], 8); s.sapu([(X + 30, y + .8, Z - 5.5), (X + 18, y, Z - 1), (X + 2, y - .8, Z + 6), (X - 14, y - 1.2, Z + 13)], [(1.8, 1.8), (3.6, 3.8), (4.4, 4.8), (4.2, 4.6)], W['krom'], 12); s.sapu([(X + 20, y - 3.6, Z - 1.4), (X + 6, y - 5, Z + 4.4), (X - 9, y - 5.4, Z + 11)], [(.5, 2.2), (.7, 3), (.5, 2.6)], W['doff'], 8, 3); s.sapu([(X - 14, y - 1.2, Z + 13), (X - 16.5, y - 1.2, Z + 14.2)], [(3.4, 3.8), (2.4, 2.6)], W['besi'], 10)
    if gaya in ('racing', 'racinghitam'):
        q = W['titan'] if gaya == 'racing' else W['doff']; s.sapu([(X + 42, -6, Z - 8), (X + 28, -11, Z - 11), (X + 17, y, Z - 9), (X + 12.6, y - .6, Z), (X + 13, y - .8, Z + 11), (X + 9, y - 1.2, Z + 18)], [1.6, 1.6, 1.7, 1.8, 2.0, 2.4], W['titan'], 10); a, b = np.array((X + 9.5, y - 1.2, Z + 17.4)), np.array((X - 16.5, y - 3, Z + 41)); s.sapu([a, a + (b - a) * .12, a + (b - a) * .92, b], [2.6, 4.3, 4.4, 3.5], q, 16, k=1)
        if d == 0: [s.sapu([a + (b - a) * t, a + (b - a) * (t + .025)], 4.65, W['krom' if gaya == 'racing' else 'besi'], 16, k=1, tumpul=0) for t in (.13, .88)]; s.sapu([a + (b - a) * .97, a + (b - a) * 1.05], 2.3, W['karet'], 12); s.sapu([a + (b - a) * .55 + (0, 2, -2.5), (X + 1, -7, Z + 14)], .9, W['besi'], 6)
    if gaya == 'vespa': s.sapu([(X + 34, -9, Z - 9), (X + 24, -12, Z - 10), (X + 14, y + 1, Z - 6)], 1.4, W['titan'], 8); s.sapu([(X + 17, y, Z - 5), (X + 6, y - .6, Z - 1), (X - 10, y - .8, Z + 2.5), (X - 17, y - .8, Z + 4)], [(2.6, 3), (4.6, 6), (4.6, 6.6), (3.6, 4.6)], W['besi'], 12, 2.6); w = lambda P: np.full(len(P), -y + 5.9); C = [(X + 14, Z - 5), (X + 9, Z + 3), (X - 11, Z + 9.6), (X - 17, Z + 8), (X - 15, Z - 1), (X - 5, Z - 5), (X + 8, Z - 8)]; s.panel(C, w, W['krom' if not W.get('gelap') else 'doff'], r=1.2, t=3, g=0, n=3, sisi=-1); d == 0 and [s.stiker([(X + 6, Z - 3.5 + i * 3), (X - 12, Z + 1 + i * 3), (X - 12, Z + 2.2 + i * 3), (X + 6, Z - 2.3 + i * 3)], w, W['tinta'], .1, n=1, sisi=-1) for i in range(3)]


def kemudi(s, W, X, Z, m='doff'):
    """Batang kemudi hitam supaya tidak tembus pandang di balik tameng."""
    if s.D < 2: s.sapu([(X, 0, Z), (X + 10, 0, Z - 26)], [(4.5, 4.5), (4.5, 5)], W[m], 8, 3)


# ---------------------------------------------------------------- lima bentuk dasar
def bebek(s, W, o):
    """Bebek 125 cc: rangka tulang punggung, mesin tidur, roda 17 inci."""
    WB = s.WB; rd, rb = 28, 28.6; g = o.get('gaya', 'p5'); roda(s, W, 0, rb, 8, 21.8, g, tromol=1, cakram=-1); roda(s, W, WB, rd, 7.2, 21.8, g, cakram=-1, per=2.7); K = W['cat']; H = W['doff']
    garpu(s, W, (103, 60), WB, rd, 6.6, 1.3)
    if s.D < 2: s.sapu([(0, 8.5, rb), (20, 8, rb - 2), (38, 6, rb)], [(1.6, 2.6), (1.5, 2.4), (1.6, 3)], W['perak' if s.D == 0 else 'besi'], 6, 3.5, k=1, cermin=True); pegas(s, W, (9, 57), (2, 33), 2.5, 'aksen' if o.get('aksen') else 'besi', 9.5); pegas(s, W, (9, 57), (2, 33), 2.5, 'aksen' if o.get('aksen') else 'besi', -9.5)
    # mesin tidur
    s.sapu([(36, 0, 28), (46, 0, 27), (60, 0, 29), (68, 0, 31)], [(9, 7), (11.5, 9), (10.5, 9), (7, 7)], W['mesin' if s.D == 0 else 'besi'], 12, 3.5)
    if s.D == 0: s.bubut([(8, 0), (7.6, 1.6), (6, 2.2), (5.4, 1.6), (2.4, 1.8), (1.6, 2.4)][::-1], 58.5, 29, W['mesin'], 22, 11); s.bubut([(8, 0), (7.6, -1.6), (6, -2.2), (5.4, -1.6), (2.4, -1.8), (1.6, -2.4)], 58.5, 29, W['besi'], 22, -11); [s.sapu([(68 + i * 2.1, -6.5, 33), (68 + i * 2.1, 6.5, 33)], (.5, 6), W['mesin'], 6, 4, k=1, tumpul=0) for i in range(5)]; s.sapu([(42, -17, 18), (42, 17, 18)], 1.0, W['besi'], 6, k=1); s.sapu([(47, 12, 24), (52, 16, 20), (62, 18, 20)], [.9, .8, 1.2], W['krom'], 6); s.sapu([(46, -12, 27), (48, -15, 34), (45, -18, 39)], [1., .8, 1.2], W['krom'], 6)
    if s.D == 0: [s.sapu([(46, k * 13, 19), (46, k * 21, 19)], (2.4, 1.2), W['karet'], 8, 3) for k in (-1, 1)]; [s.sapu([(20, k * 12, 32), (20, k * 19, 33)], (2.2, 1.1), W['karet'], 8, 3) for k in (-1, 1)]
    knalpot(s, W, o.get('knalpot', 'bebek'), 0, rb); standar(s, W, 44, 16)
    # badan belakang
    w = lebar([(-26, 78, 4.5), (-10, 72, 9), (10, 62, 11.5), (10, 74, 10), (30, 50, 12), (30, 64, 11.5), (50, 46, 11), (62, 45, 9.5), (48, 62, 9.5)])
    s.panel([(-28, 80, 1), (-16, 80.5), (0, 74.5), (16, 69), (32, 67), (50, 66.5), (52, 56), (64, 46.5, 1), (62, 43), (46, 41), (28, 42), (14, 46.5), (0, 56), (-14, 65.5), (-24, 73)], w, K, g=8, t=5)
    if o.get('stiker', 1):
        s.stiker([(-4, 71, 1), (10, 65), (28, 57), (44, 51.5), (62, 45.6, 1), (44, 47), (28, 51), (12, 58.5)], w, W['stiker2'], .2); s.stiker([(0, 65.6, 1), (14, 58), (30, 49.5), (46, 45), (56, 44, 1), (42, 43.4), (27, 45), (12, 54)], w, W['stiker'], .3); s.tulis(o.get('kata', 'KILAT'), 14, 62.6, 3.6, w, W['putih'], -26, naik=.45)
    s.panel([(14, 41.5, 1), (30, 41), (46, 40), (49, 37.5, 1), (36, 34.5), (22, 34)], lebar([(14, 38, 12.5), (48, 38, 13), (30, 34, 13), (30, 41, 12.4)]), W['perak'], r=.5, t=1.6, g=0, n=3)
    s.sapu([(-26, 0, 79.5), (-10, 0, 76), (10, 0, 70), (30, 0, 62), (48, 0, 57)], [(3.5, 2.5), (7, 4.5), (8.5, 6), (9, 7), (8, 8)], H, 8, 3); s.sapu([(44, 0, 60), (51.5, 0, 57), (56, 0, 48)], [(9.4, 8), (8.8, 7), (8, 5)], H, 8, 4)  # isi badan
    # jok
    s.sapu([(-17, 0, 80.5), (-8, 0, 79.6), (4, 0, 77.6), (18, 0, 74), (32, 0, 71.6), (44, 0, 71.4), (52, 0, 70)], [(8, 2), (11, 3.4), (12.4, 4.6), (12.6, 5), (12.2, 4.6), (10.4, 4.4), (7.6, 3.2)], W['jok'], 14, 3.2, tirus=-.12)
    if s.D < 2: s.sapu([(-6, 11.5, 80), (-20, 9, 83.6), (-28, 4, 85), (-29, 0, 85)], [(1, 1), (1.2, 1), (1.2, 1), (1.2, 1)], W['perak' if o.get('krom') else 'doff'], 8, cermin=True)
    s.kulit([[(-27.5, 0, 81), (-26.5, 3, 81), (-22, 6, 80)], [(-29, 0, 77.5), (-27.5, 4, 77.4), (-21, 7, 76.6)], [(-25.5, 0, 72), (-24, 3.6, 72), (-18, 6.4, 71.6)]], W['merah'], 2, 3, arah=(-1, 0, 0))
    if s.D < 2: s.kulit([[(-26.6, 5, 78.4), (-18, 9, 77)], [(-25.6, 5, 74), (-17, 8.8, 72.8)]], W['jingga'], 2, 2, arah=(-.5, 1, 0), sisi=True)
    # spatbor belakang
    s.kulit([[(-22, 0, 72), (-20, 5.5, 72)], [(-27, 0, 62), (-24, 6.5, 62)], [(-32, 0, 52), (-28.5, 6, 52)], [(-36.5, 0, 42), (-33, 4.5, 42)]], H, 2, 2, arah=(-1, 0, .3), dalam=H); pelat(s, W, -31.4, 60, 24)
    if s.D < 2: s.kulit([[(18, 0, 50), (17, 6, 49)], [(4, 0, 58), (4, 6.4, 56.6)], [(-14, 0, 62), (-13, 6.4, 60)]], H, 2, 2, arah=(0, 0, 1))
    # terowongan tengah
    s.sapu([(46, 0, 52), (58, 0, 47), (68, 0, 51), (78, 0, 60), (86, 0, 70), (89, 0, 82)], [(7, 9), (6.6, 5.6), (6.2, 5.4), (6.2, 5.4), (6, 6), (5, 5)], H, 10, 3)
    # sayap pelindung kaki
    v = lebar([(66, 42, 10), (80, 58, 12), (100, 72, 10), (90, 20, 17), (86, 40, 17), (96, 56, 15), (108, 64, 9), (78, 46, 13.5)])
    s.panel([(56, 47, 1), (70, 50), (82, 56), (92, 68), (97, 77, 1), (112, 72, 1), (108, 64), (99, 55), (93, 42), (91.5, 20, 1), (87, 18.5), (76, 30), (66, 40)], v, H, g=8, t=2.6)
    s.panel([(80, 53, 1), (88, 61), (95, 71, 1), (109, 69.6, 1), (106, 64), (96, 58.5)], lebar([(66, 42, 10.8), (80, 58, 12.8), (100, 72, 10.9), (90, 20, 17.8), (86, 40, 17.8), (96, 56, 15.8), (108, 64, 9.9), (78, 46, 14.3)]), W['stiker2'] if o.get('stiker', 1) else K, r=.4, t=1, g=7)
    if o.get('stiker', 1): s.stiker([(80, 52.6, 1), (90, 57.6), (103, 62.4, 1), (92, 58.6)], lebar([(66, 42, 11.6), (80, 58, 13.4), (100, 72, 11.6), (90, 20, 18.6), (86, 40, 18.4), (96, 56, 16.6), (108, 64, 10.7), (78, 46, 15)]), W['stiker'], .1)
    # wajah depan
    L = s.kulit([[(90, 0, 91), (89, 4, 91), (86, 7.5, 89)], [(101, 0, 86), (98, 7, 85), (92, 11.5, 81)], [(112, 0, 77), (108, 8.4, 75.6), (98, 14.5, 71)], [(116, 0, 70), (111, 7.6, 69), (103, 13.4, 66)], [(110, 0, 63), (107, 6, 63), (102, 10.5, 62)]], K, 3, 3)
    s.tempel(L, [(1.75, .5, 1), (1.45, 1.5), (1.7, 1.95, 1), (2.5, 1.85), (2.65, 1.2), (2.35, .5, 1)], W['lensa']); s.tempel(L, [(1.9, 1.35), (1.75, 1.8), (2.3, 1.75), (2.35, 1.35)], W['jingga'], .4, 2)
    # spatbor depan
    s.kulit([[(104, 0, 62), (103, 5, 60), (101, 7.6, 53)], [(114, 0, 65.5), (113, 5.4, 63.4), (111, 7.6, 57.5)], [(127, 0, 64), (126, 5.4, 61.6), (124, 7.2, 57.6)], [(138, 0, 60.4), (136.5, 4, 59), (134, 5.6, 56.4)], [(146.5, 0, 55.6), (145.5, 1.6, 55.4), (144, 2.6, 54.4)]], K if o.get('spatbor') else H, 3, 3, arah=(0, 0, 1), dalam=H)
    # kepala setang
    M = s.kulit([[(91, 0, 115), (90, 3, 115), (87, 4.5, 115), (84, 4, 115), (82, 2, 114.6), (81.6, 0, 114.6)], [(94.6, 0, 109.6), (93, 7, 109), (88, 11.4, 107.6), (82, 11.6, 108), (79, 7, 109), (78.4, 0, 109.4)], [(97.4, 0, 102.6), (95, 8, 102), (88.6, 13.6, 101.4), (81, 13, 102), (77.4, 7.6, 102.6), (77, 0, 102.6)], [(96, 0, 97), (93.4, 6.6, 97), (88, 10.6, 97), (82.4, 10, 97), (79.6, 6, 97), (79.2, 0, 97)], [(90, 0, 92.4), (89, 4, 92.4), (86.4, 6, 92.4), (84, 5.6, 92.4), (82.4, 3.6, 92.4), (82, 0, 92.4)]], K, 3, 3, m2=(2.7, H), tutup=True); s.tempel(M, [(.7, 0, 1), (.85, .8), (1.35, 1.75, 1), (2.2, 1.7), (2.75, .8), (2.95, 0, 1), (2, -.04)], W['lensa']); s.tempel(M, [(.75, 4.1, 1), (.7, 5, 1), (1.7, 5, 1), (1.75, 4, 1)], W['layar'], .55)
    kemudi(s, W, 85, 94); setang(s, W, 71, 100, 11, 34, o.get('spion', 'std'))
    if o.get('kotak'): boks(s, W, -26, 88)


def matik(s, W, o):
    """Skuter matik 125-150 cc bersudut tajam, roda 14 inci (paket balap: ring 17 berjari-jari)."""
    WB = s.WB; b17 = o.get('ring17'); rd, rb = (27.6, 27.6) if b17 else (24.8, 25.6); s.dz = 0 if b17 else -2.6; g = o.get('gaya', 'y5'); rim = 23 if b17 else 18
    roda(s, W, 0, rb, 6.5 if b17 else 9, rim, g, tromol=0 if b17 else 1, cakram=1 if b17 else 0); roda(s, W, WB, rd, 5.8 if b17 else 8, rim, g, cakram=1, per=2.6); K, H, Q = W['cat'], W['doff'], W['hitam']; z0 = s.dz; s.dz = 0
    garpu(s, W, (112, 58), WB, rd, 6.2); mesin_cvt(s, W, 0, rb, krom=o.get('cvt', 0)); knalpot(s, W, o.get('knalpot', 'matik'), 0, rb); pegas(s, W, (13, 60 + z0), (2, rb + 8), 2.7, 'aksen' if o.get('aksen') else 'besi', 8.5); s.dz = z0; standar(s, W, 40, 14 - z0)
    # kolong jok dan tangki
    s.sapu([(4, 0, 72), (20, 0, 66), (40, 0, 56), (56, 0, 50)], [(8, 8), (10, 12), (10.5, 18), (10, 23)], H, 10, 3.5); s.sapu([(50, 0, 63), (60, 0, 44), (64, 0, 26)], [(11.5, 9), (11, 6.5), (11.5, 5)], H, 10, 3.5)
    # jok
    s.sapu([(-3, 0, 86), (8, 0, 85), (22, 0, 80.4), (36, 0, 76), (52, 0, 72.6), (64, 0, 71.4), (74, 0, 67)], [(8.6, 2.2), (11, 3), (12.6, 4.8), (13, 6.4), (12.6, 7.4), (11, 6.4), (7, 3.4)], W['jok'], 14, 3.2, tirus=-.14)
    w = lebar([(-14, 85, 7), (0, 78, 11), (14, 80, 12), (14, 66, 14), (30, 60, 15.5), (30, 74, 13.4), (46, 56, 15), (55, 47, 13.6), (40, 48, 16)])
    s.panel([(-13, 87, 1), (-2, 83.6), (14, 82), (27, 75.6), (39.4, 67), (49, 57), (56, 46.6, 1), (45, 51), (32, 62), (23, 62.8, 1), (28, 55), (34, 47, 1), (20, 55), (10, 66), (-2, 75), (-9, 81)], w, K, g=7, t=4)
    s.panel([(23.6, 62, 1), (32, 61), (45, 50), (55, 46, 1), (50, 40), (38, 41), (33.6, 47)], lebar([(24, 60, 13), (54, 46, 12.4), (36, 44, 13.8), (40, 54, 13)]), H, g=0, t=2); s.stiker([(24, 61.4, 1), (32, 60), (42, 51.6, 1), (33, 57)], lebar([(24, 60, 13), (54, 46, 12.4), (36, 44, 13.8), (40, 54, 13)]), Q, .2)
    s.panel([(-18.4, 90, 1), (-4, 88), (6, 83, 1), (-3, 83.4), (-12, 86, 1), (-8, 80, 1), (4, 69.4), (10.6, 65, 1), (12, 60), (2, 66), (-8, 76)], lebar([(-18, 90, 3.6), (-8, 80, 8.4), (4, 84, 10.6), (10, 63, 12.4), (-2, 72, 10.4)]), Q, r=.5, t=3, g=0)
    if o.get('stiker', 1): s.stiker([(-1, 80, 1), (13, 78), (28, 71), (40, 62.5, 1), (28, 68), (14, 73.6)], w, W['stiker'], .25); s.stiker([(6, 74, 1), (18, 69.6), (30, 64.6, 1), (18, 66)], w, W['stiker2'], .25); s.tulis(o.get('kata', 'SENJA'), 17, 75.4, 3.2, w, W['tinta'], -20, naik=.42)
    # lampu belakang, spatbor belakang
    s.kulit([[(-17.6, 0, 90), (-15, 4, 90), (-6, 7.4, 89)], [(-18.6, 0, 86.6), (-15.6, 4.6, 86.4), (-8, 8, 85)], [(-13, 0, 80), (-11, 4.4, 80), (-5, 7.6, 79.6)]], W['merah'], 2, 3, arah=(-1, 0, 0)); s.sapu([(-12, 0, 74), (-24, 0, 75)], [(4, 3), (5.4, 1.4)], H, 8, 3.5)
    s.kulit([[(-10, 0, 78), (-8, 5, 77)], [(-20, 0, 72), (-17, 6.6, 71)], [(-29, 0, 57), (-26, 6.4, 57)], [(-37.5, 0, 43), (-34.5, 4.8, 43.4)]], H, 2, 2, arah=(-1, 0, .3), dalam=H); pelat(s, W, -28.4, 62, 28); s.D < 2 and [s.sapu([(-19, k * 5, 74), (-21, k * 11, 74)], [(1, 1), (2.2, 1.6)], W['jingga'], 8) for k in (-1, 1)]
    if s.D < 2: s.kulit([[(20, 0, 52), (19, 6, 50)], [(6, 0, 58.5), (6, 6.4, 57)], [(-12, 0, 60), (-11, 6.4, 58)]], H, 2, 2, arah=(0, 0, 1)); s.sapu([(4, 12, 87), (-10, 11, 90), (-17, 5, 91.6), (-18, 0, 91.6)], [(1.2, .9)] * 4, W['perak' if o.get('krom') else 'doff'], 8, cermin=True)
    # pijakan dan rok bawah
    v = lebar([(20, 50, 15), (44, 34, 17), (68, 28, 18.5), (88, 21, 19), (100, 12, 17), (60, 14, 14.5), (40, 18, 14)])
    s.panel([(14, 57, 1), (30, 46), (44, 34.6), (60, 29.6), (80, 26.6), (92, 24, 1), (101, 24, 1), (102, 11, 1), (80, 11), (58, 13), (44, 16), (36, 26), (24, 42)], v, H if not o.get('rok') else K, g=8, t=4)
    s.sapu([(58, 0, 24), (76, 0, 22), (94, 0, 20)], [(17.6, 4.4), (18, 4), (17.4, 5)], H, 10, 5); s.D == 0 and [s.sapu([(66 + i * 4, -13, 26.5), (66 + i * 4, 13, 26.5)], (.7, .4), W['karet'], 4, k=1, tumpul=0) for i in range(6)]
    # tameng dalam dan luar
    s.kulit([[(92, 0, 92), (92, 7, 92), (92, 13, 90)], [(90, 0, 76), (89, 10, 76), (87, 17.6, 74)], [(90, 0, 56), (90, 11, 56), (90, 19, 55)], [(89, 0, 38), (90, 11, 38), (93, 18.4, 38)], [(88, 0, 25), (90, 11, 25), (95, 17.4, 25)]], H, 2, 3, arah=(-1, 0, 0))
    u = lebar([(86, 76, 17.6), (90, 60, 20.4), (97, 38, 19.6), (99, 12, 17), (106, 66, 19), (112, 64, 14.6), (104, 40, 15.6), (98, 80, 18.4)])
    s.panel([(84.6, 77, 1), (92, 78), (104, 77, 1), (121, 66.6, 1), (112, 64.4), (106, 56), (103, 34), (103, 11, 1), (96, 11), (92, 34), (88, 60)], u, H, g=8, t=3); u2 = lambda P: u(P) + .7
    s.panel([(84.4, 77.4, 1), (92, 78.6), (106, 78, 1), (118, 70, 1), (107, 68), (99.4, 66.4), (98, 52), (96.2, 38.6, 1), (91, 54), (87, 66)], u2, K, g=7, t=1.6)
    # wajah
    L = s.kulit([[(95, 0, 97), (93, 6, 96.6), (89, 12, 94)], [(107, 0, 96.6), (103, 9, 95), (95, 16.4, 88)], [(121, 0, 87.4), (115, 11, 85.6), (104, 19.4, 80)], [(133, 0, 77.4), (125, 11.6, 77), (112, 19, 74.6)], [(139.4, 0, 69.6), (130, 9.6, 69), (118, 15.6, 68)], [(130, 0, 65), (124, 8, 65), (115, 13.4, 65.6)]], K, 3, 3)
    s.tempel(L, [(.55, 0, 1), (.6, .5), (1.6, .62), (2.9, .5), (3.7, .12, 1), (3.75, 0, 1), (3.75, -.05), (2, -.05), (.6, -.05)], Q, .2); s.tempel(L, [(2.55, .75, 1), (2.35, 1.5), (2.2, 1.95, 1), (2.9, 1.85), (3.65, 1.1), (3.85, .35, 1), (3.3, .55)], Q, .22); s.tempel(L, [(2.62, .86, 1), (2.42, 1.5), (2.3, 1.84, 1), (2.44, 1.82, 1), (2.56, 1.5), (2.78, .84, 1)], W['mata'], .5, 3); s.tempel(L, [(3.38, .5, 1), (3.2, 1.05), (2.98, 1.5, 1), (3.12, 1.48, 1), (3.36, 1.08), (3.56, .48, 1)], W['lensa'], .5, 3); [proyektor(s, L, a, c, 1.7, W) for a, c in ((2.98, .96), (2.82, 1.36))]; s.tempel(L, [(4.1, .1, 1), (4.0, 1.2), (4.3, 1.6, 1), (4.7, 1.2), (4.75, .1, 1)], H, .2)
    # spatbor depan
    s.kulit([[(107, 0, 57), (106.4, 5, 55), (105.6, 7.4, 47)], [(116, 0, 61.6), (115.4, 5.6, 59.6), (114, 7.4, 52)], [(128, 0, 60.6), (127, 5.6, 58.4), (125, 7, 53)], [(139, 0, 55), (138, 4.6, 53.4), (136, 6, 50)], [(147, 0, 47.6), (146, 2.4, 47.4), (144.6, 3.8, 46)]], K if o.get('spatbor') else Q, 3, 3, arah=(0, 0, 1), dalam=H)
    # kepala setang
    M = s.kulit([[(97, 0, 110.6), (95.6, 3, 110.4), (92, 5, 110), (89, 4.6, 109.6), (87, 3, 109), (86.4, 0, 109)], [(102, 0, 106.6), (99.4, 7, 105.6), (94, 11.6, 104.6), (88, 11.4, 104.6), (84.6, 7, 104.8), (84, 0, 105)], [(109, 0, 99.6), (104.6, 6.6, 99.6), (97, 11.6, 99.4), (89, 11.4, 99.6), (84.6, 7.4, 99.6), (83.6, 0, 99.6)], [(104, 0, 95.6), (101, 5.4, 95.6), (96, 8.8, 95.4), (90.6, 8.4, 95.4), (87.6, 5.4, 95), (87, 0, 95)], [(98, 0, 92), (97, 3.6, 92), (95, 5.4, 92), (92, 5.2, 92), (90.4, 3.6, 92), (90, 0, 92)]], Q, 3, 3, m2=(2.8, H), tutup=True); s.tempel(M, [(.75, 4.1, 1), (.7, 5, 1), (1.7, 5, 1), (1.75, 4, 1)], W['layar'], .55)
    kemudi(s, W, 93, 96); setang(s, W, 74, 99.6, 10, 34, o.get('spion', 'std'), ujung=o.get('ujung', 0)); s.dz = z0
    if o.get('kotak'): boks(s, W, -20, 92)
    if o.get('angin'): angin(s, W, (106, 101), (93, 124), 14)
    s.dz = 0


def maxi(s, W, o):
    """Skuter besar 155 cc: tulang tengah tinggi, ban lebar 14 inci."""
    WB = s.WB; rd, rb = 26.4, 27.6; g = o.get('gaya', 'p6'); roda(s, W, 0, rb, 13.6, 18.6, g, cakram=-1); roda(s, W, WB, rd, 11, 18.6, g, cakram=1 if o.get('cakramkiri') else -1, per=2.7); K, H, Q = W['cat'], W['doff'], W['hitam']
    garpu(s, W, (117, 60), WB, rd, 8, 1.5); mesin_cvt(s, W, 0, rb, krom=o.get('cvt', 0)); knalpot(s, W, o.get('knalpot', 'maxi'), 0, rb); [pegas(s, W, (-1, 66), (-2, rb + 6), 2.8, 'aksen' if o.get('aksen') else 'besi', y) for y in (-11, 11)]; standar(s, W, 38, 14)
    s.sapu([(-6, 0, 76), (14, 0, 72), (34, 0, 60), (52, 0, 50), (66, 0, 42)], [(9, 7), (11.5, 10), (12.5, 15), (13, 17), (12, 14)], H, 10, 3.5)
    s.panel([(20, 40, 1), (36, 41), (47, 39, 1), (49, 20), (36, 16), (18, 17, 1), (24, 28)], lebar([(20, 28, 14), (48, 28, 16), (34, 40, 15), (34, 17, 15)]), H, g=0, t=3, sisi=-1); s.D == 0 and [s.stiker([(26, 21 + i * 2.6, 1), (43, 20 + i * 2.6, 1), (43, 21.4 + i * 2.6, 1), (26, 22.4 + i * 2.6, 1)], lebar([(20, 28, 14), (48, 28, 16), (34, 40, 15), (34, 17, 15)]), W['besi'], .15, 1, -1) for i in range(6)]
    # jok
    s.sapu([(8, 0, 84.6), (16, 0, 83.6), (25, 0, 80), (33, 0, 74.4), (44, 0, 70.4), (56, 0, 69.6), (65, 0, 67), (73, 0, 62.4)], [(8.5, 2.4), (11, 3.6), (12.6, 5.4), (14, 6.6), (14, 7.4), (12.6, 8), (9.6, 6.4), (5, 3)], W['jok'], 14, 3.2, tirus=-.12)
    # ekor dan panel samping
    w = lebar([(-18, 86, 4), (0, 82, 10), (10, 84, 11), (20, 72, 14), (0, 74, 11.6), (40, 58, 16.5), (30, 64, 16), (47, 42, 16), (20, 60, 15)])
    s.panel([(-19, 87, 1), (-2, 86), (8, 83.6), (16, 77), (22.6, 70, 1), (10, 72), (-2, 75.4), (-12, 79.6)], w, K, g=7, t=4); s.sapu([(-15, 0, 84.6), (0, 0, 84), (10, 0, 82)], [(4, 1.8), (8.6, 2.4), (10, 3)], K, 10, 3.5)
    s.panel([(-9, 77.4, 1), (4, 73.6), (22, 70, 1), (40, 63.4), (47, 52), (48, 39, 1), (43, 43), (33, 53.4), (18, 60.4), (0, 68.4)], w, H if not o.get('grafiti') else K, g=8, t=4)
    s.panel([(24, 68.6, 1), (40, 61.6), (54, 56), (72, 54.6), (86, 59), (101, 69.4, 1), (96, 58), (91, 48, 1), (74, 50), (56, 51), (47, 50.6)], lebar([(24, 68, 14.8), (48, 54, 15.6), (72, 53, 12.4), (100, 68, 12.4), (90, 50, 14)]), K, g=8, t=4)
    s.panel([(48, 50.4, 1), (72, 49), (92, 47, 1), (98, 30), (98, 20, 1), (66, 27), (50, 38, 1)], lebar([(50, 44, 14), (72, 40, 12), (96, 40, 13.6), (90, 24, 14), (60, 30, 14)]), H, g=8, t=4); s.stiker([(66, 44, 1), (90, 43.6, 1), (94, 28), (72, 31), (62, 37)], lebar([(50, 44, 14), (72, 40, 12), (96, 40, 13.6), (90, 24, 14), (60, 30, 14)]), Q, .2)
    s.sapu([(50, 0, 55), (64, 0, 51), (76, 0, 52), (88, 0, 57), (99, 0, 66)], [(13, 6), (11, 5), (10, 5), (10.4, 5), (10.6, 6)], K, 10, 3.5); s.D < 2 and s.sapu([(66, 0, 40), (84, 0, 40), (100, 0, 42)], [(11, 12), (11, 14), (11, 20)], H, 8, 4)
    v = lebar([(48, 34, 17.6), (64, 26, 21), (90, 20, 21.6), (104, 18, 20), (50, 14, 15), (76, 12, 16.6), (100, 12, 17)]); s.panel([(47, 40, 1), (55, 33), (64, 27.4), (82, 23.4), (100, 21.6, 1), (109, 21, 1), (108, 15, 1), (92, 13.6), (70, 13.4), (50, 14.4, 1), (49, 26)], v, K if o.get('rok') else H, g=8, t=8); s.sapu([(56, 0, 24), (76, 0, 20.6), (100, 0, 19)], [(18, 5), (20, 4), (19.4, 4)], H, 8, 5)
    if o.get('grafiti'): x = lambda P: lebar([(24, 68, 14.8), (48, 54, 15.6), (72, 53, 12.4), (100, 68, 12.4), (90, 50, 14)])(P); s.tulis(o['grafiti'], 66, 54.6, 8.6, x, W['tinta'], -4, .1, 'comicbd.ttf', .6, .05); s.tulis(o['grafiti'], 66, 54.6, 8.6, x, W['stiker'], -4, .1, 'comicbd.ttf', .95, .012)
    # sayap depan
    u = lebar([(101, 70, 17), (112, 60, 22.6), (104, 40, 23), (104, 18, 20), (130, 62, 15.6), (118, 52, 20), (110, 46, 22.4)])
    s.panel([(100, 70, 1), (108, 73), (122, 69.4), (137, 66, 1), (131, 61), (118, 53), (111, 45), (109.4, 30), (109, 17, 1), (101, 17), (98, 34), (98, 52)], u, K if o.get('sayap') else H, g=4.5, t=3)
    if o.get('sayap'): s.tulis('155', 113, 58.6, 3.4, u, W['tinta'], -14, naik=.6)
    else: s.tulis(o.get('kata', 'GATOT'), 115, 66, 3.8, u, W['putih'], -14, .35)
    s.kulit([[(94, 0, 92), (94, 8, 92), (94, 13, 90)], [(94, 0, 78), (94, 11, 78), (95, 17, 76)], [(99, 0, 62), (99, 13, 62), (100, 21, 60)], [(100, 0, 40), (100, 13, 40), (101, 21.4, 40)], [(100, 0, 20), (100, 13, 20), (103, 19, 20)]], H, 2, 3, arah=(-1, 0, 0))
    # wajah
    L = s.kulit([[(101, 0, 95.4), (98, 7, 94.6), (93, 13, 92)], [(114, 0, 95.6), (110, 9, 94), (99, 17.6, 86)], [(128, 0, 87.4), (121, 11, 85.6), (106, 20.6, 79)], [(139, 0, 76), (130, 12, 76), (113, 21, 74.4)], [(139.6, 0, 70), (130, 10.6, 69), (117, 18.6, 69.6)], [(131, 0, 64), (125, 9, 64), (114, 16, 66.4)]], K, 3, 3)
    s.tempel(L, [(.9, 0, 1), (.95, .5), (1.7, .55), (2.2, 0, 1), (1.9, -.05), (1.2, -.05)], Q, .2); s.tempel(L, [(2.25, .85, 1), (2.0, 1.5), (1.85, 1.95, 1), (2.8, 1.9), (3.6, 1.35), (3.95, .35, 1), (3.2, .6)], Q, .22); s.tempel(L, [(2.35, .98, 1), (2.12, 1.52), (1.98, 1.86, 1), (2.12, 1.84, 1), (2.27, 1.52), (2.5, .96, 1)], W['mata'], .5, 3); s.tempel(L, [(3.45, .62, 1), (3.3, 1.1), (3.0, 1.62, 1), (3.12, 1.62, 1), (3.44, 1.12), (3.6, .6, 1)], W['lensa'], .5, 3); proyektor(s, L, 2.85, 1.22, 2.5, W); s.tempel(L, [(4.1, .1, 1), (4.05, 1.2), (4.4, 1.6, 1), (4.8, 1), (4.85, .1, 1)], H, .2)
    s.kulit([[(118, 0, 55), (117, 6.4, 53.6), (116, 8.6, 48)], [(128, 0, 57.4), (127.6, 6.8, 55.4), (126, 8.8, 50)], [(140, 0, 55.6), (139, 6.6, 53.6), (137, 8.4, 48.6)], [(150, 0, 50.6), (148.6, 5, 49), (146, 6.6, 45)], [(157, 0, 44.6), (156, 2.4, 44.4), (154, 4, 42.4)]], K, 3, 3, arah=(0, 0, 1), dalam=H); s.D < 2 and s.lempeng([(127, 52), (138, 51), (138, 36), (134, 34)], 7.6, 8.6, H, 2); s.D < 2 and s.lempeng([(127, 52), (138, 51), (138, 36), (134, 34)], -7.6, -8.6, H, 2)
    # ekor belakang
    s.kulit([[(-18.6, 0, 87), (-15, 4.4, 86.6), (-6, 8.6, 84.6)], [(-19, 0, 84), (-15.6, 5, 83.4), (-7, 9.6, 81)], [(-13, 0, 78), (-11, 5, 78), (-4, 9, 77)]], W['merah'], 2, 3, arah=(-1, 0, 0)); s.sapu([(-6, 9, 76), (-15, 8.6, 75.6), (-18, 4, 75.4), (-18.4, 0, 75.4)], [(1.4, 1.2)] * 4, H, 8, cermin=True)
    s.kulit([[(-8, 0, 76), (-6, 6, 75)], [(-20, 0, 66), (-17, 7.4, 65)], [(-27, 0, 54), (-24, 7.4, 53)], [(-34, 0, 39), (-31, 5.4, 39)]], H, 2, 2, arah=(-1, 0, .3), dalam=H); pelat(s, W, -25.4, 60, 24); s.D < 2 and [s.sapu([(-17, k * 6, 68), (-18.6, k * 12, 68)], [(1, 1), (2.2, 1.6)], W['jingga'], 8) for k in (-1, 1)]
    if s.D < 2: s.kulit([[(26, 0, 50), (24, 8, 48)], [(12, 0, 57.6), (11, 8.6, 55)], [(-8, 0, 58.6), (-8, 8.6, 56)]], H, 2, 2, arah=(0, 0, 1))
    # kepala setang
    M = s.kulit([[(101, 0, 113), (99.6, 3.4, 112.8), (96, 5.6, 112), (93, 5.2, 111.4), (91, 3.4, 111), (90.4, 0, 111)], [(107, 0, 107.6), (104, 8, 106.4), (98, 13, 105.4), (92, 12.8, 105.4), (88.4, 8, 105.8), (87.6, 0, 106)], [(114, 0, 101), (109.6, 7.4, 100.8), (101.6, 12.6, 100), (93, 12.4, 100), (88, 8, 100), (87, 0, 100)], [(108, 0, 97), (105, 5.8, 97), (100, 9.4, 96.6), (94.4, 9, 96.4), (90.6, 5.8, 95.6), (90, 0, 95.6)], [(101, 0, 92.6), (100, 4, 92.6), (98, 6, 92.6), (95, 5.8, 92.6), (92.6, 4, 92.6), (92, 0, 92.6)]], Q, 3, 3, m2=(2.8, H), tutup=True); s.tempel(M, [(.75, 4.1, 1), (.7, 5, 1), (1.7, 5, 1), (1.75, 4, 1)], W['layar'], .55)
    kemudi(s, W, 96, 97); setang(s, W, 81, 103.6, 11, 34, o.get('spion', 'std'), ujung=o.get('ujung', 0)); angin(s, W, (111, 102.6), (99, 121 if o.get('angin') else 116), 10.4)
    if o.get('kotak'): boks(s, W, -14, 89)


def kecil(s, W, o):
    """Skuter matik kecil 115 cc bertubuh bulat, roda 14 inci tipis."""
    WB = s.WB; rd, rb = 24.6, 24.8; g = o.get('gaya', 'p5'); tipis = o.get('tipis', 0); roda(s, W, 0, rb, 8.4 if not tipis else 7.4, 18.2 if not tipis else 19, g, tromol=0 if tipis else 1, cakram=1 if tipis else 0); roda(s, W, WB, rd, 7.2, 18.2 if not tipis else 19, g, cakram=-1 if tipis else -1, per=2.7); K, H, Q = W['cat'], W['doff'], W['hitam']; z = -3.4
    garpu(s, W, (112, 54), WB, rd, 6, 1.3); mesin_cvt(s, W, 0, rb, krom=o.get('cvt', 0)); knalpot(s, W, o.get('knalpot', 'matik'), 0, rb); pegas(s, W, (8, 60), (1, rb + 6), 2.5, 'aksen' if o.get('aksen') else 'besi', 8.5); standar(s, W, 40, 14); s.dz = z
    s.sapu([(0, 0, 72), (18, 0, 65), (36, 0, 55), (50, 0, 48)], [(8, 6), (9.4, 10), (10, 15), (9.6, 19)], H, 10, 3.5); s.sapu([(46, 0, 64), (56, 0, 48), (62, 0, 30)], [(10.6, 7), (10.4, 6), (11, 5)], H, 10, 3.5)
    s.sapu([(-6, 0, 80), (6, 0, 78), (20, 0, 75.4), (34, 0, 73), (48, 0, 73.4), (58, 0, 73), (64.6, 0, 70)], [(8, 1.8), (10.8, 3), (12.2, 5), (12.6, 6), (12, 5.8), (10, 5.4), (6.4, 3)], W['jok'], 14, 3, tirus=-.12)
    w = lebar([(-18, 80, 5), (0, 72, 10.6), (-4, 78, 9), (18, 64, 13), (18, 70, 12), (36, 58, 14), (52, 48, 13), (24, 52, 14.4)])
    s.panel([(-19.6, 82, 1), (-7, 80.4), (4.4, 73.6), (24, 65), (38, 62), (48, 54), (54, 46.6, 1), (40, 49), (22, 50.6), (12, 57), (-2, 66), (-13, 72.6)], w, K, g=7, t=4)
    if o.get('stiker', 1): s.stiker([(-6, 74.6, 1), (6, 70), (22, 62.6), (38, 58), (48, 51, 1), (34, 53.6), (18, 56.6), (6, 64)], w, W['stiker'], .25); s.stiker([(6, 66.6, 1), (18, 60), (34, 55), (44, 52, 1), (30, 52.4), (16, 55)], w, W['stiker2'], .35); s.tulis(o.get('kata', 'SRI'), 20, 62.4, 3.6, w, W['tinta'], -24, naik=.5)
    # rok bawah dan pijakan
    v = lebar([(20, 48, 14.6), (40, 34, 16.6), (56, 28, 17.4), (84, 24, 17), (98, 22, 15.6), (60, 18, 14.6)]); s.panel([(20, 50, 1), (34, 48.6), (50, 45), (58, 34), (66, 31), (84, 30), (90, 28, 1), (98, 28, 1), (99, 20, 1), (84, 17.6), (62, 18.6), (50, 20), (40, 24), (28, 34)], v, H, g=8, t=4)
    s.stiker([(26, 46, 1), (42, 43.6), (50, 40, 1), (44, 30), (34, 32)], v, Q, .2); s.sapu([(56, 0, 27.6), (72, 0, 26), (92, 0, 24.6)], [(16, 4), (16.6, 3.6), (15.6, 4.4)], H, 10, 5); s.D == 0 and [s.sapu([(64 + i * 4, -12, 29.8), (64 + i * 4, 12, 29.8)], (.7, .4), W['karet'], 4, k=1, tumpul=0) for i in range(6)]
    if o.get('kolong') and s.D == 0: s.panel([(46, 66, 1), (57, 66, 1), (60, 54, 1), (50, 53, 1)], lambda P: np.full(len(P), 10.9), W['stiker'], r=.3, t=1, g=0); s.stiker([(48, 64, 1), (56, 64, 1), (57, 61, 1), (49, 61, 1)], lambda P: np.full(len(P), 10.9), W['stiker2'], .15, 1)
    # tameng
    s.kulit([[(90, 0, 92), (90, 6, 92), (89, 11, 90)], [(91, 0, 76), (91, 9, 76), (91, 15, 74)], [(88, 0, 58), (89, 10, 58), (91, 17, 57)], [(86, 0, 42), (88, 10, 42), (91, 17, 42)], [(84, 0, 29), (87, 10, 29), (92, 15.6, 29)]], H, 2, 3, arah=(-1, 0, 0))
    u = lebar([(90, 80, 13.4), (92, 60, 17.6), (94, 40, 17.4), (97, 22, 15.4), (106, 62, 13.6), (102, 48, 15.4), (100, 34, 15.4)]); s.panel([(88, 88, 1), (94, 80), (106, 66, 1), (107, 60, 1), (103, 48), (100, 34), (99, 21, 1), (93, 20), (89, 34), (89.6, 56), (90.6, 72)], u, H, g=8, t=3)
    L = s.kulit([[(95, 0, 95), (93.6, 5, 94), (90, 9.4, 91)], [(106, 0, 89.6), (103, 8, 87.6), (95, 14, 82)], [(118, 0, 79), (113, 9.8, 77), (102, 16.6, 72)], [(127, 0, 69.6), (120, 10, 68.6), (107, 16.4, 65.6)], [(127, 0, 63.6), (119, 8.6, 62.4), (109, 13.8, 61)], [(118, 0, 59), (114, 6.6, 59), (107.6, 11.6, 59)]], K, 3, 3)
    s.tempel(L, [(1.75, .95, 1), (1.55, 1.6), (1.75, 1.9, 1), (2.7, 1.85), (3.35, 1.3), (3.45, .85, 1), (2.6, .95)], W['lensa'], .25); s.tempel(L, [(2.6, 1.1), (2.4, 1.6), (2.8, 1.65), (3.1, 1.2)], W['jingga'], .45, 2); s.D == 0 and [s.tempel(L, [(2.35 + i * .35, .15, 1), (2.3 + i * .35, .5, 1), (2.45 + i * .35, .5, 1), (2.52 + i * .35, .15, 1)], W['tinta'], .2, 1) for i in range(2)]
    if o.get('stiker', 1): s.tempel(L, [(.6, 1.1, 1), (1.3, .9), (2.2, .75, 1), (1.5, 1.15), (1.0, 1.5, 1)], W['stiker'], .25); s.tempel(L, [(.9, 1.45, 1), (1.4, 1.1), (1.9, .95, 1), (1.45, 1.35)], W['stiker2'], .35)
    s.kulit([[(104, 0, 53), (103.6, 5.4, 51.4), (103, 7.8, 45)], [(112, 0, 58.6), (111.4, 6, 56.6), (110, 8, 50)], [(124, 0, 59), (123, 6, 57), (121, 7.8, 51.6)], [(135, 0, 55), (134, 5, 53.4), (132, 6.8, 49.6)], [(143.6, 0, 48.6), (142.6, 2.6, 48), (141, 4, 46)]], K, 3, 3, arah=(0, 0, 1), dalam=H)
    # ekor
    s.kulit([[(-19, 0, 82), (-16, 4, 81.6), (-9, 7.6, 80)], [(-20, 0, 78.6), (-16.6, 4.8, 78), (-9.6, 8.4, 76)], [(-14, 0, 72.6), (-11.6, 4.4, 72.6), (-6, 7.8, 71.6)]], W['merah'], 2, 3, arah=(-1, 0, 0)); s.D < 2 and s.sapu([(2, 11, 81), (-10, 10.4, 84), (-19, 5, 85.6), (-20.4, 0, 85.6)], [(1.4, 1.1)] * 4, K, 8, cermin=True)
    s.kulit([[(-8, 0, 74), (-6, 5, 73)], [(-18, 0, 65), (-15, 6.4, 64)], [(-25, 0, 54), (-22, 6.2, 53.6)], [(-31.6, 0, 42), (-28.6, 4.6, 42)]], H, 2, 2, arah=(-1, 0, .3), dalam=H); pelat(s, W, -23, 60, 26); s.D < 2 and s.kulit([[(20, 0, 50), (19, 6, 48)], [(6, 0, 56), (6, 6.4, 54)], [(-11, 0, 57), (-10, 6.4, 55)]], H, 2, 2, arah=(0, 0, 1))
    # kepala setang membulat
    M = s.kulit([[(93, 0, 108.6), (92, 4, 108.4), (89, 6.4, 107.8), (86.4, 5.8, 107), (84.6, 3.6, 106.6), (84, 0, 106.6)], [(100, 0, 104.6), (97.4, 9, 103.8), (91, 15, 102.6), (85, 14.4, 102.6), (81.8, 8.6, 103), (81, 0, 103.2)], [(104, 0, 98.6), (100.4, 8, 98), (92.6, 13.4, 97.6), (86, 12.6, 97.8), (81.8, 7.6, 98), (81, 0, 98)], [(98, 0, 93.6), (95.6, 6, 93.6), (91, 9, 93.6), (87, 8.6, 93.6), (84.6, 5.4, 93.6), (84, 0, 93.6)], [(94, 0, 90.6), (93, 3.6, 90.6), (91, 5, 90.6), (88.6, 4.8, 90.6), (87, 3.2, 90.6), (86.6, 0, 90.6)]], K, 3, 3, m2=(2.9, H), tutup=True); s.tempel(M, [(.75, 4.1, 1), (.7, 5, 1), (1.7, 5, 1), (1.75, 4, 1)], W['layar'], .55)
    if o.get('proyektor'): s.tempel(M, [(.5, 0, 1), (.6, .8), (.95, 1.45, 1), (1.9, 1.05), (2.35, 0, 1), (1.6, -.04)], Q, .2); proyektor(s, M, 1.35, 0, 3.7, W, False)
    else: s.tempel(M, [(.5, 0, 1), (.6, .8), (.95, 1.45, 1), (1.9, 1.05), (2.35, 0, 1), (1.6, -.04)], W['lensa'], .25)
    kemudi(s, W, 90, 94); setang(s, W, 74, 99.6, 14, 34, o.get('spion', 'std'), ujung=o.get('ujung', 0))
    if o.get('kotak'): boks(s, W, -20, 86)
    s.dz = 0


def klasik(s, W, o):
    """Skuter klasik berbodi pelat membulat, roda 12 inci."""
    WB = s.WB; rd, rb = 22.8, 23.2; g = o.get('gaya', 'd5'); p = o.get('putih', 0); roda(s, W, 0, rb, 11.6, 15.6, g, tromol=1, putih=p); roda(s, W, WB, rd, 10.6, 15.6, g, cakram=-1, putih=p, per=2.6); K, H = W['cat'], W['doff']; C = W['krom']
    if s.D < 2: s.sapu([(118, 7.6, 50), (125, 8, 38), (WB + 6, 8.4, 25), (WB, 8.4, rd)], [(2.4, 3), (2.2, 2.6), (2, 2.6), (2, 2.6)], W['perak' if s.D == 0 else 'besi'], 8, 3); pegas(s, W, (120, 48), (WB + 3, 27), 2.4, 'aksen' if o.get('aksen') else 'besi', 9)
    mesin_cvt(s, W, 0, rb); knalpot(s, W, 'vespa', 0, rb); pegas(s, W, (2, 48), (1, rb + 4), 2.4, 'besi', 8); standar(s, W, 48, 14)
    # badan belakang: satu kulit membulat dari ekor sampai kolong jok
    B = s.kulit([[(-25.6, 0, 52), (-25.4, 3, 51), (-24, 5.4, 48.6), (-22, 6.4, 46), (-20, 6.6, 44)],
             [(-18, 0, 64), (-17, 6, 62), (-15, 11, 55.6), (-14, 13, 48.6), (-13, 12.6, 43)],
             [(-6, 0, 72), (-5, 8, 70), (-3, 15.4, 61), (-2, 18, 50), (-1, 16.4, 41)],
             [(12, 0, 74), (12, 9.6, 72.6), (12, 17.8, 62), (12, 21, 49), (12, 18, 37.6)],
             [(28, 0, 72), (28, 10, 71), (28, 18, 60), (28, 20.8, 47), (28, 17.6, 34.6)],
             [(42, 0, 69), (42, 10, 68), (42, 16, 57), (42, 18, 45), (43, 16, 33)],
             [(52, 0, 65), (52, 9.4, 64), (52, 13.6, 54), (53, 14.4, 43), (55, 14.6, 33)],
             [(57.4, 0, 60), (57.4, 7, 58), (57.4, 9.6, 50), (59, 11.6, 42), (62, 14.8, 33)]], K, 3, 3, arah=(0, 0, 1))
    s.kulit([[(57.4, 0, 61), (57.4, 7, 58), (57.4, 9.6, 50), (59, 11.6, 42), (62, 14.8, 33)][:3], [(58, 0, 50), (58, 7, 49), (58.6, 10.2, 46)], [(60, 0, 41), (60, 8, 40), (61, 13, 37)], [(66, 0, 35), (66, 9, 35), (66, 14.6, 34)]], K, 2, 3, arah=(1, 0, .4))
    # tonjolan samping
    w = lebar([(-14, 52, 15.6), (0, 44, 19), (0, 62, 17.4), (16, 52, 23.4), (16, 66, 18.6), (16, 40, 20.8), (32, 50, 22.4), (32, 62, 18.8), (32, 37, 19.4), (46, 48, 17.4)]); s.panel([(-17, 49, 1), (-10, 57), (0, 64), (14, 67), (30, 65), (42, 59), (47, 49), (44, 39), (32, 35.4), (14, 38.6), (-4, 43.6)], w, K, r=2.2, t=6, g=7)
    if s.D < 2: s.sapu([(-22, 15.6, 47), (0, 19.6, 41.4), (20, 20.6, 36.4), (40, 18.4, 32.4)], .35, C, 5, cermin=True)
    # jok
    j = W['sadel' if o.get('sadel') else 'jok']; s.sapu([(-4, 0, 79.6), (6, 0, 80), (20, 0, 78.6), (34, 0, 76), (48, 0, 74.6), (60, 0, 72.4), (68, 0, 67)], [(8, 3), (11, 4), (12.6, 5), (13, 5.6), (12.6, 6.6), (11, 7.4), (6.6, 6)], j, 14, 2.8, tirus=-.1); s.D == 0 and s.sapu([(-6, 10.6, 77.6), (8, 13.2, 78), (22, 14.2, 76), (34, 14.4, 72.4), (48, 13.6, 69.6)], .28, W['putih'], 4, cermin=True, tumpul=0)
    s.D < 2 and s.sapu([(14, 13.6, 71), (0, 12, 74), (-8, 7, 77.4), (-9, 0, 77.6)], [.9] * 4, C, 8, cermin=True)
    # lampu belakang, spatbor belakang
    s.tempel(B, [(.38, 0, 1), (.42, .3), (.9, .52), (1.45, .44), (1.68, 0, 1), (1, -.03)], C, .35); s.tempel(B, [(.47, 0, 1), (.5, .24), (.9, .43), (1.4, .36), (1.58, 0, 1), (1, -.03)], W['merah'], .9); s.tempel(B, [(.62, .78, 1), (.7, 1.25), (1.2, 1.32), (1.5, .95, 1), (1.1, .74)], C, .35); s.tempel(B, [(.7, .84, 1), (.78, 1.18), (1.16, 1.24), (1.4, .95, 1), (1.08, .81)], W['jingga'], .7)
    s.kulit([[(-20, 0, 50), (-18, 6, 49)], [(-25, 0, 41), (-22, 7, 41)], [(-30.6, 0, 31), (-27.6, 6, 31)]], H, 2, 2, arah=(-1, 0, .3), dalam=H); pelat(s, W, -26, 42, 26, t=4.8)
    # lantai
    s.kulit([[(56, 0, 38), (56, 10, 38), (55, 15.6, 36.6), (54, 16.6, 31), (56, 12, 22)], [(68, 0, 38), (68, 11, 38), (68, 16.6, 36.6), (68, 17.4, 30), (68, 11, 19)], [(82, 0, 38), (82, 11.6, 38), (82, 17.2, 36.8), (82, 18, 29), (82, 11, 19)], [(92, 0, 41), (92.6, 12, 41), (94, 18, 38), (95, 18.4, 30), (95, 11, 21)], [(97, 0, 50), (98, 12.6, 49), (102, 19, 42), (105, 18, 33), (106, 9, 28)]], K, 3, 3, arah=(0, 0, 1)); s.kulit([[(62, 0, 39), (62, 9, 39)], [(76, 0, 39), (76, 11, 39)], [(90, 0, 41), (90, 11.6, 41)], [(94, 0, 46), (94, 11, 45.4)]], W['karet'], 2, 2, arah=(-.3, 0, 1)); s.D == 0 and [s.sapu([(60 + 2 * i, 13.4 + i * 1.3, 38.3), (78, 14 + i * 1.3, 38.4 - i * .3), (92, 14.8 + i * 1.2, 40.4 - i * .6)], (.4, .3), W['karet'], 4, cermin=True, tumpul=0) for i in range(3)]
    # tameng depan
    T = [[(101, 0, 98), (100.6, 5, 97.6), (99, 9, 95)], [(109, 0, 91), (107.6, 9, 90), (102.6, 16, 86.6)], [(118, 0, 80), (115.6, 11.4, 79), (108, 20, 76)], [(125, 0, 68), (122, 12.4, 67), (113, 21.6, 64)], [(128.6, 0, 58), (124.6, 12.4, 56.6), (115, 21, 52)], [(124, 0, 44), (120, 11.6, 43), (112, 19, 40)], [(112, 0, 30), (110, 10, 29.6), (105, 17, 30)]]
    L = s.kulit(T, K, 3, 3); s.kulit([[(p[0] - 4.5 - i * .3, p[1], p[2]) for p in b] for i, b in enumerate(T[:6])], K, 2, 3, arah=(-1, 0, 0))
    if s.D < 2:
        G = np.array([b[-1] for b in T] + [(96, 18.2, 31), (80, 17.8, 30), (62, 16.8, 31)]); s.sapu(G + (-1.6, .3, 0), .8, C, 6, k=2, cermin=True); s.sapu([(101, 0, 98.8), (100, 5.2, 98.4), (97.4, 9.4, 95.4)], .7, C, 6, cermin=True)
        s.kulit([[(107, 0, 95), (106, 2.4, 94.4)], [(118.6, 0, 82.4), (117.4, 3, 81.6)], [(128, 0, 68.4), (126.6, 3.6, 67.6)], [(131, 0, 58.6), (129, 3.4, 57.4)]], K, 3, 2)  # dasi
        s.D == 0 and [s.kulit([[(127.4 + i * .9, 0, 69.6 - i * 3.2), (126 + i * .9, 3.6, 70.4 - i * 3.2)], [(128.6 + i * .9, 0, 67.8 - i * 3.2), (127 + i * .9, 3.4, 68.8 - i * 3.2)]], W['stiker2' if o.get('stiker', 1) else 'krom'], 1, 2) for i in range(3)]
    s.tempel(L, [(2.6, 1.2, 1), (2.4, 1.55), (3.6, 1.72), (3.95, 1.5), (3.9, 1.1, 1)], C, .2); s.tempel(L, [(2.72, 1.25, 1), (2.6, 1.5), (3.55, 1.65), (3.82, 1.45), (3.8, 1.16, 1)], W['lensa'], .4); s.tempel(L, [(3.3, 1.22, 1), (3.3, 1.58, 1), (3.55, 1.62), (3.78, 1.44), (3.76, 1.18, 1)], W['jingga'], .5, 2)
    if o.get('stiker', 1) and o.get('garis'): s.panel([(-8, 47, 1), (16, 41, 1), (40, 38, 1), (40, 40, 1), (16, 43.6, 1), (-8, 50, 1)], lambda P: w(P) + .6, W['stiker2'], r=.2, t=.6, g=8, n=1)
    # spatbor depan
    s.kulit([[(110, 0, 40), (109.6, 8, 36), (110, 10.6, 28)], [(113, 0, 50.6), (112.6, 9, 46), (113, 11, 36)], [(122, 0, 57.4), (121.6, 9.6, 53), (121, 11.2, 43.6)], [(134, 0, 57.6), (133, 9.6, 53.4), (132, 11, 45)], [(145, 0, 51.6), (143.6, 8.4, 48.4), (141.6, 9.8, 43)], [(151.6, 0, 42.6), (149.6, 5, 42), (147.6, 7.4, 40.6)]], K, 3, 3, arah=(0, 0, 1), dalam=H); s.D < 2 and s.kulit([[(133, 0, 59), (133, 1.1, 58.6)], [(143, 0, 54.2), (142.6, 1.1, 53.8)], [(149.6, 0, 46), (149, 1, 45.8)]], C, 3, 1, arah=(0, 0, 1))
    # kepala setang
    M = s.kulit([[(101, 0, 115), (100, 4, 114.6), (96, 6, 113.8), (92, 5.4, 112.6), (89.6, 3.4, 111.6), (89, 0, 111.6)], [(107, 0, 111.6), (106, 6.6, 110.6), (99, 10.6, 108.6), (91, 11, 107.4), (86.8, 7.4, 107), (86, 0, 107)], [(108.2, 0, 105.4), (107.2, 7.6, 105), (99, 12, 102.6), (91, 12.2, 102), (86, 8, 102), (85, 0, 102)], [(107, 0, 99.6), (105, 6.4, 99.2), (99, 9, 98), (92.6, 9.4, 97), (88.6, 6, 96.6), (88, 0, 96.6)], [(100, 0, 93), (99, 5, 93), (96.4, 6.6, 93), (93.6, 6.4, 93), (91.6, 4.4, 93), (91, 0, 93)]], K, 3, 3, tutup=True); s.tempel(M, [(.75, 4.1, 1), (.7, 5, 1), (1.7, 5, 1), (1.75, 4, 1)], W['layar'], .55)
    if s.D < 2:
        P = lambda a, d, k: (107.2 + d + (1.2 if abs(math.sin(a)) < .5 else 0), 7.0 * k * np.sign(math.cos(a)) * abs(math.cos(a)) ** .62, 105.2 + 5.6 * k * np.sign(math.sin(a)) * abs(math.sin(a)) ** .62); n = (20, 10)[s.D]; a = [i / n * 2 * PI for i in range(n)]; V = [P(q, 0, 1.12) for q in a] + [P(q, 1.8, 1.08) for q in a] + [P(q, 1.7, .9) for q in a] + [P(q, .9, .86) for q in a]; s.taruh(V, [(i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n) for i in range(3) for j in range(n)][::1], C); s.taruh([P(q, 1.0, .88) for q in a], [tuple(range(n))], W['lensa'])
    kemudi(s, W, 97, 95, 'cat'); setang(s, W, 82, 103, 11, 33, o.get('spion', 'krom'), tuas='krom')
    if o.get('angin'): angin(s, W, (106, 112), (97, 140), 17, 'kaca')
    if o.get('sandaran') and s.D < 2: s.sapu([(-8, 9, 78), (-18, 9, 81), (-20, 9, 96), (-20, 0, 99)], .8, C, 6, cermin=True); s.sapu([(-18.6, -8, 92), (-18.6, 8, 92)], (1.4, 4), W['jok'], 8, 3); [s.sapu([(-10 - i * 3.4, -9, 80.4), (-10 - i * 3.4, 9, 80.4)], .6, C, 6, k=1) for i in range(3)]
    if o.get('kotak'): boks(s, W, -16, 82)


def boks(s, W, X, Z):
    """Boks belakang."""
    s.sapu([(X + 14, 0, Z + 1), (X - 2, 0, Z + 1)], [(9, .8), (8, .8)], W['besi'], 8, 4, k=1); s.sapu([(X + 15, 0, Z + 8), (X + 10, 0, Z + 9), (X - 10, 0, Z + 9), (X - 16, 0, Z + 8)], [(15, 5.6), (18, 7), (18, 7), (15, 5.6)], W['doff'], 12, 4.5, k=2); s.sapu([(X + 14, 0, Z + 17), (X + 9, 0, Z + 19), (X - 9, 0, Z + 19), (X - 15, 0, Z + 17)], [(14.6, 3), (17.6, 5), (17.6, 5), (14.6, 3)], W['cat2'] if W.get('boks') else W['doff'], 12, 4, k=2)
    if s.D < 2: s.sapu([(X - 16.6, -13, Z + 13), (X - 16.6, 13, Z + 13)], (1, 1.4), W['merah'], 6, 3)


def angin(s, W, a, b, l, m='kaca'):
    """Kaca penahan angin."""
    if s.D > 1: return
    (x0, z0), (x1, z1) = a, b; f = lambda t: (x0 + (x1 - x0) * t, z0 + (z1 - z0) * t); G = [[(x + 1.5, 0, z), (x, l * k * .6, z), (x - 4, l * k, z - 1)] for (x, z), k in ((f(0), .7), (f(.35), .95), (f(.75), .95), (f(1), .62))]; s.kulit(G, W[m], 2, 3, dalam=W[m], tebal=.4)


# ---------------------------------------------------------------- paket: warna, velg, knalpot, aksesori
BENTUK = dict(bebek=(bebek, 123.5), matik=(matik, 128), maxi=(maxi, 135), kecil=(kecil, 124), klasik=(klasik, 134))
PAKET = {
    'bebek-striping': ('bebek', dict(cat='#17181b', stiker='#cfd3d6', stiker2='#c4141d', velg='#1b1c1f'), {}),
    'bebek-jari': ('bebek', dict(cat='#a3121b', stiker='#e9ebec', stiker2='#101215', velg='#c9ced2'), dict(gaya='jari', spatbor=1, krom=1, kata='KILAT')),
    'bebek-boks': ('bebek', dict(cat='#1d3f8f', stiker='#dfe3e6', stiker2='#6fb1e8', velg='#1b1c1f'), dict(kotak=1, spatbor=1)),
    'matik-harian': ('matik', dict(cat='#8f1019', stiker='#1a1b1e', stiker2='#d9dcdf', velg='#1a1b1e'), {}),
    'matik-ring17': ('matik', dict(cat='#eef0f0', stiker='#eef0f0', stiker2='#eef0f0', velg='#b80f3a', aksen='#c2141e'), dict(ring17=1, gaya='jari', knalpot='racing', spion='', stiker=0, aksen=1, ujung=1)),
    'maxi-harian': ('maxi', dict(cat='#10131c', velg='#c4121b'), {}),
    'maxi-grafiti': ('maxi', dict(cat='#6fc3c7', stiker='#a9dcf2', velg='#c5cacf', aksen='#3f9fe0'), dict(gaya='d5', sayap=1, rok=1, grafiti='GATOT', cvt=1, aksen=1, angin=1, spion='', ujung=1, cakramkiri=1)),
    'maxi-boks': ('maxi', dict(cat='#2b4a7d', velg='#b98a34'), dict(kotak=1, sayap=0, rok=0)),
    'kecil-harian': ('kecil', dict(cat='#eceeee', stiker='#39b5bd', stiker2='#1f7f96', velg='#1a1b1e'), {}),
    'kecil-merahmuda': ('kecil', dict(cat='#c79ab4', stiker='#4b4a55', stiker2='#e9e4ea', velg='#cdd2d6', aksen='#c2141e'), dict(gaya='p6', tipis=1, knalpot='racing', spion='', proyektor=1, kolong=1, cvt=0, ujung=1)),
    'kecil-ungu': ('kecil', dict(cat='#8a2fa0', stiker='#f1eef3', stiker2='#141518', velg='#d3d7db', aksen='#2f7fd0'), dict(gaya='p5', tipis=1, knalpot='racinghitam', spion='kotak1', proyektor=1, kolong=1, aksen=1, ujung=1)),
    'klasik-putih': ('klasik', dict(cat='#ece9e1', stiker2='#b5121c', velg='#bfc4c8', aksen='#c2141e'), dict(gaya='kipas', aksen=1)),
    'klasik-ban-putih': ('klasik', dict(cat='#9fd0bd', velg='#d6dadd'), dict(putih=1, sadel=1, sandaran=1, stiker=0)),
    'klasik-angin': ('klasik', dict(cat='#e0b32c', velg='#1b1c1f'), dict(angin=1, garis=1)),
}


def buat(R, paket, c=(0, 0, 0), rz=0, D=0, padat=True, cat=None, skala=1):
    """Taruh satu motor di ruang R. c = titik tanah di tengah kedua roda; cat = ganti warna bodi; D = 0 dekat (±16.000 segitiga), 1 sedang (±3.800), 2 jauh (±850)."""
    j, w, o = PAKET[paket]; f, WB = BENTUK[j]; W = warna_motor(**{**w, **({'cat': cat} if cat else {})}); W |= {k: o.get(k) for k in ('boks', 'gelap')} | {'kaliper': o.get('aksen')}
    with R.dorong(c, rz):
        t = Motor(R, WB, D); t.skala = skala; f(t, W, o)
        if padat: R.tabrak((0, 0, .55), (.66, 1.8, 1.1))


def segitiga(R): return sum(len(f) - 2 for b in R.B for f in b[1])


def potret(nama, dari, ke, fov=30, u=(1100, 720), orto=0, contoh=24):
    s = bpy.context.scene; c = bpy.data.cameras.new('i'); c.angle = math.radians(fov); c.clip_start = .05; k = bpy.data.objects.new('i', c); s.collection.objects.link(k); k.location = dari; k.rotation_euler = (Vector(ke) - Vector(dari)).to_track_quat('-Z', 'Y').to_euler(); s.camera = k
    if orto: c.type = 'ORTHO'; c.ortho_scale = orto
    r = s.render; r.resolution_x, r.resolution_y = u; s.cycles.samples = contoh; s.cycles.use_denoising = True; s.cycles.max_bounces = 4; s.view_settings.view_transform = 'AgX'; r.image_settings.file_format = 'JPEG'; r.filepath = os.path.join(KERJA, nama + '.jpg'); bpy.ops.render.render(write_still=True); print('potret', nama, flush=True)


def studio(R):
    lt = bahan('lt', '#b9bcc0', .7); R.kotak((0, 0, -.05), (60, 60, .1), lt, b=0); langit((.8, .88, 1), .9, 3.4, (.5, .45, -.8))


# ---------------------------------------------------------------- ribuan motor di parkiran kampus
CAT = dict(bebek='#15161a #15161a #15161a #8c1119 #1c3a86 #8d9398 #12402f', matik='#15161a #15161a #15161a #8c1119 #e6e8e8 #23488f #6d7277 #4a3428', maxi='#12141b #12141b #2f3338 #e4e6e6 #27437a #7a1018 #6b6f73', kecil='#e6e8e8 #17181c #17181c #b4121c #2554a6 #c08fac #7b2c93 #1f8f97', klasik='#e9e6dd #93c7b3 #d8a92c #a01a1f #7fb0cf #3b3f45 #d9cdb2')
RAMAI = {'bebek-striping': 17, 'bebek-jari': 8, 'bebek-boks': 5, 'matik-harian': 22, 'matik-ring17': 5, 'maxi-harian': 11, 'maxi-grafiti': 4, 'maxi-boks': 4, 'kecil-harian': 10, 'kecil-merahmuda': 3, 'kecil-ungu': 3, 'klasik-putih': 4, 'klasik-ban-putih': 2, 'klasik-angin': 2}  # perbandingan jenis: parkiran kampus lebih banyak matik dan bebek berwarna gelap


def kampus(H):
    """Ganti motor di berkas kampus: letak dan arah tetap; jenis, warna, dan bentuknya diacak dengan benih tetap. Warna butir hanya mengenai cat: bahan lain diberi nyala -1 (lihat Susun di RWBInti.hlsl)."""
    H.d['jala'] = [j for j in H.d['jala'] if not j['nama'].startswith('s_motor')]; H.d['lod'] = [l for l in H.d['lod'] if not l['j'].startswith('motor')]
    for p in PAKET:
        for D in (1, 2, 3):
            R = Ruang('k'); buat(R, p, D=min(D, 2), padat=False, cat='#ffffff'); o = R.objek()
            for m in bpy.data.materials:
                if m.name.startswith('mt_') and not m.name.startswith('mt_cat#ffffff_') and 'rwb' in m: m['rwb'] = json.dumps({**json.loads(m['rwb']), 'nyala': -1})
            if D == 3: w = o.modifiers.new('las', 'WELD'); w.merge_threshold = .004; w = o.modifiers.new('ringan', 'DECIMATE'); w.ratio = .26; w.use_collapse_triangulate = True
            x = H.dari_objek(f's_motor-{p}_{D - 1}', [o], satuan=True); print(p, D, x['ni'] // 3, x['nv'], flush=True); bpy.data.objects.remove(o)
        H.d['lod'].append({'j': 'motor-' + p, 'r': [12, 36, 190]})
    acak = np.random.default_rng(12); lain = []; nama = list(RAMAI); w = np.array([RAMAI[p] for p in nama], 'f8'); n = 0
    for s in H.d['salin']:
        if s['j'] != 'motor': lain.append(s); continue
        F = H.ambil(s['o'], s['n'] * 10, 'f4').reshape(-1, 10).copy(); k = acak.choice(len(nama), len(F), p=w / w.sum()); n += len(F)
        for i in np.unique(k): G = F[k == i]; c = [hexa(v) for v in CAT[PAKET[nama[i]][0]].split()]; G[:, 7:10] = [c[v] for v in acak.integers(len(c), size=len(G))]; lain.append({**s, 'j': 'motor-' + nama[i], 'n': len(G), 'o': H.tulis(G)})
    assert n == sum(s['n'] for s in lain if s['j'].startswith('motor-')) > 3000; H.d['salin'] = lain; print(n, 'motor,', len(lain), 'petak')


if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:]; bersih(); R = Ruang('motor')
    if A[0] == 'samping':
        for i, p in enumerate(A[1:]):
            R = Ruang('m'); buat(R, p, D=0, padat=False); print(p, segitiga(R)); o = R.objek(); R2 = Ruang('s'); i == 0 and (studio(R2), R2.objek()); WB = BENTUK[PAKET[p][0]][1] / 100; dd = float(os.environ.get('SISI', -1)); potret('mt_' + p, (dd * 6, -.12, .66), (0, -.12, .66), 30, (1300, 860), 2.1); bpy.data.objects.remove(o)
    if A[0] == 'intip':
        studio(R); N = A[1:] or list(PAKET); k = 5
        for i, p in enumerate(N): a = segitiga(R); buat(R, p, ((i % k) * 1.75, (i // k) * 2.6, 0), -.85, padat=False); print(p, segitiga(R) - a, flush=True)
        R.objek(); b = min(len(N), k); r = (len(N) - 1) // k + 1; m = ((b - 1) * .875, (r - 1) * 1.3 - .1, .5); potret('mt_semua', (m[0] + 0, m[1] - 9.5, 3.4 + r), m, 20 + b * 7.4, (1900, 330 + 240 * r))
    if A[0] == 'dekat':  # dekat sudut,tinggi,jarak[,tuju z] paket…
        studio(R); a, t, d, *z = (float(x) for x in A[1].split(',')); a = math.radians(a)
        for i, p in enumerate(A[2:]): buat(R, p, (i * 40, 0, 0), D=int(os.environ.get('D', 0)), padat=False); print(p, segitiga(R))
        R.objek()
        n = int(os.environ.get('MULAI', 0))
        for i, p in enumerate(A[2:]): potret(f'mt_d{i + n}', (i * 40 + d * math.sin(a), -d * math.cos(a), t), (i * 40, 0, z[0] if z else .56), 30, (900, 680), contoh=14)
    if A[0] == 'kampus': H = Berkas.baca(A[1]); kampus(H); H.simpan(A[2])  # kampus <asal.rwb> <hasil.rwb>
    if A[0] == 'balik':  # muka yang terbalik (tak terlihat di Unity) tampil merah: balik <rincian>
        k = 7; m = bpy.data.materials.new('balik'); m.use_nodes = True; N, Lk = m.node_tree.nodes, m.node_tree.links; e = N.new('ShaderNodeEmission'); g = N.new('ShaderNodeNewGeometry'); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[7].default_value = (1, 0, 0, 1); Lk.new(g.outputs['Backfacing'], x.inputs[0]); q = N.new('ShaderNodeVectorMath'); q.operation = 'DOT_PRODUCT'; q.inputs[1].default_value = (.3, -.4, .8); Lk.new(g.outputs['Normal'], q.inputs[0]); y = N.new('ShaderNodeMath'); y.inputs[1].default_value = .5; y.operation = 'MULTIPLY_ADD'; y.inputs[2].default_value = .5; Lk.new(q.outputs['Value'], y.inputs[0]); Lk.new(y.outputs[0], x.inputs[6]); Lk.new(x.outputs[2], e.inputs[0]); Lk.new(e.outputs[0], N['Material Output'].inputs[0]); bpy.context.view_layer.material_override = m
        for v, rz in enumerate((-.7, 2.5)):
            R = Ruang('m')
            for i, p in enumerate(PAKET): buat(R, p, ((i % k) * 1.9, -(i // k) * 2.4, 0), rz, D=int(A[1]), padat=False)
            o = R.objek(); potret(f'mt_balik{v}', (5.7, -13, 8), (5.7, -1, .5), 52, (2400, 900), contoh=6); bpy.data.objects.remove(o)
    if A[0] == 'rinci':
        studio(R)
        for i, p in enumerate(A[1:]):
            for d in (0, 1, 2): a = segitiga(R); buat(R, p, (d * 1.6, i * 2.5, 0), -.85, D=d, padat=False); print(p, d, segitiga(R) - a, flush=True)
        R.objek(); n = len(A) - 1; potret('mt_rinci', (1.6, -7, 2 + n), (1.6, n * 1.1 - 1, .5), 40, (1500, 500 + 250 * n))
